"""Loopback OpenAI-compatible gateway for external agent clients.

HTTP handler threads only enqueue/dequeue bytes. All Backend, admission and
SQLite/EventStore operations run in the calling worker thread via pump_once().
This preserves EventStore's single-thread SQLite connection contract.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import queue
import secrets
import threading
import time
import uuid
from typing import Callable
from dataclasses import dataclass, field
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

from inference_factory.contracts.budget import BudgetEnvelope
from inference_factory.inference.admission.scheduler import (
    InferenceAdmissionScheduler,
    InferenceRequest,
    classify_context,
)
from inference_factory.inference.backends.base import Backend, BackendError
from inference_factory.inference.backends.types import GenerateRequest, UsageReport
from inference_factory.ledger.store import EventStore

_END = object()


@dataclass
class _QueuedRequest:
    body: dict[str, Any]
    status: int = 200
    headers: dict[str, str] = field(default_factory=dict)
    headers_ready: threading.Event = field(default_factory=threading.Event)
    chunks: queue.Queue = field(default_factory=queue.Queue)
    headers_sent: bool = False

    def begin(self, status: int, headers: dict[str, str]) -> None:
        self.status = status
        self.headers = headers
        self.headers_sent = True
        self.headers_ready.set()

    def write(self, payload: bytes) -> None:
        self.chunks.put(payload)

    def json(self, status: int, payload: dict[str, Any]) -> None:
        raw = json.dumps(payload, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
        self.begin(status, {
            "Content-Type": "application/json",
            "Content-Length": str(len(raw)),
            "Cache-Control": "no-store",
            "Connection": "close",
        })
        self.write(raw)
        self.finish()

    def finish(self) -> None:
        self.chunks.put(_END)


class GatewayError(Exception):
    pass


class InferenceGateway:
    """Short-lived localhost gateway binding one task/session to one Backend.

    Hermes' terminal commands run inside an isolated Docker container with no
    network and no forwarded environment variables. Hermes model calls run on
    the host and connect to this temporary loopback endpoint. The worker's main
    thread pumps requests so its SQLite/EventStore connection is never used by
    an HTTP handler thread.
    """

    def __init__(
        self,
        *,
        backend: Backend,
        admission: InferenceAdmissionScheduler,
        store: EventStore,
        task_id: str,
        profile_id: str,
        host: str = "127.0.0.1",
        port: int = 0,
        api_token: str | None = None,
        queue_wait_seconds: float = 180.0,
        max_request_bytes: int = 8 * 1024 * 1024,
        task_budget: BudgetEnvelope | None = None,
        progress_callback: Callable[[], Any] | None = None,
        progress_interval_seconds: float = 20.0,
    ) -> None:
        if host not in ("127.0.0.1", "::1", "localhost"):
            raise ValueError("InferenceGateway must bind to loopback only")
        self.backend = backend
        self.admission = admission
        self.store = store
        self.task_id = task_id
        self.profile_id = profile_id
        self.host = host
        self.port = port
        self.api_token = api_token or secrets.token_urlsafe(32)
        self.queue_wait_seconds = queue_wait_seconds
        self.max_request_bytes = max_request_bytes
        self.task_budget = task_budget
        self.progress_callback = progress_callback
        self.progress_interval_seconds = max(0.0, progress_interval_seconds)
        self._task_model_calls = 0
        self._condition = threading.Condition(threading.RLock())
        self._requests: queue.Queue[_QueuedRequest] = queue.Queue()
        self._server: ThreadingHTTPServer | None = None
        self._thread: threading.Thread | None = None
        self._task_input_tokens = 0
        self._task_output_tokens = 0
        self._task_usage_unknown = False
        self._closed = False

    @property
    def base_url(self) -> str:
        if self._server is None:
            raise GatewayError("gateway has not been started")
        host = "127.0.0.1" if self.host == "localhost" else self.host
        return f"http://{host}:{self._server.server_address[1]}/v1"

    def __enter__(self) -> "InferenceGateway":
        self.start()
        return self

    def __exit__(self, *_exc: object) -> None:
        self.close()

    def start(self) -> None:
        if self._server is not None:
            return
        app = self

        class Handler(BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"

            def log_message(self, *_args: object) -> None:
                # Never log prompts, headers, API tokens or repository content.
                return

            def _json(self, status: int, payload: dict[str, Any]) -> None:
                raw = json.dumps(payload, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(raw)))
                self.send_header("Cache-Control", "no-store")
                self.send_header("Connection", "close")
                self.end_headers()
                self.wfile.write(raw)
                self.close_connection = True

            def do_GET(self) -> None:  # noqa: N802
                if self.path in ("/health", "/healthz"):
                    self._json(200, {"ok": True, "service": "miniature-inference-gateway"})
                    return
                if self.path in ("/v1/models", "/models"):
                    if not self._authorized():
                        self._json(401, {"error": {"message": "unauthorized", "type": "authentication_error"}})
                        return
                    model_id = app.backend.capabilities().model_id
                    self._json(200, {"object": "list", "data": [{"id": model_id, "object": "model"}]})
                    return
                self._json(404, {"error": {"message": "not found", "type": "invalid_request_error"}})

            def do_POST(self) -> None:  # noqa: N802
                if self.path not in ("/v1/chat/completions", "/chat/completions"):
                    self._json(404, {"error": {"message": "not found", "type": "invalid_request_error"}})
                    return
                if not self._authorized():
                    self._json(401, {"error": {"message": "unauthorized", "type": "authentication_error"}})
                    return
                try:
                    length = int(self.headers.get("Content-Length", "0"))
                    if length <= 0 or length > app.max_request_bytes:
                        raise GatewayError("request body missing or exceeds configured size cap")
                    body = json.loads(self.rfile.read(length).decode("utf-8"))
                    if not isinstance(body, dict):
                        raise GatewayError("request body must be an object")
                except (ValueError, UnicodeDecodeError, json.JSONDecodeError, GatewayError) as exc:
                    self._json(400, {"error": {"message": str(exc), "type": "invalid_request_error"}})
                    return

                if app._closed:
                    self._json(503, {"error": {"message": "gateway is closed", "type": "server_error"}})
                    return
                pending = _QueuedRequest(body=body)
                app._requests.put(pending)
                if not pending.headers_ready.wait(timeout=app.queue_wait_seconds + 60):
                    self._json(504, {"error": {"message": "gateway request pump timed out", "type": "server_error"}})
                    return
                self.send_response(pending.status)
                for key, value in pending.headers.items():
                    self.send_header(key, value)
                self.end_headers()
                self.close_connection = True
                while True:
                    try:
                        chunk = pending.chunks.get(timeout=app.queue_wait_seconds + 60)
                    except queue.Empty:
                        break
                    if chunk is _END:
                        break
                    try:
                        self.wfile.write(chunk)
                        self.wfile.flush()
                    except (BrokenPipeError, ConnectionResetError):
                        # The owner thread observes cancellation on its next
                        # write and cancels the upstream generation.
                        break

            def _authorized(self) -> bool:
                supplied = self.headers.get("Authorization", "")
                return hmac.compare_digest(supplied, f"Bearer {app.api_token}")

        self._server = ThreadingHTTPServer((self.host, self.port), Handler)
        self._server.daemon_threads = True
        self._thread = threading.Thread(
            target=self._server.serve_forever,
            name=f"inference-gateway-http-{self.task_id}",
            daemon=True,
        )
        self._thread.start()

    def pump_once(self, timeout_seconds: float = 0.0) -> bool:
        """Process one queued HTTP request in the calling (EventStore-owner) thread."""
        if self._closed:
            return False
        try:
            pending = self._requests.get(timeout=max(0.0, timeout_seconds))
        except queue.Empty:
            return False
        try:
            self._handle_completion(pending, pending.body)
        except GatewayError as exc:
            if pending.headers_sent:
                pending.write(_sse_error(str(exc)))
                pending.finish()
            else:
                pending.json(400, {"error": {"message": str(exc), "type": "invalid_request_error"}})
        except Exception:
            if pending.headers_sent:
                pending.write(_sse_error("inference gateway failed"))
                pending.finish()
            else:
                pending.json(502, {"error": {"message": "inference gateway failed", "type": "server_error"}})
        return True

    def close(self) -> None:
        if self._closed:
            return
        self._closed = True
        while True:
            try:
                pending = self._requests.get_nowait()
            except queue.Empty:
                break
            if not pending.headers_ready.is_set():
                pending.json(503, {"error": {"message": "gateway closed before request admission", "type": "server_error"}})
        if self._server is not None:
            self._server.shutdown()
            self._server.server_close()
            self._server = None
        if self._thread is not None:
            self._thread.join(timeout=3)
            self._thread = None

    def _handle_completion(self, pending: _QueuedRequest, body: dict[str, Any]) -> None:
        model_id = self.backend.capabilities().model_id
        requested_model = str(body.get("model") or model_id)
        if requested_model not in (model_id, "default"):
            raise GatewayError("requested model does not match the configured inference backend")
        messages = body.get("messages")
        if not isinstance(messages, list) or not messages:
            raise GatewayError("messages must be a non-empty array")
        if any(not isinstance(message, dict) for message in messages):
            raise GatewayError("each message must be an object")
        tools = body.get("tools") or []
        if not isinstance(tools, list) or any(not isinstance(tool, dict) for tool in tools):
            raise GatewayError("tools must be an array of objects")
        requested_output = body.get("max_tokens", body.get("max_completion_tokens", 512))
        try:
            requested_output = int(requested_output)
        except (TypeError, ValueError):
            raise GatewayError("max_tokens must be a positive integer") from None
        if requested_output < 1:
            raise GatewayError("max_tokens must be a positive integer")

        prompt_material = json.dumps(
            {"messages": messages, "tools": tools},
            ensure_ascii=False,
            sort_keys=True,
        )
        estimated_input = max(1, (len(prompt_material.encode("utf-8")) + 3) // 4)
        task_class = classify_context(estimated_input)
        request_id = f"hermes-{uuid.uuid4().hex}"
        session_id = f"hermes:{self.task_id}"
        prefix_source = json.dumps(
            {
                "model": model_id,
                "system": messages[0] if messages and messages[0].get("role") == "system" else None,
                "tools": tools,
            },
            ensure_ascii=False,
            sort_keys=True,
        ).encode("utf-8")
        prefix_identity = hashlib.sha256(prefix_source).hexdigest()
        actual_output_cap = self._cap_output(requested_output, estimated_input)
        priority = body.get("priority", 5)
        priority = int(priority) if isinstance(priority, int) and not isinstance(priority, bool) else 5
        priority = min(9, max(0, priority))
        admission_request = InferenceRequest(
            request_id=request_id,
            session_id=session_id,
            task_id=self.task_id,
            context_length=estimated_input,
            estimated_uncached_prefill_tokens=estimated_input,
            prefix_cache_identity=prefix_identity,
            max_output_tokens=actual_output_cap,
            priority=priority,
            profile_id=self.profile_id,
            task_class=task_class,
            worker_role="hermes",
            created_at_unix=int(time.time()),
        )
        if (
            self.task_budget is not None
            and self.task_budget.max_model_calls is not None
            and self._task_model_calls >= self.task_budget.max_model_calls
        ):
            raise GatewayError("task model-call budget exhausted")
        self._await_admission(admission_request)
        self._task_model_calls += 1

        generation = GenerateRequest(
            request_id=request_id,
            session_id=session_id,
            task_id=self.task_id,
            task_class=task_class,
            priority=admission_request.priority,
            prefix_identity=prefix_identity,
            model=model_id,
            messages=tuple(messages),
            max_tokens=actual_output_cap,
            temperature=float(body.get("temperature", 0.2)),
            stream=True,
            include_usage=True,
            tools=tuple(tools),
            tool_choice=body.get("tool_choice"),
            # Hermes coding tasks are serialized at the tool-call boundary as
            # well as at the inference admission boundary.
            parallel_tool_calls=False,
            response_format=body.get("response_format"),
        )
        started = time.monotonic()
        usage: UsageReport | None = None
        try:
            if body.get("stream", True):
                self._stream_response(pending, generation, request_id, model_id)
                usage = self.backend.collect_usage(request_id)
            else:
                usage = self._non_stream_response(pending, generation, request_id, model_id)
            if usage is None:
                usage = self.backend.collect_usage(request_id)
            with self._condition:
                if usage is not None:
                    if usage.input_tokens is not None:
                        self._task_input_tokens += usage.input_tokens
                    if usage.output_tokens is not None:
                        self._task_output_tokens += usage.output_tokens
                if self._usage_missing_under_budget(usage):
                    self._task_usage_unknown = True
        except Exception:
            self.backend.cancel(request_id)
            raise
        finally:
            wall_seconds = max(0.0, time.monotonic() - started)
            if usage is None:
                usage = self.backend.collect_usage(request_id)
            with self._condition:
                self.admission.complete(
                    request_id,
                    usage=usage,
                    wall_seconds=wall_seconds,
                    tpot_ms=None,
                )
                self._condition.notify_all()

    def _cap_output(self, requested: int, estimated_input: int) -> int:
        budget = self.task_budget
        if budget is None:
            return requested
        with self._condition:
            if self._task_usage_unknown and self._has_token_cap():
                raise GatewayError(
                    "task token budget cannot be enforced: prior engine usage was unavailable"
                )
            caps = [requested]
            if budget.max_output_tokens is not None:
                remaining_output = budget.max_output_tokens - self._task_output_tokens
                if remaining_output <= 0:
                    raise GatewayError("task output-token budget exhausted")
                caps.append(remaining_output)
            if budget.max_input_tokens is not None:
                remaining_input = budget.max_input_tokens - self._task_input_tokens
                if estimated_input > remaining_input:
                    raise GatewayError("estimated input exceeds remaining task input-token budget")
            if budget.max_tokens is not None:
                remaining_total = budget.max_tokens - self._task_input_tokens - self._task_output_tokens
                if remaining_total <= estimated_input:
                    raise GatewayError("task total-token budget cannot fit the next request")
                caps.append(remaining_total - estimated_input)
            actual = min(caps)
            if actual < 1:
                raise GatewayError("task token budget exhausted")
            return actual

    def _has_token_cap(self) -> bool:
        budget = self.task_budget
        return bool(
            budget is not None
            and (
                budget.max_tokens is not None
                or budget.max_input_tokens is not None
                or budget.max_output_tokens is not None
            )
        )

    def _usage_missing_under_budget(self, usage: UsageReport | None) -> bool:
        budget = self.task_budget
        if budget is None:
            return False
        input_missing = usage is None or usage.input_tokens is None
        output_missing = usage is None or usage.output_tokens is None
        return bool(
            (budget.max_tokens is not None and (input_missing or output_missing))
            or (budget.max_input_tokens is not None and input_missing)
            or (budget.max_output_tokens is not None and output_missing)
        )

    def _await_admission(self, request: InferenceRequest) -> None:
        deadline = time.monotonic() + self.queue_wait_seconds
        with self._condition:
            decision = self.admission.admit(request)
            if decision.outcome == "ADMITTED":
                return
            if decision.outcome == "REJECTED_POLICY":
                raise GatewayError("inference admission rejected request by policy")
            if decision.outcome == "CANCELLED":
                raise GatewayError("inference request cancelled before admission")
            while True:
                active = any(
                    record.request_id == request.request_id
                    for record in self.admission.active_streams()
                )
                if active:
                    return
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    self.admission.cancel(request.request_id, reason="gateway_queue_timeout")
                    self._condition.notify_all()
                    raise GatewayError("inference admission queue wait timed out")
                self._condition.wait(timeout=min(remaining, 0.5))

    def _stream_response(
        self,
        pending: _QueuedRequest,
        request: GenerateRequest,
        request_id: str,
        model_id: str,
    ) -> None:
        pending.begin(200, {
            "Content-Type": "text/event-stream; charset=utf-8",
            "Cache-Control": "no-cache, no-store",
            "Connection": "close",
            "X-Accel-Buffering": "no",
        })
        response_id = f"chatcmpl-{uuid.uuid4().hex}"
        created = int(time.time())
        finish_reason: str | None = None
        next_progress = time.monotonic() + self.progress_interval_seconds

        def emit(payload: dict[str, Any]) -> None:
            raw = json.dumps(payload, separators=(",", ":"), ensure_ascii=False)
            pending.write(f"data: {raw}\n\n".encode("utf-8"))

        try:
            for event in self.backend.generate_stream(request):
                now = time.monotonic()
                if (
                    self.progress_callback is not None
                    and self.progress_interval_seconds >= 0
                    and now >= next_progress
                ):
                    self.progress_callback()
                    next_progress = now + max(0.1, self.progress_interval_seconds)
                if event.type == "delta" and event.delta:
                    emit(_chat_chunk(response_id, created, model_id, {"content": event.delta}))
                elif event.type == "role" and event.role:
                    emit(_chat_chunk(response_id, created, model_id, {"role": event.role}))
                elif event.type == "tool_call_delta" and event.tool_calls:
                    emit(_chat_chunk(
                        response_id, created, model_id,
                        {"tool_calls": [dict(call) for call in event.tool_calls]},
                    ))
                elif event.type == "finish":
                    finish_reason = event.finish_reason or "stop"
                    emit(_chat_chunk(response_id, created, model_id, {}, finish_reason))
                elif event.type == "usage" and event.usage is not None:
                    emit({
                        "id": response_id,
                        "object": "chat.completion.chunk",
                        "created": created,
                        "model": model_id,
                        "choices": [],
                        "usage": _openai_usage(event.usage),
                    })
                elif event.type == "error":
                    emit({"error": {"message": event.error or "upstream cancelled", "type": "server_error"}})
                    break
            if finish_reason is None:
                emit(_chat_chunk(response_id, created, model_id, {}, "stop"))
            pending.write(b"data: [DONE]\n\n")
        except BackendError:
            self.backend.cancel(request_id)
            if pending.headers_sent:
                pending.write(_sse_error("upstream generation failed"))
            else:
                raise
        finally:
            pending.finish()

    def _non_stream_response(
        self,
        pending: _QueuedRequest,
        request: GenerateRequest,
        request_id: str,
        model_id: str,
    ) -> UsageReport | None:
        content: list[str] = []
        tool_calls: dict[int, dict[str, Any]] = {}
        finish_reason = "stop"
        for event in self.backend.generate_stream(request):
            if event.type == "delta" and event.delta:
                content.append(event.delta)
            elif event.type == "tool_call_delta":
                for fragment in event.tool_calls:
                    index = int(fragment.get("index", 0))
                    entry = tool_calls.setdefault(index, {
                        "id": fragment.get("id"),
                        "type": fragment.get("type", "function"),
                        "function": {"name": "", "arguments": ""},
                    })
                    if fragment.get("id"):
                        entry["id"] = fragment["id"]
                    function = fragment.get("function") or {}
                    if function.get("name"):
                        entry["function"]["name"] += str(function["name"])
                    if function.get("arguments"):
                        entry["function"]["arguments"] += str(function["arguments"])
            elif event.type == "finish":
                finish_reason = event.finish_reason or finish_reason
            elif event.type == "error":
                raise BackendError(event.error or "upstream generation cancelled")
        usage = self.backend.collect_usage(request_id)
        message: dict[str, Any] = {"role": "assistant", "content": "".join(content) or None}
        if tool_calls:
            message["tool_calls"] = [tool_calls[i] for i in sorted(tool_calls)]
            finish_reason = "tool_calls" if finish_reason == "stop" else finish_reason
        payload: dict[str, Any] = {
            "id": f"chatcmpl-{uuid.uuid4().hex}",
            "object": "chat.completion",
            "created": int(time.time()),
            "model": model_id,
            "choices": [{"index": 0, "message": message, "finish_reason": finish_reason}],
        }
        if usage is not None and usage.measured:
            payload["usage"] = _openai_usage(usage)
        raw = json.dumps(payload, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
        pending.begin(200, {
            "Content-Type": "application/json",
            "Content-Length": str(len(raw)),
            "Cache-Control": "no-store",
            "Connection": "close",
        })
        pending.write(raw)
        pending.finish()
        return usage


def _sse_error(message: str) -> bytes:
    return (
        "data: " + json.dumps(
            {"error": {"message": message, "type": "server_error"}},
            separators=(",", ":"),
        ) + "\n\n"
    ).encode("utf-8")


def _chat_chunk(
    response_id: str,
    created: int,
    model_id: str,
    delta: dict[str, Any],
    finish_reason: str | None = None,
) -> dict[str, Any]:
    return {
        "id": response_id,
        "object": "chat.completion.chunk",
        "created": created,
        "model": model_id,
        "choices": [{"index": 0, "delta": delta, "finish_reason": finish_reason}],
    }


def _openai_usage(usage: UsageReport) -> dict[str, Any]:
    result: dict[str, Any] = {}
    if usage.input_tokens is not None:
        result["prompt_tokens"] = usage.input_tokens
    if usage.output_tokens is not None:
        result["completion_tokens"] = usage.output_tokens
    if usage.input_tokens is not None and usage.output_tokens is not None:
        result["total_tokens"] = usage.input_tokens + usage.output_tokens
    if usage.cached_input_tokens is not None:
        result["prompt_tokens_details"] = {"cached_tokens": usage.cached_input_tokens}
    return result
