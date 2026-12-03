"""Deterministic runtime-portfolio selection from verified benchmark receipts.

This module selects among already-qualified profiles. It never starts/stops a
server, leases a GPU, edits profile qualification, or treats model-reported
metrics as evidence. The caller supplies scorecards only after independent
receipt verification. On a single GPU, engine changes are drain-and-switch
decisions; two runtimes are never dispatched concurrently.
"""
from __future__ import annotations

from collections.abc import Callable, Iterable, Mapping
from typing import Literal

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel
from inference_factory.inference.profiles.model import ProfileManifest

RouteObjective = Literal[
    "accepted_work_per_dollar",
    "code_output_per_dollar",
    "committed_output_per_dollar",
]
Qualification = Literal["QUALIFIED", "EXPERIMENTAL", "UNQUALIFIED", "BLOCKED"]
RouteAction = Literal[
    "NO_ELIGIBLE_PROFILE",
    "DISPATCH_ACTIVE",
    "DISPATCH_ACTIVE_AND_DRAIN_FOR_BEST",
    "SWITCH_PROFILE_WHEN_IDLE",
    "WAIT_FOR_DRAIN",
]


class RuntimeScorecard(VersionedModel):
    """One matched benchmark result for one profile and one task class."""

    profile_id: str = Field(min_length=1)
    task_class: str = Field(min_length=1, max_length=80)
    model_fingerprint: str = Field(min_length=32, max_length=128)
    hardware_fingerprint: str = Field(min_length=32, max_length=128)
    workload_sha256: str = Field(min_length=64, max_length=64)
    evidence_ref: str = Field(min_length=1)
    evidence_sha256: str = Field(min_length=64, max_length=64)
    qualification: Qualification
    measured_at_unix: int = Field(ge=0)
    valid_until_unix: int = Field(gt=0)
    quality_score: float = Field(ge=0.0, le=1.0)
    accepted_tasks_per_hour: float | None = Field(default=None, ge=0.0)
    code_output_tokens_per_second: float | None = Field(default=None, ge=0.0)
    committed_output_tokens_per_second: float | None = Field(default=None, ge=0.0)
    p95_latency_ms: float = Field(gt=0.0)
    cost_per_gpu_hour_usd: float = Field(gt=0.0)
    free_hbm_ratio: float = Field(ge=0.0, le=1.0)
    healthy: bool = True

    @model_validator(mode="after")
    def _time_and_metrics(self) -> "RuntimeScorecard":
        if self.valid_until_unix <= self.measured_at_unix:
            raise ValueError("scorecard expiry must be after its measurement time")
        if not any(
            x is not None
            for x in (
                self.accepted_tasks_per_hour,
                self.code_output_tokens_per_second,
                self.committed_output_tokens_per_second,
            )
        ):
            raise ValueError("scorecard must contain at least one measured rate")
        return self


class RuntimeRouteRequest(VersionedModel):
    """Task-specific routing constraints and current one-GPU state."""

    task_id: str = Field(min_length=1)
    actor_id: str = Field(min_length=1)
    task_class: str = Field(min_length=1, max_length=80)
    model_fingerprint: str = Field(min_length=32, max_length=128)
    hardware_fingerprint: str = Field(min_length=32, max_length=128)
    workload_sha256: str = Field(min_length=64, max_length=64)
    objective: RouteObjective = "accepted_work_per_dollar"
    min_quality_score: float = Field(default=0.99, ge=0.0, le=1.0)
    max_p95_latency_ms: float | None = Field(default=None, gt=0.0)
    min_free_hbm_ratio: float = Field(default=0.05, ge=0.0, le=1.0)
    now_unix: int = Field(ge=0)
    max_scorecard_age_seconds: int = Field(default=86_400, ge=1)
    allow_experimental_canary: bool = False
    canary_approval_ref: str | None = None
    active_profile_id: str | None = None
    active_streams: int = Field(default=0, ge=0)

    @model_validator(mode="after")
    def _canary_and_active(self) -> "RuntimeRouteRequest":
        if self.allow_experimental_canary and not (self.canary_approval_ref or "").strip():
            raise ValueError("experimental canary routing requires an approval reference")
        if self.active_streams and not self.active_profile_id:
            raise ValueError("active streams require an active_profile_id")
        return self


