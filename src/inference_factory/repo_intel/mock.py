"""Deterministic mock RepoIntelligenceProvider for tests.

Canned, provenance-complete entries with per-mode status overrides so tests
can drive OK / PARTIAL / STALE / UNSUPPORTED_LANGUAGE / UNAVAILABLE behavior
without any external dependency.
"""

from __future__ import annotations

from inference_factory.repo_intel.provider import (
    REPO_INTEL_MODES,
    RepoIntelEntry,
    RepoIntelRequest,
    RepoIntelResponse,
)

DEFAULT_INDEX_VERSION = "mock-idx-1"


class MockRepoIntelligenceProvider:
    def __init__(
        self,
        *,
        entries: dict[str, tuple[RepoIntelEntry, ...]] | None = None,
        index_version: str = DEFAULT_INDEX_VERSION,
        snapshot_id: str = "mock-snap-1",
        snapshot_repo_sha: str | None = None,
        status_overrides: dict[str, str] | None = None,
    ) -> None:
        self._entries = entries or {}
        self._index_version = index_version
        self._snapshot_id = snapshot_id
        self._snapshot_repo_sha = snapshot_repo_sha
        bad = set((status_overrides or {}).values()) - {
            "OK", "UNSUPPORTED_LANGUAGE", "STALE", "PARTIAL", "UNAVAILABLE",
        }
        if bad:
            raise ValueError(f"unknown status override(s): {sorted(bad)}")
        self._overrides = status_overrides or {}
        self.queries: list[RepoIntelRequest] = []

    def query(self, request: RepoIntelRequest) -> RepoIntelResponse:
        self.queries.append(request)
        if request.mode not in REPO_INTEL_MODES:
            raise ValueError(f"unknown mode {request.mode!r}")
        status = self._overrides.get(request.mode)
        if status == "UNAVAILABLE":
            return RepoIntelResponse(
                request_id=request.request_id, status=status, repo_sha=request.repo_sha,
                notes="mock override: provider unavailable",
            )
        if status == "STALE" or (
            self._snapshot_repo_sha is not None and self._snapshot_repo_sha != request.repo_sha
        ):
            return RepoIntelResponse(
                request_id=request.request_id, status="STALE", repo_sha=request.repo_sha,
                index_version=self._index_version, snapshot_id=self._snapshot_id,
                staleness="stale",
                notes=(
                    f"snapshot bound to {self._snapshot_repo_sha} != requested "
                    f"{request.repo_sha}"
                ),
            )
        entries = self._entries.get(request.mode, ())
        if status == "UNSUPPORTED_LANGUAGE":
            return RepoIntelResponse(
                request_id=request.request_id, status=status, repo_sha=request.repo_sha,
                notes="mock override: unsupported language for this mode",
            )
        if status == "PARTIAL" or (not entries and status is None):
            return RepoIntelResponse(
                request_id=request.request_id, status=status or "PARTIAL",
                repo_sha=request.repo_sha, entries=entries,
                index_version=self._index_version, snapshot_id=self._snapshot_id,
                coverage="partial", staleness="current",
                notes="mock override: partial inventory" if status == "PARTIAL"
                else "no canned entries for this mode",
            )
        return RepoIntelResponse(
            request_id=request.request_id, status="OK", repo_sha=request.repo_sha,
            entries=entries, index_version=self._index_version,
            snapshot_id=self._snapshot_id, coverage="full", staleness="current",
        )
