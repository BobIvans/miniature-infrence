"""CLI tests for the approval-gated MI300X benchmark command."""
from __future__ import annotations

import json

from inference_factory.cli.main import main


def _args(*extra: str) -> list[str]:
    return [
        "mi300x-benchmark",
        "--model", "test/model",
        "--profile-id", "test-profile",
        "--model-revision", "a" * 40,
        "--tokenizer-sha256", "b" * 64,
        "--engine", "vllm",
        "--engine-commit", "c" * 40,
        "--container-digest", "sha256:" + "d" * 64,
        "--rocm-version", "7.2.0",
        "--gpu-price-evidence-ref", "provider quote snapshot 2026-12-02",
        "--gpu-hourly-rate-usd", "2.39",
        "--max-cost-usd", "2.00",
        *extra,
    ]


def test_cli_defaults_to_local_preflight_and_does_not_probe_gpu_or_endpoint(
    tmp_path, monkeypatch, capsys
):
    from inference_factory.benchmarking import mi300x_live

    monkeypatch.setenv("MI300X_API_BASE_URL", "http://127.0.0.1:8000")

    def forbidden(*args, **kwargs):
        raise AssertionError("live benchmark must not run without --execute")

    monkeypatch.setattr(mi300x_live, "run_live_benchmark", forbidden)
    monkeypatch.setattr(
        mi300x_live, "collect_mi300x_evidence", forbidden
    )

    output = tmp_path / "receipt.json"
    assert main(_args("--out", str(output))) == 0
    receipt = json.loads(output.read_text(encoding="utf-8"))
    printed = json.loads(capsys.readouterr().out)

    assert receipt == printed
    assert receipt["status"] == "PREFLIGHT_ONLY"
    assert receipt["label"] == "NOT_GPU_EVIDENCE"
    assert receipt["execution_started"] is False
    assert receipt["cloud_instance_created"] is False


def test_cli_live_execution_requires_approval_reference(capsys, monkeypatch):
    monkeypatch.setenv("MI300X_API_BASE_URL", "http://127.0.0.1:8000")
    assert main(_args("--execute")) == 1
    assert "--execute requires --approval-ref" in capsys.readouterr().err


def test_cli_refuses_remote_endpoint_in_preflight(capsys):
    assert main(_args("--endpoint-url", "https://api.example.com/v1")) == 1
    assert "loopback" in capsys.readouterr().err


def test_cli_reads_local_gateway_key_only_from_environment(monkeypatch, capsys):
    monkeypatch.setenv("MI300X_API_BASE_URL", "http://127.0.0.1:8000")
    monkeypatch.setenv("MI300X_API_KEY", "not-printed-secret")
    assert main(_args()) == 0
    assert "not-printed-secret" not in capsys.readouterr().out
