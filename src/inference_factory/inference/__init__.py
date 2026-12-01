"""Inference plane: backend adapters, versioned engine profiles, KV interfaces.

The control plane never imports GPU-specific packages: inference is accessed
exclusively through the backend adapter protocol. ROCm/vLLM/SGLang/AITER
dependencies live outside this package (optional [inference] extra is only an
HTTP client).
"""

from inference_factory.inference.backends.base import Backend, BackendError
from inference_factory.inference.backends.types import (
    BackendCapabilities,
    GenerateRequest,
    HealthReport,
    StreamEvent,
    UsageReport,
)

__all__ = [
    "Backend",
    "BackendCapabilities",
    "BackendError",
    "GenerateRequest",
    "HealthReport",
    "StreamEvent",
    "UsageReport",
]
