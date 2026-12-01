"""RepoIntelligenceProvider contract (INF-071 / MVP-004).

A thin, read-only, versioned interface over the canonical Studious Pancake
repository-intelligence layer. The gap map's MVP integration contract binds
this adapter:

- every request carries the exact repo SHA, task ID, constraints (budget) and
  the requested context mode;
- every response carries path/symbol/range, byte-hash or manifest reference,
  index version, coverage and staleness;
- missing language support, partial inventory, stale index and oversized graph
  groups are returned explicitly (never silently degraded);
- no second repository code graph is created here — this package is an
  interface, not an index.
"""

from __future__ import annotations

from typing import Protocol

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel

REPO_INTEL_STATUSES = (
    "OK",
    "UNSUPPORTED_LANGUAGE",
    "STALE",
    "PARTIAL",
    "UNAVAILABLE",
)

REPO_INTEL_MODES = (
    "symbols",
    "dependency_closure",
    "reverse_dependency_closure",
    "related_tests",
    "recent_diffs",
    "coverage",
)

SUPPORTED_LANGUAGES = (".py",)


class RepoIntelRequest(VersionedModel):
    request_id: str = Field(min_length=1)
    repo_sha: str = Field(min_length=7, description="exact commit the query is bound to")
    task_id: str = Field(min_length=1)
    goal_id: str | None = None
    mode: str = Field(description=f"one of {REPO_INTEL_MODES}")
    paths: tuple[str, ...] = ()
    symbols: tuple[str, ...] = ()
    budget_bytes: int = Field(default=16_000, ge=1)
    context_mode: str = Field(default="task", description="requested context mode (gap map)")
    created_at_unix: int = Field(ge=0)

    @model_validator(mode="after")
    def _check_mode(self) -> "RepoIntelRequest":
        if self.mode not in REPO_INTEL_MODES:
            raise ValueError(f"unknown mode {self.mode!r}; known: {REPO_INTEL_MODES}")
        return self


class RepoIntelEntry(VersionedModel):
    """One provenance-complete result item."""

    path: str = Field(min_length=1)
    symbol: str | None = None
    byte_start: int | None = Field(default=None, ge=0)
    byte_end: int | None = Field(default=None, ge=0)
    content_hash: str | None = None
    manifest_ref: str | None = None

    @model_validator(mode="after")
    def _check(self) -> "RepoIntelEntry":
        if (self.byte_start is None) != (self.byte_end is None):
            raise ValueError("byte range requires both start and end")
        if self.byte_start is not None and self.byte_end < self.byte_start:
            raise ValueError("byte_end must be >= byte_start")
        if self.content_hash is None and self.manifest_ref is None:
            raise ValueError("every entry needs a content hash or manifest reference")
        return self


class RepoIntelResponse(VersionedModel):
    request_id: str
    status: str
    repo_sha: str
    entries: tuple[RepoIntelEntry, ...] = ()
    index_version: str | None = None
    snapshot_id: str | None = None
    coverage: str = Field(default="unknown", description="full | partial | unknown")
    staleness: str = Field(default="unknown", description="current | stale | unknown")
    notes: str = ""

    @model_validator(mode="after")
    def _check(self) -> "RepoIntelResponse":
        if self.status not in REPO_INTEL_STATUSES:
            raise ValueError(f"unknown status {self.status!r}; known: {REPO_INTEL_STATUSES}")
        return self


class RepoIntelligenceProvider(Protocol):
    """Read-only provider boundary. Implementations must never mutate repo or
    index state and must never fabricate entries."""

    def query(self, request: RepoIntelRequest) -> RepoIntelResponse: ...
