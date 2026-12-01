"""KV-cache accounting and calibration-probe interfaces (INF-086/INF-087).

Interfaces only at this stage: tier activation and hardware measurement
require INF-086 hardware work. UNAVAILABLE is reported rather than synthesizing
GPU data.
"""

from inference_factory.inference.kv.accounting import (
    KV_TIERS,
    KvEstimator,
    KvPressureReport,
    KvProfileParams,
    compare_with_runtime,
    kv_bytes_per_token,
    plan_kv_tier_activation,
)
from inference_factory.inference.kv.probes import (
    PROBE_CONTEXT_LENGTHS,
    HardwareKvProbe,
    MockKvProbe,
    ProbeResult,
    probe_matrix,
)

__all__ = [
    "KV_TIERS",
    "PROBE_CONTEXT_LENGTHS",
    "HardwareKvProbe",
    "KvEstimator",
    "KvPressureReport",
    "KvProfileParams",
    "MockKvProbe",
    "ProbeResult",
    "compare_with_runtime",
    "kv_bytes_per_token",
    "plan_kv_tier_activation",
    "probe_matrix",
]
