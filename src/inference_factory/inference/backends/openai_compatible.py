"""OpenAI-compatible HTTP backend adapter.

Uses httpx (optional [inference] extra) so the core control plane never
imports engine-specific packages. Cancellation is client-side stream abort;
usage comes from the engine's `usage` chunk when provided and is otherwise
marked UNAVAILABLE (measured=False).
"""

from __future__ import annotations

import itertools
import json
import threading
import time

from inference_factory.inference.backends.base import BackendError
from inference_factory.inference.backends.types import (
    BackendCapabilities,
    GenerateRequest,
    HealthReport,
    RuntimeIdentity,
    StreamEvent,
    UsageReport,
)

_COUNTER = itertools.count(1)


class OpenAICompatibleBackend:
    def __init__(
        self,
        *,
        base_url: str,
        model_id: str,
        capabilities: BackendCapabilities,
        identity: RuntimeIdentity | None = None,
        timeout_seconds: float = 120.0,
        api_key: str | None = None,
    ) -> None:
        try:
            import httpx  # noqa: PLC0415 — optional dependency boundary
        except ImportError as exc:  # pragma: no cover
            raise BackendError(
                "httpx is required for OpenAICompatibleBackend; "
                "install the [inference] extra (core control plane stays dependency-free)"
            ) from exc
        self._client = httpx.Client(
            base_url=base_url,
            timeout=timeout_seconds,
            headers={"Authorization": f"Bearer {api_key}"} if api_key else {},
        )
        self.model_id = model_id
        self._capabilities = capabilities
        self._identity = identity or RuntimeIdentity(
            backend_id=capabilities.backend_id, engine="openai-compatible-http"
        )
        self._cancel_flags: dict[str, threading.Event] = {}
        self._last_usage: dict[str, UsageReport] = {}

    def capabilities(self) -> BackendCapabilities:
        return self._capabilities

    def health(self) -> HealthReport:
        try:
            resp = self._client.get("/health")
            return HealthReport(
                ok=resp.status_code < 500, detail=f"status={resp.status_code}",
                checked_at_unix=int(time.time()),
            )
        except Exception as exc:  # noqa: BLE001 — health must never raise
            return HealthReport(ok=False, detail=str(exc), checked_at_unix=int(time.time()))

    def generate_stream(self, request: GenerateRequest):
        cancel_flag = threading.Event()
        self._cancel_flags[request.request_id] = cancel_flag
        payload = {
            "model": request.model,
            "messages": [dict(m) for m in request.messages],
            "max_tokens": request.max_tokens,
            "temperature": request.temperature,
            "stream": request.stream,
        }
        if request.stream and request.include_usage:
            payload["stream_options"] = {"include_usage": True}
        try:
            with self._client.stream(
                "POST", "/v1/chat/completions", json=payload
            ) as resp:
                if resp.status_code >= 400:
                    raise BackendError(f"backend returned {resp.status_code}")
                for line in resp.iter_lines():
                    if cancel_flag.is_set():
                        yield StreamEvent(type="error", request_id=request.request_id,
                                          error="cancelled")
                        return
                    if not line or not line.startswith("data: "):
                        continue
                    body = line[len("data: "):]
                    if body.strip() == "[DONE]":
                        break
                    chunk = json.loads(body)
                    choices = chunk.get("choices") or []
                    if choices:
                        delta = choices[0].get("delta") or {}
                        text = delta.get("content")
                        if text:
                            yield StreamEvent(type="delta", request_id=request.request_id,
                                              delta=text)
                    usage = chunk.get("usage")
                    if usage:
                        report = UsageReport(
                            request_id=request.request_id,
                            input_tokens=usage.get("prompt_tokens"),
                            cached_input_tokens=usage.get("prompt_tokens_details", {})
                            .get("cached_tokens"),
                            output_tokens=usage.get("completion_tokens"),
                            measured=True,
                            source="engine_usage_chunk",
                        )
                        if report.cached_input_tokens is not None and report.input_tokens:
                            report = report.model_copy(update={
                                "uncached_prefill_tokens":
                                    report.input_tokens - report.cached_input_tokens
                            })
                        self._last_usage[request.request_id] = report
                        yield StreamEvent(type="usage", request_id=request.request_id,
                                          usage=report)
            yield StreamEvent(type="done", request_id=request.request_id)
        finally:
            self._cancel_flags.pop(request.request_id, None)

    def cancel(self, request_id: str) -> bool:
        flag = self._cancel_flags.get(request_id)
        if flag is None:
            return False
        flag.set()
        return True

    def collect_usage(self, request_id: str) -> UsageReport | None:
        return self._last_usage.get(request_id)

    def runtime_identity(self) -> RuntimeIdentity:
        return self._identity

    def metrics_snapshot(self) -> dict:
        return {"requests_active": len(self._cancel_flags), "engine": "openai-compatible-http"}
