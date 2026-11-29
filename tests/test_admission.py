"""Admission scheduler tests: heavy-prefill throttling, fairness, backpressure."""

from __future__ import annotations

import pytest

from inference_factory.inference.admission import (
    AdmissionConfig,
    ClassBins,
    InferenceAdmissionScheduler,
    InferenceRequest,
    classify_context,
    is_extreme_context,
)
from inference_factory.inference.backends.types import UsageReport
from inference_factory.inference.kv.accounting import KvPressureReport
from inference_factory.ledger.store import EventStore


def make_request(rid, *, task_class="STANDARD", context=10_000, priority=5,
                 max_output=1_000, session=None, created=None, identity=None):
    return InferenceRequest(
        request_id=rid,
        session_id=session or f"sess-{rid}",
        context_length=context,
        estimated_uncached_prefill_tokens=max(0, context - 1_000),
        prefix_cache_identity=identity,
        max_output_tokens=max_output,
        priority=priority,
        profile_id="seekr_fp8_rocm_v1",
        task_class=task_class,
        created_at_unix=created if created is not None else 0,
    )


@pytest.fixture()
def scheduler(tmp_path, fixed_now):
    store = EventStore(tmp_path / "ledger.sqlite3", now=fixed_now)
    sched = InferenceAdmissionScheduler(
        store,
        config=AdmissionConfig(
            max_active_streams=3,
            max_active_heavy_ctx=1,
            protected_decode_streams=1,
            max_output_token_budget=4_000,
            aging_grace_seconds=0,
            aging_boost_per_minute=6.0,  # 0.1 priority per second for tests
        ),
        now=fixed_now,
        repo_sha="abc1234abcd",
    )
    yield sched
    store.close()


def test_class_bins_initial_values_only():
    bins = ClassBins()
    assert classify_context(1_000, bins) == "LIGHT_ITER"
    assert classify_context(8_000, bins) == "LIGHT_ITER"
    assert classify_context(8_001, bins) == "STANDARD"
    assert classify_context(32_000, bins) == "STANDARD"
    assert classify_context(32_001, bins) == "HEAVY_CTX"
    assert classify_context(128_000, bins) == "HEAVY_CTX"
    assert is_extreme_context(128_001, bins)
    assert not is_extreme_context(128_000, bins)


def test_bins_must_increase():
    from pydantic import ValidationError

    with pytest.raises(ValidationError):
        ClassBins(light_max=40_000, standard_max=32_000)


def test_admits_and_queues_on_capacity(scheduler):
    assert scheduler.admit(make_request("r1")).outcome == "ADMITTED"
    assert scheduler.admit(make_request("r2")).outcome == "ADMITTED"
    assert scheduler.admit(make_request("r3")).outcome == "ADMITTED"
    d4 = scheduler.admit(make_request("r4"))
    assert d4.outcome == "QUEUED"
    assert "active_stream_cap" in d4.reason_codes
    assert d4.queue_position == 1


def test_duplicate_request_fails_closed(scheduler):
    scheduler.admit(make_request("r1"))
    with pytest.raises(ValueError):
        scheduler.admit(make_request("r1"))


def test_heavy_throttled_by_protected_decode_capacity(scheduler):
    scheduler.admit(make_request("s1"))
    scheduler.admit(make_request("s2"))
    # 2 of 3 slots used; heavy may not take the last protected slot.
    heavy = scheduler.admit(make_request("h1", task_class="HEAVY_CTX", context=40_000))
    assert heavy.outcome == "QUEUED"
    assert "protected_decode_reserved" in heavy.reason_codes
    tel = scheduler.telemetry()
    assert tel["waiting_by_class"]["HEAVY_CTX"] == 1
    assert tel["active_by_class"]["STANDARD"] == 2


def test_heavy_ctx_cap(scheduler):
    scheduler.admit(make_request("h0", task_class="HEAVY_CTX", context=40_000, max_output=500))
    scheduler.admit(make_request("s1", max_output=500))
    d = scheduler.admit(make_request("h2", task_class="HEAVY_CTX", context=40_000))
    assert d.outcome == "QUEUED"
    assert "heavy_ctx_cap" in d.reason_codes


