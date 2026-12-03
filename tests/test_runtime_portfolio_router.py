"""Evidence-gated runtime portfolio selection and single-GPU switch tests."""

import pytest

from inference_factory.inference.profiles import (
    PROFILES,
    RuntimePortfolioRouter,
    RuntimeRouteRequest,
    RuntimeScorecard,
)


MODEL = "a" * 64
GPU = "b" * 64
WORKLOAD = "c" * 64
RECEIPT_SHA = "d" * 64
NOW = 1_800_000_000


def card(
    profile_id,
    *,
    qualification="QUALIFIED",
    accepted=10.0,
    code_tps=100.0,
    output_tps=200.0,
    cost=2.0,
    quality=0.995,
    task_class="coding",
    model=MODEL,
    gpu=GPU,
    workload=WORKLOAD,
    measured=NOW - 60,
    expires=NOW + 3600,
    healthy=True,
    p95=120.0,
    free_hbm=0.25,
):
    return RuntimeScorecard(
        profile_id=profile_id,
        task_class=task_class,
        model_fingerprint=model,
        hardware_fingerprint=gpu,
        workload_sha256=workload,
        evidence_ref=f"receipt:{profile_id}",
        evidence_sha256=RECEIPT_SHA,
        qualification=qualification,
        measured_at_unix=measured,
        valid_until_unix=expires,
        quality_score=quality,
        accepted_tasks_per_hour=accepted,
        code_output_tokens_per_second=code_tps,
        committed_output_tokens_per_second=output_tps,
        p95_latency_ms=p95,
        cost_per_gpu_hour_usd=cost,
        free_hbm_ratio=free_hbm,
        healthy=healthy,
    )


def request(**updates):
    values = {
        "task_id": "task-1",
        "actor_id": "operator-1",
        "task_class": "coding",
        "model_fingerprint": MODEL,
        "hardware_fingerprint": GPU,
        "workload_sha256": WORKLOAD,
        "objective": "accepted_work_per_dollar",
        "min_quality_score": 0.99,
        "now_unix": NOW,
    }
    values.update(updates)
    return RuntimeRouteRequest(**values)


def router(*, canary_verifier=None):
    return RuntimePortfolioRouter(
        PROFILES,
        receipt_verifier=lambda ref, sha: ref.startswith("receipt:") and sha == RECEIPT_SHA,
        canary_approval_verifier=canary_verifier,
    )


def test_best_accepted_work_per_dollar_wins_deterministically():
    slower_but_efficient = card("seekr_fp8_rocm_v1", accepted=10, cost=2)
    faster_but_expensive = card("radiance_iq4r_dflash2_v1", accepted=14, cost=4)
    result = router().choose(request(), [faster_but_expensive, slower_but_efficient])
    assert result.desired_profile_id == "seekr_fp8_rocm_v1"
    assert result.action == "SWITCH_PROFILE_WHEN_IDLE"
    assert result.dispatch_profile_id is None
    assert [x.profile_id for x in result.ranked] == [
        "seekr_fp8_rocm_v1",
        "radiance_iq4r_dflash2_v1",
    ]


def test_code_output_objective_uses_code_counter_not_total_output():
    a = card("seekr_fp8_rocm_v1", accepted=1, code_tps=100, output_tps=900, cost=2)
    b = card("radiance_iq4r_dflash2_v1", accepted=1, code_tps=300, output_tps=100, cost=3)
    result = router().choose(request(objective="code_output_per_dollar"), [a, b])
    assert result.desired_profile_id == "radiance_iq4r_dflash2_v1"
    assert result.ranked[0].primary_rate == 300


def test_unqualified_and_blocked_profiles_never_enter_normal_route():
    unqualified = card("seekr_fp8_rocm_v1", qualification="UNQUALIFIED")
    blocked = card("sglang_mini_rocm_v1", qualification="QUALIFIED")
    result = router().choose(request(), [unqualified, blocked])
    assert result.action == "NO_ELIGIBLE_PROFILE"
    assert "scorecard_not_qualified" in result.rejected["seekr_fp8_rocm_v1"]
    assert "profile_hardware_status_blocked" in result.rejected["sglang_mini_rocm_v1"]


def test_bad_or_missing_receipt_fails_closed():
    r = RuntimePortfolioRouter(PROFILES, receipt_verifier=lambda _ref, _sha: False)
    result = r.choose(request(), [card("seekr_fp8_rocm_v1")])
    assert result.action == "NO_ELIGIBLE_PROFILE"
    assert "benchmark_receipt_not_verified" in result.rejected["seekr_fp8_rocm_v1"]


