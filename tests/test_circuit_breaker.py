"""Circuit breaker unit tests: trip signals, hysteresis, anti-oscillation."""

from __future__ import annotations

from inference_factory.inference.admission.circuit_breaker import (
    BreakerObservation,
    BreakerThresholds,
    PrefillCircuitBreaker,
)


def obs(ts, *, tpot=None, base=20.0, age=None, kv=None, goodput=None):
    return BreakerObservation(
        ts_unix=ts, tpot_ms_observed=tpot, tpot_ms_baseline=base,
        oldest_queue_age_seconds=age, kv_pressure_ratio=kv,
        committed_goodput_ratio=goodput,
    )


def test_trips_on_each_signal():
    cases = [
        obs(1, tpot=40.0),            # 2x baseline -> tpot_degradation
        obs(1, age=200.0),            # queue age growth
        obs(1, kv=0.99),              # kv pressure
        obs(1, goodput=0.3),          # goodput drop
    ]
    for observation in cases:
        br = PrefillCircuitBreaker()
        assert br.state == "CLOSED"
        assert br.observe(observation) is not None
        assert br.state == "OPEN"
        assert br.blocking(2)


def test_healthy_observations_do_not_trip():
    br = PrefillCircuitBreaker()
    for ts in range(1, 10):
        assert br.observe(obs(ts, tpot=21.0, age=10.0, kv=0.5, goodput=0.9)) is None
    assert br.state == "CLOSED"
    assert not br.blocking(10)


def test_absent_measurements_never_trip():
    br = PrefillCircuitBreaker()
    assert br.observe(obs(1)) is None
    assert br.state == "CLOSED"


def test_resume_requires_sustained_recovery():
    th = BreakerThresholds(min_open_seconds=10, recovery_window_seconds=30)
    br = PrefillCircuitBreaker(th)
    assert br.observe(obs(0, tpot=40.0)) is not None
    assert br.state == "OPEN"
    # Healthy but not yet past min_open.
    br.observe(obs(5, tpot=20.0))
    assert br.state == "OPEN"
    # Healthy sustained past both windows.
    br.observe(obs(12, tpot=20.0))
    br.observe(obs(43, tpot=20.0))
    assert br.state == "HALF_OPEN"


def test_unhealthy_observation_while_open_extends_open():
    th = BreakerThresholds(min_open_seconds=10, recovery_window_seconds=30)
    br = PrefillCircuitBreaker(th)
    br.observe(obs(0, tpot=40.0))
    br.observe(obs(2, tpot=20.0))   # healthy_since = 2
    br.observe(obs(10, tpot=45.0))  # degraded again: recovery restarts
    br.observe(obs(45, tpot=20.0))  # healthy_since = 45
    assert br.state == "OPEN"
    br.observe(obs(75, tpot=20.0))  # 30s sustained healthy
    assert br.state == "HALF_OPEN"


def test_half_open_probe_resumes_on_healthy():
    th = BreakerThresholds(min_open_seconds=0, recovery_window_seconds=30)
    br = PrefillCircuitBreaker(th)
    br.observe(obs(0, tpot=40.0))
    br.observe(obs(31, tpot=20.0))  # healthy_since = 31
    assert br.state == "OPEN"
    br.observe(obs(61, tpot=20.0))  # 30s sustained healthy
    assert br.state == "HALF_OPEN"
    assert br.allow_probe(61)
    assert not br.allow_probe(61)  # single probe
    br.report_probe(62, healthy=True)
    assert br.state == "CLOSED"


def test_half_open_probe_failure_reopens():
    th = BreakerThresholds(min_open_seconds=0, recovery_window_seconds=30)
    br = PrefillCircuitBreaker(th)
    br.observe(obs(0, tpot=40.0))
    br.observe(obs(31, tpot=20.0))
    br.observe(obs(61, tpot=20.0))
    assert br.state == "HALF_OPEN"
    br.allow_probe(61)
    assert br.report_probe(62, healthy=False) == "probe_unhealthy"
    assert br.state == "OPEN"


def test_anti_oscillation_cooldown_requires_persistence():
    th = BreakerThresholds(min_open_seconds=0, recovery_window_seconds=10,
                           resume_cooldown_seconds=60)
    br = PrefillCircuitBreaker(th)
    br.observe(obs(0, tpot=40.0))       # trip
    br.observe(obs(11, tpot=20.0))
    br.observe(obs(21, tpot=20.0))      # sustained recovery
    assert br.state == "HALF_OPEN"
    br.allow_probe(21)
    br.report_probe(22, healthy=True)   # resume at 22
    assert br.state == "CLOSED"
    # Within cooldown: a single degraded observation is suppressed.
    assert br.observe(obs(30, tpot=50.0)) is None
    assert br.state == "CLOSED"
    # Persistence: the same signal observed again trips despite cooldown.
    assert br.observe(obs(31, tpot=50.0)) == "tpot_degradation"
    assert br.state == "OPEN"


def test_trip_and_recovery_are_recorded():
    records: list[dict] = []
    br = PrefillCircuitBreaker(recorder=records.append)
    br.observe(obs(1, tpot=40.0))
    br.observe(obs(2, tpot=20.0))
    assert any(r["event"] == "tripped" and r["reason"] == "tpot_degradation"
               for r in records)
    assert br.history[0]["event"] == "tripped"
