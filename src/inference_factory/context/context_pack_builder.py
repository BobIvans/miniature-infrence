"""Context pack builder: the smallest useful context per worker (INF-071/072).

Assembles a hash-bound, provenance-complete context pack for one task and one
repository. A multi-repository task builds one pack per pinned repository SHA;
the pack identity includes repository_id so equal Git SHAs cannot alias.
"""
from __future__ import annotations

import hashlib
import json

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel
from inference_factory.repo_intel.provider import (
    REPO_INTEL_MODES,
    RepoIntelRequest,
    RepoIntelResponse,
    RepoIntelligenceProvider,
)

BLOCK_TYPES = (
    "task_scope",
    "symbols",
    "dep_closure",
    "reverse_dep_closure",
    "related_tests",
    "recent_diffs",
    "accepted_patterns",
    "tool_schemas",
)

_MODE_FOR_BLOCK = {
    "symbols": "symbols",
    "dep_closure": "dependency_closure",
    "reverse_dep_closure": "reverse_dependency_closure",
    "related_tests": "related_tests",
    "recent_diffs": "recent_diffs",
    "accepted_patterns": "coverage",
}


class BlockProvenance(VersionedModel):
    source_ref: str = Field(min_length=1)
    repo_sha: str = Field(min_length=7)
    content_hash: str
    index_version: str | None = None
    relevance: float = Field(ge=0.0, le=1.0)
    freshness: str = Field(default="unknown", description="current | stale | unknown")
    provider_status: str = Field(description="RepoIntel status backing this block")


class ContextPackBlock(VersionedModel):
    block_type: str
    title: str
    content: str
    bytes: int = Field(ge=1)
    provenance: BlockProvenance

    @model_validator(mode="after")
    def _check(self) -> "ContextPackBlock":
        if self.block_type not in BLOCK_TYPES:
            raise ValueError(f"unknown block_type {self.block_type!r}; known: {BLOCK_TYPES}")
        if len(self.content.encode("utf-8")) != self.bytes:
            raise ValueError("bytes must equal the utf-8 length of content")
        return self


class PackRequest(VersionedModel):
    request_id: str = Field(min_length=1)
    task_id: str = Field(min_length=1)
    repository_id: str = Field(default="studious-pancake", min_length=1)
    goal_id: str | None = None
    goal: str = ""
    repo_sha: str = Field(min_length=7)
    owned_paths: tuple[str, ...] = ()
    owned_symbols: tuple[str, ...] = ()
    change_intent_summary: str | None = None
    accepted_patterns: tuple[str, ...] = ()
    include_tool_schemas: bool = False
    tool_schemas_json: str | None = None
    budget_bytes: int = Field(default=16_000, ge=256)

    @model_validator(mode="after")
    def _check_tools(self) -> "PackRequest":
        if self.include_tool_schemas and not self.tool_schemas_json:
            raise ValueError("include_tool_schemas requires tool_schemas_json")
        return self


class ContextPack(VersionedModel):
    pack_id: str = Field(description="'pack-' + sha256[:32] over canonical pack content")
    request_id: str
    task_id: str
    repository_id: str = "studious-pancake"
    repo_sha: str
    blocks: tuple[ContextPackBlock, ...] = Field(min_length=1)
    total_bytes: int = Field(ge=1)
    budget_bytes: int = Field(ge=256)
    truncated: bool = False
    provider_statuses: tuple[str, ...] = ()
    notes: str = ""
    created_at_unix: int = Field(ge=0)

    @model_validator(mode="after")
    def _hash_bound(self) -> "ContextPack":
        expected = pack_hash(
            self.repo_sha, self.task_id, self.blocks, repository_id=self.repository_id
        )
        if expected != self.pack_id:
            raise ValueError("pack_id does not match pack content (hash-bound)")
        if self.total_bytes != sum(b.bytes for b in self.blocks):
            raise ValueError("total_bytes mismatch")
        return self


def pack_hash(
    repo_sha: str,
    task_id: str,
    blocks: tuple[ContextPackBlock, ...],
    *,
    repository_id: str = "studious-pancake",
) -> str:
    payload = {
        "repository_id": repository_id,
        "repo_sha": repo_sha,
        "task_id": task_id,
        "blocks": [
            {
                "block_type": b.block_type,
                "title": b.title,
                "content": b.content,
                "provenance": b.provenance.model_dump(mode="json"),
            }
            for b in blocks
        ],
    }
    blob = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return "pack-" + hashlib.sha256(blob).hexdigest()[:32]


_DEFAULT_RELEVANCE = {
    "task_scope": 1.0,
    "symbols": 0.9,
    "dep_closure": 0.8,
    "reverse_dep_closure": 0.7,
    "related_tests": 0.8,
    "recent_diffs": 0.6,
    "accepted_patterns": 0.5,
    "tool_schemas": 0.95,
}


