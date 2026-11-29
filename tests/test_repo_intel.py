"""RepoIntelligenceProvider adapter tests: statuses, provenance, degradation."""

from __future__ import annotations

import pytest

from inference_factory.repo_intel.mock import MockRepoIntelligenceProvider
from inference_factory.repo_intel.provider import RepoIntelEntry, RepoIntelRequest
from inference_factory.repo_intel.studious_pancake import (
    AUDIT_BASIS_SHA,
    StudiousPancakeProvider,
)

SHA = "abc1234abcd"


def req(mode="symbols", *, paths=("src/a.py",), sha=SHA):
    return RepoIntelRequest(request_id="rq-1", repo_sha=sha, task_id="task-1",
                            mode=mode, paths=paths, created_at_unix=1)


def test_unknown_mode_fails_closed():
    with pytest.raises(ValueError):
        req(mode="whole_repo_dump")


def test_studious_absent_degrades_to_unavailable():
    provider = StudiousPancakeProvider(intelligence=None)
    assert provider.available is False
    response = provider.query(req())
    assert response.status == "UNAVAILABLE"
    assert response.entries == ()
    assert "not present locally" in response.notes
    assert AUDIT_BASIS_SHA[:12] in response.notes


def test_non_python_is_explicitly_unsupported():
    provider = StudiousPancakeProvider(intelligence=object())
    response = provider.query(req(paths=("src/a.rs", "src/b.cpp")))
    assert response.status == "UNSUPPORTED_LANGUAGE"
    assert "src/a.rs" in response.notes


class _FakeIntel:
    """Minimal stand-in with the documented external owner attributes."""

    class repo_manifest:  # noqa: N801 - mirrors external module attribute
        index_version = "snap-idx-7"
        repo_sha = SHA

    class repo_snapshot:  # noqa: N801
        snapshot_id = "snap-1"

    class repo_source:  # noqa: N801
        @staticmethod
        def lookup(paths=(), symbols=()):
            class _Item:
                path = paths[0] if paths else "src/a.py"
                symbol = symbols[0] if symbols else "func_a"
                byte_start = 0
                byte_end = 42
                content_hash = "aaa"
                manifest_ref = None
            return [_Item()]


def test_external_mapping_reports_ok_with_provenance():
    provider = StudiousPancakeProvider(intelligence=_FakeIntel)
    assert provider.available is True
    response = provider.query(req())
    assert response.status == "OK"
    assert response.index_version == "snap-idx-7"
    assert response.snapshot_id == "snap-1"
    assert response.coverage == "full"
    assert response.staleness == "current"
    assert response.entries[0].path == "src/a.py"
    assert response.entries[0].content_hash == "aaa"


def test_stale_snapshot_detected_by_sha_change():
    provider = StudiousPancakeProvider(intelligence=_FakeIntel)
    response = provider.query(req(sha="def5678cdef"))
    assert response.status == "STALE"
    assert response.staleness == "stale"
    assert "invalidates stale context" in response.notes


def test_mock_provider_records_queries():
    provider = MockRepoIntelligenceProvider()
    provider.query(req())
    provider.query(req(mode="related_tests"))
    assert [q.mode for q in provider.queries] == ["symbols", "related_tests"]


def test_mock_override_statuses():
    provider = MockRepoIntelligenceProvider(status_overrides={"symbols": "PARTIAL"})
    assert provider.query(req()).status == "PARTIAL"


def test_entry_requires_provenance():
    with pytest.raises(ValueError):
        RepoIntelEntry(path="src/a.py")  # no hash, no manifest ref
    with pytest.raises(ValueError):
        RepoIntelEntry(path="src/a.py", byte_start=5, byte_end=2, content_hash="h")
