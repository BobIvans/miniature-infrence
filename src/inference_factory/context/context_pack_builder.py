"""Context pack builder: the smallest useful context per worker (INF-071/072).

Assembles a hash-bound, provenance-complete context pack for one task: exact
repo SHA, symbols/ranges, dependency and reverse-dependency closures, related
tests, recent diffs, accepted patterns, task scope/ChangeIntent, and tool
schemas only when explicitly requested. Every block carries provenance
(source ref, content hash, repo SHA, relevance, freshness). Whole-repo dumps
are impossible by construction (byte budget + typed blocks).

Provider responses drive the repository-derived blocks; when the provider is
UNAVAILABLE (the normal offline case) the pack still assembles from local,
deterministic blocks and records the degraded provenance explicitly.
"""

from __future__ import annotations

import hashlib
import json

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel
from inference_factory.memory.archive import MemoryArchive, MemoryHit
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
    "memory_evidence",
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
    goal_id: str | None = None
    repo_sha: str = Field(min_length=7)
    owned_paths: tuple[str, ...] = ()
    owned_symbols: tuple[str, ...] = ()
    change_intent_summary: str | None = None
    accepted_patterns: tuple[str, ...] = ()
    include_tool_schemas: bool = False
    tool_schemas_json: str | None = None
    include_memory: bool = False
    memory_query: str | None = None
    memory_project_id: str | None = None
    memory_source_kinds: tuple[str, ...] = ()
    memory_limit: int = Field(default=5, ge=1, le=20)
    budget_bytes: int = Field(default=16_000, ge=256)

    @model_validator(mode="after")
    def _check_tools(self) -> "PackRequest":
        if self.include_tool_schemas and not self.tool_schemas_json:
            raise ValueError("include_tool_schemas requires tool_schemas_json")
        if self.include_memory and not (self.memory_query or "").strip():
            raise ValueError("include_memory requires memory_query")
        if not self.include_memory and self.memory_query:
            raise ValueError("memory_query requires include_memory=True")
        return self


class ContextPack(VersionedModel):
    pack_id: str = Field(description="'pack-' + sha256[:32] over canonical pack content")
    request_id: str
    task_id: str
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
        expected = pack_hash(self.repo_sha, self.task_id, self.blocks)
        if expected != self.pack_id:
            raise ValueError("pack_id does not match pack content (hash-bound)")
        if self.total_bytes != sum(b.bytes for b in self.blocks):
            raise ValueError("total_bytes mismatch")
        return self


def pack_hash(repo_sha: str, task_id: str, blocks: tuple[ContextPackBlock, ...]) -> str:
    payload = {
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
    "memory_evidence": 0.85,
}


