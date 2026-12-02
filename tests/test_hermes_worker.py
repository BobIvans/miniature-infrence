"""Scheduler and ledger integration tests for HermesWorker."""
from __future__ import annotations

import hashlib
import subprocess
from pathlib import Path

import pytest

from inference_factory.contracts.budget import BudgetEnvelope
from inference_factory.contracts.lease import Lease
from inference_factory.contracts.task import Task
from inference_factory.control_plane.governor import BudgetGovernor
from inference_factory.ledger.store import EventStore
from inference_factory.workers.base import WorkerError
from inference_factory.workers.hermes_runner import HermesRunConfig, HermesRunnerError
from inference_factory.workers import hermes_worker as worker_module


def _git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        check=True, capture_output=True, text=True,
    )
    return result.stdout.strip()


def _repo(tmp_path: Path) -> tuple[Path, str]:
    repo = tmp_path / "source"
    repo.mkdir()
    subprocess.run(["git", "init", str(repo)], check=True, capture_output=True)
    _git(repo, "config", "user.name", "Hermes test")
    _git(repo, "config", "user.email", "hermes-test@example.invalid")
    (repo / "src").mkdir()
    (repo / "src" / "module.py").write_text("VALUE = 1\n", encoding="utf-8")
    _git(repo, "add", "src/module.py")
    _git(repo, "commit", "-m", "fixture")
    return repo, _git(repo, "rev-parse", "HEAD")


def _task(sha: str, *, task_id: str = "hermes-task-1") -> Task:
    return Task(
        task_id=task_id,
        goal_id="goal-1",
        title="Update module",
        owner="hermes-worker-1",
        base_commit=sha,
        owned_paths=("src/module.py",),
        budget=BudgetEnvelope(
            max_tokens=10_000,
            max_output_tokens=5_000,
            max_model_calls=2,
            max_runtime_minutes=10,
        ),
        acceptance_command="pytest -q",
        created_at_unix=1_700_000_000,
    )


def _lease(task_id: str = "hermes-task-1") -> Lease:
    return Lease(
        task_id=task_id,
        worker_id="hermes-worker-1",
        fencing_token=1,
        acquired_at_unix=1_700_000_000,
        expires_at_unix=1_700_000_300,
        heartbeat_at_unix=1_700_000_000,
    )


def _config() -> HermesRunConfig:
    return HermesRunConfig(
        executable="hermes",
        base_url="http://127.0.0.1:8000/v1",
        model="local/qualified-model",
        context_window_tokens=64_000,
        context_window_verified=True,
        context_window_evidence="model context manifest sha256:abc123",
        hardware_status="QUALIFIED",
        hardware_evidence_ref="MI300X receipt #42",
        server_output_token_cap=2_048,
        server_output_cap_evidence_ref="gateway-policy: max_tokens=2048",
    )


def _fake_run(**kwargs):
    heartbeat_check = kwargs["heartbeat_check"]
    halt_check = kwargs["halt_check"]
    if heartbeat_check:
        heartbeat_check()
    if halt_check and halt_check():
        raise HermesRunnerError("Hermes cancelled by out-of-band halt")
    artifact_dir = Path(kwargs["artifact_dir"])
    artifact_dir.mkdir(parents=True, exist_ok=True)
    patch = b"diff --git a/src/module.py b/src/module.py\n"
    patch_path = artifact_dir / "candidate.patch"
    receipt_path = artifact_dir / "run-receipt.json"
    patch_path.write_bytes(patch)
    import json
    receipt = {
        "status": "CANDIDATE_PATCH_UNCOMMITTED",
        "patch_sha256": hashlib.sha256(patch).hexdigest(),
        "patch_path": str(patch_path),
        "context_pack_sha256": "c" * 64,
        "changed_paths": ["src/module.py"],
        "input_tokens": 100,
        "output_tokens": 50,
        "elapsed_seconds": 2.0,
    }
    receipt_path.write_text(json.dumps(receipt), encoding="utf-8")
    return receipt


def _worker(tmp_path, repo, store, governor, heartbeat, capsule_resolver=None):
    return worker_module.HermesWorker(
        worker_id="hermes-worker-1",
        repo_root=repo,
        worktree_root=tmp_path / "worktrees",
        artifact_root=tmp_path / "artifacts",
        capsule_resolver=capsule_resolver or (
            lambda _task: (tmp_path / "capsule.json", "b" * 40)
        ),
        store=store,
        governor=governor,
        config=_config(),
        heartbeat=heartbeat,
    )


