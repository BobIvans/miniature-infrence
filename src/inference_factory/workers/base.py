"""Worker protocol."""

from __future__ import annotations

from typing import Callable, Protocol

from inference_factory.contracts.lease import Lease
from inference_factory.contracts.task import Task
from inference_factory.contracts.worker import WorkerCapability


class WorkerError(Exception):
    pass


class AttemptResult:
    """Outcome of one worker attempt; artifacts are ledger references only."""

    def __init__(
        self,
        *,
        attempt_id: str,
        task_id: str,
        ok: bool,
        artifact_ids: list[str],
        patch_paths: list[str],
        notes: str = "",
        tokens_used: int = 0,
        tool_calls_used: int = 0,
        fenced: bool = True,
    ) -> None:
        self.attempt_id = attempt_id
        self.task_id = task_id
        self.ok = ok
        self.artifact_ids = artifact_ids
        self.patch_paths = patch_paths
        self.notes = notes
        self.tokens_used = tokens_used
        self.tool_calls_used = tool_calls_used
        self.fenced = fenced


class Worker(Protocol):
    capability: WorkerCapability

    def execute(
        self, task: Task, lease: Lease, *, repo_sha: str,
        halt_check: Callable[[], bool] | None = None,
        heartbeat_fn: Callable[[], Lease] | None = None,
    ) -> AttemptResult: ...

    def heartbeat(self, lease: Lease) -> Lease: ...
