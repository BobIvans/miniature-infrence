"""KV calibration probe interfaces for the context-length matrix.

Probes measure actual KV bytes/blocks for the exact checkpoint at
4K/16K/32K/64K/128K contexts (Task 002 §1: do not assume KV scales as a
fixed multiple). Without hardware, every probe reports UNAVAILABLE —
never a synthesized measurement. The mock probe exists for deterministic
tests and labels its output simulated.
"""

from __future__ import annotations

from typing import Protocol

from pydantic import Field

from inference_factory.contracts.base import VersionedModel
from inference_factory.inference.kv.accounting import KvEstimator, KvProfileParams

PROBE_CONTEXT_LENGTHS = (4_096, 16_384, 32_768, 65_536, 131_072)

_RUNTIME_KV_USED_KEY = "kv_cache_used_bytes"


class ProbeResult(VersionedModel):
    context_length: int = Field(ge=1)
    available: bool = False
    measured_kv_bytes: int | None = None
    source: str = Field(default="unavailable", description="runtime | simulated | unavailable")
    notes: str = ""


class KvCalibrationProbe(Protocol):
    def probe(self, context_length: int) -> ProbeResult: ...


class HardwareKvProbe:
    """Probe backed by runtime telemetry; UNAVAILABLE without hardware.

    ``metrics_provider()`` must return the serving engine's metrics dict (e.g.
    ``Backend.metrics_snapshot()``). Any missing key yields UNAVAILABLE.
    """

    def __init__(self, metrics_provider=None) -> None:
        self._metrics_provider = metrics_provider

    def probe(self, context_length: int) -> ProbeResult:
        if self._metrics_provider is None:
            return ProbeResult(
                context_length=context_length,
                available=False,
                source="unavailable",
                notes="no hardware telemetry source; KV measurement requires the GPU service",
            )
        try:
            metrics = self._metrics_provider() or {}
        except Exception as exc:  # noqa: BLE001 — probe must not crash callers
            return ProbeResult(
                context_length=context_length,
                available=False,
                source="unavailable",
                notes=f"telemetry provider failed: {exc}",
            )
        used = metrics.get(_RUNTIME_KV_USED_KEY)
        if not isinstance(used, (int, float)):
            return ProbeResult(
                context_length=context_length,
                available=False,
                source="unavailable",
                notes="runtime metrics without KV usage key",
            )
        return ProbeResult(
            context_length=context_length,
            available=True,
            measured_kv_bytes=int(used),
            source="runtime",
            notes="runtime-reported KV usage",
        )


class MockKvProbe:
    """Deterministic arithmetic probe for tests — clearly SIMULATED."""

    def __init__(self, params: KvProfileParams, *, concurrent_streams: int = 1) -> None:
        self._estimator = KvEstimator(params)
        self._streams = max(1, concurrent_streams)

    def probe(self, context_length: int) -> ProbeResult:
        report = self._estimator.estimate(
            context_tokens=context_length, concurrent_streams=self._streams
        )
        return ProbeResult(
            context_length=context_length,
            available=True,
            measured_kv_bytes=report.estimated_bytes,
            source="simulated",
            notes="SIMULATED arithmetic estimate — not MI300X evidence",
        )


def probe_matrix(prober: KvCalibrationProbe) -> tuple[ProbeResult, ...]:
    """Run the full 4K→128K calibration matrix in canonical order."""
    return tuple(prober.probe(length) for length in PROBE_CONTEXT_LENGTHS)
