"""Scheduler-compatible Hermes worker and real Git worktree preparation.

The worker plugs into the existing AgentScheduler.run_task protocol. The
canonical task ledger, leases, budgets and independent evaluator remain owned
by the control plane; this module only adapts a Hermes invocation to Worker.
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path
from uuid import uuid4
from typing import Callable

from inference_factory.contracts.lease import Lease
from inference_factory.contracts.task import Task
from inference_factory.contracts.worker import WorkerCapability
from inference_factory.control_plane.governor import BudgetExceeded, BudgetGovernor
from inference_factory.ledger.store import EventStore
from inference_factory.workers.base import AttemptResult, WorkerError
from inference_factory.workers.hermes_runner import (
    HermesRunConfig,
    HermesRunnerError,
    run_hermes_task,
    _git_common_dir,
    _git_text,
    _inside,
)

_TASK_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$")


def prepare_linked_worktree(
    *,
    repo_root: str | Path,
    worktree_path: str | Path,
    expected_base_sha: str,
) -> Path:
    """Create a clean detached Git worktree at the exact source checkout SHA."""
    repo = Path(repo_root).expanduser().resolve(strict=True)
    target = Path(worktree_path).expanduser().resolve()
    if not repo.is_dir():
        raise WorkerError("repo_root must be a directory")
    top = Path(_git_text(repo, "rev-parse", "--show-toplevel")).resolve()
    if _git_text(top, "rev-parse", "HEAD") != expected_base_sha:
        raise WorkerError("source checkout HEAD differs from task.base_commit")
    if _git_text(top, "status", "--porcelain"):
        raise WorkerError("source checkout must be clean before worktree creation")
    if _inside(target, top):
        raise WorkerError("task worktree must be outside the source checkout")
    if target.exists() or target.is_symlink():
        raise WorkerError(f"task worktree path already exists: {target}")

    target.parent.mkdir(parents=True, exist_ok=True)
    try:
        subprocess.run(
            [
                "git", "-C", str(top), "worktree", "add",
                "--detach", str(target), expected_base_sha,
            ],
            check=True,
            capture_output=True,
            timeout=60,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        raise WorkerError(f"cannot create linked Git worktree: {exc}") from exc

    work_top = Path(_git_text(target, "rev-parse", "--show-toplevel")).resolve()
    if work_top != target:
        raise WorkerError("Git created a worktree at an unexpected path")
    if _git_text(work_top, "rev-parse", "HEAD") != expected_base_sha:
        raise WorkerError("new worktree does not match the exact requested SHA")
    if _git_common_dir(work_top) != _git_common_dir(top):
        raise WorkerError("new directory is not linked to the source Git checkout")
    if _git_text(work_top, "status", "--porcelain"):
        raise WorkerError("new Git worktree is not clean")
    return work_top


class HermesWorker:
    """Concrete Worker adapter for the existing task lifecycle.

    capsule_resolver returns the verified context capsule path and the exact
    source repository SHA. heartbeat should be wired to AgentScheduler.heartbeat.
    Worktrees are left in place for recovery and review; this worker never
    commits, pushes or opens a PR.
    """

    def __init__(
        self,
        *,
        worker_id: str,
        repo_root: str | Path,
        worktree_root: str | Path,
        artifact_root: str | Path,
        capsule_resolver: Callable[[Task], tuple[str | Path, str]],
        store: EventStore,
        governor: BudgetGovernor,
        config: HermesRunConfig,
        heartbeat: Callable[[Lease], Lease],
    ) -> None:
        if not worker_id.strip():
            raise ValueError("worker_id must not be empty")
        self.worker_id = worker_id
        self.repo_root = Path(repo_root).expanduser().resolve(strict=True)
        self.worktree_root = Path(worktree_root).expanduser().resolve()
        self.artifact_root = Path(artifact_root).expanduser().resolve()
        self.capsule_resolver = capsule_resolver
        self.store = store
        self.governor = governor
        self.config = config
        self._heartbeat = heartbeat
        self.capability = WorkerCapability(
            worker_id=worker_id,
            roles=("implementation",),
            can_mutate_files=True,
            can_run_tests=False,
            can_access_inference=True,
            max_parallel_tasks=1,
            supported_task_classes=("LIGHT_ITER", "STANDARD", "HEAVY_CTX"),
        )

    def execute(
        self,
        task: Task,
        lease: Lease,
        *,
        repo_sha: str,
        halt_check: Callable[[], bool] | None = None,
    ) -> AttemptResult:
        if task.task_id != lease.task_id or lease.worker_id != self.worker_id:
            raise WorkerError("task/lease/worker identity mismatch")
        if task.base_commit != repo_sha:
            raise WorkerError("task.base_commit differs from scheduler repo_sha")
        if not _TASK_ID_RE.fullmatch(task.task_id) or task.task_id in {".", ".."}:
            raise WorkerError("task_id is not a safe worktree/artifact identifier")
        if not task.owned_paths:
            raise WorkerError(
                "Hermes implementation tasks require explicit owned_paths"
            )

        attempt_id = f"hermes-{task.task_id}-{uuid4().hex[:12]}"
        worktree = prepare_linked_worktree(
            repo_root=self.repo_root,
            worktree_path=self.worktree_root / attempt_id,
            expected_base_sha=repo_sha,
        )
        capsule_path, context_repo_sha = self.capsule_resolver(task)
        artifact_dir = self.artifact_root / attempt_id
        active_lease = [lease]

        def heartbeat_check() -> None:
            active_lease[0] = self._heartbeat(active_lease[0])

        try:
            receipt = run_hermes_task(
                repo_root=self.repo_root,
                workspace=worktree,
                expected_base_sha=repo_sha,
                capsule_path=capsule_path,
                capsule_repo_sha=context_repo_sha,
                task=task.title,
                owned_paths=tuple(task.owned_paths),
                artifact_dir=artifact_dir,
                config=self.config,
                heartbeat_check=heartbeat_check,
                halt_check=halt_check,
            )
        except HermesRunnerError as exc:
            raise WorkerError(f"Hermes worker stopped: {exc}") from exc

        patch_path = Path(str(receipt["patch_path"]))
        receipt_path = artifact_dir / "run-receipt.json"
        if not patch_path.is_file() or not receipt_path.is_file():
            raise WorkerError(
                "Hermes run did not produce both patch and receipt artifacts"
            )
        patch_id = self.store.store_artifact(
            content=patch_path.read_bytes(),
            kind="patch",
            meta={
                "task_id": task.task_id,
                "worker_id": self.worker_id,
                "repo_sha": repo_sha,
                "sha256": receipt["patch_sha256"],
            },
        )
        receipt_id = self.store.store_artifact(
            content=receipt_path.read_bytes(),
            kind="hermes_run_receipt",
            meta={
                "task_id": task.task_id,
                "worker_id": self.worker_id,
                "repo_sha": repo_sha,
                "context_repo_sha": context_repo_sha,
                "context_pack_sha256": receipt["context_pack_sha256"],
            },
        )

        input_tokens = receipt.get("input_tokens")
        output_tokens = receipt.get("output_tokens")
        if not isinstance(input_tokens, int) or not isinstance(output_tokens, int):
            return AttemptResult(
                attempt_id=attempt_id,
                task_id=task.task_id,
                ok=False,
                artifact_ids=[patch_id, receipt_id],
                patch_paths=list(receipt.get("changed_paths", [])),
                notes="UNAVAILABLE token counters; attempt not accepted",
                tokens_used=0,
                tool_calls_used=0,
            )

        task_governor = self.governor.child_bounded(
            f"{task.task_id}:{lease.fencing_token}",
            task.budget,
        )
        try:
            task_governor.charge(
                tokens=input_tokens + output_tokens,
                output_tokens=output_tokens,
                model_calls=1,
                runtime_minutes=float(receipt.get("elapsed_seconds", 0.0)) / 60.0,
            )
        except BudgetExceeded as exc:
            return AttemptResult(
                attempt_id=f"hermes-{task.task_id}",
                task_id=task.task_id,
                ok=False,
                artifact_ids=[patch_id, receipt_id],
                patch_paths=list(receipt.get("changed_paths", [])),
                notes=f"budget exceeded after measured run; artifacts retained: {exc}",
                tokens_used=input_tokens + output_tokens,
                tool_calls_used=0,
            )

        ok = receipt.get("status") == "CANDIDATE_PATCH_UNCOMMITTED"
        return AttemptResult(
            attempt_id=f"hermes-{task.task_id}",
            task_id=task.task_id,
            ok=ok,
            artifact_ids=[patch_id, receipt_id],
            patch_paths=list(receipt.get("changed_paths", [])),
            notes=(
                "candidate patch awaits independent evaluator"
                if ok
                else (
                    "Hermes candidate rejected by worker gates: "
                    f"{receipt.get('status')}"
                )
            ),
            tokens_used=input_tokens + output_tokens,
            tool_calls_used=0,
        )

    def heartbeat(self, lease: Lease) -> Lease:
        """Expose the scheduler lease renewal through the Worker protocol."""
        return self._heartbeat(lease)
