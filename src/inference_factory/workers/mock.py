"""Deterministic mock worker with fault-injection hooks.

The mock simulates the coding loop locally: it produces a patch artifact,
charges budgets, respects halt, and can be told to crash at specific points
so fault tests exercise the real control plane, not fabricated success.
"""

from __future__ import annotations

import itertools

from inference_factory.contracts.lease import Lease
from inference_factory.contracts.task import Task
from inference_factory.contracts.worker import WorkerCapability
from inference_factory.control_plane.governor import BudgetExceeded, BudgetGovernor
from inference_factory.ledger.store import EventStore
from inference_factory.workers.base import AttemptResult, WorkerError

_COUNTER = itertools.count(1)


class MockWorker:
    def __init__(
        self,
        worker_id: str,
        store: EventStore,
        governor: BudgetGovernor,
        *,
        roles: tuple[str, ...] = ("implementation",),
        can_mutate_files: bool = True,
        crash_after_claim: bool = False,
        crash_during_write: bool = False,
        duplicate_attempt_id: str | None = None,
        fail_note: str | None = None,
    ) -> None:
        self.worker_id = worker_id
        self.store = store
        self.governor = governor
        self.capability = WorkerCapability(
            worker_id=worker_id,
            roles=roles,
            can_mutate_files=can_mutate_files,
            can_run_tests=True,
            can_access_inference=False,
            supported_task_classes=("LIGHT_ITER", "STANDARD", "HEAVY_CTX"),
        )
        self.crash_after_claim = crash_after_claim
        self.crash_during_write = crash_during_write
        self.duplicate_attempt_id = duplicate_attempt_id
        self.fail_note = fail_note

    def execute(
        self, task: Task, lease: Lease, *, repo_sha: str, halt_check=None
    ) -> AttemptResult:
        if halt_check is not None and halt_check():
            raise WorkerError("halted: out-of-band halt active")
        if self.crash_after_claim:
            # Simulate a crash before producing anything: lease will expire.
            raise WorkerError(f"mock crash after claim on {task.task_id}")

        owned = ",".join(task.owned_paths) or task.task_id
        patch = (
            f"# mock patch for {task.task_id}\n"
            f"# base {task.base_commit} owned={owned}\n"
            f"attempt: {next(_COUNTER)}\n"
        ).encode("utf-8")
        if self.crash_during_write:
            raise WorkerError(f"mock crash during artifact write on {task.task_id}")

        # The task envelope tightens the worker envelope; both still
        # propagate usage into the parent goal governor.
        task_governor = self.governor.child_bounded(
            f"{task.task_id}:{lease.fencing_token}",
            task.budget,
        )
        tokens = 120
        try:
            task_governor.charge(tokens=tokens, tool_calls=1, model_calls=1)
        except BudgetExceeded:
            raise WorkerError(f"budget exhausted for {self.worker_id}") from None

        artifact_id = self.store.store_artifact(
            content=patch,
            kind="patch",
            meta={"task_id": task.task_id, "worker": self.worker_id},
        )
        attempt_id = self.duplicate_attempt_id or f"attempt-{next(_COUNTER):06d}"
        ok = self.fail_note is None
        return AttemptResult(
            attempt_id=attempt_id,
            task_id=task.task_id,
            ok=ok,
            artifact_ids=[artifact_id],
            patch_paths=list(task.owned_paths) or [f"mock/{task.task_id}.patch"],
            notes=self.fail_note or "mock implementation complete",
            tokens_used=tokens,
            tool_calls_used=1,
        )

    def heartbeat(self, lease: Lease) -> Lease:
        # Heartbeat goes through the scheduler in real flows; the mock just echoes.
        return lease
