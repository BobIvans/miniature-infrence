"""DSpark A/B planning constraints + committed-output promotion gate (V2 §6).

The pinned Seekr checkpoint supports exactly ONE DSpark configuration:
method=dspark with num_speculative_tokens=7 (SEVEN-token block, from
inference.profiles.seekr) plus probabilistic draft sampling as a config-level
mode. The checkpoint's fixed block size rejects shorter depths, so DRAFT-DEPTH
SWEEPS (3/5/7) ARE REJECTED at planning time — never planned, never run.

Allowed experiment axes: DSpark on/off, supported draft/sampling modes, batch
sizes and concurrency, prefix caching, AITER/backend selection, supported KV
precision, kernel variants. Planning rules (V2 §6):
- ONE variable at a time — a candidate changing several axes is rejected.
- every candidate run is BRACKETED by control runs (before and after).
- JIT/compilation warmup happens OUTSIDE timed regions (separate field).
- unsuccessful experiments are RETAINED in the ledger (never deleted).
Promotion gate: net valid COMMITTED output throughput + quality — reuse of
accounting.counters/output_tps (which counts output_tokens only; cached
prompt, prefill and rejected speculative tokens never enter) — NEVER raw
speculative draft tokens or acceptance rate alone. Receipts come from
benchmarking.ab.run_ab_experiment and are SIMULATED until a measured evidence
artifact is attached; SIMULATED evidence can never promote a candidate.
"""

from __future__ import annotations

import hashlib
import json
from typing import Any, Callable

from pydantic import Field

from inference_factory.accounting.counters import CounterSet, merge_totals, output_tps
from inference_factory.benchmarking.ab import config_identity, run_ab_experiment
from inference_factory.benchmarking.harness import SIMULATED_NOTE
from inference_factory.contracts.base import VersionedModel
from inference_factory.inference.profiles.model import Fact, ProfileManifest
from inference_factory.inference.profiles.seekr import HF_CARD, SEEKR_FP8_ROCM_V1
from inference_factory.ledger.store import EventStore

# --- pinned facts (from the profile, not literals) ---------------------------
PINNED_DSPARK_NUM_SPECULATIVE_TOKENS = int(
    SEEKR_FP8_ROCM_V1.dspark.config_json["num_speculative_tokens"]  # type: ignore[index]
)
PINNED_ENGINE_COMMIT = str(SEEKR_FP8_ROCM_V1.engine.commit)

DSPARK_EXPERIMENT_EVENT_TYPE = "dspark_ab_experiment"
DSPARK_EXPERIMENT_ACTOR = "benchmarking"

DEFAULT_WARMUP_SECONDS = 30.0
DEFAULT_TIMED_SECONDS = 120.0

# --- supported / forbidden experiment axes -----------------------------------
SUPPORTED_AXES = (
    "dspark_enabled",
    "draft_sampling_mode",
    "batch_size",
    "concurrency",
    "prefix_caching",
    "aiter_backend",
    "kv_precision",
    "kernel_variant",
)

# The checkpoint's fixed DSpark block size rejects shorter depths: any
# draft-depth/draft-token axis is forbidden at planning time.
FORBIDDEN_AXES = (
    "draft_depth",
    "draft_tokens",
    "num_speculative_tokens",
    "dspark_draft_tokens",
    "speculative_tokens",
    "draft_token_count",
)

SUPPORTED_DRAFT_SAMPLING_MODES = ("greedy", "probabilistic")
# model_default = upstream precision kept by non-expert weights per the profile
# quantization note; fp8_e4m3fnuz is the AMD-specific FP8 named by the profile.
SUPPORTED_KV_PRECISIONS = ("model_default", "fp8_e4m3fnuz")

PROMOTION_STATUSES = ("PROMOTED", "REJECTED", "BLOCKED_UNMEASURED", "UNAVAILABLE")

_HARDWARE_CLAIM_MEASURED = "single-MI300X measured"
_HARDWARE_CLAIM_SIMULATED = "NOT MI300X evidence — SIMULATED"


class PlanRejected(ValueError):
    """A requested A/B plan violates the pinned-checkpoint constraints."""


