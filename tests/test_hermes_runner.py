"""Hermes one-shot runner preflight and usage accounting tests."""
from __future__ import annotations

import json
import sys
import pytest

from inference_factory.workers.hermes_runner import (
    HERMES_MIN_CONTEXT_TOKENS,
    HermesRunConfig, HermesRunnerError, _endpoint_host,
    _parse_stream_json, build_hermes_command, validate_run_config, _run_command,
)


def _config(**overrides):
    values = dict(
        executable="hermes", base_url="http://127.0.0.1:8000/v1",
        model="local/qualified-model", context_window_tokens=64_000,
        context_window_verified=True,
        context_window_evidence="model manifest sha256:abc123",
        hardware_status="QUALIFIED",
        hardware_evidence_ref="MI300X qualification receipt #1",
        server_output_token_cap=2048,
        server_output_cap_evidence_ref="gateway-policy: max_tokens=2048",
    )
    values.update(overrides)
    return HermesRunConfig(**values)


def test_build_command_is_noninteractive_and_file_only(tmp_path):
    cmd = build_hermes_command(
        executable="hermes", workspace=tmp_path / "worktree",
        query_file=tmp_path / "task.txt", config=_config(),
    )
    assert "--oneshot" in cmd
    assert "--query-file" in cmd
    assert "--format" in cmd and "stream-json" in cmd
    assert "--safe-mode" in cmd
    assert "--toolsets" in cmd and cmd[cmd.index("--toolsets") + 1] == "file"
    assert "terminal" not in cmd
    assert "--api-key" not in cmd
    assert "--commit" not in cmd
    assert "--push" not in cmd


def test_endpoint_is_local_by_default():
    assert _endpoint_host("http://localhost:8000/v1", False) == "localhost"
    with pytest.raises(HermesRunnerError, match="remote endpoints"):
        _endpoint_host("https://api.example.com/v1", False)


def test_remote_endpoint_requires_explicit_https_opt_in():
    assert _endpoint_host("https://api.example.com/v1", True) == "api.example.com"
    with pytest.raises(HermesRunnerError, match="remote endpoints"):
        _endpoint_host("http://api.example.com/v1", True)


@pytest.mark.parametrize("url", [
    "http://user:pass@localhost:8000/v1",
    "http://localhost:8000/v1?token=secret",
    "ftp://localhost/v1",
])
def test_endpoint_rejects_credentials_and_unsafe_urls(url):
    with pytest.raises(HermesRunnerError):
        _endpoint_host(url, True)


def test_verified_context_and_hardware_are_mandatory():
    assert validate_run_config(_config()) == "127.0.0.1"
    with pytest.raises(HermesRunnerError, match="context tokens"):
        validate_run_config(_config(context_window_tokens=33_280))
    with pytest.raises(HermesRunnerError, match="context window needs verified"):
        validate_run_config(_config(context_window_verified=False))
    with pytest.raises(HermesRunnerError, match="MI300X hardware"):
        validate_run_config(_config(hardware_status="UNQUALIFIED"))


def test_stream_json_usage_is_parsed_from_terminal_result():
    stdout = "\n".join([
        json.dumps({"type": "system", "subtype": "init", "model": "local"}),
        json.dumps({"type": "text", "text": "Updated module"}),
        json.dumps({
            "type": "result", "session_id": "sess-1", "exit_code": 0,
            "text": "Updated module",
            "tokens": {
                "input": 1000, "output": 500, "total": 1500,
                "cache_read": 250, "cache_write": 0,
            },
            "duration_ms": 12000,
        }),
    ])
    result = _parse_stream_json(stdout)
    assert result["tokens"]["output"] == 500
    assert result["session_id"] == "sess-1"


def test_stream_json_requires_terminal_result():
    with pytest.raises(HermesRunnerError, match="terminal result"):
        _parse_stream_json('{"type":"text","text":"partial"}')


def test_malformed_stream_json_is_rejected():
    with pytest.raises(HermesRunnerError, match="invalid stream-json"):
        _parse_stream_json("{not-json}")


def test_hermes_minimum_is_explicit():
    assert HERMES_MIN_CONTEXT_TOKENS == 64_000


def test_output_cap_policy_is_required():
    with pytest.raises(HermesRunnerError, match="server-enforced output token cap"):
        validate_run_config(_config(server_output_cap_evidence_ref=""))


def test_run_command_services_lease_heartbeat(tmp_path):
    heartbeats = []
    code = "import time; print('started', flush=True); time.sleep(0.15)"
    rc, stdout, _stderr, elapsed = _run_command(
        [sys.executable, "-c", code],
        cwd=tmp_path,
        timeout_seconds=5,
        heartbeat_check=lambda: heartbeats.append(True),
        halt_check=lambda: False,
        heartbeat_interval_seconds=0.01,
        poll_interval_seconds=0.01,
    )
    assert rc == 0
    assert "started" in stdout
    assert heartbeats
    assert elapsed > 0


def test_run_command_terminates_process_when_halt_is_issued(tmp_path):
    code = "import time; time.sleep(10)"
    checks = [0]

    def halt():
        checks[0] += 1
        return checks[0] >= 1

    with pytest.raises(HermesRunnerError, match="out-of-band halt"):
        _run_command(
            [sys.executable, "-c", code],
            cwd=tmp_path,
            timeout_seconds=5,
            heartbeat_check=None,
            halt_check=halt,
            heartbeat_interval_seconds=1,
            poll_interval_seconds=0.01,
        )
