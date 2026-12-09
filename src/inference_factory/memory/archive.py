"""Local-first, provenance-preserving text memory over the canonical EventStore.

This deterministic lexical MVP does not call an LLM, perform semantic search,
or upload data. Raw source bytes are immutable artifacts; searchable metadata is
recorded in the existing append-only event ledger.
"""

from __future__ import annotations

import hashlib
import json
import re
from typing import Any, Literal
from urllib.parse import urlsplit, urlunsplit

from pydantic import Field

from inference_factory.contracts.base import VersionedModel
from inference_factory.ledger.store import EventStore, LedgerError

SourceKind = Literal[
    "chat_export",
    "telegram_export",
    "note",
    "transcript",
    "browser_capture",
    "github_reference",
    "document",
]

_TOKEN_RE = re.compile(r"[^\W_]+", flags=re.UNICODE)
_SOURCE_KINDS = {
    "chat_export", "telegram_export", "note", "transcript",
    "browser_capture", "github_reference", "document",
}
MAX_SOURCE_BYTES = 512 * 1024
MAX_SCAN_EVENTS = 10_000


class MemoryIntegrityError(LedgerError):
    """Stored source bytes no longer match their recorded SHA-256."""


class MemorySourceReceipt(VersionedModel):
    source_id: str
    artifact_id: str
    content_sha256: str
    byte_count: int = Field(ge=1)
    event_id: int = Field(ge=1)
    created: bool


class MemoryHit(VersionedModel):
    source_id: str
    source_kind: str
    title: str
    source_uri: str | None = None
    project_id: str | None = None
    language: str
    tags: tuple[str, ...] = ()
    artifact_id: str
    content_sha256: str
    byte_count: int = Field(ge=1)
    created_at_unix: int = Field(ge=0)
    score: float = Field(ge=0)
    excerpt: str


class MemoryCapsuleBlock(VersionedModel):
    source_id: str
    artifact_id: str
    title: str
    source_uri: str | None = None
    excerpt: str
    bytes: int = Field(ge=1)


class MemoryCapsule(VersionedModel):
    capsule_id: str
    query: str
    blocks: tuple[MemoryCapsuleBlock, ...]
    total_bytes: int = Field(ge=0)
    budget_bytes: int = Field(ge=256)
    truncated: bool = False
    retrieval_mode: str = "deterministic_lexical"

    def as_markdown(self) -> str:
        sections = [f"# Context capsule: {self.query}"]
        for block in self.blocks:
            source = f"{block.source_id} / {block.artifact_id}"
            if block.source_uri:
                source += f" / {block.source_uri}"
            sections.append(
                f"## {block.title}\n\nSource: {source}\n\n{block.excerpt}"
            )
        return "\n\n---\n\n".join(sections) + "\n"


def _tokens(text: str) -> tuple[str, ...]:
    return tuple(
        token.casefold()
        for token in _TOKEN_RE.findall(text)
        if len(token) > 1
    )


def _safe_uri(value: str | None) -> str | None:
    """Remove credentials, query strings and fragments before persisting a URI."""
    if not value:
        return None
    cleaned = value.strip()
    parts = urlsplit(cleaned)
    if not parts.scheme:
        return cleaned[:500]
    try:
        host = parts.hostname or ""
        if parts.port:
            host = f"{host}:{parts.port}"
    except ValueError as exc:
        raise ValueError("source_uri contains an invalid port") from exc
    return urlunsplit((parts.scheme, host, parts.path, "", ""))[:500]


def _stable_json(value: dict[str, Any]) -> bytes:
    return json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")


