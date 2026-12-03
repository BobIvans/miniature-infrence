"""KV-cache accounting interfaces (INF-086/INF-087 support, Task 002 §5).

KV cache is treated as a measured hierarchy, not a single HBM switch. This
module provides:
- a configuration-driven bytes-per-token estimator (arithmetic, clearly
  labeled estimated — never a synthesized measurement),
- a pressure-report model that is UNAVAILABLE when neither runtime telemetry
  nor an explicit capacity budget exists,
- a runtime comparison that only produces numbers when the backend actually
  reports them,
- a multi-tier (HBM / host-DRAM-LMCache / conditional-NVMe) DECISION INTERFACE
  that is present but NOT activated: activation requires measured evidence and
  belongs to INF-086 hardware work. NVMe is only a later conditional tier.

No GPU data is ever synthesized here.
"""

from __future__ import annotations

from pydantic import Field

from inference_factory.contracts.base import VersionedModel

KV_TIERS = ("L1_HBM", "L2_HOST_DRAM_LMCACHE", "L3_NVME_CONDITIONAL")


class KvProfileParams(VersionedModel):
    """Architecture parameters sufficient for exact KV arithmetic."""

    layers: int = Field(ge=1)
    kv_heads: int = Field(ge=1)
    head_dim: int = Field(ge=1)
    dtype_bytes: int = Field(default=2, ge=1)
    concurrent_streams: int = Field(default=1, ge=1)


def kv_bytes_per_token(params: KvProfileParams) -> int:
    """2 (K and V) x layers x kv_heads x head_dim x dtype_bytes."""
    return 2 * params.layers * params.kv_heads * params.head_dim * params.dtype_bytes


class KvPressureReport(VersionedModel):
    """KV pressure for one admission decision.

    ``available=False`` means UNAVAILABLE: no number is invented.
    """

    available: bool = False
    source: str = Field(default="unavailable", description="estimated | runtime | unavailable")
    context_tokens: int = Field(default=0, ge=0)
    estimated_bytes: int | None = None
    capacity_bytes: int | None = None
    ratio: float | None = None
    notes: str = ""


class KvEstimator:
    """Deterministic arithmetic estimator (source=estimated, never runtime)."""

    def __init__(self, params: KvProfileParams) -> None:
        self.params = params
        self._bytes_per_token = kv_bytes_per_token(params)

    @property
    def bytes_per_token(self) -> int:
        return self._bytes_per_token

    def estimate(
        self,
        *,
        context_tokens: int,
        extra_output_tokens: int = 0,
        concurrent_streams: int = 1,
    ) -> KvPressureReport:
        total_tokens = max(0, context_tokens + max(0, extra_output_tokens))
        streams = max(1, concurrent_streams)
        return KvPressureReport(
            available=True,
            source="estimated",
            context_tokens=total_tokens,
            estimated_bytes=self._bytes_per_token * total_tokens * streams,
            notes="arithmetic estimate from profile parameters; not a measurement",
        )


_RUNTIME_CAPACITY_KEY = "kv_cache_capacity_bytes"
_RUNTIME_USED_KEY = "kv_cache_used_bytes"


def compare_with_runtime(
    *,
    estimated: KvPressureReport,
    runtime_metrics: dict | None,
) -> KvPressureReport:
    """Prefer runtime-reported KV telemetry when it exists.

    Without telemetry the report is UNAVAILABLE (available=False, source
    "unavailable") — the normal case in this CPU-only repository.
    """
    if not runtime_metrics:
        return KvPressureReport(
            available=False,
            source="unavailable",
            context_tokens=estimated.context_tokens,
            notes="no runtime KV telemetry; comparing requires the serving engine",
        )
    capacity = runtime_metrics.get(_RUNTIME_CAPACITY_KEY)
    used = runtime_metrics.get(_RUNTIME_USED_KEY)
    if not isinstance(capacity, (int, float)) or not isinstance(used, (int, float)):
        return KvPressureReport(
            available=False,
            source="unavailable",
            context_tokens=estimated.context_tokens,
            notes="runtime metrics present but without KV capacity/used keys",
        )
    capacity_f = float(capacity)
    used_f = float(used)
    ratio = (used_f / capacity_f) if capacity_f > 0 else None
    return KvPressureReport(
        available=True,
        source="runtime",
        context_tokens=estimated.context_tokens,
        estimated_bytes=estimated.estimated_bytes,
        capacity_bytes=int(capacity_f),
        ratio=ratio,
        notes="runtime-reported KV telemetry",
    )


def plan_kv_tier_activation(*, measured_evidence: dict | None = None) -> dict:
    """Multi-tier decision interface — present but NOT activated (INF-086).

    Returns a plan in which every tier is inactive. Host-DRAM/LMCache (L2) and
    NVMe (L3, conditional) activation requires measured evidence that the
    preceding tier is the demonstrated limiter (Task 002 §5) and is out of
    scope for this codebase; passing ``measured_evidence`` that claims an
    active tier is refused fail-closed.
    """
    plan = {
        "tiers": {
            "L1_HBM": {"activated": False, "reason": "default single-tier HBM residency"},
            "L2_HOST_DRAM_LMCACHE": {
                "activated": False,
                "reason": "decision interface only; activation is INF-086 hardware work",
            },
            "L3_NVME_CONDITIONAL": {
                "activated": False,
                "reason": "conditional later tier only; not activated",
            },
        },
        "activated_any": False,
    }
    if measured_evidence:
        claims = {
            k for k, v in (measured_evidence or {}).items()
            if k.startswith("activate_") and v
        }
        if claims:
            raise ValueError(
                "KV tier activation cannot be decided from this codebase "
                f"(claimed: {sorted(claims)}); requires INF-086 measured evidence"
            )
        plan["considered_evidence_keys"] = sorted(measured_evidence.keys())
    return plan
