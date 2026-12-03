"""Security and behavior tests for the pinned Docker sandbox evaluator."""
from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

import pytest

from inference_factory.contracts.budget import BudgetEnvelope
from inference_factory.contracts.task import Task
from inference_factory.evaluation.base import EvaluatorError
from inference_factory.evaluation.docker_sandbox import (
    DockerSandboxConfig,
    DockerSandboxEvaluator,
)
from inference_factory.ledger.store import EventStore

IMAGE = "python:3.13-slim@sha256:" + ("a" * 64)
BASE_TIME = 1_700_000_000


def _git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()


def _repo(tmp_path: Path) -> tuple[Path, str]:
    repo = tmp_path / "source"
    repo.mkdir()
    subprocess.run(["git", "init", str(repo)], check=True, capture_output=True)
    _git(repo, "config", "user.name", "Sandbox test")
    _git(repo, "config", "user.email", "sandbox-test@example.invalid")
    (repo / "src").mkdir()
    (repo / "tests").mkdir()
    (repo / "src" / "module.py").write_text("VALUE = 1\n", encoding="utf-8")
    (repo / "config").mkdir()
    (repo / "config" / "secret.txt").write_text("VALUE = 1\n", encoding="utf-8")
    (repo / "conftest.py").write_text("VALUE = 1\n", encoding="utf-8")
    (repo / "tests" / "test_smoke.py").write_text(
        "def test_fixture():\n    assert True\n",
        encoding="utf-8",
    )
    _git(
        repo,
        "add",
        "src/module.py",
        "config/secret.txt",
        "conftest.py",
        "tests/test_smoke.py",
    )
    _git(repo, "commit", "-m", "sandbox fixture")
    return repo, _git(repo, "rev-parse", "HEAD")


def _task(
    sha: str,
    *,
    owned_paths=("src/module.py",),
    command="pytest -q tests/test_smoke.py",
) -> Task:
    return Task(
        task_id="task-sandbox-1",
        goal_id="goal-sandbox",
        title="Update module under sandbox evaluation",
        owner="coder-1",
        base_commit=sha,
        owned_paths=tuple(owned_paths),
        budget=BudgetEnvelope(
            max_tokens=5000,
            max_output_tokens=2000,
            max_model_calls=2,
            max_runtime_minutes=5,
            max_fanout=1,
            max_depth=1,
        ),
        acceptance_command=command,
        created_at_unix=BASE_TIME,
    )


def _patch(*, path="src/module.py") -> bytes:
    return (
        f"diff --git a/{path} b/{path}\n"
        f"--- a/{path}\n"
        f"+++ b/{path}\n"
        "@@ -1 +1 @@\n"
        "-VALUE = 1\n"
        "+VALUE = 2\n"
    ).encode("utf-8")


class FakeDocker:
    def __init__(
        self,
        *,
        image_ref=IMAGE,
        exit_code=0,
        output="3 passed in 0.1s\n",
        timeout=False,
    ):
        self.image_ref = image_ref
        self.exit_code = exit_code
        self.output = output
        self.timeout = timeout
        self.calls: list[list[str]] = []

    def __call__(self, args, **kwargs):
        self.calls.append(list(args))
        assert kwargs["shell"] is False
        assert kwargs["check"] is False
        if args[3:5] == ["image", "inspect"]:
            return subprocess.CompletedProcess(
                args,
                0,
                stdout=json.dumps([self.image_ref]),
                stderr="",
            )
        if args[3] == "run":
            cidfile = Path(args[args.index("--cidfile") + 1])
            cidfile.write_text("0123456789abcdef0123", encoding="ascii")
            if self.timeout:
                raise subprocess.TimeoutExpired(args, kwargs["timeout"])
            return subprocess.CompletedProcess(
                args,
                self.exit_code,
                stdout=self.output,
                stderr="",
            )
        if args[3:5] == ["rm", "-f"]:
            return subprocess.CompletedProcess(args, 0, stdout="", stderr="")
        raise AssertionError(f"unexpected docker command: {args}")


