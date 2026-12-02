"""OpenAI-compatible HTTP backend adapter.

Preserves content deltas, streamed tool-call deltas and finish reasons. This is
required for agent runtimes such as Hermes; stripping tool_calls would turn a
coding agent into a text-only chat client.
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
                ok=200 <= resp.status_code < 300,
                detail=f"status={resp.status_code}",
                checked_at_unix=int(time.time()),
            )
        except Exception as exc:  # noqa: BLE001 — health must never raise
            return HealthReport(ok=False, detail=str(exc), checked_at_unix=int(time.time()))

    def generate_stream(self, request: GenerateRequest):
        cancel_flag = threading.Event()
        self._cancel_flags[request.request_id] = cancel_flag
        self._last_usage.pop(request.request_id, None)
        payload = {
            "model": request.model,
            "messages": [dict(m) for m in request.messages],
            "max_tokens": request.max_tokens,
            "temperature": request.temperature,
            "stream": True,
        }
        if request.tools:
            payload["tools"] = [dict(t) for t in request.tools]
        if request.tool_choice is not None:
            payload["tool_choice"] = request.tool_choice
        if request.parallel_tool_calls is not None:
            payload["parallel_tool_calls"] = request.parallel_tool_calls
        if request.response_format is not None:
            payload["response_format"] = request.response_format
        if request.include_usage:
            payload["stream_options"] = {"include_usage": True}
        try:
            with self._client.stream(
                "POST", "/v1/chat/completions", json=payload
            ) as resp:
                if resp.status_code >= 400:
                    raise BackendError(f"backend returned {resp.status_code}")
                for line in resp.iter_lines():
                    if cancel_flag.is_set():
                        yield StreamEvent(
                            type="error", request_id=request.request_id, error="cancelled"
                        )
                        return
                    if not line or not line.startswith("data: "):
                        continue
                    body = line[len("data: "):]
                    if body.strip() == "[DONE]":
                        break
                    try:
                        chunk = json.loads(body)
                    except json.JSONDecodeError as exc:
                        raise BackendError("upstream returned malformed SSE JSON") from exc
                    choices = chunk.get("choices") or []
                    if choices:
                        choice = choices[0]
                        delta = choice.get("delta") or {}
                        if delta.get("role"):
                            yield StreamEvent(
                                type="role", request_id=request.request_id,
                                role=str(delta["role"]),
                            )
                        text = delta.get("content")
                        if isinstance(text, str) and text:
                            yield StreamEvent(
                                type="delta", request_id=request.request_id, delta=text
                            )
                        tool_calls = delta.get("tool_calls") or []
                        if tool_calls:
                            # Preserve index/id/function-argument fragments exactly.
                            yield StreamEvent(
                                type="tool_call_delta",
                                request_id=request.request_id,
                                tool_calls=tuple(dict(call) for call in tool_calls),
                            )
                        legacy_call = delta.get("function_call")
                        if legacy_call:
                            yield StreamEvent(
                                type="tool_call_delta",
                                request_id=request.request_id,
                                tool_calls=({"index": 0, "type": "function",
                                             "function": dict(legacy_call)},),
                            )
                        if choice.get("finish_reason") is not None:
                            yield StreamEvent(
                                type="finish",
                                request_id=request.request_id,
                                finish_reason=str(choice["finish_reason"]),
                            )
                    usage = chunk.get("usage")
                    if usage:
                        prompt_details = usage.get("prompt_tokens_details") or {}
                        report = UsageReport(
                            request_id=request.request_id,
                            input_tokens=usage.get("prompt_tokens"),
                            cached_input_tokens=prompt_details.get("cached_tokens"),
                            output_tokens=usage.get("completion_tokens"),
                            measured=(
                                usage.get("prompt_tokens") is not None
                                and usage.get("completion_tokens") is not None
                            ),
                            source="engine_usage_chunk",
                        )
                        if report.cached_input_tokens is not None and report.input_tokens is not None:
                            report = report.model_copy(update={
                                "uncached_prefill_tokens": max(
                                    0, report.input_tokens - report.cached_input_tokens
                                )
                            })
                        self._last_usage[request.request_id] = report
                        yield StreamEvent(
                            type="usage", request_id=request.request_id, usage=report
                        )
            yield StreamEvent(type="done", request_id=request.request_id)
        except Exception as exc:
            if isinstance(exc, BackendError):
                raise
            raise BackendError(f"upstream generation failed: {exc}") from exc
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

    def close(self) -> None:
        """Close the underlying HTTP client and release sockets."""
        self._client.close()

    def metrics_snapshot(self) -> dict:
        return {"requests_active": len(self._cancel_flags), "engine": "openai-compatible-http"}