class RankedRuntime(VersionedModel):
    profile_id: str
    score: float
    quality_score: float
    primary_rate: float
    cost_per_gpu_hour_usd: float
    p95_latency_ms: float
    qualification: Qualification


class RuntimeRouteDecision(VersionedModel):
    task_id: str
    action: RouteAction
    desired_profile_id: str | None = None
    dispatch_profile_id: str | None = None
    active_profile_id: str | None = None
    active_streams: int
    objective: RouteObjective
    ranked: tuple[RankedRuntime, ...] = ()
    rejected: dict[str, tuple[str, ...]] = Field(default_factory=dict)
    reason_codes: tuple[str, ...] = ()


ReceiptVerifier = Callable[[str, str], bool]
CanaryApprovalVerifier = Callable[[str, str, str, str], bool]


class RuntimePortfolioRouter:
    """Select the best eligible engine/profile for a task class.

    The injected receipt verifier must independently verify provenance,
    benchmark pins, qualification and policy. This is a pure selector: it
    performs no process, filesystem, network or GPU side effects.
    """

    def __init__(
        self,
        profiles: Mapping[str, ProfileManifest],
        *,
        receipt_verifier: ReceiptVerifier,
        canary_approval_verifier: CanaryApprovalVerifier | None = None,
    ) -> None:
        self._profiles = dict(profiles)
        self._verify = receipt_verifier
        self._verify_canary = canary_approval_verifier

    def choose(
        self,
        request: RuntimeRouteRequest,
        scorecards: Iterable[RuntimeScorecard],
    ) -> RuntimeRouteDecision:
        accepted: list[tuple[RuntimeScorecard, float, float]] = []
        rejected: dict[str, list[str]] = {}

        for card in scorecards:
            reasons = self._rejection_reasons(request, card)
            if reasons:
                rejected.setdefault(card.profile_id, []).extend(reasons)
                continue
            primary_rate = self._primary_rate(request.objective, card)
            latency_factor = 1.0
            if request.max_p95_latency_ms is not None:
                latency_factor = min(
                    1.0, request.max_p95_latency_ms / card.p95_latency_ms
                )
            score = (
                primary_rate
                * card.quality_score
                * latency_factor
                / card.cost_per_gpu_hour_usd
            )
            accepted.append((card, score, primary_rate))

        accepted.sort(
            key=lambda item: (-item[1], item[0].p95_latency_ms, item[0].profile_id)
        )
        ranked = tuple(
            RankedRuntime(
                profile_id=card.profile_id,
                score=round(score, 12),
                quality_score=card.quality_score,
                primary_rate=primary_rate,
                cost_per_gpu_hour_usd=card.cost_per_gpu_hour_usd,
                p95_latency_ms=card.p95_latency_ms,
                qualification=card.qualification,
            )
            for card, score, primary_rate in accepted
        )

        if not accepted:
            return RuntimeRouteDecision(
                task_id=request.task_id,
                action="NO_ELIGIBLE_PROFILE",
                active_profile_id=request.active_profile_id,
                active_streams=request.active_streams,
                objective=request.objective,
                rejected={k: tuple(sorted(set(v))) for k, v in sorted(rejected.items())},
                reason_codes=("no_verified_profile_meets_task_constraints",),
            )

        desired = accepted[0][0]
        active = next(
            (entry for entry in accepted if entry[0].profile_id == request.active_profile_id),
            None,
        )
        if request.active_profile_id == desired.profile_id:
            action: RouteAction = "DISPATCH_ACTIVE"
            dispatch = desired.profile_id
            reasons = ("active_profile_is_best_eligible",)
        elif request.active_streams > 0:
            action = (
                "DISPATCH_ACTIVE_AND_DRAIN_FOR_BEST"
                if active is not None
                else "WAIT_FOR_DRAIN"
            )
            dispatch = request.active_profile_id if active is not None else None
            reasons = (
                ("active_profile_remains_eligible_until_drain", "best_profile_change_deferred")
                if active is not None
                else ("active_profile_not_eligible_for_task", "wait_for_active_streams_to_drain")
            )
        else:
            action = "SWITCH_PROFILE_WHEN_IDLE"
            dispatch = None
            reasons = ("exclusive_engine_switch_required", "dispatch_after_health_check")

        return RuntimeRouteDecision(
            task_id=request.task_id,
            action=action,
            desired_profile_id=desired.profile_id,
            dispatch_profile_id=dispatch,
            active_profile_id=request.active_profile_id,
            active_streams=request.active_streams,
            objective=request.objective,
            ranked=ranked,
            rejected={k: tuple(sorted(set(v))) for k, v in sorted(rejected.items())},
            reason_codes=reasons,
        )

    @staticmethod
    def _primary_rate(objective: RouteObjective, card: RuntimeScorecard) -> float:
        if objective == "accepted_work_per_dollar":
            return card.accepted_tasks_per_hour or 0.0
        if objective == "code_output_per_dollar":
            return card.code_output_tokens_per_second or 0.0
        return card.committed_output_tokens_per_second or 0.0

    def _rejection_reasons(
        self, request: RuntimeRouteRequest, card: RuntimeScorecard
    ) -> list[str]:
        reasons: list[str] = []
        profile = self._profiles.get(card.profile_id)
        if profile is None:
            return ["unknown_profile"]
        if profile.hardware_status in {"BLOCKED", "NO-GO"}:
            reasons.append("profile_hardware_status_blocked")
        if profile.local_status in {"BLOCKED", "NO-GO"}:
            reasons.append("profile_local_status_blocked")
        if card.qualification == "BLOCKED":
            reasons.append("scorecard_qualification_blocked")
        if card.qualification == "UNQUALIFIED":
            reasons.append("scorecard_not_qualified")
        if card.qualification == "EXPERIMENTAL":
            if not request.allow_experimental_canary:
                reasons.append("experimental_profile_requires_canary")
            approval_ref = (request.canary_approval_ref or "").strip()
            if not approval_ref:
                reasons.append("experimental_profile_requires_approval")
            else:
                try:
                    approval_verified = bool(
                        self._verify_canary(
                            approval_ref, request.actor_id, request.task_id, card.profile_id
                        )
                    ) if self._verify_canary is not None else False
                except Exception:
                    approval_verified = False
                if not approval_verified:
                    reasons.append("canary_approval_not_verified")
        if card.model_fingerprint != request.model_fingerprint:
            reasons.append("model_fingerprint_mismatch")
        if card.hardware_fingerprint != request.hardware_fingerprint:
            reasons.append("hardware_fingerprint_mismatch")
        if card.task_class != request.task_class:
            reasons.append("task_class_mismatch")
        if card.workload_sha256 != request.workload_sha256:
            reasons.append("workload_sha256_mismatch")
        if card.measured_at_unix > request.now_unix:
            reasons.append("measurement_from_future")
        if card.valid_until_unix <= request.now_unix:
            reasons.append("scorecard_expired")
        if request.now_unix - card.measured_at_unix > request.max_scorecard_age_seconds:
            reasons.append("scorecard_too_old")
        if card.quality_score < request.min_quality_score:
            reasons.append("quality_below_floor")
        if (
            request.max_p95_latency_ms is not None
            and card.p95_latency_ms > request.max_p95_latency_ms
        ):
            reasons.append("latency_above_limit")
        if card.free_hbm_ratio < request.min_free_hbm_ratio:
            reasons.append("insufficient_hbm_headroom")
        if not card.healthy:
            reasons.append("profile_unhealthy")
        if self._primary_rate(request.objective, card) <= 0:
            reasons.append("objective_metric_unavailable_or_zero")
        try:
            verified = bool(self._verify(card.evidence_ref, card.evidence_sha256))
        except Exception:
            verified = False
        if not verified:
            reasons.append("benchmark_receipt_not_verified")
        return reasons
