"""A local OpenAI-compatible mock server for CPU-only integration tests.

Standard library only (http.server + SSE). It simulates a serving engine with
deterministic token output, usage accounting, prompt-cache accounting and a
reasoning channel — enough to test the real adapter, scheduler and watchdog
paths without any GPU or model download. Everything it emits is SIMULATED.
"""

from __future__ import annotations

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

MODEL_ID = "mock/inference-factory-sim"


class _Handler(BaseHTTPRequestHandler):
    server_version = "MockInferenceFactory/0.1"

    def log_message(self, *args) -> None:  # silence test output
        pass

    # ---------------------------------------------------------------- helpers
    def _json(self, code: int, obj: dict) -> None:
        body = json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _read_body(self) -> dict:
        length = int(self.headers.get("Content-Length", "0"))
        if not length:
            return {}
        return json.loads(self.rfile.read(length).decode("utf-8"))

    # ------------------------------------------------------------------ routes
    def do_GET(self) -> None:  # noqa: N802
        if self.path in ("/health", "/healthz"):
            self._json(200, {"ok": True, "simulated": True})
        elif self.path == "/v1/models":
            self._json(200, {"data": [{"id": MODEL_ID, "object": "model"}]})
        else:
            self._json(404, {"error": "not found"})

    def do_POST(self) -> None:  # noqa: N802
        if self.path != "/v1/chat/completions":
            self._json(404, {"error": "not found"})
            return
        req = self._read_body()
        messages = req.get("messages", [])
        max_tokens = int(req.get("max_tokens", 16))
        prompt_chars = sum(len(str(m.get("content", ""))) for m in messages)
        # Deterministic pseudo-usage (SIMULATED): ~4 chars/token.
        prompt_tokens = max(1, prompt_chars // 4)
        cached = self._cached_tokens(messages)
        completion_tokens = max(1, min(max_tokens, 32))
        usage = {
            "prompt_tokens": prompt_tokens,
            "completion_tokens": completion_tokens,
            "prompt_tokens_details": {"cached_tokens": cached},
        }
        content = self._completion_text(messages, completion_tokens)
        if req.get("stream"):
            self._stream_response(req, content, usage)
        else:
            self._json(200, {
                "id": "chatcmpl-mock", "object": "chat.completion", "model": req.get("model"),
                "choices": [{"index": 0, "message": {"role": "assistant", "content": content},
                             "finish_reason": "stop"}],
                "usage": usage,
            })

    # ------------------------------------------------------------- simulation
    @staticmethod
    def _cached_tokens(messages: list[dict]) -> int:
        """Deterministic prefix-cache accounting: a stable system prefix hits."""
        first = str(messages[0].get("content", "")) if messages else ""
        if len(first) >= 64:  # long stable prefix -> partially cached
            return max(0, (len(first) // 4) - 8)
        return 0

    @staticmethod
    def _completion_text(messages: list[dict], n_tokens: int) -> str:
        # Deterministic "code-like" output; the watchdog tests use custom bodies.
        seed = str(messages[-1].get("content", ""))[-16:] if messages else ""
        return " ".join(f"tok{i}:{seed}" for i in range(n_tokens))

    def _stream_response(self, req: dict, content: str, usage: dict) -> None:
        try:
            self._write_stream(req, content, usage)
        except (BrokenPipeError, ConnectionResetError):
            return  # client cancelled mid-stream — expected in cancel tests

    def _write_stream(self, req: dict, content: str, usage: dict) -> None:
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Cache-Control", "no-cache")
        self.end_headers()
        pieces = content.split(" ")
        for i, piece in enumerate(pieces):
            chunk = {
                "id": "chatcmpl-mock", "object": "chat.completion.chunk",
                "model": req.get("model"),
                "choices": [{"index": 0, "delta": {"content": piece + " "}, "finish_reason": None}],
            }
            self.wfile.write(f"data: {json.dumps(chunk)}\n\n".encode("utf-8"))
            self.wfile.flush()
        if req.get("stream_options", {}).get("include_usage"):
            chunk = {
                "id": "chatcmpl-mock", "object": "chat.completion.chunk",
                "model": req.get("model"), "choices": [], "usage": usage,
            }
            self.wfile.write(f"data: {json.dumps(chunk)}\n\n".encode("utf-8"))
        self.wfile.write(b"data: [DONE]\n\n")
        self.wfile.flush()


class MockOpenAIServer:
    """Context manager running the mock server on an ephemeral localhost port."""

    def __init__(self, *, host: str = "127.0.0.1", port: int = 0) -> None:
        self._server = ThreadingHTTPServer((host, port), _Handler)
        self.base_url = f"http://{host}:{self._server.server_address[1]}"
        self._thread = threading.Thread(target=self._server.serve_forever, daemon=True)

    def __enter__(self) -> "MockOpenAIServer":
        self._thread.start()
        return self

    def __exit__(self, *exc) -> None:
        self._server.shutdown()
        self._server.server_close()

    def capabilities_kwargs(self) -> dict:
        return {
            "backend_id": "mock-openai-sim",
            "model_id": MODEL_ID,
            "quantization": "none (SIMULATED)",
            "device_arch": None,
            "max_context_tokens": 33280,
            "speculative_decoding": False,
            "prefix_caching": True,
            "cancellation": True,
            "streaming": True,
            "reasoning_channel": False,
            "available_metrics": ("active_requests",),
        }