# --------------------------------------------------------------------- models
class PlannedRun(VersionedModel):
    """One planned run: warmup is recorded OUTSIDE the timed region."""

    run_role: str  # "control" | "candidate"
    run_config: dict
    warmup_seconds: float = Field(default=DEFAULT_WARMUP_SECONDS, ge=0)
    timed_seconds: float = Field(default=DEFAULT_TIMED_SECONDS, gt=0)
    warmup_outside_timed_region: bool = True


class PlannedComparison(VersionedModel):
    """One candidate vs base comparison, bracketed by control runs."""

    comparison_id: str
    axis: str
    value: Any
    profile_delta: dict
    run_config_delta: dict
    control_before: PlannedRun
    candidate_run: PlannedRun
    control_after: PlannedRun


class ExperimentPlan(VersionedModel):
    """Deterministic A/B plan over the pinned DSpark configuration."""

    plan_id: str
    base_profile_id: str
    base_profile: dict
    base_run_config: dict
    workload_name: str
    comparisons: tuple[PlannedComparison, ...]
    label: str = "SIMULATED"  # planning produces no measurements
    notes: tuple[str, ...] = ()

    def schedule(self) -> tuple[PlannedRun, ...]:
        """Flat sequential schedule: control -> candidate -> control per comparison."""
        runs: list[PlannedRun] = []
        for comparison in self.comparisons:
            runs.extend(
                (comparison.control_before, comparison.candidate_run, comparison.control_after)
            )
        return tuple(runs)


class PromotionDecision(VersionedModel):
    """Verdict of the committed-output + quality promotion gate."""

    allowed: bool
    promotion_status: str
    reasons: tuple[str, ...] = ()
    candidate_output_tps: float | None = None
    control_output_tps: float | None = None
    net_output_tps_delta: float | None = None
    quality_candidate: dict = Field(default_factory=dict)
    quality_control: dict = Field(default_factory=dict)
    label: str  # MEASURED | SIMULATED
    hardware_claim: str
    evidence_artifact: str | None = None


# ------------------------------------------------------------------ validation
def _reject(message: str) -> None:
    raise PlanRejected(message)


def _validate_axis_value(axis: str, value: Any) -> None:
    if axis in FORBIDDEN_AXES or "depth" in axis.lower():
        _reject(
            f"axis {axis!r} is a draft-depth sweep; the checkpoint's fixed "
            f"DSpark block size ({PINNED_DSPARK_NUM_SPECULATIVE_TOKENS} tokens) "
            "rejects shorter depths — draft-depth sweeps (3/5/7) are not supported"
        )
    if axis not in SUPPORTED_AXES:
        _reject(
            f"unsupported experiment axis {axis!r}; supported axes: {SUPPORTED_AXES}"
        )
    if axis == "dspark_enabled" and not isinstance(value, bool):
        _reject(f"axis 'dspark_enabled' requires a bool, got {value!r}")
    if axis == "draft_sampling_mode" and value not in SUPPORTED_DRAFT_SAMPLING_MODES:
        _reject(
            f"unsupported draft sampling mode {value!r}; supported: "
            f"{SUPPORTED_DRAFT_SAMPLING_MODES}"
        )
    if axis in ("batch_size", "concurrency") and (
        not isinstance(value, int) or isinstance(value, bool) or value <= 0
    ):
        _reject(f"axis {axis!r} requires a positive integer, got {value!r}")
    if axis == "prefix_caching" and not isinstance(value, bool):
        _reject(f"axis 'prefix_caching' requires a bool, got {value!r}")
    if axis == "aiter_backend" and not isinstance(value, bool):
        _reject(f"axis 'aiter_backend' requires a bool (AITER on/off), got {value!r}")
    if axis == "kv_precision" and value not in SUPPORTED_KV_PRECISIONS:
        _reject(
            f"unsupported KV precision {value!r}; supported (from the profile "
            f"quantization note): {SUPPORTED_KV_PRECISIONS}"
        )
    if axis == "kernel_variant" and not (isinstance(value, str) and value.strip()):
        _reject(f"axis 'kernel_variant' requires a non-empty string, got {value!r}")