@pytest.mark.parametrize(
    ("overrides", "reason"),
    [
        ({"model": "e" * 64}, "model_fingerprint_mismatch"),
        ({"gpu": "f" * 64}, "hardware_fingerprint_mismatch"),
        ({"workload": "1" * 64}, "workload_sha256_mismatch"),
        ({"expires": NOW}, "scorecard_expired"),
        ({"measured": NOW - 200_000}, "scorecard_too_old"),
        ({"quality": 0.98}, "quality_below_floor"),
        ({"healthy": False}, "profile_unhealthy"),
        ({"free_hbm": 0.01}, "insufficient_hbm_headroom"),
    ],
)
def test_incompatible_or_stale_scorecard_is_rejected(overrides, reason):
    result = router().choose(request(), [card("seekr_fp8_rocm_v1", **overrides)])
    assert result.action == "NO_ELIGIBLE_PROFILE"
    assert reason in result.rejected["seekr_fp8_rocm_v1"]


def test_experimental_requires_explicit_canary_approval():
    experimental = card("radiance_iq4r_dflash2_v1", qualification="EXPERIMENTAL")
    denied = router().choose(request(), [experimental])
    assert denied.action == "NO_ELIGIBLE_PROFILE"
    assert "experimental_profile_requires_canary" in denied.rejected[
        "radiance_iq4r_dflash2_v1"
    ]
    allowed_router = router(
        canary_verifier=lambda ref, actor, task, profile: (
            ref == "approval:42" and actor == "operator-1"
            and task == "task-1" and profile == "radiance_iq4r_dflash2_v1"
        )
    )
    allowed = allowed_router.choose(
        request(allow_experimental_canary=True, canary_approval_ref="approval:42"),
        [experimental],
    )
    assert allowed.desired_profile_id == "radiance_iq4r_dflash2_v1"


def test_experimental_canary_cannot_be_requested_without_approval():
    with pytest.raises(ValueError, match="approval reference"):
        request(allow_experimental_canary=True)


def test_forged_canary_approval_reference_is_rejected():
    experimental = card("radiance_iq4r_dflash2_v1", qualification="EXPERIMENTAL")
    result = router().choose(
        request(allow_experimental_canary=True, canary_approval_ref="approval:fake"),
        [experimental],
    )
    assert result.action == "NO_ELIGIBLE_PROFILE"
    assert "canary_approval_not_verified" in result.rejected["radiance_iq4r_dflash2_v1"]


def test_active_best_profile_dispatches_without_switch():
    result = router().choose(
        request(active_profile_id="seekr_fp8_rocm_v1", active_streams=3),
        [card("seekr_fp8_rocm_v1")],
    )
    assert result.action == "DISPATCH_ACTIVE"
    assert result.dispatch_profile_id == "seekr_fp8_rocm_v1"


def test_single_gpu_defers_switch_until_active_streams_drain():
    best = card("seekr_fp8_rocm_v1", accepted=20, cost=2)
    current = card("radiance_iq4r_dflash2_v1", accepted=5, cost=2)
    result = router().choose(
        request(active_profile_id="radiance_iq4r_dflash2_v1", active_streams=2),
        [current, best],
    )
    assert result.desired_profile_id == "seekr_fp8_rocm_v1"
    assert result.action == "DISPATCH_ACTIVE_AND_DRAIN_FOR_BEST"
    assert result.dispatch_profile_id == "radiance_iq4r_dflash2_v1"


def test_if_current_engine_not_eligible_wait_for_drain_before_switch():
    current = card(
        "radiance_iq4r_dflash2_v1", task_class="long_context", accepted=5
    )
    best = card("seekr_fp8_rocm_v1", task_class="coding", accepted=20)
    result = router().choose(
        request(active_profile_id="radiance_iq4r_dflash2_v1", active_streams=2),
        [current, best],
    )
    assert result.action == "WAIT_FOR_DRAIN"
    assert result.dispatch_profile_id is None


def test_switch_is_only_requested_when_device_is_idle():
    result = router().choose(
        request(active_profile_id="radiance_iq4r_dflash2_v1", active_streams=0),
        [card("seekr_fp8_rocm_v1", accepted=20), card("radiance_iq4r_dflash2_v1", accepted=5)],
    )
    assert result.action == "SWITCH_PROFILE_WHEN_IDLE"
    assert result.desired_profile_id == "seekr_fp8_rocm_v1"
    assert result.dispatch_profile_id is None


def test_objective_metric_must_be_measured():
    c = card("seekr_fp8_rocm_v1", code_tps=None)
    result = router().choose(request(objective="code_output_per_dollar"), [c])
    assert result.action == "NO_ELIGIBLE_PROFILE"
    assert "objective_metric_unavailable_or_zero" in result.rejected["seekr_fp8_rocm_v1"]
