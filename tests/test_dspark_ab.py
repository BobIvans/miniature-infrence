"""DSpark A/B constraints: depth-sweep rejection, bracketing, promotion gate."""

from __future__ import annotations

import pytest

from inference_factory.accounting.counters import CounterSet, unavailable
from inference_factory.accounting.goodput import GoodputReport
from inference_factory.benchmarking.dspark_ab import (
    PINNED_DSPARK_NUM_SPECULATIVE_TOKENS,
    PlanRejected,
    evaluate_promotion,
    plan_ab,
    run_planned_comparison,
)
from inference_factory.inference.profiles.seekr import SEEKR_FP8_ROCM_V1
from inference_factory.ledger.store import EventStore

BASE_RUN_CONFIG = {"warmup_seconds": 30.0, "timed_seconds": 120.0}


def quality(total: int, accepted: int, passed: int, failed: int) -> GoodputReport:
    return GoodputReport(
        total_tasks=total,
        accepted_tasks=accepted,
        rejected_tasks=total - accepted,
        regression_tasks=0,
        regression_rate=0.0,
        tests_passed=passed,
        tests_failed=failed,
        committed_output_tokens=0,
        quality_adjusted_goodput=float(accepted),
        label="SIMULATED",
    )


def counters(request_id: str, output_tokens: int) -> CounterSet:
    return CounterSet(
        request_id=request_id, output_tokens=output_tokens, measured=True, source="test"
    )


ALL_SUPPORTED_CANDIDATES = [
    {"dspark_enabled": False},
    {"draft_sampling_mode": "probabilistic"},
    {"batch_size": 4096},
    {"concurrency": 16},
    {"prefix_caching": False},
    {"aiter_backend": False},
    {"kv_precision": "fp8_e4m3fnuz"},
    {"kernel_variant": "aiter_v2"},
]


def test_draft_depth_sweep_rejected():
    with pytest.raises(PlanRejected, match="fixed DSpark block size"):
        plan_ab(SEEKR_FP8_ROCM_V1, BASE_RUN_CONFIG, [
            {"draft_depth": 3}, {"draft_depth": 5}, {"draft_depth": 7},
        ])
    with pytest.raises(PlanRejected, match="draft-depth sweep"):
        plan_ab(SEEKR_FP8_ROCM_V1, BASE_RUN_CONFIG, [{"num_speculative_tokens": 5}])
    assert PINNED_DSPARK_NUM_SPECULATIVE_TOKENS == 7  # the SEVEN-token pin holds


def test_one_variable_at_a_time_enforced():
    with pytest.raises(PlanRejected, match="exactly ONE variable"):
        plan_ab(SEEKR_FP8_ROCM_V1, BASE_RUN_CONFIG, [
            {"batch_size": 4096, "concurrency": 16},
        ])
    with pytest.raises(PlanRejected, match="unsupported experiment axis"):
        plan_ab(SEEKR_FP8_ROCM_V1, BASE_RUN_CONFIG, [{"quantization": "nvfp4"}])


def test_all_supported_axes_plan_deterministically():
    plan = plan_ab(SEEKR_FP8_ROCM_V1, BASE_RUN_CONFIG, ALL_SUPPORTED_CANDIDATES)
    assert len(plan.comparisons) == len(ALL_SUPPORTED_CANDIDATES)
    assert plan.label == "SIMULATED"  # planning produces no measurements
    assert "depth" in plan.notes[0] and "rejected" in plan.notes[0]
    again = plan_ab(SEEKR_FP8_ROCM_V1, BASE_RUN_CONFIG, ALL_SUPPORTED_CANDIDATES)
    assert again.plan_id == plan.plan_id  # same inputs -> identical plan identity


def test_every_candidate_bracketed_by_control_runs():
    plan = plan_ab(SEEKR_FP8_ROCM_V1, BASE_RUN_CONFIG, ALL_SUPPORTED_CANDIDATES)
    for comparison in plan.comparisons:
        assert comparison.control_before.run_role == "control"
        assert comparison.candidate_run.run_role == "candidate"
        assert comparison.control_after.run_role == "control"
        assert comparison.control_before.run_config == BASE_RUN_CONFIG
        assert comparison.control_after.run_config == BASE_RUN_CONFIG
    schedule = plan.schedule()
    assert len(schedule) == 3 * len(ALL_SUPPORTED_CANDIDATES)
    roles = [run.run_role for run in schedule]
    assert roles == ["control", "candidate", "control"] * len(ALL_SUPPORTED_CANDIDATES)


def test_warmup_outside_timed_region():
    plan = plan_ab(SEEKR_FP8_ROCM_V1, BASE_RUN_CONFIG, [{"batch_size": 4096}])
    run = plan.comparisons[0].candidate_run
    assert run.warmup_outside_timed_region is True
    assert run.warmup_seconds > 0 and run.timed_seconds > 0
    assert run.warmup_seconds != run.timed_seconds

    receipt = run_planned_comparison(plan, plan.comparisons[0])
    # The receipt records the workload name only, but the full workload dict
    # (incl. the warmup flag) feeds the config identity hash.
    assert receipt["workload"] == "unnamed"
    assert receipt["dspark_ab"]["warmup_outside_timed_region"] is True


