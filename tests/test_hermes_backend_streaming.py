"""Tool-call streaming must survive the OpenAI-compatible backend adapter."""
from __future__ import annotations

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from inference_factory.inference.backends.openai_compatible import OpenAICompatibleBackend
from inference_factory.inference.backends.types import (
    BackendCapabilities,
    GenerateRequest,
)


def test_openai_backend_preserves_streamed_tool_call_fragments():
    received = {}

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *_args):
            return

        def do_POST(self):  # noqa: N802
            length = int(self.headers.get("Content-Length", "0"))
            received["body"] = json.loads(self.rfile.read(length))
            events = [
                {"choices": [{"delta": {"role": "assistant"}}]},
                {"choices": [{"delta": {"tool_calls": [
                    {"index": 0, "id": "call_1", "type": "function",
                     "function": {"name": "read_", "arguments": "{\"path\":"}}
                ]}}]},
                {"choices": [{"delta": {"tool_calls": [
                    {"index": 0, "function": {"name": "file", "arguments": "\"src/app.py\"}"}}
                ]}}]},
                {"choices": [{"finish_reason": "tool_calls", "delta": {}}]},
                {"choices": [], "usage": {"prompt_tokens": 20, "completion_tokens": 3}},
            ]
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.end_headers()
            for event in events:
                self.wfile.write(("data: " + json.dumps(event) + "\n\n").encode())
            self.wfile.write(b"data: [DONE]\n\n")
            self.wfile.flush()

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    backend = OpenAICompatibleBackend(
        base_url=f"http://127.0.0.1:{server.server_address[1]}",
        model_id="test-model",
        capabilities=BackendCapabilities(
            backend_id="test", model_id="test-model", quantization="none",
            streaming=True, cancellation=True,
        ),
    )
    try:
        request = GenerateRequest(
            request_id="req-tool",
            session_id="session-tool",
            model="test-model",
            messages=({"role": "user", "content": "call read_file"},),
            tools=({"type": "function", "function": {"name": "read_file", "parameters": {}}},),
            max_tokens=8,
        )
        events = list(backend.generate_stream(request))
        calls = [call for event in events if event.type == "tool_call_delta"
                 for call in event.tool_calls]
        assert len(calls) == 2
        assert calls[0]["id"] == "call_1"
        assert calls[0]["function"]["arguments"].startswith("{")
        assert calls[1]["function"]["arguments"] == "\"src/app.py\"}"
        assert any(event.finish_reason == "tool_calls" for event in events)
        assert received["body"]["tools"][0]["function"]["name"] == "read_file"
        assert backend.collect_usage("req-tool").output_tokens == 3
    finally:
        backend.close()
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)
