from __future__ import annotations

import io
import zipfile

import pytest

from inference_factory.ledger.store import EventStore
from inference_factory.laya.knowledge_library import (
    KnowledgeImportError,
    build_knowledge_context,
    list_knowledge_sources,
    normalize_knowledge_source,
    search_knowledge_sources,
    store_knowledge_source,
    transcript_to_knowledge_source,
)


def test_markdown_import_preserves_provenance_and_redacts_api_secrets() -> None:
    raw = b"# Design\n\nUse the API key sk-ABCDEFGHIJKLMNOPQRSTUVWXYZ123456 for local tests."
    item = normalize_knowledge_source("design.md", raw, "document")
    assert item["source_filename"] == "design.md"
    assert item["source_sha256"]
    assert item["text_sha256"]
    assert "sk-ABCDEFGHIJKLMNOPQRSTUVWXYZ123456" not in item["text"]
    assert "[REDACTED_SECRET]" in item["text"]


def test_html_chat_import_discards_active_content() -> None:
    raw = b"<html><head><style>.secret{}</style></head><body><h1>Plan</h1><p>Build UI</p><script>alert(1)</script></body></html>"
    item = normalize_knowledge_source("chat.html", raw, "chatgpt")
    assert "Plan" in item["text"]
    assert "Build UI" in item["text"]
    assert "alert(1)" not in item["text"]
    assert ".secret" not in item["text"]


def test_html_source_import_preserves_code_as_non_executable_text() -> None:
    raw = b"<html><head><style>.panel{display:grid}</style></head><body><script>const app = true;</script></body></html>"
    item = normalize_knowledge_source("prototype.html", raw, "document")
    assert "<style>" in item["text"]
    assert ".panel{display:grid}" in item["text"]
    assert "const app = true;" in item["text"]


def test_chatgpt_export_mapping_extracts_role_labelled_messages() -> None:
    payload = b"""
    [
      {
        "title": "UI decisions",
        "mapping": {
          "u1": {"message": {"author": {"role": "user"}, "content": {"parts": ["Build a library tab"]}}},
          "a1": {"message": {"author": {"role": "assistant"}, "content": {"parts": ["Reuse Laya Desk"]}}}
        }
      }
    ]
    """
    item = normalize_knowledge_source("conversations.json", payload, "chatgpt")
    assert item["extractor"] == "chatgpt-chat-json"
    assert "[user]" in item["text"]
    assert "Build a library tab" in item["text"]
    assert "[assistant]" in item["text"]
    assert "Reuse Laya Desk" in item["text"]


def test_generic_chat_export_with_role_and_parts_is_supported() -> None:
    payload = b'{"messages":[{"role":"user","parts":[{"text":"Add search"}]},{"role":"assistant","content":"Use FTS"}]}'
    item = normalize_knowledge_source("deepseek.json", payload, "deepseek")
    assert "[user]" in item["text"]
    assert "Add search" in item["text"]
    assert "[assistant]" in item["text"]
    assert "Use FTS" in item["text"]


def test_docx_import_extracts_paragraph_text() -> None:
    xml = (
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        '<w:body><w:p><w:r><w:t>Project brief</w:t></w:r></w:p>'
        '<w:p><w:r><w:t>One PR</w:t></w:r></w:p></w:body></w:document>'
    ).encode()
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        archive.writestr("word/document.xml", xml)
    item = normalize_knowledge_source("brief.docx", buffer.getvalue(), "document")
    assert "Project brief" in item["text"]
    assert "One PR" in item["text"]


def test_library_store_search_and_bounded_context_are_idempotent() -> None:
    store = EventStore(":memory:")
    try:
        item = normalize_knowledge_source(
            "chat.md", b"Decision: add a source-aware Knowledge Studio tab.", "chatgpt"
        )
        first = store_knowledge_source(store, item, "a" * 40)
        second = store_knowledge_source(store, item, "a" * 40)
        assert first["created"] is True
        assert second["created"] is False
        rows = list_knowledge_sources(store)
        assert len(rows) == 1
        hits = search_knowledge_sources(store, "Knowledge Studio", limit=5)
        assert len(hits) == 1
        context = build_knowledge_context(store, [item["item_id"]])
        assert "untrusted source evidence" in context["context"]
        assert "Knowledge Studio" in context["context"]
        assert len(context["sources"]) == 1
    finally:
        store.close()


def test_video_transcript_is_converted_without_losing_source_hash_and_timing() -> None:
    item = transcript_to_knowledge_source({
        "document_id": "media-12345678",
        "source_filename": "meeting.mp4",
        "source_sha256": "a" * 64,
        "source_size_bytes": 1000,
        "segments": [
            {"start_ms": 1000, "end_ms": 2000, "source_text": "First decision", "translated_text_ru": "Первое решение"},
            {"start_ms": None, "end_ms": None, "source_text": "Second decision"},
        ],
    })
    assert item["source_provider"] == "video_transcript"
    assert item["source_sha256"] == "a" * 64
    assert "[1000-2000 ms]" in item["text"]
    assert "Первое решение" in item["text"]
    assert "[time-unavailable]" in item["text"]


@pytest.mark.parametrize("filename", ["archive.zip", "../unsafe.md", "unknown.exe"])
def test_unsupported_or_unsafe_source_is_rejected(filename: str) -> None:
    with pytest.raises(KnowledgeImportError):
        normalize_knowledge_source(filename, b"not allowed", "document")