class MemoryArchive:
    """Capture, lexically search and package explicit text sources locally.

    EventStore remains the sole durable event/task/artifact authority. Memory
    records use typed events and a bounded derived index in event payloads.
    """

    def __init__(
        self, store: EventStore, *, max_source_bytes: int = MAX_SOURCE_BYTES
    ) -> None:
        if max_source_bytes < 1:
            raise ValueError("max_source_bytes must be positive")
        self._store = store
        self._max_source_bytes = max_source_bytes

    def capture_text(
        self,
        *,
        source_kind: SourceKind,
        title: str,
        text: str,
        source_uri: str | None = None,
        project_id: str | None = None,
        language: str = "und",
        tags: tuple[str, ...] = (),
        actor: str = "user",
    ) -> MemorySourceReceipt:
        normalized_title = " ".join(title.split())[:200]
        if not normalized_title:
            raise ValueError("title must not be empty")
        if not text or not text.strip():
            raise ValueError("text must not be empty")
        raw = text.encode("utf-8")
        if len(raw) > self._max_source_bytes:
            raise ValueError(
                f"source is {len(raw)} bytes; maximum is {self._max_source_bytes}"
            )
        if source_kind not in _SOURCE_KINDS:
            raise ValueError(f"unsupported source_kind: {source_kind}")

        clean_uri = _safe_uri(source_uri)
        clean_tags = tuple(
            dict.fromkeys(
                " ".join(tag.split())[:64] for tag in tags if tag.strip()
            )
        )[:20]
        clean_project = (project_id or "").strip()[:100] or None
        clean_language = (language or "und").strip().casefold()[:24]
        content_sha = hashlib.sha256(raw).hexdigest()
        identity = {
            "content_sha256": content_sha,
            "source_kind": source_kind,
            "title": normalized_title,
            "source_uri": clean_uri,
            "project_id": clean_project,
        }
        source_id = "mem-" + hashlib.sha256(_stable_json(identity)).hexdigest()[:24]

        artifact_id = self._store.store_artifact(
            content=raw,
            kind="memory-source-text",
            meta={
                "source_id": source_id,
                "source_kind": source_kind,
                "content_sha256": content_sha,
                "privacy": "local_plaintext_database",
            },
        )
        terms = tuple(dict.fromkeys(
            _tokens(f"{normalized_title} {' '.join(clean_tags)} {text}")
        ))
        payload = {
            "source_id": source_id,
            "source_kind": source_kind,
            "title": normalized_title,
            "source_uri": clean_uri,
            "project_id": clean_project,
            "language": clean_language,
            "tags": list(clean_tags),
            "artifact_id": artifact_id,
            "content_sha256": content_sha,
            "byte_count": len(raw),
            "terms": list(terms[:4096]),
            "excerpt": text.strip()[:800],
        }
        event_id, created = self._store.append(
            type="memory_source_saved",
            actor=actor,
            payload=payload,
            idempotency_key=f"memory-source:{source_id}",
        )
        return MemorySourceReceipt(
            source_id=source_id,
            artifact_id=artifact_id,
            content_sha256=content_sha,
            byte_count=len(raw),
            event_id=event_id,
            created=created,
        )

    def search(
        self,
        query: str,
        *,
        project_id: str | None = None,
        source_kinds: tuple[str, ...] = (),
        limit: int = 20,
        scan_limit: int = MAX_SCAN_EVENTS,
    ) -> tuple[MemoryHit, ...]:
        query_terms = set(_tokens(query))
        if not query_terms:
            raise ValueError("query must contain at least one searchable word")
        if not 1 <= limit <= 100:
            raise ValueError("limit must be between 1 and 100")
        if not 1 <= scan_limit <= MAX_SCAN_EVENTS:
            raise ValueError(f"scan_limit must be between 1 and {MAX_SCAN_EVENTS}")

        retired = {
            event.payload.get("source_id")
            for event in self._store.events_by_type(
                "memory_source_retired", limit=scan_limit
            )
        }
        candidates: list[MemoryHit] = []
        for event in self._store.events_by_type(
            "memory_source_saved", limit=scan_limit
        ):
            item = event.payload
            if item.get("source_id") in retired:
                continue
            if project_id and item.get("project_id") != project_id:
                continue
            if source_kinds and item.get("source_kind") not in source_kinds:
                continue

            terms = set(item.get("terms", ()))
            title_terms = set(_tokens(item.get("title", "")))
            tag_terms = set(_tokens(" ".join(item.get("tags", ()))))
            matched = query_terms & (terms | title_terms | tag_terms)
            if not matched:
                continue
            score = sum(
                4.0 if term in title_terms
                else 3.0 if term in tag_terms
                else 1.0
                for term in matched
            ) / len(query_terms)
            candidates.append(MemoryHit(
                source_id=item["source_id"],
                source_kind=item["source_kind"],
                title=item["title"],
                source_uri=item.get("source_uri"),
                project_id=item.get("project_id"),
                language=item.get("language", "und"),
                tags=tuple(item.get("tags", ())),
                artifact_id=item["artifact_id"],
                content_sha256=item["content_sha256"],
                byte_count=item["byte_count"],
                created_at_unix=event.ts_unix,
                score=score,
                excerpt=item.get("excerpt", ""),
            ))
        candidates.sort(
            key=lambda hit: (-hit.score, -hit.created_at_unix, hit.source_id)
        )
        return tuple(candidates[:limit])


    def read_verified_source(self, hit: MemoryHit) -> str:
        """Read a retrieved source only after re-verifying artifact identity and SHA-256."""
        raw, meta = self._store.get_artifact(hit.artifact_id)
        if meta.get("source_id") not in (None, hit.source_id):
            raise MemoryIntegrityError(
                f"artifact/source identity mismatch for {hit.source_id}"
            )
        if hashlib.sha256(raw).hexdigest() != hit.content_sha256:
            raise MemoryIntegrityError(
                f"source hash mismatch for {hit.source_id}"
            )
        try:
            return raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise MemoryIntegrityError(
                f"source is no longer valid UTF-8 for {hit.source_id}"
            ) from exc


    def relevant_excerpt(
        self,
        hit: MemoryHit,
        query: str,
        *,
        max_bytes: int = 1_200,
    ) -> str:
        """Return the highest-overlap source paragraphs within a strict UTF-8 byte limit."""
        if not 128 <= max_bytes <= 16 * 1024:
            raise ValueError("max_bytes must be between 128 and 16384")
        query_terms = set(_tokens(query))
        if not query_terms:
            raise ValueError("query must contain at least one searchable word")

        source_text = self.read_verified_source(hit)
        paragraphs = [
            paragraph.strip()
            for paragraph in re.split(r"\n\s*\n", source_text)
            if paragraph.strip()
        ]
        ranked = []
        for index, paragraph in enumerate(paragraphs):
            overlap = len(query_terms & set(_tokens(paragraph)))
            if overlap:
                ranked.append((overlap, -index, paragraph))
        ranked.sort(reverse=True)
        if not ranked and paragraphs:
            ranked = [(0, 0, paragraphs[0])]

        selected: list[str] = []
        used = 0
        for _overlap, _position, paragraph in ranked:
            separator = 2 if selected else 0
            remaining = max_bytes - used - separator
            if remaining <= 0:
                break
            encoded = paragraph.encode("utf-8")
            if len(encoded) > remaining:
                # Trim only on Unicode code-point boundaries.
                clipped = []
                clipped_bytes = 0
                for char in paragraph:
                    width = len(char.encode("utf-8"))
                    if clipped_bytes + width > remaining:
                        break
                    clipped.append(char)
                    clipped_bytes += width
                if clipped:
                    selected.append("".join(clipped))
                break
            selected.append(paragraph)
            used += separator + len(encoded)
        return "\n\n".join(selected)

    def build_capsule(
        self,
        query: str,
        *,
        budget_bytes: int = 8_000,
        project_id: str | None = None,
        limit: int = 10,
    ) -> MemoryCapsule:
        if not 256 <= budget_bytes <= 64 * 1024:
            raise ValueError("budget_bytes must be between 256 and 65536")
        hits = self.search(query, project_id=project_id, limit=limit)
        remaining = budget_bytes
        blocks: list[MemoryCapsuleBlock] = []
        truncated = False
        query_terms = set(_tokens(query))

        for hit in hits:
            raw, _meta = self._store.get_artifact(hit.artifact_id)
            if hashlib.sha256(raw).hexdigest() != hit.content_sha256:
                raise MemoryIntegrityError(
                    f"source hash mismatch for {hit.source_id}"
                )
            source_text = raw.decode("utf-8")
            paragraphs = [
                paragraph.strip()
                for paragraph in re.split(r"\n\s*\n", source_text)
                if paragraph.strip()
            ]
            scored = []
            for index, paragraph in enumerate(paragraphs):
                overlap = len(query_terms & set(_tokens(paragraph)))
                if overlap:
                    scored.append((overlap, -index, paragraph))
            scored.sort(reverse=True)
            if not scored and source_text.strip():
                scored = [(0, 0, source_text.strip())]

            for _score, _position, paragraph in scored:
                header = f"[{hit.source_id}] {hit.title}\n"
                block_text = header + paragraph
                block_bytes = len(block_text.encode("utf-8"))
                if block_bytes > remaining:
                    truncated = True
                    continue
                blocks.append(MemoryCapsuleBlock(
                    source_id=hit.source_id,
                    artifact_id=hit.artifact_id,
                    title=hit.title,
                    source_uri=hit.source_uri,
                    excerpt=paragraph,
                    bytes=block_bytes,
                ))
                remaining -= block_bytes

        canonical = {
            "query": query,
            "blocks": [block.model_dump(mode="json") for block in blocks],
            "budget_bytes": budget_bytes,
        }
        capsule_id = "ctx-" + hashlib.sha256(
            _stable_json(canonical)
        ).hexdigest()[:24]
        return MemoryCapsule(
            capsule_id=capsule_id,
            query=query,
            blocks=tuple(blocks),
            total_bytes=sum(block.bytes for block in blocks),
            budget_bytes=budget_bytes,
            truncated=truncated,
        )

    def retire_source(
        self, source_id: str, *, actor: str = "user", reason: str
    ) -> int:
        """Hide a source from retrieval; this is not a physical/privacy purge."""
        if not source_id.startswith("mem-") or not reason.strip():
            raise ValueError("source_id and non-empty reason are required")
        event_id, _created = self._store.append(
            type="memory_source_retired",
            actor=actor,
            payload={
                "source_id": source_id,
                "reason": reason.strip()[:300],
            },
            idempotency_key=f"memory-source-retired:{source_id}",
        )
        return event_id


__all__ = [
    "MemoryArchive",
    "MemoryCapsule",
    "MemoryCapsuleBlock",
    "MemoryHit",
    "MemoryIntegrityError",
    "MemorySourceReceipt",
    "SourceKind",
]
