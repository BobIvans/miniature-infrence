"""IterationConvergenceScorer: stop duplicate, stagnant and low-value branches (V2 §7).

Branch-level verdicts on top of the per-iteration primitives from
``workers.scoring``: a repeated identical patch, consecutive negligible score
deltas, or a marginal accepted-work value below the floor each stop the
branch. Objective evidence only — an LLM's claim of progress is not an input.
"""

from __future__ import annotations

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel
from inference_factory.workers.scoring import (
    STAGNATION_CONSECUTIVE,
    STAGNATION_EPSILON,
    repeated_identical_patch,
)

VERDICT_CONTINUE = "continue"
VERDICT_DUPLICATE = "repeated_identical_patch"
VERDICT_STAGNATION = "stagnation"
VERDICT_LOW_VALUE = "low_value"


class BranchState(VersionedModel):
    branch_id: str = Field(min_length=1)
    patch_hashes: tuple[str, ...] = Field(min_length=1,
                                          description="chronological patch hashes")
    score_deltas: tuple[float, ...] = Field(default=(), description="chronological deltas")
    marginal_value: float = Field(
        ge=0.0, le=1.0,
        description="measured marginal accepted-work value of the latest iteration",
    )


class ConvergenceVerdict(VersionedModel):
    branch_id: str
    verdict: str
    reason: str = Field(min_length=1)

    @model_validator(mode="after")
    def _known(self) -> "ConvergenceVerdict":
        known = (VERDICT_CONTINUE, VERDICT_DUPLICATE, VERDICT_STAGNATION, VERDICT_LOW_VALUE)
        if self.verdict not in known:
            raise ValueError(f"unknown verdict {self.verdict!r}; known: {known}")
        return self


class IterationConvergenceScorer:
    def __init__(self, *, value_floor: float = 0.05) -> None:
        if value_floor < 0:
            raise ValueError("value_floor must be >= 0")
        self._value_floor = value_floor
        self._evaluations = 0
        self._stopped = 0

    def evaluate(self, branch: BranchState) -> ConvergenceVerdict:
        self._evaluations += 1
        # 1. Duplicate patch — byte-identical work was already tried.
        if repeated_identical_patch(branch.patch_hashes, branch.patch_hashes[-1]):
            self._stopped += 1
            return ConvergenceVerdict(branch_id=branch.branch_id, verdict=VERDICT_DUPLICATE,
                                      reason="current patch is byte-identical to an earlier attempt")
        # 2. Stagnation — consecutive negligible score deltas.
        tail = branch.score_deltas[-STAGNATION_CONSECUTIVE:]
        if len(tail) >= STAGNATION_CONSECUTIVE and all(
            abs(d) < STAGNATION_EPSILON for d in tail
        ):
            self._stopped += 1
            return ConvergenceVerdict(branch_id=branch.branch_id, verdict=VERDICT_STAGNATION,
                                      reason=f"{STAGNATION_CONSECUTIVE} consecutive deltas below "
                                             f"{STAGNATION_EPSILON}")
        # 3. Low value — measured marginal accepted-work value below the floor.
        if branch.marginal_value < self._value_floor:
            self._stopped += 1
            return ConvergenceVerdict(branch_id=branch.branch_id, verdict=VERDICT_LOW_VALUE,
                                      reason=f"marginal value {branch.marginal_value:.3f} below "
                                             f"floor {self._value_floor:.3f}")
        return ConvergenceVerdict(branch_id=branch.branch_id, verdict=VERDICT_CONTINUE,
                                  reason="branch still producing measured value")

    def metrics(self) -> dict[str, float]:
        return {
            "evaluations": self._evaluations,
            "stopped": self._stopped,
            "continue_rate": (
                (self._evaluations - self._stopped) / self._evaluations
                if self._evaluations else 1.0
            ),
        }