class ContextPackBuilder:
    def __init__(
        self,
        provider: RepoIntelligenceProvider | None,
        *,
        memory_archive: MemoryArchive | None = None,
        max_bytes: int = 16_000,
    ) -> None:
        self._provider = provider
        self._memory_archive = memory_archive
        self._max_bytes = max_bytes

    def build(self, request: PackRequest, *, now: int) -> ContextPack:
        budget = min(self._max_bytes, request.budget_bytes)
        blocks: list[ContextPackBlock] = []
        provider_statuses: list[str] = []
        notes: list[str] = []

        blocks.append(self._task_scope_block(request))

        if request.include_tool_schemas:
            blocks.append(self._tool_schemas_block(request))

        if request.include_memory:
            if self._memory_archive is None:
                notes.append("memory_evidence: local memory archive unavailable")
            else:
                memory_blocks, memory_note = self._memory_blocks(request)
                blocks.extend(memory_blocks)
                if memory_note:
                    notes.append(memory_note)

        for block_type in ("symbols", "dep_closure", "reverse_dep_closure",
                           "related_tests", "recent_diffs", "accepted_patterns"):
            mode = _MODE_FOR_BLOCK[block_type]
            response = self._query_provider(request, mode, now)
            if response is None:
                notes.append(f"{block_type}: provider unavailable (offline normal case)")
                continue
            provider_statuses.append(response.status)
            block = self._block_from_response(block_type, request, response, now)
            if block is not None:
                blocks.append(block)

        selected, truncated = _fit_budget(blocks, budget)
        pack_id = pack_hash(request.repo_sha, request.task_id, tuple(selected))
        return ContextPack(
            pack_id=pack_id,
            request_id=request.request_id,
            task_id=request.task_id,
            repo_sha=request.repo_sha,
            blocks=tuple(selected),
            total_bytes=sum(b.bytes for b in selected),
            budget_bytes=budget,
            truncated=truncated,
            provider_statuses=tuple(provider_statuses),
            notes="; ".join(notes),
            created_at_unix=now,
        )

    # ----------------------------------------------------------------- blocks
    def _task_scope_block(self, request: PackRequest) -> ContextPackBlock:
        content = json.dumps(
            {
                "task_id": request.task_id,
                "goal_id": request.goal_id,
                "repo_sha": request.repo_sha,
                "owned_paths": sorted(request.owned_paths),
                "owned_symbols": sorted(request.owned_symbols),
                "change_intent_summary": request.change_intent_summary,
            },
            sort_keys=True,
            indent=2,
        )
        return self._local_block(
            "task_scope", f"task scope {request.task_id}", content, request.repo_sha
        )

    def _tool_schemas_block(self, request: PackRequest) -> ContextPackBlock:
        return self._local_block(
            "tool_schemas", "tool schemas (explicitly requested)",
            request.tool_schemas_json or "{}", request.repo_sha,
        )

    def _local_block(self, block_type: str, title: str, content: str,
                     repo_sha: str) -> ContextPackBlock:
        return ContextPackBlock(
            block_type=block_type,
            title=title,
            content=content,
            bytes=len(content.encode("utf-8")),
            provenance=BlockProvenance(
                source_ref=f"local:{block_type}",
                repo_sha=repo_sha,
                content_hash=hashlib.sha256(content.encode("utf-8")).hexdigest()[:32],
                relevance=_DEFAULT_RELEVANCE[block_type],
                freshness="current",
                provider_status="LOCAL",
            ),
        )


    def _memory_blocks(
        self, request: PackRequest
    ) -> tuple[list[ContextPackBlock], str | None]:
        """Build source-linked local memory blocks; never call an LLM/provider."""
        if self._memory_archive is None or not request.memory_query:
            return [], None

        hits = self._memory_archive.search(
            request.memory_query,
            project_id=request.memory_project_id,
            source_kinds=request.memory_source_kinds,
            limit=request.memory_limit,
        )
        if not hits:
            return [], "memory_evidence: no lexical source matches"

        blocks: list[ContextPackBlock] = []
        for hit in hits:
            excerpt = self._memory_archive.relevant_excerpt(
                hit,
                request.memory_query,
                max_bytes=1_200,
            )
            content = json.dumps(
                {
                    "source_id": hit.source_id,
                    "source_kind": hit.source_kind,
                    "title": hit.title,
                    "source_uri": hit.source_uri,
                    "project_id": hit.project_id,
                    "language": hit.language,
                    "tags": list(hit.tags),
                    "artifact_id": hit.artifact_id,
                    "content_sha256": hit.content_sha256,
                    "excerpt": excerpt,
                    "retrieval_mode": "deterministic_lexical",
                },
                ensure_ascii=False,
                sort_keys=True,
                indent=2,
            )
            blocks.append(ContextPackBlock(
                block_type="memory_evidence",
                title=f"memory: {hit.title}",
                content=content,
                bytes=len(content.encode("utf-8")),
                provenance=BlockProvenance(
                    source_ref=f"memory:{hit.source_id}:{hit.artifact_id}",
                    repo_sha=request.repo_sha,
                    content_hash=hit.content_sha256,
                    index_version="memory-lexical-v1",
                    relevance=min(1.0, max(0.0, hit.score / 4.0)),
                    freshness="unknown",
                    provider_status="LOCAL_MEMORY",
                ),
            ))
        return blocks, None

    def _query_provider(self, request: PackRequest, mode: str, now: int) -> RepoIntelResponse | None:
        if self._provider is None:
            return None
        if mode not in REPO_INTEL_MODES:  # defensive; impossible by construction
            return None
        return self._provider.query(
            RepoIntelRequest(
                request_id=f"{request.request_id}:{mode}",
                repo_sha=request.repo_sha,
                task_id=request.task_id,
                goal_id=request.goal_id,
                mode=mode,
                paths=request.owned_paths,
                symbols=request.owned_symbols,
                budget_bytes=request.budget_bytes,
                created_at_unix=now,
            )
        )

    def _block_from_response(
        self, block_type: str, request: PackRequest, response: RepoIntelResponse, now: int
    ) -> ContextPackBlock | None:
        status = response.status
        if status == "UNAVAILABLE":
            return None  # noted by caller
        entries = sorted(response.entries, key=lambda e: (e.path, e.symbol or ""))
        body = {
            "status": status,
            "coverage": response.coverage,
            "staleness": response.staleness,
            "index_version": response.index_version,
            "entries": [e.model_dump(mode="json") for e in entries],
            "notes": response.notes,
        }
        if status == "UNSUPPORTED_LANGUAGE" and not entries:
            return None  # nothing usable for this language; recorded in notes
        content = json.dumps(body, sort_keys=True, indent=2)
        freshness = "stale" if (status == "STALE" or response.staleness == "stale") else "current"
        return ContextPackBlock(
            block_type=block_type,
            title=f"{block_type} @ {request.repo_sha[:12]}",
            content=content,
            bytes=len(content.encode("utf-8")),
            provenance=BlockProvenance(
                source_ref=f"repo_intel:{response.request_id}",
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
    """Deterministic fit: mandatory blocks first (task_scope), then by
    descending relevance; ties broken by BLOCK_TYPES order. Anything that no
    longer fits is dropped (truncated=True) — never a whole-repo dump."""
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
