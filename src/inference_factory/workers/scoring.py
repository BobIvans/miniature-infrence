"""Objective iteration scoring and stop conditions (bounded coding loop).

``score_iteration_delta`` consumes ONLY objective evidence: diff size, test
results, static-check issues, acceptance criteria mapping, evaluator findings.
There is no self-assessment input by construction — an LLM's claim of progress
cannot establish progress. Stop conditions: accepted tests, budget
exhaustion, cancellation, repeated identical patches, measured stagnation.
"""

from __future__ import annotations

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel

STOP_REASONS = (
    "accepted_tests",
    "budget_exhausted",
    "cancelled",
    "repeated_identical_patch",
    "stagnation",
)

# Initial deterministic weights (documented heuristic; not tuned on live data).
_W_TESTS = 0.40
_W_ACCEPTANCE = 0.25
_W_STATIC = 0.15
_W_DIFF = 0.10
_W_EVALUATOR = 0.10

STAGNATION_EPSILON = 0.01
STAGNATION_CONSECUTIVE = 2


class IterationEvidence(VersionedModel):
    """Objective, machine-checked inputs for one iteration."""

    patch_hash: str = Field(min_length=1)
    files_changed: int = Field(default=0, ge=0)
    diff_changed_bytes: int = Field(default=0, ge=0)
    tests_passed: int = Field(default=0, ge=0)
    tests_failed: int = Field(default=0, ge=0)
    static_issues: int = Field(default=0, ge=0)
    acceptance_criteria_met: int = Field(default=0, ge=0)
    acceptance_criteria_total: int = Field(default=0, ge=0)
    evaluator_findings: int = Field(default=0, ge=0)
    evaluator_verdict: str = Field(default="", description="PASS|FAIL|INCONCLUSIVE|")

    @model_validator(mode="after")
    def _check(self) -> "IterationEvidence":
        if self.acceptance_criteria_total == 0 and self.acceptance_criteria_met > 0:
            raise ValueError("acceptance_criteria_met without acceptance_criteria_total")
        return self


class IterationScore(VersionedModel):
    patch_hash: str
    score: float = Field(ge=0.0, le=1.0)
    delta: float | None = None
    components: dict[str, float] = Field(default_factory=dict)


def score_iteration_delta(
    evidence: IterationEvidence,
    *,
    previous: IterationScore | None = None,
) -> IterationScore:
    """Deterministic score in [0, 1] from objective evidence only."""
    total_tests = evidence.tests_passed + evidence.tests_failed
    test_component = (evidence.tests_passed / total_tests) if total_tests else 0.0
    acceptance_component = (
        evidence.acceptance_criteria_met / evidence.acceptance_criteria_total
        if evidence.acceptance_criteria_total else 0.0
    )
    static_component = 1.0 / (1.0 + evidence.static_issues)
    diff_component = 1.0 / (1.0 + evidence.diff_changed_bytes / 10_000) \
        if evidence.diff_changed_bytes else 0.0
    evaluator_component = 1.0 if evidence.evaluator_verdict == "PASS" else \
        0.0 if evidence.evaluator_verdict == "FAIL" else 0.5 \
        if evidence.evaluator_verdict == "INCONCLUSIVE" else 0.0
    evaluator_component -= min(0.5, evidence.evaluator_findings * 0.1)
    evaluator_component = max(0.0, evaluator_component)

    score = (
        _W_TESTS * test_component
        + _W_ACCEPTANCE * acceptance_component
        + _W_STATIC * static_component
        + _W_DIFF * diff_component
        + _W_EVALUATOR * max(0.0, evaluator_component)
    )
    score = round(min(1.0, max(0.0, score)), 6)
    delta = None if previous is None else round(score - previous.score, 6)
    return IterationScore(
        patch_hash=evidence.patch_hash,
        score=score,
        delta=delta,
        components={
            "tests": round(test_component, 6),
            "acceptance": round(acceptance_component, 6),
            "static": round(static_component, 6),
            "diff": round(diff_component, 6),
            "evaluator": round(evaluator_component, 6),
        },
    )


def repeated_identical_patch(history_hashes: tuple[str, ...], current_hash: str) -> bool:
    """True when the current patch is byte-identical to any earlier attempt."""
    return current_hash in history_hashes[:-1] if history_hashes else False


def evaluate_stop(
    *,
    last_score: IterationScore | None,
    evidence: IterationEvidence,
    history_hashes: tuple[str, ...],
    budget_exhausted: bool = False,
    cancelled: bool = False,
    stagnation_deltas: tuple[float, ...] = (),
) -> tuple[bool, str | None]:
    """Return (should_stop, reason) — order matters: acceptance first."""
    if evidence.evaluator_verdict == "PASS" and evidence.tests_failed == 0:
        return True, "accepted_tests"
    if cancelled:
        return True, "cancelled"
    if budget_exhausted:
        return True, "budget_exhausted"
    if repeated_identical_patch(history_hashes, evidence.patch_hash):
        return True, "repeated_identical_patch"
    if len(stagnation_deltas) >= STAGNATION_CONSECUTIVE and all(
        abs(d) < STAGNATION_EPSILON for d in stagnation_deltas[-STAGNATION_CONSECUTIVE:]
    ):
        return True, "stagnation"
    _ = last_score  # delta is already folded into stagnation_deltas by the caller
    return False, None
