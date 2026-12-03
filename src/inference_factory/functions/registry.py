"""FunctionReuseRegistry: verified reusable functions linked to task classes (V2 §7).

A card's static evidence can never make a function REUSE-eligible on its own.
Promotion to ``verified`` requires an independent EvaluationReceipt (PASS) from
an evaluator that is NOT the proposing worker — the same fail-closed rule as
memory.skills. Deprecation preserves the reason; nothing is silently erased.
"""

from __future__ import annotations

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel
from inference_factory.contracts.evaluation import EvaluationReceipt

REGISTRY_STATUSES = ("proposed", "verified", "deprecated")


class FunctionReuseEntry(VersionedModel):
    """One function ↔ task-class linkage with independent evidence."""

    entry_id: str = Field(min_length=1)
    symbol_id: str = Field(min_length=1)
    card_id: str = Field(min_length=1)
    repo_sha: str = Field(min_length=7)
    task_classes: tuple[str, ...] = Field(min_length=1)
    owner: str = Field(min_length=1)
    proposed_by_worker_id: str = Field(min_length=1)
    evidence_artifact_ids: tuple[str, ...] = ()
    tests: tuple[str, ...] = Field(default=(), description="acceptance/eval test references")
    status: str = "proposed"
    receipt_id: str | None = None
    evaluator_id: str | None = None
    deprecation_reason: str | None = None
    created_at_unix: int = Field(ge=0)

    @model_validator(mode="after")
    def _check(self) -> "FunctionReuseEntry":
        if self.status not in REGISTRY_STATUSES:
            raise ValueError(f"unknown registry status {self.status!r}; known: {REGISTRY_STATUSES}")
        if self.status == "verified" and not (self.receipt_id and self.evaluator_id):
            raise ValueError("verified entry requires an independent evaluation receipt")
        if self.status == "deprecated" and not self.deprecation_reason:
            raise ValueError("deprecated entry requires a reason")
        return self


class FunctionReuseRegistry:
    """In-memory registry; the ledger remains the durable authority."""

    def __init__(self) -> None:
        self._entries: dict[str, FunctionReuseEntry] = {}

    def propose(self, entry: FunctionReuseEntry) -> FunctionReuseEntry:
        if entry.status != "proposed":
            raise ValueError("propose() only accepts status='proposed' entries")
        if entry.entry_id in self._entries:
            raise ValueError(f"entry {entry.entry_id} already exists")
        self._entries[entry.entry_id] = entry
        return entry

    def verify(self, entry_id: str, receipt: EvaluationReceipt) -> FunctionReuseEntry:
        entry = self._entries.get(entry_id)
        if entry is None:
            raise ValueError(f"unknown entry {entry_id}")
        if entry.status == "deprecated":
            raise ValueError(f"entry {entry_id} is deprecated; re-propose instead")
        if receipt.verdict != "PASS":
            raise ValueError(f"verification requires verdict PASS, got {receipt.verdict!r}")
        if receipt.evaluator_id == entry.proposed_by_worker_id:
            raise ValueError(
                "no agent may promote its own strategy: evaluator must differ from proposer"
            )
        updated = entry.model_copy(update={
            "status": "verified",
            "receipt_id": receipt.receipt_id,
            "evaluator_id": receipt.evaluator_id,
        })
        self._entries[entry_id] = updated
        return updated

    def deprecate(self, entry_id: str, reason: str) -> FunctionReuseEntry:
        if not reason:
            raise ValueError("deprecated entry requires a reason")
        entry = self._entries.get(entry_id)
        if entry is None:
            raise ValueError(f"unknown entry {entry_id}")
        updated = entry.model_copy(update={"status": "deprecated",
                                           "deprecation_reason": reason})
        self._entries[entry_id] = updated
        return updated

    def query(self, task_class: str, *, repo_sha: str | None = None) -> list[FunctionReuseEntry]:
        """Verified entries linked to a task class, newest SHA first, deterministic."""
        out = [
            e for e in self._entries.values()
            if e.status == "verified"
            and task_class in e.task_classes
            and (repo_sha is None or e.repo_sha == repo_sha)
        ]
        return sorted(out, key=lambda e: (e.repo_sha, e.symbol_id, e.entry_id))

    def get(self, entry_id: str) -> FunctionReuseEntry:
        entry = self._entries.get(entry_id)
        if entry is None:
            raise ValueError(f"unknown entry {entry_id}")
        return entry

    def all_entries(self) -> tuple[FunctionReuseEntry, ...]:
        return tuple(sorted(self._entries.values(), key=lambda e: e.entry_id))
