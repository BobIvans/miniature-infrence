"""Tests for MI300X live benchmark safety gates and exact metrics."""
from __future__ import annotations

import pytest

from inference_factory.accounting.counters import CounterSet
from inference_factory.benchmarking.mi300x_live import (
    GpuEvidence,
    LiveBenchmarkConfig,
    LiveBenchmarkError,
    TARGET_OUTPUT_TPS,
    build_preflight_receipt,
    summarize_trial,
    validate_gpu_evidence,
)


def _config(**overrides):
    values = dict(
        endpoint_url="http://127.0.0.1:8000",
        model_id="test/model",
        profile_id="test-profile",
        model_revision="a" * 40,
        tokenizer_sha256="b" * 64,
        engine="vllm",
        engine_commit="c" * 40,
        container_digest="sha256:" + "d" * 64,
        rocm_version="7.2.0",
        approval_ref="operator-approval-2026-12-02-01",
        gpu_price_evidence_ref="provider quote snapshot 2026-12-02",
        gpu_hourly_rate_usd=2.39,
        max_cost_usd=2.0,
        max_runtime_seconds=3600,
        concurrency_levels=(1, 2, 4, 8),
        repetitions=3,
        trial_seconds=30,
        soak_seconds=1800,
        warmup_requests=2,
        max_output_tokens=512,
        request_timeout_seconds=90,
    )
    values.update(overrides)
    return LiveBenchmarkConfig(**values)


def _gpu(**overrides):
    values = dict(
        captured_at_utc="2026-12-02T18:00:00+00:00",
        gpu_count=1,
        product_name="AMD Instinct MI300X",
        architecture="gfx942",
        device_uuid="GPU-12345678",
        vram_type="HBM3",
        vram_size_mb=196608,
        rocm_driver="test-driver",
        amd_smi_api_sha256="e" * 64,
    )
    values.update(overrides)
    return GpuEvidence(**values)


def test_preflight_is_local_only_and_never_claims_gpu_evidence():
    receipt = build_preflight_receipt(_config())
    assert receipt["status"] == "PREFLIGHT_ONLY"
    assert receipt["label"] == "NOT_GPU_EVIDENCE"
    assert receipt["execution_started"] is False
    assert receipt["cloud_instance_created"] is False
    assert receipt["model_downloaded"] is False
    assert receipt["required_output_tps"] == pytest.approx(TARGET_OUTPUT_TPS)


def test_live_preflight_rejects_non_loopback_endpoint():
    with pytest.raises(LiveBenchmarkError, match="loopback"):
        _config(endpoint_url="https://api.example.com/v1").validate(
            require_approval=True
        )


def test_live_preflight_requires_explicit_owner_approval():
    with pytest.raises(LiveBenchmarkError, match="approval_ref"):
        _config(approval_ref="").validate(require_approval=True)


def test_live_preflight_rejects_budget_below_planned_workload():
    with pytest.raises(LiveBenchmarkError, match="time/cost envelope"):
        _config(max_cost_usd=0.01).validate(require_approval=True)


def test_gpu_attestation_accepts_only_one_mi300x_gfx942():
    validate_gpu_evidence(_gpu())
    with pytest.raises(LiveBenchmarkError, match="exactly one"):
        validate_gpu_evidence(_gpu(gpu_count=2))
    with pytest.raises(LiveBenchmarkError, match="MI300X"):
        validate_gpu_evidence(_gpu(product_name="AMD Instinct MI325X"))
    with pytest.raises(LiveBenchmarkError, match="gfx942"):
        validate_gpu_evidence(_gpu(architecture="gfx950"))


def test_usage_summary_keeps_output_separate_from_input_and_cache():
    result = summarize_trial(
        counters=[
            CounterSet(
                request_id="r1",
                input_tokens=1000,
                cached_input_tokens=300,
                uncached_prefill_tokens=700,
                output_tokens=500,
                measured=True,
                source="engine_usage_chunk",
            ),
            CounterSet(
                request_id="r2",
                input_tokens=800,
                cached_input_tokens=200,
                uncached_prefill_tokens=600,
                output_tokens=500,
                measured=True,
                source="engine_usage_chunk",
            ),
        ],
        wall_seconds=2.0,
        ttft_seconds=[0.1, 0.2],
        latency_seconds=[1.0, 1.5],
    )
    assert result["counters"]["output_tokens"] == 1000
    assert result["counters"]["input_tokens"] == 1800
    assert result["counters"]["cached_input_tokens"] == 500
    assert result["output_tps"] == pytest.approx(500.0)
    assert result["total_tps"] == pytest.approx(1400.0)
    assert result["code_output_tps"] is None
