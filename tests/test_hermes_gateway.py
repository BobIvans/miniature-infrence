"""Hermes clients use one loopback gateway bound to inference admission."""
from __future__ import annotations

import json
import threading
import urllib.error
import urllib.request

from inference_factory.contracts.budget import BudgetEnvelope
from inference_factory.inference.admission.scheduler import InferenceAdmissionScheduler
from inference_factory.inference.backends.types import (
    BackendCapabilities,
    HealthReport,
    RuntimeIdentity,
    StreamEvent,
    UsageReport,
)
from inference_factory.inference.gateway import InferenceGateway
from inference_factory.ledger.store import EventStore


class FakeBackend:
    def __init__(self):
        self._usage = {}

    def capabilities(self):
        return BackendCapabilities(
            backend_id="fake", model_id="fake-model", quantization="none",
            streaming=True, cancellation=True,
        )

    def health(self):
        return HealthReport(ok=True)

    def runtime_identity(self):
        return RuntimeIdentity(backend_id="fake", engine="test")

    def metrics_snapshot(self):
        return {}

    def cancel(self, request_id):
        return True

    def collect_usage(self, request_id):
        return self._usage.get(request_id)

    def generate_stream(self, request):
        yield StreamEvent(type="role", role="assistant", request_id=request.request_id)
        yield StreamEvent(
            type="tool_call_delta",
            request_id=request.request_id,
            tool_calls=({
                "index": 0, "id": "call_fake", "type": "function",
                "function": {"name": "read_file", "arguments": "{\"path\":\"a.py\"}"},
            },),
        )
        usage = UsageReport(
            request_id=request.request_id, input_tokens=8, output_tokens=2,
            measured=True, source="fake-test",
        )
        self._usage[request.request_id] = usage
        yield StreamEvent(type="usage", request_id=request.request_id, usage=usage)
        yield StreamEvent(type="finish", request_id=request.request_id, finish_reason="tool_calls")


def test_gateway_auth_tool_calls_and_admission_release(tmp_path):
    store = EventStore(tmp_path / "ledger.sqlite3")
    backend = FakeBackend()
    admission = InferenceAdmissionScheduler(store, repo_sha="a" * 40)
    try:
        with InferenceGateway(
            backend=backend,
            admission=admission,
            store=store,
            task_id="task-hermes",
            profile_id="test-profile",
            api_token="test-secret-token",
            task_budget=BudgetEnvelope(
                max_tokens=100, max_input_tokens=50, max_output_tokens=20,
            ),
        ) as gateway:
            payload = {
                "model": "fake-model",
                "messages": [{"role": "user", "content": "read a.py"}],
                "tools": [{"type": "function", "function": {"name": "read_file", "parameters": {}}}],
                "max_tokens": 10,
                "stream": True,
            }
            request = urllib.request.Request(
                gateway.base_url + "/chat/completions",
                data=json.dumps(payload).encode(),
                headers={
                    "Authorization": "Bearer test-secret-token",
                    "Content-Type": "application/json",
                },
                method="POST",
            )
            result = {}

            def send_request():
                try:
                    with urllib.request.urlopen(request, timeout=5) as response:
                        result["stream"] = response.read().decode()
                except Exception as exc:  # noqa: BLE001
                    result["error"] = exc

            client = threading.Thread(target=send_request, daemon=True)
            client.start()
            while client.is_alive():
                gateway.pump_once(timeout_seconds=0.05)
                client.join(timeout=0.01)
            assert "error" not in result
            stream = result["stream"]
            assert "tool_calls" in stream and "read_file" in stream
            assert "data: [DONE]" in stream

            bad = urllib.request.Request(
                gateway.base_url + "/chat/completions",
                data=json.dumps(payload).encode(),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            try:
                urllib.request.urlopen(bad, timeout=5)
                raise AssertionError("unauthenticated gateway request unexpectedly succeeded")
            except urllib.error.HTTPError as error:
                assert error.code == 401

            releases = store.events_by_type("inference_admission_release", limit=10)
            assert len(releases) == 1
            assert releases[0].payload["input_tokens"] == 8
            assert releases[0].payload["output_tokens"] == 2
            assert admission.telemetry()["active_streams"] == 0
    finally:
        store.close()