# --------------------------------------------------------------------- planner
def _profile_delta(base: ProfileManifest, axis: str, value: Any) -> dict:
    """Map an axis value onto a ProfileManifest update (empty = no profile change)."""
    if axis == "dspark_enabled":
        # The base profile pins DSpark ON at the fixed 7-token block; disabling
        # is the only profile-level change. The 7-token pin itself is immutable.
        return {} if value else {"dspark": None}
    if axis == "batch_size":
        return {"batching": {**base.batching, "max_num_batched_tokens": int(value)}}
    if axis == "concurrency":
        return {"batching": {**base.batching, "max_num_seqs": int(value)}}
    if axis == "prefix_caching":
        return {
            "prefix_cache": Fact(
                value=bool(value),
                source=f"{HF_CARD} A/B candidate (verification against pinned "
                f"build {PINNED_ENGINE_COMMIT} required)",
                verified=False,
            )
        }
    if axis == "aiter_backend":
        return {
            "environment": {**base.environment, "VLLM_ROCM_USE_AITER": "1" if value else "0"}
        }
    if axis == "kernel_variant":
        return {"compilation": {**base.compilation, "kernel_variant": str(value)}}
    # draft_sampling_mode and kv_precision are run-config overlays (no profile field).
    return {}


def _run_config_delta(axis: str, value: Any) -> dict:
    if axis == "draft_sampling_mode":
        return {"draft_sampling_mode": value}
    if axis == "kv_precision":
        return {"kv_precision": value}
    return {}


def plan_ab(
    base_profile: ProfileManifest,
    base_run_config: dict,
    candidates: list[dict],
    *,
    workload_name: str = "unnamed",
) -> ExperimentPlan:
    """Plan sequential one-variable comparisons against the pinned baseline.

    Each candidate is a ONE-KEY dict {axis: value}. A candidate changing
    several axes at once, an unsupported axis, or any draft-depth/draft-token
    axis is rejected with PlanRejected BEFORE anything is planned or run.
    """
    comparisons: list[PlannedComparison] = []
    errors: list[str] = []
    for index, candidate in enumerate(candidates):
        if not isinstance(candidate, dict) or len(candidate) != 1:
            axes = sorted(candidate.keys()) if isinstance(candidate, dict) else None
            errors.append(
                f"candidate {index} must change exactly ONE variable at a time "
                f"(got {axes!r})"
            )
            continue
        axis, value = next(iter(candidate.items()))
        try:
            _validate_axis_value(axis, value)
        except PlanRejected as exc:
            errors.append(f"candidate {index}: {exc}")
            continue
        profile_delta = _profile_delta(base_profile, axis, value)
        run_delta = _run_config_delta(axis, value)
        candidate_run_config = {**base_run_config, **run_delta}
        control_run = PlannedRun(
            run_role="control", run_config=dict(base_run_config)
        )
        candidate_run = PlannedRun(
            run_role="candidate", run_config=candidate_run_config
        )
        comparisons.append(
            PlannedComparison(
                comparison_id=f"c{index:02d}",
                axis=axis,
                value=value,
                profile_delta=profile_delta,
                run_config_delta=run_delta,
                control_before=control_run,
                candidate_run=candidate_run,
                control_after=PlannedRun(run_role="control", run_config=dict(base_run_config)),
            )
        )
    if errors:
        raise PlanRejected(
            "A/B plan rejected; "
            + "; ".join(errors)
            + " — one variable at a time; draft-depth sweeps (3/5/7) are "
            f"rejected because the checkpoint's fixed DSpark block size is "
            f"{PINNED_DSPARK_NUM_SPECULATIVE_TOKENS} tokens"
        )
    if not comparisons:
        _reject("no candidates supplied")

    identity_blob = json.dumps(
        {
            "base": base_profile.canonical_json(),
            "run_config": base_run_config,
            "candidates": candidates,
            "workload_name": workload_name,
        },
        sort_keys=True,
    ).encode("utf-8")
    plan_id = "dsparkab-" + hashlib.sha256(identity_blob).hexdigest()[:32]
    return ExperimentPlan(
        plan_id=plan_id,
        base_profile_id=base_profile.profile_id,
        base_profile=base_profile.model_dump(mode="json"),
        base_run_config=dict(base_run_config),
        workload_name=workload_name,
        comparisons=tuple(comparisons),
        notes=(
            f"pinned DSpark configuration: method=dspark, "
            f"num_speculative_tokens={PINNED_DSPARK_NUM_SPECULATIVE_TOKENS} "
            f"(engine build {PINNED_ENGINE_COMMIT}); draft-depth sweeps rejected",
            "one variable at a time; each candidate is bracketed by control runs",
            "JIT/compilation warmup runs OUTSIDE the timed region",
            "unsuccessful experiments are RETAINED in the ledger",
            f"planning produces no measurements: {SIMULATED_NOTE}",
        ),
    )