def test_unsuccessful_experiments_retained_in_ledger(tmp_path, fixed_now):
    store = EventStore(tmp_path / "ledger.sqlite", now=fixed_now)
    plan = plan_ab(SEEKR_FP8_ROCM_V1, BASE_RUN_CONFIG, [{"batch_size": 4096}])

    def failing_runner(base, candidate, workload):
        raise RuntimeError("mock runner failure")

    receipt = run_planned_comparison(
        plan, plan.comparisons[0], runner=failing_runner, store=store, now=fixed_now
    )
    assert receipt["dspark_ab"]["status"] == "failed"
    assert "mock runner failure" in receipt["dspark_ab"]["error"]
    assert receipt["evidence"]["label"] == "SIMULATED"  # even failures are labeled
    events = store.events_by_type("dspark_ab_experiment")
    assert len(events) == 1  # the FAILED experiment is RETAINED, not deleted
    assert events[0].payload["dspark_ab"]["status"] == "failed"

    # A successful rerun of the same comparison is idempotent in the ledger.
    ok_receipt = run_planned_comparison(plan, plan.comparisons[0], store=store, now=fixed_now)
    assert ok_receipt["dspark_ab"]["status"] == "completed"
    assert len(store.events_by_type("dspark_ab_experiment")) == 1  # idempotency key held


def test_promotion_gate_rejects_acceptance_rate_only_claims():
    draft_win = CounterSet(
        request_id="rq-cand",
        draft_tokens=7000,
        accepted_draft_tokens=4200,
        output_tokens=None,  # no committed output evidence
        measured=True,
        source="test",
    )
    control = counters("rq-ctrl", output_tokens=240_000)
    decision = evaluate_promotion(
        candidate_counters=[draft_win],
        control_counters=[control],
        wall_seconds=120.0,
        quality_candidate=quality(10, 9, 100, 0),
        quality_control=quality(10, 8, 100, 0),
    )
    assert decision.allowed is False
    assert decision.promotion_status == "REJECTED"
    assert any("acceptance-rate-only" in reason for reason in decision.reasons)
    assert any("not committed output" in reason for reason in decision.reasons)


def test_promotion_gate_requires_net_throughput_and_quality():
    control = [counters("rq-ctrl", output_tokens=240_000)]  # 2,000 tok/s over 120 s
    better = [counters("rq-cand", output_tokens=300_000)]  # 2,500 tok/s
    worse_tps = [counters("rq-cand", output_tokens=180_000)]
    lower_quality = quality(10, 9, 80, 20)  # pass ratio 0.8 vs control 1.0
    control_quality = quality(10, 8, 100, 0)

    # Positive math but SIMULATED evidence -> BLOCKED_UNMEASURED, never promoted.
    blocked = evaluate_promotion(
        candidate_counters=better, control_counters=control, wall_seconds=120.0,
        quality_candidate=control_quality, quality_control=control_quality,
    )
    assert blocked.promotion_status == "BLOCKED_UNMEASURED"
    assert blocked.allowed is False
    assert blocked.label == "SIMULATED"
    assert blocked.hardware_claim == "NOT MI300X evidence — SIMULATED"
    assert blocked.candidate_output_tps == pytest.approx(2500.0)
    assert blocked.control_output_tps == pytest.approx(2000.0)

    # Throughput regression -> REJECTED.
    rejected_tps = evaluate_promotion(
        candidate_counters=worse_tps, control_counters=control, wall_seconds=120.0,
        quality_candidate=control_quality, quality_control=control_quality,
    )
    assert rejected_tps.promotion_status == "REJECTED"
    assert any("no net committed-output throughput gain" in r for r in rejected_tps.reasons)

    # Quality regression -> REJECTED even with higher throughput.
    rejected_quality = evaluate_promotion(
        candidate_counters=better, control_counters=control, wall_seconds=120.0,
        quality_candidate=lower_quality, quality_control=control_quality,
    )
    assert rejected_quality.promotion_status == "REJECTED"
    assert any("test_pass_ratio" in r for r in rejected_quality.reasons)

    # Measured evidence + positive math -> PROMOTED (qualification stays unclaimed).
    promoted = evaluate_promotion(
        candidate_counters=better, control_counters=control, wall_seconds=120.0,
        quality_candidate=control_quality, quality_control=control_quality,
        measured_evidence_artifact="artifacts/ab_measured_receipt.json",
    )
    assert promoted.allowed is True
    assert promoted.promotion_status == "PROMOTED"
    assert promoted.label == "MEASURED"
    assert promoted.hardware_claim == "single-MI300X measured"
    assert promoted.net_output_tps_delta == pytest.approx(500.0)


def test_promotion_gate_fails_closed_on_unavailable_counters():
    decision = evaluate_promotion(
        candidate_counters=[unavailable("rq-cand")],
        control_counters=[unavailable("rq-ctrl")],
        wall_seconds=120.0,
        quality_candidate=quality(10, 9, 100, 0),
        quality_control=quality(10, 9, 100, 0),
    )
    assert decision.promotion_status == "UNAVAILABLE"
    assert decision.allowed is False
    assert any("fails closed" in reason for reason in decision.reasons)


def test_receipts_simulated_labeled_and_profile_pin_immutable():
    plan = plan_ab(SEEKR_FP8_ROCM_V1, BASE_RUN_CONFIG, ALL_SUPPORTED_CANDIDATES)
    batch = plan.comparisons[2]  # batch_size 4096
    assert batch.profile_delta == {
        "batching": {"max_num_batched_tokens": 4096, "max_num_seqs": 8}
    }
    dspark_off = plan.comparisons[0]
    assert dspark_off.profile_delta == {"dspark": None}

    receipt = run_planned_comparison(plan, batch)
    assert receipt["evidence"]["label"] == "SIMULATED"
    assert receipt["evidence"]["measured"] is False
    assert receipt["evidence"]["hardware_claim"] == "NOT MI300X evidence — SIMULATED"
    assert receipt["candidate_profile"]["profile_id"] == "seekr_fp8_rocm_v1"

    # Planning never mutates the pinned base profile.
    assert SEEKR_FP8_ROCM_V1.dspark.config_json["num_speculative_tokens"] == 7
    assert SEEKR_FP8_ROCM_V1.batching["max_num_batched_tokens"] == 2048
