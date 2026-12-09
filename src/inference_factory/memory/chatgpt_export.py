"""Import user-selected ChatGPT data exports into the local MemoryArchive.

Supported inputs are the exported conversations.json file or a ZIP containing
one such file. No account API, cookies, browser session or network access is used.
"""

from __future__ import annotations

import hashlib
import json
import re
import zipfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from typing import Any
from urllib.parse import quote

from pydantic import Field

from inference_factory.contracts.base import VersionedModel
from inference_factory.memory.archive import MAX_SOURCE_BYTES, MemoryArchive

MAX_EXPORT_BYTES = 256 * 1024 * 1024
DEFAULT_CHUNK_BYTES = 64 * 1024
MAX_CHUNK_BYTES = 256 * 1024
_HIDDEN_ASSISTANT_CHANNELS = {
    "analysis", "justify", "confidence", "delegate_summary",
    "juicepred", "notification",
}
_ALLOWED_ROLES = {"user", "assistant", "tool"}


class ChatGPTExportError(ValueError):
    """The selected file is not a supported ChatGPT data export."""


class ChatGPTImportReceipt(VersionedModel):
    export_sha256: str
    conversation_count: int = Field(ge=0)
    message_node_count: int = Field(ge=0)
    imported_messages: int = Field(ge=0)
    skipped_messages: int = Field(ge=0)
    chunk_count: int = Field(ge=0)
    new_sources: int = Field(ge=0)
    duplicate_sources: int = Field(ge=0)
    conversation_ids: tuple[str, ...] = ()


def _flatten_text(value: Any) -> str:
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        return "".join(_flatten_text(part) for part in value)
    if isinstance(value, dict):
        for key in ("text", "transcript", "caption"):
            if isinstance(value.get(key), str):
                return value[key]
        if "parts" in value:
            return _flatten_text(value["parts"])
        if "text" in value:
            return _flatten_text(value["text"])
    return ""


def _safe_id(value: Any, *, fallback: str) -> str:
    raw = str(value or fallback).strip()
    safe = re.sub(r"[^A-Za-z0-9._-]+", "-", raw).strip("-")
    return safe[:100] or fallback


def _time_label(value: Any) -> str:
    try:
        timestamp = float(value)
        if timestamp <= 0:
            return "undated"
        return datetime.fromtimestamp(timestamp, timezone.utc).isoformat()
    except (TypeError, ValueError, OverflowError, OSError):
        return "undated"


def _split_utf8(text: str, max_bytes: int) -> list[str]:
    chunks: list[str] = []
    current: list[str] = []
    size = 0
    for char in text:
        char_size = len(char.encode("utf-8"))
        if char_size > max_bytes:
            raise ChatGPTExportError("chunk budget is too small for a Unicode code point")
        if current and size + char_size > max_bytes:
            chunks.append("".join(current))
            current = []
            size = 0
        current.append(char)
        size += char_size
    if current:
        chunks.append("".join(current))
    return chunks


def _read_export(path: Path) -> tuple[bytes, str]:
    if not path.is_file():
        raise ChatGPTExportError(f"export file does not exist: {path}")
    if path.stat().st_size <= 0 or path.stat().st_size > MAX_EXPORT_BYTES:
        raise ChatGPTExportError(
            f"export size must be between 1 and {MAX_EXPORT_BYTES} bytes"
        )

    if zipfile.is_zipfile(path):
        try:
            with zipfile.ZipFile(path, "r") as archive:
                matches = [
                    item for item in archive.infolist()
                    if not item.is_dir()
                    and PurePosixPath(item.filename).name == "conversations.json"
                ]
                if len(matches) != 1:
                    raise ChatGPTExportError(
                        "ZIP must contain exactly one conversations.json file"
                    )
                item = matches[0]
                if not 0 < item.file_size <= MAX_EXPORT_BYTES:
                    raise ChatGPTExportError(
                        "conversations.json exceeds the uncompressed size limit"
                    )
                ratio = item.file_size / max(1, item.compress_size)
                if ratio > 1000:
                    raise ChatGPTExportError(
                        "suspicious ZIP compression ratio; refusing to expand archive"
                    )
                raw = archive.read(item)
        except (OSError, zipfile.BadZipFile, RuntimeError) as exc:
            raise ChatGPTExportError("unable to read ChatGPT export ZIP") from exc
    else:
        raw = path.read_bytes()
        if len(raw) > MAX_EXPORT_BYTES:
            raise ChatGPTExportError("JSON export exceeds the size limit")

    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise ChatGPTExportError("export is not valid UTF-8") from exc
    return raw, text



