"""Per-task isolated worktree lifecycle bound to a ChangeIntent (INF-060).

Isolation contract enforced here:
- only the canonical task owner (``intent.worker_id``) may edit the owned
  surface, and only paths inside ``intent.scope``;
- reviewers and testers are read-only: mutation raises;
- a candidate triggers NO tool execution or repository side effects until the
  integrity and admission gates explicitly pass — before that, side-effect
  calls fail closed;
- scope expansion is impossible silently: writes outside the admitted scope
  raise (a new ChangeIntent + admission decision is required by protocol).

The isolated workspace is a scratch directory per task (no repo mutation from
this module); git-worktree plumbing attaches at integration time through the
integration authority, never from a worker.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from pydantic import Field

from inference_factory.contracts.base import VersionedModel
from inference_factory.contracts.change_intent import ChangeIntent
from inference_factory.ledger.store import EventStore

GATE_INTEGRITY = "integrity"
GATE_ADMISSION = "admission"


class WorktreeError(Exception):
    pass


class WriteDenied(WorktreeError):
    pass


class SideEffectBlocked(WorktreeError):
    pass


class CandidatePatch(VersionedModel):
    candidate_id: str
    task_id: str
    intent_id: str
    files: tuple[str, ...]
    content_hash: str = Field(description="sha256[:32] over canonical file map")
    bytes_total: int = Field(ge=1)
    created_at_unix: int = Field(ge=0)


def _canonical_hash(files: dict[str, str]) -> str:
    blob = json.dumps(sorted(files.items()), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()[:32]


def _scope_allows(intent: ChangeIntent, rel_path: str) -> bool:
    normalized = rel_path.replace("\\", "/").rstrip("/")
    for scoped in intent.scope.paths:
        base = scoped.replace("\\", "/").rstrip("/")
        if normalized == base or normalized.startswith(base + "/"):
            return True
    return False


class TaskWorktree:
    """One task's isolated workspace with the mutation gate enforced."""

    def __init__(self, store: EventStore, intent: ChangeIntent, path: Path, *,
                 now=None, repo_sha: str = "unknown") -> None:
        import itertools
        import time

        self._store = store
        self.intent = intent
        self.path = path
        self._now = now or (lambda: int(time.time()))
        self._repo_sha = repo_sha
        self._gates: set[str] = set()
        self._counter = itertools.count(1)
        self._candidates: dict[str, CandidatePatch] = {}
        self._files: dict[str, str] = {}

    # ------------------------------------------------------------------ state
    @property
    def gates_passed(self) -> tuple[str, ...]:
        return tuple(g for g in (GATE_INTEGRITY, GATE_ADMISSION) if g in self._gates)

    @property
    def candidates(self) -> tuple[CandidatePatch, ...]:
        return tuple(self._candidates.values())

    # ------------------------------------------------------------------- gate
    def authorize_edit(self, worker_id: str, rel_path: str) -> None:
        """Fail closed unless the canonical owner writes inside the scope."""
        if worker_id != self.intent.worker_id:
            raise WriteDenied(
                f"worker {worker_id!r} is not the canonical owner "
                f"({self.intent.worker_id!r}) of task {self.intent.task_id!r}"
            )
        if not _scope_allows(self.intent, rel_path):
            raise WriteDenied(
                f"path {rel_path!r} is outside the admitted scope of intent "
                f"{self.intent.intent_id!r}; scope expansion requires a new "
                "ChangeIntent and admission decision"
            )

    def write(self, worker_id: str, rel_path: str, content: str) -> None:
        """Stage a file inside the isolated workspace (no external effect)."""
        self.authorize_edit(worker_id, rel_path)
        self._files[rel_path.replace("\\", "/")] = content

    def read(self, rel_path: str) -> str:
        return self._files.get(rel_path.replace("\\", "/"), "")

    # -------------------------------------------------------------- candidate
    def stage_candidate(self, worker_id: str) -> CandidatePatch:
        """Freeze the current staged files into a candidate patch artifact.

        Staging writes ONLY to the evidence ledger (content-addressed
        artifact) — no tool execution, no repository mutation.
        """
        if worker_id != self.intent.worker_id:
            raise WriteDenied("only the canonical owner stages a candidate")
        if not self._files:
            raise WorktreeError("no staged files to stage as candidate")
        now = int(self._now())
        content_hash = _canonical_hash(self._files)
        artifact_id = self._store.store_artifact(
            content=json.dumps(sorted(self._files.items()), sort_keys=True).encode("utf-8"),
            kind="candidate_patch",
            meta={"task_id": self.intent.task_id, "intent_id": self.intent.intent_id,
                  "content_hash": content_hash},
            ts_unix=now,
        )
        candidate = CandidatePatch(
            candidate_id=f"cand-{next(self._counter):06d}-{artifact_id[:12]}",
            task_id=self.intent.task_id,
            intent_id=self.intent.intent_id,
            files=tuple(sorted(self._files)),
            content_hash=content_hash,
            bytes_total=sum(len(c.encode("utf-8")) for c in self._files.values()),
            created_at_unix=now,
        )
        self._candidates[candidate.candidate_id] = candidate
        return candidate

    def pass_gate(self, gate: str) -> None:
        """Record an external gate result (integrity check, admission check)."""
        if gate not in (GATE_INTEGRITY, GATE_ADMISSION):
            raise ValueError(f"unknown gate {gate!r}")
        self._gates.add(gate)

    def admit_candidate(self, candidate_id: str) -> bool:
        """Unlock external effects for this candidate — only when BOTH the
        integrity and admission gates have explicitly passed (fail closed)."""
        if candidate_id not in self._candidates:
            raise WorktreeError(f"unknown candidate {candidate_id!r}")
        if not {GATE_INTEGRITY, GATE_ADMISSION} <= self._gates:
            return False
        return True

    # ------------------------------------------------------------- side effect
    def execute_tool(self, worker_id: str, tool_name: str) -> str:
        """Any tool/repo side effect: blocked until gates pass (fail closed)."""
        if worker_id != self.intent.worker_id:
            raise WriteDenied(f"worker {worker_id!r} may not execute tools here")
        if not {GATE_INTEGRITY, GATE_ADMISSION} <= self._gates:
            raise SideEffectBlocked(
                f"tool {tool_name!r} blocked: candidate has not passed the "
                "integrity+admission gates; candidates trigger no side effects "
                "until checks pass"
            )
        event_id, _created = self._store.append(
            type="worktree_tool_executed",
            actor=worker_id,
            payload={"task_id": self.intent.task_id, "tool": tool_name,
                     "intent_id": self.intent.intent_id},
            task_id=self.intent.task_id,
            intent_id=self.intent.intent_id,
            repo_sha=self._repo_sha,
            ts_unix=int(self._now()),
        )
        return f"tool-event-{event_id}"


class TaskWorktreeManager:
    """Creates/releases per-task isolated workspaces bound to ChangeIntents."""

    def __init__(self, store: EventStore, scratch_root: Path, *, now=None,
                 repo_sha: str = "unknown") -> None:
        self._store = store
        self._scratch_root = Path(scratch_root)
        self._now = now
        self._repo_sha = repo_sha
        self._open: dict[str, TaskWorktree] = {}

    def create(self, intent: ChangeIntent) -> TaskWorktree:
        if intent.task_id in self._open:
            raise WorktreeError(f"task {intent.task_id!r} already has an open worktree")
        path = self._scratch_root / intent.task_id
        path.mkdir(parents=True, exist_ok=True)
        worktree = TaskWorktree(self._store, intent, path, now=self._now,
                                repo_sha=self._repo_sha)
        self._open[intent.task_id] = worktree
        return worktree

    def get(self, task_id: str) -> TaskWorktree | None:
        return self._open.get(task_id)

    def release(self, task_id: str) -> None:
        self._open.pop(task_id, None)