def test_output_budget_backpressure(scheduler):
    assert scheduler.admit(make_request("a", max_output=2_000)).outcome == "ADMITTED"
    assert scheduler.admit(make_request("b", max_output=1_000)).outcome == "ADMITTED"
    d = scheduler.admit(make_request("c", max_output=2_000))
    assert d.outcome == "QUEUED"
    assert "output_budget_backpressure" in d.reason_codes


def test_queue_full_is_fail_closed_policy_rejection(tmp_path, fixed_now):
    store = EventStore(tmp_path / "q.sqlite3", now=fixed_now)
    sched = InferenceAdmissionScheduler(
        store,
        config=AdmissionConfig(max_active_streams=1, max_queue_depth=1,
                               aging_grace_seconds=0, aging_boost_per_minute=0.1),
        now=fixed_now, repo_sha="abc1234abcd",
    )
    sched.admit(make_request("active"))
    q = sched.admit(make_request("q1"))
    assert q.outcome == "QUEUED"
    rejected = sched.admit(make_request("q2"))
    assert rejected.outcome == "REJECTED_POLICY"
    assert "queue_full" in rejected.reason_codes
    store.close()


def test_kv_pressure_gate_queues(tmp_path, fixed_now):
    store = EventStore(tmp_path / "kv.sqlite3", now=fixed_now)

    def pressure(request):
        if request.task_class == "HEAVY_CTX":
            return KvPressureReport(available=True, source="estimated", context_tokens=40_000,
                                    estimated_bytes=9_000_000_000, capacity_bytes=8_000_000_000,
                                    ratio=1.125)
        return KvPressureReport(available=True, source="estimated", context_tokens=10_000,
                                estimated_bytes=1_000_000, capacity_bytes=8_000_000_000,
                                ratio=0.000125)

    sched = InferenceAdmissionScheduler(store, kv_pressure=pressure, now=fixed_now,
                                        repo_sha="abc1234abcd")
    d = sched.admit(make_request("big", task_class="HEAVY_CTX", context=40_000))
    assert d.outcome == "QUEUED"
    assert "kv_pressure" in d.reason_codes
    assert d.kv_source == "estimated"
    ok = sched.admit(make_request("small"))
    assert ok.outcome == "ADMITTED"
    store.close()


def test_heavy_prefill_throttle_resumes_with_hysteresis(tmp_path, fixed_now):
    """Breaker trips under degraded decode; heavy queues while lighter flows;
    heavy resumes only after sustained measured recovery (hysteresis)."""
    store = EventStore(tmp_path / "b.sqlite3", now=fixed_now)
    sched = InferenceAdmissionScheduler(
        store,
        config=AdmissionConfig(max_active_streams=3, max_active_heavy_ctx=1,
                               protected_decode_streams=0, max_output_token_budget=100_000,
                               aging_grace_seconds=0, aging_boost_per_minute=0.1),
        now=fixed_now, repo_sha="abc1234abcd",
    )
    sched.set_tpot_baseline(20.0)

    # Healthy phase.
    for i in range(3):
        sched.admit(make_request(f"a{i}", max_output=500))
    for i in range(3):
        sched.complete(f"a{i}", tpot_ms=20.0, wall_seconds=1.0)
        fixed_now.advance(1)
    assert sched.breaker.state == "CLOSED"

    # Degradation: 50ms vs 20ms baseline = 2.5x >= 2.0 trip ratio.
    for i in range(3):
        sched.admit(make_request(f"d{i}", max_output=500))
    for i in range(3):
        sched.complete(f"d{i}", tpot_ms=50.0, wall_seconds=1.0)
        fixed_now.advance(1)
    assert sched.breaker.state == "OPEN"

    # While OPEN: heavy queues, lighter class is still admitted (no starvation).
    heavy = sched.admit(make_request("h1", task_class="HEAVY_CTX", context=40_000))
    assert heavy.outcome == "QUEUED"
    assert "prefill_breaker_open" in heavy.reason_codes
    light = sched.admit(make_request("l1", task_class="LIGHT_ITER", context=2_000,
                                     max_output=500))
    assert light.outcome == "ADMITTED"

    # Measured recovery: sustained healthy TPOT across the recovery window.
    sched.complete("l1", tpot_ms=20.0, wall_seconds=1.0)  # healthy_since starts here (t=7)
    for i in range(6):
        fixed_now.advance(15)
        r = sched.admit(make_request(f"rec{i}", max_output=500))
        sched.complete(r.request_id, tpot_ms=20.0, wall_seconds=1.0)
    assert sched.breaker.state in ("HALF_OPEN", "CLOSED")

    # The queued heavy drains through the HALF_OPEN probe gate and reports
    # measured health, which closes the breaker.
    sched.complete("h1", tpot_ms=20.0, wall_seconds=1.0)
    assert sched.breaker.state == "CLOSED"

    probe = sched.admit(make_request("probe", task_class="HEAVY_CTX", context=40_000))
    assert probe.outcome == "ADMITTED"

    # Breaker trip/recovery decisions were recorded to the ledger.
    breaker_events = store.events_by_type("inference_prefill_breaker")
    assert any(e.payload["event"] == "tripped" for e in breaker_events)
    assert any(e.payload["event"] == "resumed" for e in breaker_events)
    store.close()


