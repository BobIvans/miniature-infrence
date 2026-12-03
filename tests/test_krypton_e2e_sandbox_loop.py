"""Simulated end-to-end proof of capsule -> Hermes adapter -> sandbox evaluator."""
from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

from inference_factory.contracts.budget import BudgetEnvelope
from inference_factory.contracts.goal import GoalContract
from inference_factory.contracts.task import Task, TaskGraph
from inference_factory.control_plane.governor import BudgetGovernor
from inference_factory.control_plane.halt import HaltSupervisor
from inference_factory.control_plane.scheduler import AgentScheduler
from inference_factory.control_plane.swarm import AutonomousCodingLoop
from inference_factory.evaluation.docker_sandbox import (
    DockerSandboxConfig,
    DockerSandboxEvaluator,
)
from inference_factory.ledger.store import EventStore
from inference_factory.repo_intel.pinned_capsule_resolver import (
    CapsulePin,
    PinnedStudiousCapsuleResolver,
)
from inference_factory.workers.hermes_runner import HermesRunConfig
from inference_factory.workers import hermes_worker as hermes_worker_module
from inference_factory.workers.hermes_worker import HermesWorker
from tests.test_studious_capsule import REPO_SHA, _write_capsule

BASE_TIME = 1_700_000_100
IMAGE = "python:3.13-slim@sha256:" + ("a" * 64)


def _git(repo: Path, *args: str) -> str:
    completed = subprocess.run(
        ["git", "-C", str(repo), *args],
        check=True,
        capture_output=True,
        text=True,
    )
    return completed.stdout.strip()


class FakeDocker:
    def __init__(self):
        self.calls = []

    def __call__(self, args, **kwargs):
        self.calls.append(list(args))
        if args[3:5] == ["image", "inspect"]:
            return subprocess.CompletedProcess(
                args,
                0,
                stdout=json.dumps([IMAGE]),
                stderr="",
            )
        if args[3] == "run":
            return subprocess.CompletedProcess(
                args,
                0,
                stdout="2 passed in 0.03s\n",
                stderr="",
            )
        raise AssertionError(f"unexpected fake Docker command: {args}")