def _setup(
    tmp_path,
    *,
    fake=None,
    task=None,
    patch=None,
    command=None,
    owned_paths=("src/module.py",),
):
    repo, sha = _repo(tmp_path)
    store = EventStore(tmp_path / "ledger.sqlite3", now=lambda: BASE_TIME)
    selected_task = task or _task(
        sha,
        owned_paths=owned_paths,
        command=command or "pytest -q tests/test_smoke.py",
    )
    store.append(
        type="task_registered",
        actor="test",
        goal_id=selected_task.goal_id,
        task_id=selected_task.task_id,
        repo_sha=sha,
        payload={
            "task": selected_task.model_dump(mode="json"),
            "initial_status": "READY",
        },
        idempotency_key="task-reg:" + selected_task.task_id,
    )
    patch_bytes = patch if patch is not None else _patch()
    patch_sha = hashlib.sha256(patch_bytes).hexdigest()
    patch_id = store.store_artifact(
        content=patch_bytes,
        kind="patch",
        meta={
            "task_id": selected_task.task_id,
            "repo_sha": sha,
            "sha256": patch_sha,
        },
    )
    docker = fake or FakeDocker()
    evaluator = DockerSandboxEvaluator(
        repo_root=repo,
        work_root=tmp_path / "evaluation-work",
        store=store,
        config=DockerSandboxConfig(
            image_ref=IMAGE,
            timeout_seconds=30,
        ),
        docker_runner=docker,
    )
    return repo, sha, store, selected_task, patch_id, docker, evaluator


def test_evaluator_handles_new_file_patch_within_owned_paths(tmp_path):
    new_file_patch = (
        "diff --git a/src/new_module.py b/src/new_module.py\\n"
        "new file mode 100644\\n"
        "--- /dev/null\\n"
        "+++ b/src/new_module.py\\n"
        "@@ -0,0 +1 @@\\n"
        "+VALUE = 2\\n"
    ).encode("utf-8")
    _, sha, store, task, patch_id, _, evaluator = _setup(
        tmp_path,
        owned_paths=("src/new_module.py",),
        patch=new_file_patch,
    )

    receipt = evaluator.evaluate(
        task_id=task.task_id,
        attempt_id="attempt-new-file",
        candidate_commit=sha,
        artifact_ids=[patch_id],
        acceptance_command=task.acceptance_command,
    )

    assert receipt.verdict == "PASS"
    assert receipt.candidate_commit != sha
    store.close()


def test_sandbox_evaluator_creates_exact_candidate_and_records_provenance(tmp_path):
    _, sha, store, task, patch_id, docker, evaluator = _setup(tmp_path)

    receipt = evaluator.evaluate(
        task_id=task.task_id,
        attempt_id="attempt-001",
        candidate_commit=sha,
        artifact_ids=[patch_id],
        acceptance_command=task.acceptance_command,
    )

    assert receipt.verdict == "PASS"
    assert receipt.candidate_commit != sha
    assert receipt.base_commit == sha
    assert receipt.candidate_patch_sha256 == hashlib.sha256(_patch()).hexdigest()
    assert receipt.evaluator_image_digest == "sha256:" + ("a" * 64)
    assert receipt.exit_code == 0
    assert receipt.log_sha256
    assert receipt.tests_passed == 3
    assert len(receipt.evidence_artifact_ids) == 2

    run_call = next(call for call in docker.calls if call[3] == "run")
    for flag in (
        "--pull=never",
        "--network=none",
        "--read-only",
        "--cap-drop=ALL",
        "--security-opt=no-new-privileges:true",
        "--pids-limit",
        "--memory",
        "--cpus",
        "--user",
        "--tmpfs",
        "--mount",
    ):
        assert flag in run_call
    assert "65532:65532" in run_call
    assert not any("DOCKER_HOST" in item or "API_KEY" in item for item in run_call)
    assert any("target=/workspace,readonly" in item for item in run_call)

    stored_receipt = store.events_by_type("evaluation_recorded")
    assert stored_receipt == []
    store.close()


def test_evaluator_rejects_unpinned_images_and_remote_docker_hosts(tmp_path):
    repo, _, store, _, _, docker, _ = _setup(tmp_path)

    with pytest.raises(ValueError, match="pinned"):
        DockerSandboxConfig(image_ref="python:latest").validate()
    with pytest.raises(ValueError, match="local socket"):
        DockerSandboxConfig(
            image_ref=IMAGE,
            docker_host="tcp://docker.example:2376",
        ).validate()

    with pytest.raises(ValueError, match="pinned"):
        DockerSandboxEvaluator(
            repo_root=repo,
            work_root=tmp_path / "other",
            store=store,
            config=DockerSandboxConfig(image_ref="python:latest"),
            docker_runner=docker,
        )
    store.close()


@pytest.mark.parametrize(
    "command",
    [
        "pytest -q; curl https://example.invalid",
        "python -c 'import os; os.system(\"id\")'",
        "pytest -q ../private",
        "pytest --rootdir=/tmp",
        "python -m compileall -q src arbitrary",
    ],
)
def test_evaluator_rejects_commands_outside_the_allowlist(tmp_path, command):
    _, sha, store, task, patch_id, _, evaluator = _setup(tmp_path, command=command)
    with pytest.raises(EvaluatorError):
        evaluator.evaluate(
            task_id=task.task_id,
            attempt_id="attempt-002",
            candidate_commit=sha,
            artifact_ids=[patch_id],
            acceptance_command=command,
        )
    store.close()