def test_no_starvation_aging_promotes_old_low_priority(tmp_path, fixed_now):
    """A long-waiting low-priority request must beat fresh high-priority ones."""
    store = EventStore(tmp_path / "n.sqlite3", now=fixed_now)
    sched = InferenceAdmissionScheduler(
        store,
        config=AdmissionConfig(max_active_streams=2, max_active_heavy_ctx=1,
                               protected_decode_streams=0, max_output_token_budget=100_000,
                               aging_grace_seconds=0, aging_boost_per_minute=6.0),
        now=fixed_now, repo_sha="abc1234abcd",
    )
    for i in range(2):
        sched.admit(make_request(f"act{i}", priority=9))
    low = sched.admit(make_request("low", priority=0))
    assert low.outcome == "QUEUED"
    fixed_now.advance(120)  # low has now accumulated +12.0 aging boost
    fresh = sched.admit(
        make_request("fresh", priority=9, created=int(fixed_now()))
    )  # fresh boost = 0
    assert fresh.outcome == "QUEUED"
    fixed_now.advance(1)
    sched.complete("act0", wall_seconds=1.0)  # frees a slot; drain promotes "low"
    sched.complete("act1", wall_seconds=1.0)  # frees another; drain promotes "fresh"
    decisions = store.events_by_type("inference_admission_decision")
    admitted_order = [
        e.payload["request_id"] for e in decisions if e.payload["outcome"] == "ADMITTED"
    ]
    assert "low" in admitted_order
    assert admitted_order.index("low") < admitted_order.index("fresh")
    store.close()


def test_cancel_frees_capacity_and_records(scheduler):
    assert scheduler.admit(make_request("c1")).outcome == "ADMITTED"
    cancelled = scheduler.cancel("c1", reason="test")
    assert cancelled is not None and cancelled.outcome == "CANCELLED"
    assert scheduler.telemetry()["active_streams"] == 0
    events = scheduler._store.events_by_type("inference_admission_decision")
    assert any(e.payload["outcome"] == "CANCELLED" for e in events)


def test_cancel_unknown_request_is_none(scheduler):
    assert scheduler.cancel("ghost") is None


def test_telemetry_is_distinct_inference_state(scheduler):
    scheduler.admit(make_request("t1"))
    tel = scheduler.telemetry()
    assert tel["active_streams"] == 1
    assert tel["breaker_state"] == "CLOSED"
    assert "observed_avg_tpot_ms" in tel
    assert "waiting_sessions" in tel
    assert tel["waiting_by_class"] == {"LIGHT_ITER": 0, "STANDARD": 0, "HEAVY_CTX": 0}
    # No agent-scheduler fields leak in.
    assert "status" not in tel and "lease" not in tel


def test_complete_releases_and_records_usage(scheduler):
    scheduler.admit(make_request("u1", identity="pfx-aaa"))
    usage = UsageReport(
        request_id="u1", input_tokens=10_000, cached_input_tokens=4_000,
        uncached_prefill_tokens=6_000, output_tokens=128, measured=True,
        source="mock",
    )
    record = scheduler.complete("u1", usage=usage, wall_seconds=2.0, tpot_ms=20.0)
    assert record is not None and record.completed_at_unix is not None
    releases = scheduler._store.events_by_type("inference_admission_release")
    assert releases and releases[-1].payload["cached_input_tokens"] == 4_000
    assert releases[-1].payload["usage_measured"] is True
