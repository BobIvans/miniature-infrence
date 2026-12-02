from __future__ import annotations

import pytest

from inference_factory.laya.desk import (
    LayaError,
    LayaDeskServer,
    _read_git_state,
    _require_loopback_url,
    compile_laya_script,
)


REPO_SHA = "a" * 40


def script(*, paths: tuple[str, ...] = ("src/example.py",), command: str = "python -m pytest -q tests/test_example.py") -> dict:
    return {
        "schema_version": "laya/v1",
        "goal_id": "goal-laya-test",
        "title": "Test Laya compilation",
        "accountable_owner": "owner",
        "repo_sha": REPO_SHA,
        "budget": {
            "max_tokens": 10_000,
            "max_output_tokens": 5_000,
            "max_tool_calls": 0,
            "max_runtime_minutes": 30,
            "max_cost_usd": 0,
            "max_fanout": 2,
            "max_depth": 2,
            "reserved_tokens": 1_000,
        },
        "acceptance_criteria": ["focused tests pass"],
        "tasks": [{
            "task_id": "task-laya-001",
            "title": "Add a small tested change",
            "owner": "worker-a",
            "owned_paths": list(paths),
            "depends_on": [],
            "acceptance_command": command,
            "function_ids": [],
            "budget": {
                "max_tokens": 2_000,
                "max_output_tokens": 1_000,
                "max_runtime_minutes": 15,
                "max_fanout": 1,
                "max_depth": 1,
            },
        }],
    }


def test_compiles_to_existing_goal_and_task_graph_without_execution():
    goal, graph, report = compile_laya_script(
        script(), expected_repo_sha=REPO_SHA, now_unix=1_700_000_000
    )

    assert goal.base_commit == REPO_SHA
    assert graph.goal_id == goal.goal_id
    assert graph.tasks[0].base_commit == REPO_SHA
    assert graph.tasks[0].status == "PROPOSED"
    assert report["label"] == "VALIDATED_PLAN_ONLY"
    assert report["execution"] == "NOT_STARTED"


def test_rejects_stale_repository_sha():
    with pytest.raises(LayaError, match="stale repo SHA"):
        compile_laya_script(script(), expected_repo_sha="b" * 40)


@pytest.mark.parametrize("path", [
    "../outside.py",
    "/tmp/outside.py",
    "src/../../outside.py",
    ".env",
    "src/.env",
    ".github/workflows/ci.yml",
    "isolated_signer_service/src/signer.py",
])
def test_rejects_unsafe_or_protected_write_paths(path: str):
    with pytest.raises(LayaError):
        compile_laya_script(script(paths=(path,)), expected_repo_sha=REPO_SHA)


@pytest.mark.parametrize("command", [
    "python -m pytest -q tests/test_example.py && echo hacked",
    "python -c import os",
    "bash tests/run.sh",
    "pytest tests/test_example.py; git push",
])
def test_rejects_unallowlisted_or_shell_acceptance_commands(command: str):
    with pytest.raises(LayaError):
        compile_laya_script(
            script(command=command), expected_repo_sha=REPO_SHA
        )


def test_rejects_overlapping_task_file_ownership():
    payload = script()
    second = dict(payload["tasks"][0])
    second["task_id"] = "task-laya-002"
    payload["tasks"].append(second)
    with pytest.raises(LayaError, match="overlapping write ownership"):
        compile_laya_script(payload, expected_repo_sha=REPO_SHA)


def test_local_endpoints_only():
    assert _require_loopback_url("http://127.0.0.1:8000/v1", "test") == "http://127.0.0.1:8000/v1"
    with pytest.raises(LayaError, match="loopback"):
        _require_loopback_url("https://example.com/v1", "test")
    with pytest.raises(LayaError, match="loopback"):
        _require_loopback_url("http://192.168.1.10:8000/v1", "test")


def test_function_references_require_matching_catalog_when_supplied():
    payload = script()
    payload["tasks"][0]["function_ids"] = ["fn-not-in-index"]
    with pytest.raises(LayaError, match="catalog is required"):
        compile_laya_script(payload, expected_repo_sha=REPO_SHA)