def _ordered_message_nodes(conversation: dict[str, Any]) -> list[dict[str, Any]]:
    mapping = conversation.get("mapping")
    if isinstance(mapping, dict):
        current_node = conversation.get("current_node")
        if current_node is not None and str(current_node) in mapping:
            path: list[dict[str, Any]] = []
            seen: set[str] = set()
            node_id = str(current_node)
            while node_id and node_id not in seen:
                seen.add(node_id)
                node = mapping.get(node_id)
                if not isinstance(node, dict):
                    break
                path.append(node)
                parent = node.get("parent")
                node_id = str(parent) if parent is not None else ""
            return list(reversed(path))

        indexed = list(enumerate(mapping.values()))

        def sort_key(pair: tuple[int, Any]) -> tuple[int, float, int]:
            index, node = pair
            message = node.get("message") if isinstance(node, dict) else None
            value = message.get("create_time") if isinstance(message, dict) else None
            try:
                return (0, float(value), index)
            except (TypeError, ValueError):
                return (1, float(index), index)

        indexed.sort(key=sort_key)
        return [node for _index, node in indexed if isinstance(node, dict)]

    messages = conversation.get("messages")
    if isinstance(messages, list):
        return [node for node in messages if isinstance(node, dict)]
    raise ChatGPTExportError("conversation does not contain a mapping or messages list")


def _iter_messages(conversation: dict[str, Any]) -> tuple[list[tuple[str, str]], int, int]:
    nodes = _ordered_message_nodes(conversation)

    fragments: list[tuple[str, str]] = []
    imported = 0
    skipped = 0
    for node in nodes:
        if not isinstance(node, dict):
            skipped += 1
            continue
        message = node.get("message") or node
        if not isinstance(message, dict):
            skipped += 1
            continue
        author = message.get("author") or {}
        if not isinstance(author, dict):
            author = {}
        role = str(author.get("role") or message.get("role") or "unknown").casefold()
        if role not in _ALLOWED_ROLES:
            skipped += 1
            continue

        metadata = message.get("metadata") or {}
        if not isinstance(metadata, dict):
            metadata = {}
        channel = str(
            metadata.get("channel")
            or message.get("channel")
            or ""
        ).casefold()
        if role == "assistant" and channel in _HIDDEN_ASSISTANT_CHANNELS:
            skipped += 1
            continue

        content = _flatten_text(message.get("content", ""))
        if not content.strip():
            skipped += 1
            continue

        message_id = _safe_id(
            message.get("id") or node.get("id"), fallback="unknown-message"
        )
        parent_id = _safe_id(node.get("parent"), fallback="root")
        author_name = _safe_id(author.get("name"), fallback=role)
        timestamp = _time_label(message.get("create_time"))
        recipient = _safe_id(message.get("recipient"), fallback="all")
        header = (
            f"[message_id={message_id} | parent={parent_id} | role={role} "
            f"| author={author_name} | time={timestamp} | recipient={recipient}]\n"
        )
        fragments.append((header, content.strip()))
        imported += 1
    return fragments, imported, skipped


