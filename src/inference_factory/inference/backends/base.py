"""Backend protocol: the only boundary between the control plane and engines."""

from __future__ import annotations

from typing import Iterable, Protocol, runtime_checkable

from inference_factory.inference.backends.types import (
    BackendCapabilities,
    GenerateRequest,
    HealthReport,
    RuntimeIdentity,
    StreamEvent,
    UsageReport,
)


class BackendError(Exception):
    pass


@runtime_checkable
class Backend(Protocol):
    """Serving backend boundary.

    Implementations MUST:
    - declare capabilities explicitly (never infer from HTTP reachability),
    - report UNAVAILABLE rather than synthesize missing usage/metrics,
    - honor cancellation between stream events,
    - expose usage counters with benchmark-contract semantics.
    """

    def capabilities(self) -> BackendCapabilities: ...

    def health(self) -> HealthReport: ...

    def generate_stream(self, request: GenerateRequest) -> Iterable[StreamEvent]: ...

    def cancel(self, request_id: str) -> bool: ...

    def collect_usage(self, request_id: str) -> UsageReport | None: ...

    def runtime_identity(self) -> RuntimeIdentity: ...

    def metrics_snapshot(self) -> dict: ...
