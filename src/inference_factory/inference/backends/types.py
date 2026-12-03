"""Typed models for the backend boundary."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class BackendModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class BackendCapabilities(BackendModel):
    """Explicit capability declaration.

    A backend must never claim support merely because it can accept an HTTP
    request: every capability is declared, and hardware qualification is a
    separate, evidence-backed status (see inference/profiles).
    """

    backend_id: str
    model_id: str
    model_revision: str | None = None
    quantization: str
    device_arch: str | None = None
    max_context_tokens: int | None = None
    speculative_decoding: bool = False
    prefix_caching: bool = False
    cancellation: bool = False
    streaming: bool = True
    reasoning_channel: bool = False
    available_metrics: tuple[str, ...] = ()


class GenerateRequest(BackendModel):
    request_id: str = Field(min_length=1)
    session_id: str = Field(min_length=1)
    task_id: str | None = None
    attempt_id: str | None = None
    task_class: str = "STANDARD"
    priority: int = Field(default=5, ge=0, le=9)
    deadline_unix: int | None = None
    prefix_identity: str | None = Field(
        default=None,
        description="Cache identity from profile+prompt ver+tool schema ver+repo SHA+hashes",
    )
    model: str = Field(min_length=1)
    messages: tuple[dict, ...] = Field(min_length=1)
    max_tokens: int = Field(default=512, ge=1)
    temperature: float = Field(default=0.2, ge=0, le=2)
    stream: bool = True
    include_usage: bool = True


class UsageReport(BackendModel):
    """Exact usage counters (BENCHMARK_CONTRACT §2 semantics).

    Cached prompt tokens are never generated output. Absent measurements are
    None (UNAVAILABLE), never synthesized.
    """

    request_id: str
    input_tokens: int | None = None
    cached_input_tokens: int | None = None
    uncached_prefill_tokens: int | None = None
    output_tokens: int | None = None
    code_output_tokens: int | None = Field(
        default=None,
        description="committed output classified as code; None = UNAVAILABLE",
    )
    reasoning_output_tokens: int | None = None
    draft_tokens: int | None = None
    accepted_draft_tokens: int | None = None
    rejected_draft_tokens: int | None = None
    measured: bool = False
    source: str = "unknown"


class HealthReport(BackendModel):
    ok: bool
    detail: str = ""
    checked_at_unix: int = 0


class StreamEvent(BackendModel):
    """One streaming event from a generation.

    type: delta | usage | done | error | integrity
    """

    type: str
    delta: str | None = None
    request_id: str | None = None
    usage: UsageReport | None = None
    error: str | None = None


class RuntimeIdentity(BackendModel):
    """Immutable identity of the serving stack for evidence receipts."""

    backend_id: str
    engine: str
    engine_commit: str | None = None
    container_digest: str | None = None
    rocm_version: str | None = None
    gpu_identity: str | None = None
    profile_id: str | None = None