def test_hermes_worker_creates_linked_worktree_and_stores_receipts(
    tmp_path, monkeypatch
):
    repo, sha = _repo(tmp_path)
    store = EventStore(tmp_path / "ledger.sqlite3")
    governor = BudgetGovernor(
        "task-1",
        BudgetEnvelope(
            max_tokens=1_000,
            max_output_tokens=500,
            max_model_calls=2,
            max_runtime_minutes=10,
        ),
    )
    heartbeats = []
    worker = _worker(
        tmp_path, repo, store, governor,
        heartbeat=lambda lease: (heartbeats.append(lease.task_id) or lease),
    )
    monkeypatch.setattr(worker_module, "run_hermes_task", _fake_run)

    result = worker.execute(_task(sha), _lease(), repo_sha=sha, halt_check=lambda: False)

    assert result.ok is True
    assert len(result.artifact_ids) == 2
    assert result.patch_paths == ["src/module.py"]
    assert heartbeats == ["hermes-task-1"]
    assert governor.usage.tokens == 150
    assert governor.usage.output_tokens == 50
    created_worktrees = list((tmp_path / "worktrees").iterdir())
    assert len(created_worktrees) == 1
    assert created_worktrees[0].name.startswith("hermes-hermes-task-1-")
    assert (created_worktrees[0] / ".git").exists()
    patch, patch_meta = store.get_artifact(result.artifact_ids[0])
    receipt, receipt_meta = store.get_artifact(result.artifact_ids[1])
    assert patch.startswith(b"diff --git")
    assert b"CANDIDATE_PATCH_UNCOMMITTED" in receipt
    assert patch_meta["repo_sha"] == sha
    assert receipt_meta["context_pack_sha256"] == "c" * 64
    store.close()


def test_hermes_worker_rejects_task_sha_mismatch_before_creating_worktree(
    tmp_path,
):
    repo, sha = _repo(tmp_path)
    store = EventStore(tmp_path / "ledger.sqlite3")
    governor = BudgetGovernor("task-1", BudgetEnvelope(max_tokens=1000))
    worker = _worker(tmp_path, repo, store, governor, heartbeat=lambda lease: lease)

    with pytest.raises(WorkerError, match="scheduler repo_sha"):
        worker.execute(_task("a" * 40), _lease(), repo_sha=sha)

    assert not (tmp_path / "worktrees" / "hermes-task-1").exists()
    store.close()


def test_hermes_worker_preserves_artifacts_when_budget_is_exceeded(
    tmp_path, monkeypatch
):
    repo, sha = _repo(tmp_path)
    store = EventStore(tmp_path / "ledger.sqlite3")
    governor = BudgetGovernor(
        "task-1",
        BudgetEnvelope(max_tokens=10, max_output_tokens=10, max_model_calls=2),
    )
    worker = _worker(tmp_path, repo, store, governor, heartbeat=lambda lease: lease)
    monkeypatch.setattr(worker_module, "run_hermes_task", _fake_run)

    result = worker.execute(_task(sha), _lease(), repo_sha=sha)

    assert result.ok is False
    assert len(result.artifact_ids) == 2
    assert "budget exceeded" in result.notes
    assert store.get_artifact(result.artifact_ids[0])[0].startswith(b"diff --git")
    assert governor.usage.tokens == 0
    store.close()


def test_hermes_worker_propagates_out_of_band_halt(tmp_path, monkeypatch):
    repo, sha = _repo(tmp_path)
    store = EventStore(tmp_path / "ledger.sqlite3")
    governor = BudgetGovernor("task-1", BudgetEnvelope(max_tokens=1000))
    worker = _worker(tmp_path, repo, store, governor, heartbeat=lambda lease: lease)

    def halted(**kwargs):
        raise HermesRunnerError("Hermes cancelled by out-of-band halt")

    monkeypatch.setattr(worker_module, "run_hermes_task", halted)
    with pytest.raises(WorkerError, match="out-of-band halt"):
        worker.execute(_task(sha), _lease(), repo_sha=sha, halt_check=lambda: True)
    store.close()