def test_rejects_non_hex_expected_sha():
    with pytest.raises(LayaError, match="full lowercase Git SHA"):
        compile_laya_script(script(), expected_repo_sha="z" * 40)


def test_git_state_binds_to_real_head_and_detects_dirty_worktree(tmp_path):
    import subprocess

    def git(*args: str) -> str:
        result = subprocess.run(
            ["git", "-C", str(tmp_path), *args],
            check=True,
            capture_output=True,
            text=True,
        )
        return result.stdout.strip()

    git("init")
    git("config", "user.email", "laya-test@example.invalid")
    git("config", "user.name", "Laya Test")
    source = tmp_path / "README.md"
    source.write_text("clean\n", encoding="utf-8")
    git("add", "README.md")
    git("commit", "-m", "init")
    expected = git("rev-parse", "HEAD")

    actual, clean = _read_git_state(tmp_path)
    assert actual == expected
    assert clean is True

    source.write_text("dirty\n", encoding="utf-8")
    actual, clean = _read_git_state(tmp_path)
    assert actual == expected
    assert clean is False


def test_media_context_provenance_survives_laya_compilation():
    payload = script()
    payload["media_context"] = {
        "document_id": "media-document-12345678",
        "source_sha256": "b" * 64,
        "source_filename": "demo.mp4",
        "source_language": "en",
        "timing_status": "ASR_SEGMENT_TIMECODES",
        "segment_ids": ["seg-123456789012345678901234"],
    }

    _, _, report = compile_laya_script(
        payload, expected_repo_sha=REPO_SHA, now_unix=1_700_000_000
    )

    assert report["media_context"]["source_sha256"] == "b" * 64
    assert report["media_context"]["segment_ids"] == [
        "seg-123456789012345678901234"
    ]


def test_media_context_rejects_empty_segment_reference():
    payload = script()
    payload["media_context"] = {
        "document_id": "media-document-12345678",
        "source_sha256": "b" * 64,
        "source_filename": "demo.mp4",
        "source_language": "en",
        "timing_status": "ASR_SEGMENT_TIMECODES",
        "segment_ids": [],
    }

    with pytest.raises(Exception):
        compile_laya_script(payload, expected_repo_sha=REPO_SHA)


def test_loopback_provider_redirects_are_rejected_without_following():
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    from threading import Thread
    from urllib.request import Request

    from inference_factory.laya.desk import _open_local_request

    class RedirectHandler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(302)
            self.send_header("Location", "https://example.invalid/should-not-be-followed")
            self.end_headers()

        def log_message(self, fmt, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), RedirectHandler)
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        request = Request(f"http://127.0.0.1:{server.server_port}/redirect")
        with pytest.raises(LayaError, match="redirects are forbidden"):
            _open_local_request(request, timeout=2)
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)



def test_server_rechecks_clean_checkout_and_detects_head_change(tmp_path):
    import subprocess

    def git(*args: str) -> str:
        result = subprocess.run(
            ["git", "-C", str(tmp_path), *args],
            check=True,
            capture_output=True,
            text=True,
        )
        return result.stdout.strip()

    git("init")
    git("config", "user.email", "laya-test@example.invalid")
    git("config", "user.name", "Laya Test")
    source = tmp_path / "README.md"
    source.write_text("first\n", encoding="utf-8")
    git("add", "README.md")
    git("commit", "-m", "first")
    pinned_sha = git("rev-parse", "HEAD")

    server = object.__new__(LayaDeskServer)
    server.repo_root = tmp_path
    server.repo_sha = pinned_sha
    server.allow_submit_requested = True

    server.refresh_workspace_state()
    assert server.allow_submit is True
    assert server.workspace_clean is True

    source.write_text("dirty\n", encoding="utf-8")
    server.refresh_workspace_state()
    assert server.allow_submit is False
    assert server.submit_disabled_reason == (
        "workspace is dirty; commit/stash changes before queueing"
    )

    git("add", "README.md")
    git("commit", "-m", "changed head")
    server.refresh_workspace_state()
    assert server.allow_submit is False
    assert server.current_head_sha != pinned_sha
    assert "workspace HEAD changed" in server.submit_disabled_reason