def test_evaluator_rejects_patch_that_changes_trusted_test_policy(tmp_path):
    fake = FakeDocker()
    _, sha, store, task, patch_id, docker, evaluator = _setup(
        tmp_path,
        fake=fake,
        owned_paths=("conftest.py",),
        patch=_patch(path="conftest.py"),
    )

    with pytest.raises(EvaluatorError, match="evaluator-protected"):
        evaluator.evaluate(
            task_id=task.task_id,
            attempt_id="attempt-protected",
            candidate_commit=sha,
            artifact_ids=[patch_id],
            acceptance_command=task.acceptance_command,
        )
    assert not any(call[3] == "run" for call in docker.calls)
    store.close()


def test_evaluator_rejects_out_of_scope_patch_before_docker_run(tmp_path):
    fake = FakeDocker()
    _, sha, store, task, patch_id, docker, evaluator = _setup(
        tmp_path,
        fake=fake,
        patch=_patch(path="config/secret.txt"),
    )
    with pytest.raises(EvaluatorError, match="owned_paths"):
        evaluator.evaluate(
            task_id=task.task_id,
            attempt_id="attempt-003",
            candidate_commit=sha,
            artifact_ids=[patch_id],
            acceptance_command=task.acceptance_command,
        )
    assert not any(call[3] == "run" for call in docker.calls)
    store.close()


def test_evaluator_rejects_patch_with_wrong_base_or_hash(tmp_path):
    _, sha, store, task, patch_id, _, evaluator = _setup(tmp_path)
    with pytest.raises(EvaluatorError, match="base SHA"):
        evaluator.evaluate(
            task_id=task.task_id,
            attempt_id="attempt-004",
            candidate_commit="b" * 40,
            artifact_ids=[patch_id],
            acceptance_command=task.acceptance_command,
        )

    content, meta = store.get_artifact(patch_id)
    store._conn.execute(
        "UPDATE artifacts SET meta=? WHERE artifact_id=?",
        (json.dumps({**meta, "sha256": "0" * 64}), patch_id),
    )
    with pytest.raises(EvaluatorError, match="hash mismatch"):
        evaluator.evaluate(
            task_id=task.task_id,
            attempt_id="attempt-005",
            candidate_commit=sha,
            artifact_ids=[patch_id],
            acceptance_command=task.acceptance_command,
        )
    store.close()


def test_evaluator_returns_fail_for_nonzero_test_exit(tmp_path):
    fake = FakeDocker(exit_code=1, output="1 failed, 2 passed\n")
    _, sha, store, task, patch_id, _, evaluator = _setup(tmp_path, fake=fake)

    receipt = evaluator.evaluate(
        task_id=task.task_id,
        attempt_id="attempt-006",
        candidate_commit=sha,
        artifact_ids=[patch_id],
        acceptance_command=task.acceptance_command,
    )

    assert receipt.verdict == "FAIL"
    assert receipt.tests_failed == 1
    assert receipt.exit_code == 1
    store.close()


def test_evaluator_records_timeout_and_removes_container(tmp_path):
    fake = FakeDocker(timeout=True)
    _, sha, store, task, patch_id, docker, evaluator = _setup(tmp_path, fake=fake)

    receipt = evaluator.evaluate(
        task_id=task.task_id,
        attempt_id="attempt-007",
        candidate_commit=sha,
        artifact_ids=[patch_id],
        acceptance_command=task.acceptance_command,
    )

    assert receipt.verdict == "INCONCLUSIVE"
    assert receipt.exit_code is None
    assert any(call[3:5] == ["rm", "-f"] for call in docker.calls)
    store.close()


def test_evaluator_fails_closed_when_exact_image_digest_is_not_local(tmp_path):
    fake = FakeDocker(image_ref="python:3.12-slim@sha256:" + ("b" * 64))
    _, sha, store, task, patch_id, _, evaluator = _setup(tmp_path, fake=fake)

    receipt = evaluator.evaluate(
        task_id=task.task_id,
        attempt_id="attempt-008",
        candidate_commit=sha,
        artifact_ids=[patch_id],
        acceptance_command=task.acceptance_command,
    )

    assert receipt.verdict == "INCONCLUSIVE"
    log_bytes, _ = store.get_artifact(receipt.evidence_artifact_ids[1])
    assert b"exact digest" in log_bytes
    store.close()
