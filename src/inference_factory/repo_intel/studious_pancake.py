"""Read-only adapter to the Studious Pancake repository-intelligence owners.

Audit basis: BobIvans/studious-pancake ``main`` at 0a0c8ad9b58d866eab3e8dbac5e7b9d6c241fb54
(reviewed 2026-11-29; re-fetch the current SHA before any hardware-phase
integration). The external ``intelligence`` package is NOT vendored in this
repository — when it is absent locally (the normal offline case here) this
adapter degrades to explicit ``UNAVAILABLE`` responses. It never fetches from
the network, never builds a competing graph and never writes to repo state.

Mapping (defensive ``getattr`` use because the external module is optional):
- ``repo_source``  → symbols / closure queries (Python AST only; other
  suffixes are ``UNSUPPORTED_LANGUAGE`` — mirror of the external contract),
- ``repo_snapshot``/``repo_manifest`` → snapshot id + index version + staleness,
- ``repo_history``  → stale detection on base-SHA change,
- ``repo_coverage`` → partial coverage is reported as partial/unknown, never
  as analyzed.
"""

from __future__ import annotations

from inference_factory.repo_intel.provider import (
    SUPPORTED_LANGUAGES,
    RepoIntelRequest,
    RepoIntelResponse,
)

AUDIT_BASIS_SHA = "0a0c8ad9b58d866eab3e8dbac5e7b9d6c241fb54"


class StudiousPancakeProvider:
    """Thin read-only boundary to the external ``intelligence`` package."""

    def __init__(self, intelligence=None) -> None:
        if intelligence is None:
            try:  # pragma: no cover - absent in this repository (normal case)
                import intelligence  # type: ignore[import-not-found]
            except ImportError:
                intelligence = None
        self._intelligence = intelligence

    @property
    def available(self) -> bool:
        return self._intelligence is not None

    # -------------------------------------------------------------------- query
    def query(self, request: RepoIntelRequest) -> RepoIntelResponse:
        if self._intelligence is None:
            return self._unavailable(request)
        non_python = [p for p in request.paths if not p.endswith(SUPPORTED_LANGUAGES)]
        if non_python:
            return RepoIntelResponse(
                request_id=request.request_id,
                status="UNSUPPORTED_LANGUAGE",
                repo_sha=request.repo_sha,
                notes=(
                    "non-Python paths are explicitly unsupported by the canonical "
                    f"Python AST source: {sorted(set(non_python))}"
                ),
            )
        return self._query_external(request)

    # ----------------------------------------------------------------- internals
    def _unavailable(self, request: RepoIntelRequest) -> RepoIntelResponse:
        return RepoIntelResponse(
            request_id=request.request_id,
            status="UNAVAILABLE",
            repo_sha=request.repo_sha,
            notes=(
                "Studious Pancake src/intelligence is not present locally (the normal "
                "offline case in this repository); audit basis "
                f"{AUDIT_BASIS_SHA[:12]}. No competing graph is built here."
            ),
        )

    def _query_external(self, request: RepoIntelRequest) -> RepoIntelResponse:
        intel = self._intelligence
        snapshot = getattr(intel, "repo_snapshot", None)
        source = getattr(intel, "repo_source", None)
        history = getattr(intel, "repo_history", None)
        coverage = getattr(intel, "repo_coverage", None)

        snapshot_id = None
        index_version = None
        snapshot_sha = None
        if snapshot is not None and hasattr(snapshot, "snapshot_id"):
            snapshot_id = str(getattr(snapshot, "snapshot_id"))
        manifest = getattr(intel, "repo_manifest", None)
        if manifest is not None:
            index_version = (
                str(getattr(manifest, "index_version"))
                if hasattr(manifest, "index_version") else None
            )
            snapshot_sha = (
                str(getattr(manifest, "repo_sha"))
                if hasattr(manifest, "repo_sha") else None
            )

        stale = bool(snapshot_sha and snapshot_sha != request.repo_sha)
        if stale:
            return RepoIntelResponse(
                request_id=request.request_id,
                status="STALE",
                repo_sha=request.repo_sha,
                snapshot_id=snapshot_id,
                index_version=index_version,
                staleness="stale",
                notes=(
                    f"index bound to {snapshot_sha} != requested {request.repo_sha}; "
                    "repo_history invalidates stale context on base-SHA change"
                ),
            )

        entries = self._map_entries(source, request)
        partial = coverage is not None and hasattr(coverage, "partial_paths")
        return RepoIntelResponse(
            request_id=request.request_id,
            status="PARTIAL" if (partial or not entries) else "OK",
            repo_sha=request.repo_sha,
            entries=tuple(entries),
            snapshot_id=snapshot_id,
            index_version=index_version,
            coverage="partial" if partial else ("full" if entries else "unknown"),
            staleness="current",
            notes="" if entries else "no mapped entries from external intelligence API",
        )

    @staticmethod
    def _map_entries(source, request: RepoIntelRequest) -> list:
        from inference_factory.repo_intel.provider import RepoIntelEntry

        if source is None:
            return []
        lookup = getattr(source, "lookup", None)
        if not callable(lookup):
            return []
        raw = lookup(paths=request.paths, symbols=request.symbols) or []
        entries: list[RepoIntelEntry] = []
        for item in raw:
            path = str(getattr(item, "path", "") or "")
            if not path:
                continue
            entries.append(
                RepoIntelEntry(
                    path=path,
                    symbol=getattr(item, "symbol", None),
                    byte_start=getattr(item, "byte_start", None),
                    byte_end=getattr(item, "byte_end", None),
                    content_hash=getattr(item, "content_hash", None),
                    manifest_ref=getattr(item, "manifest_ref", None),
                )
            )
        return entries