# --------------------------------------------------------------------- runner
def run_planned_comparison(
    plan: ExperimentPlan,
    comparison: PlannedComparison,
    *,
    runner: Callable[[ProfileManifest, ProfileManifest, dict], dict] | None = None,
    measured_evidence_artifact: str | None = None,
    store: EventStore | None = None,
    repo_sha: str | None = None,
    now: Callable[[], int] | None = None,
) -> dict:
    """Execute (or mock-execute) ONE planned comparison and retain its receipt.

    The receipt comes from benchmarking.ab.run_ab_experiment (SIMULATED until a
    measured evidence artifact is attached). Unsuccessful runs are RETAINED in
    the ledger with status "failed" — never deleted.
    """
    base = ProfileManifest(**plan.base_profile)
    candidate = base.model_copy(update=comparison.profile_delta)
    workload = {
        "name": plan.workload_name,
        "run_config": comparison.candidate_run.run_config,
        "warmup_outside_timed_region": True,
        "bracketing": {"control_before": True, "control_after": True},
    }
    identity = config_identity(base, candidate, workload)
    dspark_meta = {
        "plan_id": plan.plan_id,
        "comparison_id": comparison.comparison_id,
        "axis": comparison.axis,
        "value": comparison.value,
        "bracketed_by_controls": True,
        "warmup_outside_timed_region": True,
        "candidate_run_config": comparison.candidate_run.run_config,
    }
    try:
        receipt = run_ab_experiment(
            base, candidate, workload,
            runner=runner, measured_evidence_artifact=measured_evidence_artifact,
        )
        dspark_meta["status"] = "completed"
    except Exception as exc:  # noqa: BLE001 — failures are RETAINED, not swallowed
        dspark_meta["status"] = "failed"
        dspark_meta["error"] = f"{type(exc).__name__}: {exc}"
        receipt = {
            "experiment_id": None,
            "config_identity": identity,
            "base_profile": {"profile_id": base.profile_id, "status": base.hardware_status},
            "candidate_profile": {
                "profile_id": candidate.profile_id, "status": candidate.hardware_status
            },
            "workload": plan.workload_name,
            "results": None,
            "evidence": {
                "label": "MEASURED" if measured_evidence_artifact else "SIMULATED",
                "measured": bool(measured_evidence_artifact),
                "hardware_claim": (
                    _HARDWARE_CLAIM_MEASURED if measured_evidence_artifact
                    else _HARDWARE_CLAIM_SIMULATED
                ),
            },
        }
    receipt["dspark_ab"] = dspark_meta
    if store is not None:
        store.append(
            type=DSPARK_EXPERIMENT_EVENT_TYPE,
            actor=DSPARK_EXPERIMENT_ACTOR,
            payload=receipt,
            idempotency_key=f"dspark_ab:{identity}",
            repo_sha=repo_sha,
            ts_unix=now() if now else None,
        )
    return receipt


# -------------------------------------------------------------- promotion gate
def _quality_view(report) -> dict:
    """acceptance rate + test pass ratio from a GoodputReport (evidence-only)."""
    total = int(report.total_tasks)
    accepted = int(report.accepted_tasks)
    tests = int(report.tests_passed) + int(report.tests_failed)
    return {
        "acceptance_rate": (accepted / total) if total > 0 else None,
        "test_pass_ratio": (
            report.tests_passed / tests if tests > 0 else None
        ),
        "quality_adjusted_goodput": float(report.quality_adjusted_goodput),
    }


