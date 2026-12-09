"""ChatGPT data-export importer tests."""

from __future__ import annotations

import json
import zipfile

import pytest

from inference_factory.ledger.store import EventStore
from inference_factory.memory.archive import MemoryArchive
from inference_factory.memory.chatgpt_export import (
    ChatGPTExportError,
    ChatGPTExportImporter,
)


def _conversation(conversation_id="conversation-1", title="Miniature plans"):
    return {
        "id": conversation_id,
        "title": title,
        "create_time": 1_700_000_000,
        "current_node": "assistant-final",
        "mapping": {
            "root": {"id": "root", "message": None, "parent": None},
            "user-node": {
                "id": "user-node",
                "parent": "root",
                "message": {
                    "id": "message-user-1",
                    "author": {"role": "user", "name": None},
                    "create_time": 1_700_000_001,
                    "content": {
                        "content_type": "text",
                        "parts": ["Please remember the Miniature context map."],
                    },
                },
            },
            "analysis-node": {
                "id": "analysis-node",
                "parent": "user-node",
                "message": {
                    "id": "message-analysis",
                    "author": {"role": "assistant"},
                    "create_time": 1_700_000_002,
                    "metadata": {"channel": "analysis"},
                    "content": {"content_type": "text", "parts": ["hidden analysis text"]},
                },
            },
            "assistant-final": {
                "id": "assistant-final",
                "parent": "analysis-node",
                "message": {
                    "id": "message-assistant-1",
                    "author": {"role": "assistant", "name": None},
                    "create_time": 1_700_000_003,
                    "metadata": {"channel": "final"},
                    "content": {
                        "content_type": "text",
                        "parts": ["The final answer links goals to source evidence."],
                    },
                },
            },
            "assistant-alternative": {
                "id": "assistant-alternative",
                "parent": "user-node",
                "message": {
                    "id": "message-assistant-alt",
                    "author": {"role": "assistant"},
                    "create_time": 1_700_000_004,
                    "metadata": {"channel": "final"},
                    "content": {"content_type": "text", "parts": ["An abandoned alternative answer."]},
                },
            },
        },
    }


def _write_json(path, conversations):
    path.write_text(
        json.dumps(conversations, ensure_ascii=False),
        encoding="utf-8",
    )
    return path


def test_import_uses_current_conversation_branch_and_skips_hidden_analysis(tmp_path):
    path = _write_json(tmp_path / "conversations.json", [_conversation()])
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        importer = ChatGPTExportImporter(MemoryArchive(store))
        receipt = importer.import_file(path, project_id="miniature", language="en")
        assert receipt.conversation_count == 1
        assert receipt.message_node_count == 4
        assert receipt.imported_messages == 2
        assert receipt.skipped_messages == 2
        assert receipt.chunk_count == 1
        assert receipt.conversation_ids == ("conversation-1",)

        hits = MemoryArchive(store).search("context map", project_id="miniature")
        assert hits
        raw, _meta = store.get_artifact(hits[0].artifact_id)
        text = raw.decode("utf-8")
        assert "message_id=message-user-1" in text
        assert "message_id=message-assistant-1" in text
        assert "hidden analysis text" not in text
        assert "abandoned alternative" not in text
        assert "role=user" in text
        assert "role=assistant" in text
        assert hits[0].source_uri == "chatgpt://conversation/conversation-1"
    finally:
        store.close()


def test_import_zip_with_conversations_json(tmp_path):
    export = tmp_path / "chatgpt-export.zip"
    payload = json.dumps([_conversation()], ensure_ascii=False).encode("utf-8")
    with zipfile.ZipFile(export, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("account/conversations.json", payload)
        archive.writestr("readme.txt", "ignored")
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        receipt = ChatGPTExportImporter(MemoryArchive(store)).import_file(
            export, project_id="miniature"
        )
        assert receipt.imported_messages == 2
        assert receipt.chunk_count == 1
    finally:
        store.close()


def test_import_is_idempotent_for_same_export(tmp_path):
    path = _write_json(tmp_path / "conversations.json", [_conversation()])
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        importer = ChatGPTExportImporter(MemoryArchive(store))
        first = importer.import_file(path, project_id="miniature")
        second = importer.import_file(path, project_id="miniature")
        assert first.export_sha256 == second.export_sha256
        assert first.chunk_count == second.chunk_count == 1
        assert first.new_sources == 1
        assert second.new_sources == 0
        assert second.duplicate_sources == 1
        assert len(store.events_by_type("memory_source_saved")) == 1
    finally:
        store.close()


def test_large_russian_message_is_split_on_utf8_boundaries(tmp_path):
    conversation = {
        "id": "long-conversation",
        "title": "Long message",
        "messages": [
            {
                "id": "long-message",
                "author": {"role": "user"},
                "create_time": 1_700_000_001,
                "content": {"content_type": "text", "parts": ["Привет мир. " * 350]},
            }
        ],
    }
    path = _write_json(tmp_path / "conversations.json", [conversation])
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        receipt = ChatGPTExportImporter(MemoryArchive(store)).import_file(
            path, chunk_bytes=1024
        )
        assert receipt.imported_messages == 1
        assert receipt.chunk_count > 1
        for event in store.events_by_type("memory_source_saved"):
            assert event.payload["source_kind"] == "chat_export"
            assert event.payload["byte_count"] <= 1024
    finally:
        store.close()


@pytest.mark.parametrize("payload", [
    "not-json",
    "{}",
    "null",
    '{"conversations":"wrong-type"}',
])
def test_invalid_exports_are_rejected(tmp_path, payload):
    path = tmp_path / "bad.json"
    path.write_text(payload, encoding="utf-8")
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        with pytest.raises(ChatGPTExportError):
            ChatGPTExportImporter(MemoryArchive(store)).import_file(path)
        assert store.events_by_type("memory_source_saved") == []
    finally:
        store.close()


def test_zip_without_conversations_json_is_rejected(tmp_path):
    path = tmp_path / "wrong.zip"
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("other.json", "[]")
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        with pytest.raises(ChatGPTExportError):
            ChatGPTExportImporter(MemoryArchive(store)).import_file(path)
    finally:
        store.close()


def test_import_chatgpt_cli_then_memory_search(tmp_path, capsys):
    from inference_factory.cli.main import main

    export = _write_json(tmp_path / "conversations.json", [_conversation()])
    db = tmp_path / "memory.sqlite3"
    assert main([
        "memory", "import-chatgpt", str(export),
        "--db", str(db), "--project-id", "miniature", "--language", "en",
    ]) == 0
    receipt = json.loads(capsys.readouterr().out)
    assert receipt["imported_messages"] == 2

    assert main([
        "memory", "search", "source evidence",
        "--db", str(db), "--project-id", "miniature",
    ]) == 0
    assert "message-assistant-1" in capsys.readouterr().out
