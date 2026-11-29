"""Inference admission: the canonical single-GPU admission authority (INF-087).

Distinct from ``control_plane`` (agent task lifecycle): separate state, limits,
telemetry and event vocabulary. No model pools, no replicas, no second router.
"""

from inference_factory.inference.admission.affinity import (
    AffinityRecord,
    CacheMovementPlan,
    SessionAffinityTable,
)
from inference_factory.inference.admission.circuit_breaker import (
    BREAKER_STATES,
    BreakerObservation,
    BreakerThresholds,
    PrefillCircuitBreaker,
)
from inference_factory.inference.admission.scheduler import (
    INF_ADMISSION_OUTCOMES,
    INF_TASK_CLASSES,
    AdmissionConfig,
    AdmissionDecision,
    ClassBins,
    InferenceAdmissionScheduler,
    InferenceRequest,
    StreamRecord,
    classify_context,
    is_extreme_context,
)

__all__ = [
    "BREAKER_STATES",
    "INF_ADMISSION_OUTCOMES",
    "INF_TASK_CLASSES",
    "AffinityRecord",
    "AdmissionConfig",
    "AdmissionDecision",
    "BreakerObservation",
    "BreakerThresholds",
    "CacheMovementPlan",
    "ClassBins",
    "InferenceAdmissionScheduler",
    "InferenceRequest",
    "PrefillCircuitBreaker",
    "SessionAffinityTable",
    "StreamRecord",
    "classify_context",
    "is_extreme_context",
]
