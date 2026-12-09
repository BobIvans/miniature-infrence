"""Telegram Desktop export import tests."""

from __future__ import annotations

import json

import pytest

from inference_factory.ledger.store import EventStore
from inference_factory.memory.archive import MemoryArchive
from inference_factory.memory.telegram_export import (
    TelegramExportError,
    TelegramExportImporter,
)


def _export(path, messages):
    path.write_text(
        json.dumps({"name": "Miniature work chat", "type": "personal_chat",
                    "id": 123, "messages": messages}, ensure_ascii=False),
        encoding="utf-8",
    )
    return path


def test_import_mixed_telegram_text_preserves_message_provenance(tmp_path):
    path = _export(tmp_path / "result.json", [
        {"id": 1, "type": "message", "date": "2026-12-09T08:00:00",
         "from": "Ivan", "text": ["Build ", {"type": "bold", "text": "memory"}]},
        {"id": 2, "type": "message", "date": "2026-12-09T08:01:00",
         "from": "Agent", "text": "Add source-linked retrieval."},
        {"id": 3, "type": "service", "date": "2026-12-09T08:02:00",
         "text": "group photo changed"},
        {"id": 4, "type": "message", "date": "2026-12-09T08:03:00",
         "from": "Ivan", "text": ""},
    ])
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        importer = TelegramExportImporter(MemoryArchive(store))
        receipt = importer.import_file(path, project_id="miniature", language="en")
        assert receipt.chat_title == "Miniature work chat"
        assert receipt.total_records == 4
        assert receipt.imported_messages == 2
        assert receipt.skipped_records == 2
        assert receipt.chunk_count == 1
        hits = MemoryArchive(store).search("source linked retrieval", project_id="miniature")
        assert hits
        assert "message_id=2" in hits[0].excerpt
        raw, _meta = store.get_artifact(hits[0].artifact_id)
        assert b"message_id=1" in raw
        assert b"message_id=2" in raw
    finally:
        store.close()


def test_import_is_idempotent_for_same_export(tmp_path):
    path = _export(tmp_path / "result.json", [
        {"id": 7, "type": "message", "date": "2026-12-09",
         "from": "Ivan", "text": "Persistent memory and task recovery."},
    ])
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        importer = TelegramExportImporter(MemoryArchive(store))
        first = importer.import_file(path, project_id="miniature")
        second = importer.import_file(path, project_id="miniature")
        assert first.source_ids == second.source_ids
        assert first.new_sources == 1
        assert second.new_sources == 0
        assert second.duplicate_sources == 1
        assert len(store.events_by_type("memory_source_saved")) == 1
    finally:
        store.close()


def test_large_message_is_split_on_utf8_boundaries(tmp_path):
    path = _export(tmp_path / "result.json", [
        {"id": 11, "type": "message", "date": "2026-12-09",
         "from": "Ivan", "text": "Привет мир. " * 400},
    ])
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        receipt = TelegramExportImporter(MemoryArchive(store)).import_file(
            path, chunk_bytes=1024
        )
        assert receipt.imported_messages == 1
        assert receipt.chunk_count > 1
        for source_id in receipt.source_ids:
            event = next(
                e for e in store.events_by_type("memory_source_saved")
                if e.payload["source_id"] == source_id
            )
            assert event.payload["byte_count"] <= 1024
    finally:
        store.close()


@pytest.mark.parametrize("payload", [
    "not-json",
    "[]",
    '{"name":"chat"}',
])
def test_invalid_telegram_export_is_rejected(tmp_path, payload):
    path = tmp_path / "bad.json"
    path.write_text(payload, encoding="utf-8")
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        with pytest.raises(TelegramExportError):
            TelegramExportImporter(MemoryArchive(store)).import_file(path)
        assert store.events_by_type("memory_source_saved") == []
    finally:
        store.close()


def test_chunk_size_out_of_range_is_rejected(tmp_path):
    path = _export(tmp_path / "result.json", [])
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        with pytest.raises(TelegramExportError):
            TelegramExportImporter(MemoryArchive(store)).import_file(
                path, chunk_bytes=256
            )
    finally:
        store.close()



def test_telegram_import_cli_then_memory_search(tmp_path, capsys):
    from inference_factory.cli.main import main

    export = _export(tmp_path / "telegram.json", [
        {"id": 31, "type": "message", "date": "2026-12-09",
         "from": "Ivan", "text": "Remember the Miniature context capsule feature."},
    ])
    db = tmp_path / "memory.sqlite3"
    assert main([
        "memory", "import-telegram", str(export),
        "--db", str(db), "--project-id", "miniature", "--language", "en",
    ]) == 0
    receipt = capsys.readouterr().out
    assert "imported_messages" in receipt

    assert main([
        "memory", "search", "context capsule",
        "--db", str(db), "--project-id", "miniature",
    ]) == 0
    result = capsys.readouterr().out
    assert "message_id=31" in result