def test_one_task_flows_through_pinned_capsule_worker_and_sandbox_evaluator(
    tmp_path,
    monkeypatch,
):
    source_repo = tmp_path / "miniature-source"
    source_repo.mkdir()
    subprocess.run(
        ["git", "init", str(source_repo)],
        check=True,
        capture_output=True,
    )
    _git(source_repo, "config", "user.name", "Krypton integration test")
    _git(source_repo, "config", "user.email", "krypton-integration@example.invalid")
    (source_repo / "src").mkdir()
    (source_repo / "tests").mkdir()
    (source_repo / "src" / "module.py").write_text(
        "VALUE = 1\n",
        encoding="utf-8",
    )
    (source_repo / "tests" / "test_smoke.py").write_text(
        "def test_fixture():\n    assert True\n",
        encoding="utf-8",
    )
    _git(source_repo, "add", "src/module.py", "tests/test_smoke.py")
    _git(source_repo, "commit", "-m", "integration base")
    base_sha = _git(source_repo, "rev-parse", "HEAD")

    capsule_build = tmp_path / "capsule-build"
    capsule_build.mkdir()
    capsule_source, capsule_payload = _write_capsule(capsule_build)
    capsule_root = tmp_path / "capsules"
    capsule_root.mkdir()
    capsule_path = capsule_root / "task-one.json"
    capsule_source.replace(capsule_path)
    capsule_resolver = PinnedStudiousCapsuleResolver(
        capsule_root=capsule_root,
        pins={
            "task-one": CapsulePin(
                relative_path="task-one.json",
                repo_sha=REPO_SHA,
                pack_sha256=capsule_payload["pack_sha256"],
            )
        },
    )

    store = EventStore(tmp_path / "ledger.sqlite3", now=lambda: BASE_TIME)
    scheduler = AgentScheduler(store, repo_sha=base_sha, now=lambda: BASE_TIME)
    goal = GoalContract(
        goal_id="goal-krypton-e2e",
        title="one bounded integration task",
        accountable_owner="operator",
        base_commit=base_sha,
        budget=BudgetEnvelope(
            max_tokens=5000,
            max_fanout=1,
            max_depth=1,
        ),
        acceptance_criteria=("candidate patch passes immutable base tests",),
        created_at_unix=BASE_TIME,
    )
    task = Task(
        task_id="task-one",
        goal_id=goal.goal_id,
        title="Change module value",
        owner="hermes-worker-1",
        base_commit=base_sha,
        owned_paths=("src/module.py",),
        budget=BudgetEnvelope(
            max_tokens=1000,
            max_output_tokens=500,
            max_model_calls=2,
            max_runtime_minutes=5,
            max_fanout=1,
            max_depth=1,
        ),
        acceptance_command="pytest -q tests/test_smoke.py",
        created_at_unix=BASE_TIME,
    )
    scheduler.submit_plan(
        goal,
        TaskGraph(goal_id=goal.goal_id, tasks=(task,)),
    )
    goal_governor = BudgetGovernor(goal.goal_id, goal.budget)
    worker_governor = goal_governor.child(
        "hermes-worker-1",
        BudgetEnvelope(
            max_tokens=2000,
            max_output_tokens=1000,
            max_model_calls=2,
            max_runtime_minutes=5,
            max_fanout=1,
            max_depth=1,
        ),
    )
    worker_config = HermesRunConfig(
        executable="hermes",
        base_url="http://127.0.0.1:8000/v1",
        model="fixture-only/model",
        context_window_tokens=64_000,
        context_window_verified=True,
        context_window_evidence="fixture-only context evidence",
        hardware_status="TEST_FIXTURE_ONLY",
        hardware_evidence_ref="not real hardware evidence",
        server_output_token_cap=2048,
        server_output_cap_evidence_ref="fixture-only output cap",
    )

    def fake_hermes_run(**kwargs):
        assert kwargs["capsule_repo_sha"] == REPO_SHA
        assert Path(kwargs["capsule_path"]) == capsule_path
        assert kwargs["heartbeat_check"] is not None
        kwargs["heartbeat_check"]()
        workspace = Path(kwargs["workspace"])
        (workspace / "src" / "module.py").write_text(
            "VALUE = 2\n",
            encoding="utf-8",
        )
        patch = subprocess.run(
            ["git", "-C", str(workspace), "diff", "--binary", "HEAD"],
            check=True,
            capture_output=True,
        ).stdout
        artifact_dir = Path(kwargs["artifact_dir"])
        artifact_dir.mkdir(parents=True, exist_ok=True)
        patch_path = artifact_dir / "candidate.patch"
        receipt_path = artifact_dir / "run-receipt.json"
        patch_path.write_bytes(patch)
        receipt = {
            "status": "CANDIDATE_PATCH_UNCOMMITTED",
            "patch_sha256": hashlib.sha256(patch).hexdigest(),
            "patch_path": str(patch_path),
            "context_pack_sha256": capsule_payload["pack_sha256"],
            "changed_paths": ["src/module.py"],
            "input_tokens": 100,
            "output_tokens": 50,
            "elapsed_seconds": 0.1,
        }
        receipt_path.write_text(json.dumps(receipt), encoding="utf-8")
        return receipt

    monkeypatch.setattr(
        hermes_worker_module,
        "run_hermes_task",
        fake_hermes_run,
    )
    worker = HermesWorker(
        worker_id="hermes-worker-1",
        repo_root=source_repo,
        worktree_root=tmp_path / "hermes-worktrees",
        artifact_root=tmp_path / "hermes-artifacts",
        capsule_resolver=capsule_resolver,
        store=store,
        governor=worker_governor,
        config=worker_config,
        heartbeat=scheduler.heartbeat,
    )
    fake_docker = FakeDocker()
    evaluator = DockerSandboxEvaluator(
        repo_root=source_repo,
        work_root=tmp_path / "evaluator-work",
        store=store,
        config=DockerSandboxConfig(image_ref=IMAGE),
        docker_runner=fake_docker,
    )
    halt = HaltSupervisor(store, repo_sha=base_sha)
    loop = AutonomousCodingLoop(
        store=store,
        scheduler=scheduler,
        evaluator=evaluator,
        governor=goal_governor,
        halt=halt,
        workers=(worker,),
        goal_id=goal.goal_id,
        repo_sha=base_sha,
    )

    receipt = loop.run(
        max_tasks=1,
        execute=True,
        approval_ref="operator-e2e-approval-001",
    )

    assert receipt.status == "COMPLETED"
    assert receipt.execution_label == "UNQUALIFIED_CANDIDATE"
    assert receipt.processed_task_ids == ("task-one",)
    assert receipt.accepted_task_ids == ("task-one",)
    assert store.task_status("task-one") == "ACCEPTED"
    evaluation_events = store.events_by_type("evaluation_recorded")
    assert len(evaluation_events) == 1
    assert evaluation_events[0].payload["verdict"] == "PASS"
    assert goal_governor.usage.tokens == 150
    assert any(call[3] == "run" for call in fake_docker.calls)

    # Source checkout remains exactly at its base SHA and clean.
    assert _git(source_repo, "rev-parse", "HEAD") == base_sha
    assert _git(source_repo, "status", "--porcelain") == ""
    store.close()
