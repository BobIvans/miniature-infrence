"""Integrity and scope tests for the Studious context-capsule consumer."""

from __future__ import annotations

import hashlib
import json

import pytest

from inference_factory.repo_intel.studious_capsule import (
    CAPSULE_SCHEMA,
    CapsuleError,
    load_capsule,
)

REPO_SHA = "a" * 40


def _write_capsule(tmp_path, *, content="def answer():\n    return 42\n",
                   resolution="FULL", repo_sha=REPO_SHA, status="FRESH",
                   freshness="FRESH"):
    source_bytes = content.encode("utf-8")
    blob_sha = hashlib.sha256(source_bytes).hexdigest()
    included = {
        "path": "src/example.py",
        "blob_sha256": blob_sha,
        "bytes": len(source_bytes),
        "resolution": resolution,
        "token_estimate": 10,
    }
    envelope = {
        "schema": "studious.repo-graph.v1",
        "task": "inspect example",
        "task_type": "architecture",
        "repo_sha": repo_sha,
        "graph_generation": "g-1",
        "freshness": {"status": freshness},
        "status": status,
        "budget_tokens": 2000,
        "included_refs": [included],
    }
    payload = {
        "schema": CAPSULE_SCHEMA,
        "envelope": envelope,
        "contents": {"src/example.py": content},
    }
    canonical = json.dumps(payload, sort_keys=True, indent=1).encode("utf-8")
    payload["pack_sha256"] = hashlib.sha256(canonical).hexdigest()
    path = tmp_path / "capsule.json"
    path.write_text(json.dumps(payload, sort_keys=True, indent=1) + "\n",
                    encoding="utf-8")
    return path, payload


def test_verified_full_capsule_is_rendered_with_sha_provenance(tmp_path):
    path, payload = _write_capsule(tmp_path)
    capsule = load_capsule(path, expected_repo_sha=REPO_SHA)
    rendered = capsule.render()
    assert capsule.pack_sha256 == payload["pack_sha256"]
    assert capsule.repo_sha == REPO_SHA
    assert "src/example.py" in rendered
    assert "source_blob_sha256" in rendered


def test_tampered_content_is_rejected(tmp_path):
    path, _ = _write_capsule(tmp_path)
    data = json.loads(path.read_text(encoding="utf-8"))
    data["contents"]["src/example.py"] = "changed"
    path.write_text(json.dumps(data, sort_keys=True, indent=1), encoding="utf-8")
    with pytest.raises(CapsuleError, match="pack_sha256 verification"):
        load_capsule(path, expected_repo_sha=REPO_SHA)


def test_wrong_repo_sha_is_rejected(tmp_path):
    path, _ = _write_capsule(tmp_path)
    with pytest.raises(CapsuleError, match="repository SHA mismatch"):
        load_capsule(path, expected_repo_sha="b" * 40)


@pytest.mark.parametrize("bad_path", ["../secret.txt", "/etc/passwd", "src\\..\\secret"])
def test_unsafe_paths_are_rejected(tmp_path, bad_path):
    path, payload = _write_capsule(tmp_path)
    payload["envelope"]["included_refs"][0]["path"] = bad_path
    payload["contents"] = {bad_path: "secret"}
    unsigned = dict(payload)
    unsigned.pop("pack_sha256")
    payload["pack_sha256"] = hashlib.sha256(
        json.dumps(unsigned, sort_keys=True, indent=1).encode()
    ).hexdigest()
    path.write_text(json.dumps(payload, sort_keys=True, indent=1), encoding="utf-8")
    with pytest.raises(CapsuleError, match="unsafe|canonical"):
        load_capsule(path, expected_repo_sha=REPO_SHA)


@pytest.mark.parametrize(("status", "freshness"), [("STALE", "STALE"), ("FRESH", "STALE")])
def test_stale_graph_is_rejected(tmp_path, status, freshness):
    path, _ = _write_capsule(tmp_path, status=status, freshness=freshness)
    with pytest.raises(CapsuleError, match="freshness|usable"):
        load_capsule(path, expected_repo_sha=REPO_SHA)


def test_full_content_hash_is_checked_even_after_outer_hash_is_recomputed(tmp_path):
    path, payload = _write_capsule(tmp_path)
    payload["envelope"]["included_refs"][0]["blob_sha256"] = "0" * 64
    unsigned = dict(payload)
    unsigned.pop("pack_sha256")
    payload["pack_sha256"] = hashlib.sha256(
        json.dumps(unsigned, sort_keys=True, indent=1).encode()
    ).hexdigest()
    path.write_text(json.dumps(payload, sort_keys=True, indent=1), encoding="utf-8")
    with pytest.raises(CapsuleError, match="full source hash mismatch"):
        load_capsule(path, expected_repo_sha=REPO_SHA)


def test_render_byte_budget_is_enforced(tmp_path):
    path, _ = _write_capsule(tmp_path, content="x" * 400)
    capsule = load_capsule(path, expected_repo_sha=REPO_SHA)
    with pytest.raises(CapsuleError, match="byte budget"):
        capsule.render(max_bytes=100)