class ChatGPTExportImporter:
    """Import a selected ChatGPT JSON/ZIP data export using MemoryArchive."""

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
    ) -> ChatGPTImportReceipt:
        source = Path(path)
        if not 1024 <= chunk_bytes <= min(MAX_SOURCE_BYTES, MAX_CHUNK_BYTES):
            raise ChatGPTExportError("chunk_bytes must be between 1024 and 262144")

        raw, export_text = _read_export(source)
        export_sha = hashlib.sha256(raw).hexdigest()
        try:
            data = json.loads(export_text)
        except json.JSONDecodeError as exc:
            raise ChatGPTExportError("export is not valid ChatGPT conversation JSON") from exc

        if isinstance(data, dict) and isinstance(data.get("conversations"), list):
            conversations = data["conversations"]
        elif isinstance(data, list):
            conversations = data
        else:
            raise ChatGPTExportError(
                "expected an exported conversations.json array"
            )

        conversation_ids: list[str] = []
        message_node_count = 0
        imported_messages = 0
        skipped_messages = 0
        chunk_count = 0
        new_sources = 0
        duplicate_sources = 0

        for conversation_index, conversation in enumerate(conversations):
            if not isinstance(conversation, dict):
                skipped_messages += 1
                continue
            conversation_id = _safe_id(
                conversation.get("id"), fallback=f"conversation-{conversation_index}"
            )
            title = " ".join(
                str(conversation.get("title") or "Untitled conversation").split()
            )[:140]
            try:
                fragments, imported, skipped = _iter_messages(conversation)
            except ChatGPTExportError:
                skipped_messages += 1
                continue

            mapping = conversation.get("mapping")
            if isinstance(mapping, dict):
                message_node_count += sum(
                    1 for node in mapping.values()
                    if isinstance(node, dict) and isinstance(node.get("message"), dict)
                )
            elif isinstance(conversation.get("messages"), list):
                message_node_count += len(conversation["messages"])

            imported_messages += imported
            skipped_messages += skipped
            if not fragments:
                continue
            conversation_ids.append(conversation_id)

            chunk: list[str] = []
            chunk_size = 0
            chunk_index = 0

            def flush() -> None:
                nonlocal chunk, chunk_size, chunk_index
                nonlocal chunk_count, new_sources, duplicate_sources
                if not chunk:
                    return
                chunk_index += 1
                content = "\n\n".join(chunk)
                source_title = (
                    f"ChatGPT — {title} — {conversation_id[:24]} — "
                    f"chunk {chunk_index:04d}"
                )[:200]
                uri_id = quote(conversation_id, safe="._-")
                receipt = self._archive.capture_text(
                    source_kind="chat_export",
                    title=source_title,
                    text=content,
                    source_uri=f"chatgpt://conversation/{uri_id}",
                    project_id=project_id,
                    language=language,
                    tags=tuple(dict.fromkeys(
                        ("chatgpt", *tags, f"conversation:{conversation_id[:40]}",
                         f"export:{export_sha[:12]}")
                    )),
                    actor=actor,
                )
                chunk_count += 1
                if receipt.created:
                    new_sources += 1
                else:
                    duplicate_sources += 1
                chunk = []
                chunk_size = 0

            for header, body in fragments:
                header_size = len(header.encode("utf-8"))
                body_budget = max(1, chunk_bytes - header_size - 16)
                parts = _split_utf8(body, body_budget)
                for part_index, part in enumerate(parts, start=1):
                    prefix = header.rstrip("\n")
                    if len(parts) > 1:
                        prefix += f" | part={part_index}/{len(parts)}"
                    fragment = prefix + "\n" + part
                    fragment_size = len(fragment.encode("utf-8"))
                    if fragment_size > chunk_bytes:
                        raise ChatGPTExportError(
                            "message fragment exceeds configured chunk size"
                        )
                    if chunk and chunk_size + fragment_size + 2 > chunk_bytes:
                        flush()
                    chunk.append(fragment)
                    chunk_size += fragment_size + (2 if len(chunk) > 1 else 0)
            flush()

        return ChatGPTImportReceipt(
            export_sha256=export_sha,
            conversation_count=len(conversations),
            message_node_count=message_node_count,
            imported_messages=imported_messages,
            skipped_messages=skipped_messages,
            chunk_count=chunk_count,
            new_sources=new_sources,
            duplicate_sources=duplicate_sources,
            conversation_ids=tuple(conversation_ids),
        )


__all__ = [
    "ChatGPTExportError",
    "ChatGPTExportImporter",
    "ChatGPTImportReceipt",
    "DEFAULT_CHUNK_BYTES",
    "MAX_EXPORT_BYTES",
]
