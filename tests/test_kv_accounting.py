"""KV accounting tests: estimator math, UNAVAILABLE without telemetry, probes."""

from __future__ import annotations

import pytest

from inference_factory.inference.kv.accounting import (
    KvEstimator,
    KvProfileParams,
    compare_with_runtime,
    kv_bytes_per_token,
    plan_kv_tier_activation,
)
from inference_factory.inference.kv.probes import (
    PROBE_CONTEXT_LENGTHS,
    HardwareKvProbe,
    MockKvProbe,
    probe_matrix,
)


def params():
    return KvProfileParams(layers=80, kv_heads=8, head_dim=128, dtype_bytes=2)


def test_bytes_per_token_arithmetic():
    assert kv_bytes_per_token(params()) == 2 * 80 * 8 * 128 * 2  # 327,680 B/token


def test_estimator_reports_estimated_source():
    est = KvEstimator(params())
    report = est.estimate(context_tokens=32_000, extra_output_tokens=1_280)
    assert report.available is True
    assert report.source == "estimated"
    assert report.estimated_bytes == est.bytes_per_token * 33_280


def test_runtime_comparison_without_telemetry_is_unavailable():
    est = KvEstimator(params())
    estimated = est.estimate(context_tokens=16_000)
    report = compare_with_runtime(estimated=estimated, runtime_metrics=None)
    assert report.available is False
    assert report.source == "unavailable"
    assert report.ratio is None


def test_runtime_comparison_uses_reported_values():
    est = KvEstimator(params())
    estimated = est.estimate(context_tokens=16_000)
    report = compare_with_runtime(
        estimated=estimated,
        runtime_metrics={"kv_cache_capacity_bytes": 1_000, "kv_cache_used_bytes": 950},
    )
    assert report.available is True
    assert report.source == "runtime"
    assert report.ratio == pytest.approx(0.95)


def test_runtime_metrics_without_kv_keys_fail_closed():
    est = KvEstimator(params())
    report = compare_with_runtime(estimated=est.estimate(context_tokens=16_000),
                                  runtime_metrics={"active_requests": 3})
    assert report.available is False
    assert report.source == "unavailable"


def test_hardware_probe_unavailable_without_backend():
    probe = HardwareKvProbe(metrics_provider=None)
    result = probe.probe(32_768)
    assert result.available is False
    assert result.measured_kv_bytes is None
    assert "no hardware telemetry" in result.notes


def test_hardware_probe_uses_runtime_metrics_when_present():
    probe = HardwareKvProbe(
        metrics_provider=lambda: {"kv_cache_used_bytes": 4_242})
    result = probe.probe(4_096)
    assert result.available is True
    assert result.source == "runtime"
    assert result.measured_kv_bytes == 4_242


def test_mock_probe_is_labeled_simulated():
    probe = MockKvProbe(params())
    result = probe.probe(16_384)
    assert result.available is True
    assert result.source == "simulated"
    assert "SIMULATED" in result.notes
    assert result.measured_kv_bytes == kv_bytes_per_token(params()) * 16_384


def test_probe_matrix_covers_calibration_contexts():
    probe = MockKvProbe(params())
    results = probe_matrix(probe)
    assert tuple(r.context_length for r in results) == PROBE_CONTEXT_LENGTHS
    assert all(r.available for r in results)


def test_tier_interface_present_but_not_activated():
    plan = plan_kv_tier_activation()
    assert plan["activated_any"] is False
    for tier in ("L1_HBM", "L2_HOST_DRAM_LMCACHE", "L3_NVME_CONDITIONAL"):
        assert plan["tiers"][tier]["activated"] is False


def test_tier_activation_claims_are_refused_fail_closed():
    with pytest.raises(ValueError):
        plan_kv_tier_activation(measured_evidence={"activate_L2_HOST_DRAM_LMCACHE": True})
