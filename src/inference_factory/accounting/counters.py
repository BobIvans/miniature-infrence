"""Exact benchmark-contract counters (BENCHMARK_CONTRACT §2).

The nine canonical counters, from EXACT backend usage only — tokens are never
estimated from characters. Any absent measurement stays UNAVAILABLE (None).
Committed output is ``output_tokens`` alone: cached input, prefill and
rejected speculative drafts are never generated output, and rejected drafts
never increase any committed metric.
"""

from __future__ import annotations

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel
from inference_factory.inference.backends.types import UsageReport

COUNTER_NAMES = (
    "input_tokens",
    "cached_input_tokens",
    "uncached_prefill_tokens",
    "output_tokens",
    "code_output_tokens",
    "reasoning_output_tokens",
    "draft_tokens",
    "accepted_draft_tokens",
    "rejected_draft_tokens",
)


class CounterSet(VersionedModel):
    """One request's counters. None = UNAVAILABLE (never synthesized)."""

    request_id: str
    input_tokens: int | None = Field(default=None, ge=0)
    cached_input_tokens: int | None = Field(default=None, ge=0)
    uncached_prefill_tokens: int | None = Field(default=None, ge=0)
    output_tokens: int | None = Field(default=None, ge=0)
    code_output_tokens: int | None = Field(default=None, ge=0)
    reasoning_output_tokens: int | None = Field(default=None, ge=0)
    draft_tokens: int | None = Field(default=None, ge=0)
    accepted_draft_tokens: int | None = Field(default=None, ge=0)
    rejected_draft_tokens: int | None = Field(default=None, ge=0)
    measured: bool = False
    source: str = "unavailable"

    @model_validator(mode="after")
    def _guards(self) -> "CounterSet":
        if self.output_tokens is not None and self.code_output_tokens is not None \
                and self.code_output_tokens > self.output_tokens:
            raise ValueError("code_output_tokens cannot exceed output_tokens")
        if self.output_tokens is not None and self.reasoning_output_tokens is not None \
                and self.reasoning_output_tokens > self.output_tokens:
            raise ValueError("reasoning_output_tokens cannot exceed output_tokens")
        if self.draft_tokens is not None and self.accepted_draft_tokens is not None \
                and self.accepted_draft_tokens > self.draft_tokens:
            raise ValueError("accepted drafts cannot exceed drafted tokens")
        if self.draft_tokens is not None and self.rejected_draft_tokens is not None \
                and self.rejected_draft_tokens > self.draft_tokens:
            raise ValueError("rejected drafts cannot exceed drafted tokens")
        return self

    def committed_output(self) -> int | None:
        """The ONLY committed-output number: output_tokens. Cached input,
        prefill and rejected drafts never enter this."""
        return self.output_tokens

    def as_labelled(self) -> dict:
        """Machine-readable dict with the MEASURED/SIMULATED distinction."""
        return {
            "request_id": self.request_id,
            "counters": {name: getattr(self, name) for name in COUNTER_NAMES},
            "measured": self.measured,
            "label": "MEASURED" if self.measured else "SIMULATED",
            "source": self.source,
        }


def from_usage(usage: UsageReport) -> CounterSet:
    """Exact mapping from a backend UsageReport. No estimation happens here."""
    return CounterSet(
        request_id=usage.request_id,
        input_tokens=usage.input_tokens,
        cached_input_tokens=usage.cached_input_tokens,
        uncached_prefill_tokens=usage.uncached_prefill_tokens,
        output_tokens=usage.output_tokens,
        code_output_tokens=usage.code_output_tokens,
        reasoning_output_tokens=usage.reasoning_output_tokens,
        draft_tokens=usage.draft_tokens,
        accepted_draft_tokens=usage.accepted_draft_tokens,
        rejected_draft_tokens=usage.rejected_draft_tokens,
        measured=usage.measured,
        source=usage.source,
    )


def unavailable(request_id: str, *, reason: str = "no exact backend usage") -> CounterSet:
    return CounterSet(request_id=request_id, measured=False, source="unavailable")


def merge_totals(counters: list[CounterSet]) -> dict[str, int | None]:
    """Sum each counter across requests; UNAVAILABLE if every source is None.

    Cached input, prefill and rejected drafts are summed into their OWN
    buckets — they are never folded into output_tokens.
    """
    totals: dict[str, int | None] = {name: 0 for name in COUNTER_NAMES}
    for name in COUNTER_NAMES:
        values = [getattr(c, name) for c in counters]
        totals[name] = sum(v for v in values if v is not None) \
            if any(v is not None for v in values) else None
    return totals


def output_tps(counters: list[CounterSet], wall_seconds: float) -> float | None:
    """output_tps = committed output_tokens / wall_clock_seconds (§2)."""
    totals = merge_totals(counters)
    output = totals["output_tokens"]
    if output is None or wall_seconds <= 0:
        return None
    return output / wall_seconds


def total_tps(counters: list[CounterSet], wall_seconds: float) -> float | None:
    """total_tps = (input_tokens + output_tokens) / wall_clock_seconds (§2).

    Reported SEPARATELY from output_tps and never as a substitute for it.
    """
    totals = merge_totals(counters)
    output, inputs = totals["output_tokens"], totals["input_tokens"]
    if output is None or inputs is None or wall_seconds <= 0:
        return None
    return (inputs + output) / wall_seconds


def cache_read_tps(counters: list[CounterSet], wall_seconds: float) -> float | None:
    totals = merge_totals(counters)
    cached = totals["cached_input_tokens"]
    if cached is None or wall_seconds <= 0:
        return None
    return cached / wall_seconds


def uncached_prefill_tps(counters: list[CounterSet], prefill_seconds: float) -> float | None:
    totals = merge_totals(counters)
    prefill = totals["uncached_prefill_tokens"]
    if prefill is None or prefill_seconds <= 0:
        return None
    return prefill / prefill_seconds


def committed_hourly_output(counters: list[CounterSet], wall_seconds: float) -> float | None:
    """committed_hourly_output = output_tps x 3600 (§2)."""
    tps = output_tps(counters, wall_seconds)
    return None if tps is None else tps * 3600.0
