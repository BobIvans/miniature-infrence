"""Versioned skill/memory records with independent promotion (INF-072).

Workers may PROPOSE skills; promotion requires independent evaluation across
matched tasks — the proposing agent can never promote its own strategy (the
evaluator id must differ from the proposer id, with PASS receipts across at
least two distinct matched tasks). Quarantine and rollback preserve evidence;
nothing is ever silently erased.
"""

from __future__ import annotations

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel
from inference_factory.contracts.evaluation import VERDICTS, EvaluationReceipt

SKILL_STATUSES = ("proposed", "promoted", "quarantined")

MIN_MATCHED_TASKS = 2


class SkillRecord(VersionedModel):
    skill_id: str = Field(min_length=1)
    version: int = Field(default=1, ge=1)
    title: str = Field(min_length=1)
    proposer_worker_id: str = Field(min_length=1)
    source_task_id: str = Field(min_length=1)
    evidence_artifact_ids: tuple[str, ...] = ()
    task_classes: tuple[str, ...] = Field(min_length=1)
    confidence: float = Field(ge=0.0, le=1.0)
    limitations: str = ""
    rollback_ref: str = ""
    status: str = "proposed"
    created_at_unix: int = Field(ge=0)
    promoted_at_unix: int | None = None
    promoted_by_evaluator: str | None = None
    quarantined_reason: str | None = None

    @model_validator(mode="after")
    def _check(self) -> "SkillRecord":
        if self.status not in SKILL_STATUSES:
            raise ValueError(f"unknown status {self.status!r}; known: {SKILL_STATUSES}")
        if self.status == "promoted" and not (self.promoted_by_evaluator
                                              and self.promoted_at_unix):
            raise ValueError("promoted skill requires evaluator and time")
        return self


class SkillRegistry:
    """In-memory versioned registry with fail-closed promotion rules."""

    def __init__(self) -> None:
        self._skills: dict[str, list[SkillRecord]] = {}

    # ----------------------------------------------------------------- propose
    def propose(self, record: SkillRecord) -> SkillRecord:
        if record.status != "proposed":
            raise ValueError("propose() only accepts status='proposed' records")
        history = self._skills.setdefault(record.skill_id, [])
        if history and record.version != history[-1].version + 1:
            raise ValueError(
                f"version {record.version} does not follow {history[-1].version}"
            )
        history.append(record)
        return record

    # ----------------------------------------------------------------- promote
    def promote(
        self,
        skill_id: str,
        *,
        evaluator_id: str,
        receipts: tuple[EvaluationReceipt, ...],
        matched_tasks: tuple[str, ...],
        now: int,
    ) -> SkillRecord:
        """Promote only on independent, matched, passing evaluation evidence."""
        history = self._skills.get(skill_id)
        if not history:
            raise ValueError(f"unknown skill {skill_id!r}")
        current = history[-1]
        if current.status != "proposed":
            raise ValueError(f"skill {skill_id!r} is {current.status!r}, not proposed")
        if evaluator_id == current.proposer_worker_id:
            raise ValueError(
                "no agent may promote its own strategy: evaluator must differ "
                "from the proposer"
            )
        for receipt in receipts:
            if receipt.verdict not in VERDICTS:
                raise ValueError(f"unknown verdict {receipt.verdict!r}")
            if receipt.verdict != "PASS":
                raise ValueError(
                    f"promotion requires PASS receipts; got {receipt.verdict}"
                )
            if receipt.evaluator_id == current.proposer_worker_id:
                raise ValueError("receipt evaluator must differ from the proposer")
            if receipt.task_id not in matched_tasks:
                raise ValueError(
                    f"receipt task {receipt.task_id!r} is not in matched tasks"
                )
        covered = {receipt.task_id for receipt in receipts}
        if len(covered) < MIN_MATCHED_TASKS or len(matched_tasks) < MIN_MATCHED_TASKS:
            raise ValueError(
                f"promotion requires evaluation across at least {MIN_MATCHED_TASKS} "
                f"matched tasks; got {len(covered)} evidenced"
            )
        promoted = current.model_copy(
            update={
                "status": "promoted",
                "promoted_at_unix": now,
                "promoted_by_evaluator": evaluator_id,
            }
        )
        history[-1] = promoted
        return promoted

    # -------------------------------------------------------------- quarantine
    def quarantine(self, skill_id: str, *, reason: str, now: int) -> SkillRecord:
        history = self._skills.get(skill_id)
        if not history:
            raise ValueError(f"unknown skill {skill_id!r}")
        quarantined = history[-1].model_copy(
            update={"status": "quarantined", "quarantined_reason": reason}
        )
        history[-1] = quarantined
        return quarantined

    # ----------------------------------------------------------------- rollback
    def rollback(self, skill_id: str, *, now: int) -> SkillRecord:
        """Restore the last known-good state as a fresh proposal; history kept."""
        history = self._skills.get(skill_id)
        if not history:
            raise ValueError("nothing to roll back")
        base = history[-2] if len(history) >= 2 else history[-1]
        restored = base.model_copy(
            update={"version": history[-1].version + 1, "status": "proposed",
                    "created_at_unix": now, "promoted_at_unix": None,
                    "promoted_by_evaluator": None, "quarantined_reason": None}
        )
        history.append(restored)
        return restored

    # -------------------------------------------------------------------- read
    def get(self, skill_id: str) -> SkillRecord | None:
        history = self._skills.get(skill_id)
        return history[-1] if history else None

    def list(self, status: str | None = None) -> tuple[SkillRecord, ...]:
        records = [self.get(skill_id) for skill_id in self._skills]
        records = [r for r in records if r is not None]
        if status:
            records = [r for r in records if r.status == status]
        return tuple(sorted(records, key=lambda r: r.skill_id))
