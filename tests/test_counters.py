"""Exact benchmark-contract counter tests (BENCHMARK_CONTRACT §2)."""

from __future__ import annotations

import pytest

from inference_factory.accounting.counters import (
    COUNTER_NAMES,
    CounterSet,
    cache_read_tps,
    committed_hourly_output,
    from_usage,
    merge_totals,
    output_tps,
    total_tps,
    unavailable,
    uncached_prefill_tps,
)
from inference_factory.inference.backends.types import UsageReport

EXPECTED = (
    "input_tokens", "cached_input_tokens", "uncached_prefill_tokens",
    "output_tokens", "code_output_tokens", "reasoning_output_tokens",
    "draft_tokens", "accepted_draft_tokens", "rejected_draft_tokens",
)


def test_exact_contract_counter_names():
    assert COUNTER_NAMES == EXPECTED


def test_from_usage_maps_exact_values():
    usage = UsageReport(
        request_id="rq-1", input_tokens=10_000, cached_input_tokens=4_000,
        uncached_prefill_tokens=6_000, output_tokens=512,
        code_output_tokens=300, reasoning_output_tokens=212,
        draft_tokens=256, accepted_draft_tokens=192, rejected_draft_tokens=64,
        measured=True, source="vllm-openai",
    )
    counters = from_usage(usage)
    for name in EXPECTED:
        assert getattr(counters, name) == getattr(usage, name)
    assert counters.measured is True
    assert counters.committed_output() == 512


def test_missing_usage_is_unavailable_never_estimated():
    counters = unavailable("rq-2")
    assert all(getattr(counters, name) is None for name in EXPECTED)
    assert counters.measured is False
    assert counters.committed_output() is None


def test_cached_and_rejected_never_count_as_committed_output():
    counters = CounterSet(
        request_id="rq-3", input_tokens=10_000, cached_input_tokens=8_000,
        uncached_prefill_tokens=2_000, output_tokens=100,
        draft_tokens=50, accepted_draft_tokens=30, rejected_draft_tokens=20,
    )
    # Committed output is output_tokens alone.
    assert counters.committed_output() == 100
    totals = merge_totals([counters])
    assert totals["cached_input_tokens"] == 8_000      # own bucket only
    assert totals["rejected_draft_tokens"] == 20       # own bucket only
    assert totals["output_tokens"] == 100              # untouched by cache/drafts


def test_subcounter_guards_fail_closed():
    with pytest.raises(ValueError):
        CounterSet(request_id="x", output_tokens=10, code_output_tokens=11)
    with pytest.raises(ValueError):
        CounterSet(request_id="x", output_tokens=10, reasoning_output_tokens=12)
    with pytest.raises(ValueError):
        CounterSet(request_id="x", draft_tokens=10, accepted_draft_tokens=11)


def test_rate_formulas_report_output_and_total_separately():
    counters = [CounterSet(request_id=f"r{i}", input_tokens=1_000, output_tokens=100)
                for i in range(8)]
    out = output_tps(counters, wall_seconds=10.0)
    tot = total_tps(counters, wall_seconds=10.0)
    assert out == pytest.approx(80.0)                    # 800 output / 10s
    assert tot == pytest.approx(880.0)                   # (8000+800) / 10s
    assert out != tot
    assert committed_hourly_output(counters, 10.0) == pytest.approx(80 * 3600)


def test_cache_and_prefill_rates():
    counters = [CounterSet(request_id="r", cached_input_tokens=2_000,
                           uncached_prefill_tokens=500)]
    assert cache_read_tps(counters, 10.0) == pytest.approx(200.0)
    assert uncached_prefill_tps(counters, 5.0) == pytest.approx(100.0)


def test_rates_with_unavailable_usage_are_none():
    counters = [unavailable("r")]
    assert output_tps(counters, 10.0) is None
    assert total_tps(counters, 10.0) is None
    assert committed_hourly_output(counters, 10.0) is None


def test_labelled_form_carries_measured_flag():
    measured = from_usage(UsageReport(request_id="a", output_tokens=5, measured=True))
    simulated = unavailable("b")
    assert measured.as_labelled()["label"] == "MEASURED"
    assert simulated.as_labelled()["label"] == "SIMULATED"