class ContextPackBuilder:
    def __init__(
        self,
        provider: RepoIntelligenceProvider | None,
        *,
        max_bytes: int = 16_000,
    ) -> None:
        self._provider = provider
        self._max_bytes = max_bytes

    def build(self, request: PackRequest, *, now: int) -> ContextPack:
        budget = min(self._max_bytes, request.budget_bytes)
        blocks: list[ContextPackBlock] = []
        provider_statuses: list[str] = []
        notes: list[str] = []

        blocks.append(self._task_scope_block(request))

        if request.include_tool_schemas:
            blocks.append(self._tool_schemas_block(request))

        for block_type in (
            "symbols", "dep_closure", "reverse_dep_closure",
            "related_tests", "recent_diffs", "accepted_patterns",
        ):
            mode = _MODE_FOR_BLOCK[block_type]
            response = self._query_provider(request, mode, now)
            if response is None:
                notes.append(f"{block_type}: provider unavailable (offline normal case)")
                continue
            provider_statuses.append(response.status)
            block = self._block_from_response(block_type, request, response)
            if block is not None:
                blocks.append(block)

        selected, truncated = _fit_budget(blocks, budget)
        pack_id = pack_hash(
            request.repo_sha, request.task_id, tuple(selected),
            repository_id=request.repository_id,
        )
        return ContextPack(
            pack_id=pack_id,
            request_id=request.request_id,
            task_id=request.task_id,
            repository_id=request.repository_id,
            repo_sha=request.repo_sha,
            blocks=tuple(selected),
            total_bytes=sum(b.bytes for b in selected),
            budget_bytes=budget,
            truncated=truncated,
            provider_statuses=tuple(provider_statuses),
            notes="; ".join(notes),
            created_at_unix=now,
        )

    def _task_scope_block(self, request: PackRequest) -> ContextPackBlock:
        content = json.dumps(
            {
                "task_id": request.task_id,
                "goal_id": request.goal_id,
                "repository_id": request.repository_id,
                "repo_sha": request.repo_sha,
                "owned_paths": sorted(request.owned_paths),
                "owned_symbols": sorted(request.owned_symbols),
                "change_intent_summary": request.change_intent_summary,
            },
            sort_keys=True,
            indent=2,
        )
        return self._local_block(
            "task_scope", f"task scope {request.task_id}", content, request
        )

    def _tool_schemas_block(self, request: PackRequest) -> ContextPackBlock:
        return self._local_block(
            "tool_schemas", "tool schemas (explicitly requested)",
            request.tool_schemas_json or "{}", request,
        )

    def _local_block(
        self, block_type: str, title: str, content: str, request: PackRequest
    ) -> ContextPackBlock:
        return ContextPackBlock(
            block_type=block_type,
            title=title,
            content=content,
            bytes=len(content.encode("utf-8")),
            provenance=BlockProvenance(
                source_ref=f"local:{request.repository_id}:{block_type}",
                repo_sha=request.repo_sha,
                content_hash=hashlib.sha256(content.encode("utf-8")).hexdigest()[:32],
                relevance=_DEFAULT_RELEVANCE[block_type],
                freshness="current",
                provider_status="LOCAL",
            ),
        )

    def _query_provider(
        self, request: PackRequest, mode: str, now: int
    ) -> RepoIntelResponse | None:
        if self._provider is None:
            return None
        if mode not in REPO_INTEL_MODES:
            return None
        return self._provider.query(
            RepoIntelRequest(
                request_id=f"{request.request_id}:{mode}",
                repository_id=request.repository_id,
                repo_sha=request.repo_sha,
                task_id=request.task_id,
                goal_id=request.goal_id,
                goal=request.goal,
                mode=mode,
                paths=request.owned_paths,
                symbols=request.owned_symbols,
                budget_bytes=max(256, request.budget_bytes // 2),
                created_at_unix=now,
            )
        )

    def _block_from_response(
        self, block_type: str, request: PackRequest, response: RepoIntelResponse
    ) -> ContextPackBlock | None:
        status = response.status
        if status == "UNAVAILABLE":
            return None
        entries = sorted(response.entries, key=lambda e: (e.path, e.symbol or ""))
        body = {
            "repository_id": response.repository_id,
            "repo_sha": response.repo_sha,
            "snapshot_id": response.snapshot_id,
            "status": status,
            "coverage": response.coverage,
            "staleness": response.staleness,
            "index_version": response.index_version,
            "entries": [e.model_dump(mode="json") for e in entries],
            "graph_data": response.graph_data,
            "context_text": response.context_text,
            "notes": response.notes,
        }
        if status == "UNSUPPORTED_LANGUAGE" and not entries and not response.graph_data:
            return None
        content = json.dumps(body, sort_keys=True, ensure_ascii=False)
        freshness = "stale" if (status == "STALE" or response.staleness == "stale") else "current"
        return ContextPackBlock(
            block_type=block_type,
            title=f"{block_type} · {request.repository_id} @ {request.repo_sha[:12]}",
            content=content,
            bytes=len(content.encode("utf-8")),
            provenance=BlockProvenance(
                source_ref=f"repo_intel:{response.repository_id}:{response.request_id}",
                repo_sha=request.repo_sha,
                content_hash=hashlib.sha256(content.encode("utf-8")).hexdigest()[:32],
                index_version=response.index_version,
                relevance=_DEFAULT_RELEVANCE[block_type] * (0.5 if status != "OK" else 1.0),
                freshness=freshness,
                provider_status=status,
            ),
        )


def _fit_budget(
    blocks: list[ContextPackBlock], budget: int
) -> tuple[list[ContextPackBlock], bool]:
    """Deterministic fit: mandatory blocks first, then relevance; no whole-repo dump."""
    mandatory = [b for b in blocks if b.block_type == "task_scope"]
    rest = [b for b in blocks if b.block_type != "task_scope"]
    order = {name: i for i, name in enumerate(BLOCK_TYPES)}
    rest.sort(key=lambda b: (-b.provenance.relevance, order.get(b.block_type, 99), b.title))
    selected = list(mandatory)
    used = sum(b.bytes for b in selected)
    truncated = False
    for block in rest:
        if used + block.bytes <= budget:
            selected.append(block)
            used += block.bytes
        else:
            truncated = True
    selected.sort(key=lambda b: order.get(b.block_type, 99))
    return selected, truncated
