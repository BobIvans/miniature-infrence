"""Typed models for the OpenAI-compatible inference backend boundary."""
from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class BackendModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class BackendCapabilities(BackendModel):
    """Explicit capability declaration; hardware qualification is separate."""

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
    prefix_identity: str | None = None
    model: str = Field(min_length=1)
    messages: tuple[dict, ...] = Field(min_length=1)
    max_tokens: int = Field(default=512, ge=1)
    temperature: float = Field(default=0.2, ge=0, le=2)
    stream: bool = True
    include_usage: bool = True
    tools: tuple[dict, ...] = ()
    tool_choice: str | dict | None = None
    parallel_tool_calls: bool | None = None
    response_format: dict | None = None


class UsageReport(BackendModel):
    """Missing counters are None (UNAVAILABLE), never synthesized."""

    request_id: str
    input_tokens: int | None = None
    cached_input_tokens: int | None = None
    uncached_prefill_tokens: int | None = None
    output_tokens: int | None = None
    code_output_tokens: int | None = None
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
    """Normalized upstream event; tool-call deltas are preserved verbatim."""

    type: str
    delta: str | None = None
    request_id: str | None = None
    usage: UsageReport | None = None
    tool_calls: tuple[dict, ...] = ()
    role: str | None = None
    finish_reason: str | None = None
    error: str | None = None


class RuntimeIdentity(BackendModel):
    backend_id: str
    engine: str
    engine_commit: str | None = None
    container_digest: str | None = None
    rocm_version: str | None = None
    gpu_identity: str | None = None
    profile_id: str | None = None
