"""AdaptiveContextBudgeter: allocate context budgets by measured task state (V2 §7).

Deterministic allocation over explicit factors — complexity, quality, progress,
queue pressure — with hard floors and a hard total. No factor, no matter how
urgent, can push the sum past the total budget; the remainder of any clamp is
redistributed deterministically by weight order.
"""

from __future__ import annotations

import hashlib
import json

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel


class BudgetTask(VersionedModel):
    task_id: str = Field(min_length=1)
    complexity: float = Field(ge=0.0, le=1.0)
    quality: float = Field(ge=0.0, le=1.0)
    progress: float = Field(ge=0.0, le=1.0)
    queue_pressure: float = Field(ge=0.0, le=1.0)
    min_bytes: int = Field(default=256, ge=1)
    max_bytes: int | None = Field(default=None, ge=1)


class BudgetAllocation(VersionedModel):
    task_id: str
    allocated_bytes: int = Field(ge=1)
    weight: float = Field(ge=0.0)


class AllocationResult(VersionedModel):
    allocation_id: str = Field(description="'alloc-' + sha256[:32] over canonical content")
    total_bytes: int = Field(ge=1)
    allocated_bytes: int = Field(ge=0)
    allocations: tuple[BudgetAllocation, ...] = Field(min_length=1)
    utilization: float = Field(ge=0.0, le=1.0)

    @model_validator(mode="after")
    def _check(self) -> "AllocationResult":
        if self.allocated_bytes != sum(a.allocated_bytes for a in self.allocations):
            raise ValueError("allocated_bytes mismatch")
        if self.allocated_bytes > self.total_bytes:
            raise ValueError("allocation exceeds the total budget")
        ids = [a.task_id for a in self.allocations]
        if len(ids) != len(set(ids)):
            raise ValueError("duplicate task_id in allocations")
        if self.allocation_id != self.compute_allocation_id():
            raise ValueError("allocation_id does not match content (hash-bound)")
        return self

    def compute_allocation_id(self) -> str:
        payload = {
            "total_bytes": self.total_bytes,
            "allocations": [a.model_dump(mode="json") for a in self.allocations],
        }
        blob = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
        return "alloc-" + hashlib.sha256(blob).hexdigest()[:32]


class AdaptiveContextBudgeter:
    """weight = complexity * quality * headroom * urgency (all in (0, 1])."""

    def __init__(self) -> None:
        self._allocations = 0
        self._bytes_allocated = 0
        self._bytes_total = 0

    def allocate(self, total_bytes: int, tasks: tuple[BudgetTask, ...]) -> AllocationResult:
        if total_bytes < 1:
            raise ValueError("total_bytes must be >= 1")
        if not tasks:
            raise ValueError("allocate() requires at least one task")

        def weight_of(task: BudgetTask) -> float:
            complexity = 0.25 + 0.75 * task.complexity
            quality = 0.25 + 0.75 * task.quality
            headroom = 1.0 - 0.75 * task.progress  # less progress → more budget
            urgency = 0.25 + 0.75 * task.queue_pressure
            return max(1e-6, complexity * quality * headroom * urgency)

        weights = {t.task_id: weight_of(t) for t in tasks}
        total_weight = sum(weights.values())
        shares = {
            tid: max(1, int(round(total_bytes * w / total_weight)))
            for tid, w in weights.items()
        }

        # Clamp to per-task floors/caps, then deterministically redistribute.
        clamped: dict[str, int] = {}
        for task in tasks:
            cap = min(task.max_bytes, total_bytes) if task.max_bytes else total_bytes
            clamped[task.task_id] = max(task.min_bytes, min(shares[task.task_id], cap))
        deficit = total_bytes - sum(clamped.values())
        order = sorted(weights, key=lambda tid: (-weights[tid], tid))
        guard = 0
        while deficit != 0 and guard < 10_000:
            guard += 1
            progressed = False
            for tid in order:
                task = next(t for t in tasks if t.task_id == tid)
                if deficit == 0:
                    break
                step = 1 if deficit > 0 else -1
                candidate = clamped[tid] + step
                cap = min(task.max_bytes, total_bytes) if task.max_bytes else total_bytes
                if step > 0 and candidate <= cap:
                    clamped[tid] = candidate
                    deficit -= 1
                    progressed = True
                elif step < 0 and candidate >= task.min_bytes:
                    clamped[tid] = candidate
                    deficit += 1
                    progressed = True
            if not progressed:
                break

        allocations = tuple(
            BudgetAllocation(task_id=t.task_id, allocated_bytes=clamped[t.task_id],
                             weight=round(weights[t.task_id], 6))
            for t in sorted(tasks, key=lambda t: t.task_id)
        )
        allocated = sum(a.allocated_bytes for a in allocations)
        fields = dict(
            total_bytes=total_bytes,
            allocated_bytes=allocated,
            allocations=allocations,
            utilization=round(allocated / total_bytes, 6),
        )
        self._allocations += 1
        self._bytes_allocated += allocated
        self._bytes_total += total_bytes
        return AllocationResult(
            allocation_id=_allocation_id_for(fields), **fields,
        )

    def metrics(self) -> dict[str, float]:
        return {
            "allocation_rounds": self._allocations,
            "bytes_allocated": self._bytes_allocated,
            "utilization": (
                self._bytes_allocated / self._bytes_total if self._bytes_total else 0.0
            ),
        }


def _allocation_id_for(fields: dict) -> str:
    """Derive allocation_id from a JSON-mode dump (validator runs on construction)."""
    provisional = AllocationResult.model_construct(allocation_id="", **fields)
    payload = {
        "total_bytes": provisional.total_bytes,
        "allocations": [a.model_dump(mode="json") for a in provisional.allocations],
    }
    blob = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return "alloc-" + hashlib.sha256(blob).hexdigest()[:32]