def evaluate_promotion(
    *,
    candidate_counters: list[CounterSet],
    control_counters: list[CounterSet],
    wall_seconds: float,
    quality_candidate,
    quality_control,
    measured_evidence_artifact: str | None = None,
    min_net_gain_tps: float = 0.0,
) -> PromotionDecision:
    """Promotion gate: net valid COMMITTED output throughput + quality.

    Throughput comes from accounting.output_tps — committed output_tokens only
    (cached prompt, prefill and rejected speculative tokens never enter).
    Acceptance-rate-only or draft-token-based claims are REJECTED. Counters or
    quality evidence that is UNAVAILABLE fails closed. SIMULATED evidence can
    never promote: the decision is BLOCKED_UNMEASURED.
    """
    measured = measured_evidence_artifact is not None
    label = "MEASURED" if measured else "SIMULATED"
    hardware_claim = _HARDWARE_CLAIM_MEASURED if measured else _HARDWARE_CLAIM_SIMULATED

    def reject(status: str, reasons: list[str], **kwargs) -> PromotionDecision:
        return PromotionDecision(
            allowed=False,
            promotion_status=status,
            reasons=tuple(reasons),
            label=label,
            hardware_claim=hardware_claim,
            evidence_artifact=measured_evidence_artifact,
            **kwargs,
        )

    cand_totals = merge_totals(candidate_counters)
    ctrl_totals = merge_totals(control_counters)
    if cand_totals["output_tokens"] is None and (
        cand_totals["accepted_draft_tokens"] is not None
        or cand_totals["draft_tokens"] is not None
    ):
        return reject(
            "REJECTED",
            [
                "acceptance-rate-only evidence is never a promotion basis: "
                "draft token acceptance is not committed output "
                "(output_tokens UNAVAILABLE while draft counters are present)"
            ],
            quality_candidate=_quality_view(quality_candidate),
            quality_control=_quality_view(quality_control),
        )

    cand_tps = output_tps(candidate_counters, wall_seconds)
    ctrl_tps = output_tps(control_counters, wall_seconds)
    if cand_tps is None or ctrl_tps is None or wall_seconds <= 0:
        return reject(
            "UNAVAILABLE",
            [
                "committed output counters UNAVAILABLE; the gate fails closed "
                "rather than estimating"
            ],
            quality_candidate=_quality_view(quality_candidate),
            quality_control=_quality_view(quality_control),
        )

    cand_quality = _quality_view(quality_candidate)
    ctrl_quality = _quality_view(quality_control)
    reasons: list[str] = []
    delta = cand_tps - ctrl_tps
    if delta <= min_net_gain_tps:
        reasons.append(
            f"no net committed-output throughput gain "
            f"(candidate {cand_tps:.4f} vs control {ctrl_tps:.4f} tok/s, "
            f"delta {delta:.4f} <= min {min_net_gain_tps:.4f})"
        )
    for name, cand_value, ctrl_value in (
        ("acceptance_rate", cand_quality["acceptance_rate"], ctrl_quality["acceptance_rate"]),
        ("test_pass_ratio", cand_quality["test_pass_ratio"], ctrl_quality["test_pass_ratio"]),
    ):
        if cand_value is None or ctrl_value is None:
            reasons.append(
                f"quality evidence UNAVAILABLE ({name}); the gate fails closed"
            )
        elif cand_value < ctrl_value:
            reasons.append(
                f"quality regression ({name}: candidate {cand_value:.4f} < "
                f"control {ctrl_value:.4f})"
            )
    if reasons:
        return reject(
            "REJECTED", reasons,
            candidate_output_tps=cand_tps, control_output_tps=ctrl_tps,
            net_output_tps_delta=delta,
            quality_candidate=cand_quality, quality_control=ctrl_quality,
        )

    if not measured:
        return PromotionDecision(
            allowed=False,
            promotion_status="BLOCKED_UNMEASURED",
            reasons=(
                "positive gate math, but the evidence is SIMULATED; promotion "
                "requires a measured evidence artifact "
                f"({SIMULATED_NOTE})",
            ),
            candidate_output_tps=cand_tps,
            control_output_tps=ctrl_tps,
            net_output_tps_delta=delta,
            quality_candidate=cand_quality,
            quality_control=ctrl_quality,
            label=label,
            hardware_claim=hardware_claim,
            evidence_artifact=None,
        )
    return PromotionDecision(
        allowed=True,
        promotion_status="PROMOTED",
        reasons=(
            "net committed-output throughput gain with non-regressing quality "
            "on measured evidence (hardware qualification remains a separate, "
            "unclaimed step)",
        ),
        candidate_output_tps=cand_tps,
        control_output_tps=ctrl_tps,
        net_output_tps_delta=delta,
        quality_candidate=cand_quality,
        quality_control=ctrl_quality,
        label=label,
        hardware_claim=hardware_claim,
        evidence_artifact=measured_evidence_artifact,
    )
