"""Import user-selected Telegram Desktop JSON exports into MemoryArchive.

No Telegram account API, session token, network access or live polling is used.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from pydantic import Field

from inference_factory.contracts.base import VersionedModel
from inference_factory.memory.archive import MAX_SOURCE_BYTES, MemoryArchive

MAX_EXPORT_BYTES = 128 * 1024 * 1024
DEFAULT_CHUNK_BYTES = 64 * 1024


class TelegramExportError(ValueError):
    """The selected file is not a supported Telegram Desktop JSON export."""


class TelegramImportReceipt(VersionedModel):
    export_sha256: str
    chat_title: str
    total_records: int = Field(ge=0)
    imported_messages: int = Field(ge=0)
    skipped_records: int = Field(ge=0)
    chunk_count: int = Field(ge=0)
    new_sources: int = Field(ge=0)
    duplicate_sources: int = Field(ge=0)
    source_ids: tuple[str, ...] = ()


def _flatten_telegram_text(value: Any) -> str:
    """Flatten Telegram's string-or-entity-list text representation."""
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        return "".join(_flatten_telegram_text(part) for part in value)
    if isinstance(value, dict):
        return _flatten_telegram_text(value.get("text", ""))
    return ""


def _safe_label(value: Any, *, fallback: str) -> str:
    text = " ".join(str(value or fallback).replace("\x00", " ").split())
    return text[:120] or fallback


def _split_utf8(text: str, max_bytes: int) -> list[str]:
    """Split on Unicode code-point boundaries without exceeding max_bytes."""
    chunks: list[str] = []
    current: list[str] = []
    size = 0
    for char in text:
        char_size = len(char.encode("utf-8"))
        if char_size > max_bytes:
            raise TelegramExportError(
                "chunk budget is too small for a Unicode code point"
            )
        if current and size + char_size > max_bytes:
            chunks.append("".join(current))
            current = []
            size = 0
        current.append(char)
        size += char_size
    if current:
        chunks.append("".join(current))
    return chunks


def _iter_message_fragments(
    messages: list[dict[str, Any]], *, chunk_bytes: int
) -> tuple[list[tuple[str, str, str]], int, int]:
    """Return (header, body, message_id) fragments and imported/skipped counts."""
    fragments: list[tuple[str, str, str]] = []
    imported = 0
    skipped = 0
    for record in messages:
        if not isinstance(record, dict) or record.get("type", "message") != "message":
            skipped += 1
            continue
        body = _flatten_telegram_text(record.get("text", "")).strip()
        if not body:
            skipped += 1
            continue
        message_id = _safe_label(record.get("id"), fallback="unknown")
        date = _safe_label(
            record.get("date") or record.get("date_unixtime"), fallback="undated"
        )
        sender = _safe_label(
            record.get("from") or record.get("actor"), fallback="unknown sender"
        )
        prefix = f"[message_id={message_id} | date={date} | sender={sender}]\n"
        body_budget = max(1, chunk_bytes - len(prefix.encode("utf-8")) - 40)
        pieces = _split_utf8(body, body_budget)
        for index, piece in enumerate(pieces, start=1):
            suffix = f" [part={index}/{len(pieces)}]" if len(pieces) > 1 else ""
            fragments.append((prefix.rstrip("\n") + suffix + "\n", piece, message_id))
        imported += 1
    return fragments, imported, skipped


class TelegramExportImporter:
    """Chunk a selected Telegram Desktop JSON export into MemoryArchive records."""

    def __init__(self, archive: MemoryArchive) -> None:
        self._archive = archive

    def import_file(
        self,
        path: str | Path,
        *,
        project_id: str | None = None,
        language: str = "und",
        tags: tuple[str, ...] = (),
        chunk_bytes: int = DEFAULT_CHUNK_BYTES,
        actor: str = "user",
    ) -> TelegramImportReceipt:
        source = Path(path)
        size = source.stat().st_size
        if size <= 0 or size > MAX_EXPORT_BYTES:
            raise TelegramExportError(
                f"export size must be between 1 and {MAX_EXPORT_BYTES} bytes"
            )
        if not 1024 <= chunk_bytes <= min(MAX_SOURCE_BYTES, 256 * 1024):
            raise TelegramExportError("chunk_bytes must be between 1024 and 262144")
        raw = source.read_bytes()
        export_sha = hashlib.sha256(raw).hexdigest()
        try:
            data = json.loads(raw.decode("utf-8-sig"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise TelegramExportError("file is not valid UTF-8 Telegram JSON") from exc
        if not isinstance(data, dict) or not isinstance(data.get("messages"), list):
            raise TelegramExportError(
                "expected a Telegram Desktop export with a messages array"
            )

        chat_title = _safe_label(data.get("name"), fallback="Telegram chat")
        records = data["messages"]
        fragments, imported_count, skipped_count = _iter_message_fragments(
            records, chunk_bytes=chunk_bytes
        )

        source_ids: list[str] = []
        new_sources = 0
        duplicate_sources = 0
        chunk: list[str] = []
        chunk_size = 0
        chunk_ids: list[str] = []
        chunk_index = 0

        def flush() -> None:
            nonlocal chunk, chunk_size, chunk_ids, chunk_index
            nonlocal new_sources, duplicate_sources
            if not chunk:
                return
            chunk_index += 1
            first_id = chunk_ids[0]
            last_id = chunk_ids[-1]
            title = (
                f"Telegram — {chat_title} — chunk {chunk_index:04d} "
                f"(messages {first_id}..{last_id})"
            )[:200]
            receipt = self._archive.capture_text(
                source_kind="telegram_export",
                title=title,
                text="\n\n".join(chunk),
                project_id=project_id,
                language=language,
                tags=tuple(dict.fromkeys(
                    ("telegram", *tags, f"export:{export_sha[:12]}")
                )),
                actor=actor,
            )
            source_ids.append(receipt.source_id)
            if receipt.created:
                new_sources += 1
            else:
                duplicate_sources += 1
            chunk = []
            chunk_size = 0
            chunk_ids = []

        for header, body, message_id in fragments:
            combined = header + body
            combined_size = len(combined.encode("utf-8"))
            if chunk and chunk_size + combined_size + 2 > chunk_bytes:
                flush()
            if combined_size > chunk_bytes:
                raise TelegramExportError(
                    "message fragment exceeds configured chunk size"
                )
            chunk.append(combined)
            chunk_size += combined_size + (2 if len(chunk) > 1 else 0)
            chunk_ids.append(message_id)
        flush()

        return TelegramImportReceipt(
            export_sha256=export_sha,
            chat_title=chat_title,
            total_records=len(records),
            imported_messages=imported_count,
            skipped_records=skipped_count,
            chunk_count=len(source_ids),
            new_sources=new_sources,
            duplicate_sources=duplicate_sources,
            source_ids=tuple(source_ids),
        )


__all__ = [
    "DEFAULT_CHUNK_BYTES",
    "MAX_EXPORT_BYTES",
    "TelegramExportError",
    "TelegramExportImporter",
    "TelegramImportReceipt",
]
