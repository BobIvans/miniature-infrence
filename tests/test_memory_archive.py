"""Memory archive tests: provenance, idempotency, retrieval and integrity."""

from __future__ import annotations

import pytest

from inference_factory.ledger.store import EventStore
from inference_factory.memory.archive import MemoryArchive, MemoryIntegrityError


def test_capture_search_and_capsule_use_canonical_event_store(tmp_path):
    store = EventStore(tmp_path / "memory.sqlite3", now=lambda: 1_700_000_000)
    try:
        memory = MemoryArchive(store)
        receipt = memory.capture_text(
            source_kind="telegram_export",
            title="Agent plan",
            text=(
                "We should build Miniature memory and agent orchestration.\n\n"
                "Then test coding agents."
            ),
            source_uri="https://t.me/channel/2?token=must-not-be-saved",
            project_id="miniature",
            language="en",
            tags=("AI", "agent"),
        )
        assert receipt.created is True
        hits = memory.search("agent orchestration", project_id="miniature")
        assert hits
        assert hits[0].source_id == receipt.source_id
        assert hits[0].source_uri == "https://t.me/channel/2"
        capsule = memory.build_capsule(
            "coding agents", project_id="miniature", budget_bytes=2048
        )
        assert capsule.blocks
        assert capsule.total_bytes <= capsule.budget_bytes
        assert receipt.artifact_id in capsule.as_markdown()
        assert capsule.retrieval_mode == "deterministic_lexical"
    finally:
        store.close()


def test_capture_is_idempotent_for_same_source_identity(tmp_path):
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        memory = MemoryArchive(store)
        kwargs = {
            "source_kind": "note",
            "title": "same note",
            "text": "same body",
            "project_id": "miniature",
        }
        first = memory.capture_text(**kwargs)
        second = memory.capture_text(**kwargs)
        assert first.source_id == second.source_id
        assert first.artifact_id == second.artifact_id
        assert first.created is True
        assert second.created is False
        assert len(store.events_by_type("memory_source_saved")) == 1
    finally:
        store.close()


def test_search_filters_by_project_and_source_kind(tmp_path):
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        memory = MemoryArchive(store)
        memory.capture_text(
            source_kind="note", title="Solana research",
            text="Solana data and protocol analysis", project_id="web3",
        )
        memory.capture_text(
            source_kind="document", title="Solana coding",
            text="Solana coding infrastructure", project_id="miniature",
        )
        assert len(memory.search("Solana")) == 2
        assert len(memory.search("Solana", project_id="web3")) == 1
        assert len(memory.search("Solana", source_kinds=("document",))) == 1
    finally:
        store.close()


def test_retired_source_is_hidden_but_not_physically_deleted(tmp_path):
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        memory = MemoryArchive(store)
        receipt = memory.capture_text(
            source_kind="note", title="private note", text="searchable phrase"
        )
        memory.retire_source(
            receipt.source_id, reason="user asked to hide from recall"
        )
        assert memory.search("searchable phrase") == ()
        # Event-sourced retirement is deliberately not represented as a data purge.
        assert store.get_artifact(receipt.artifact_id)[0] == b"searchable phrase"
    finally:
        store.close()


def test_context_capsule_detects_tampered_source_bytes(tmp_path):
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        memory = MemoryArchive(store)
        receipt = memory.capture_text(
            source_kind="note", title="integrity", text="distinctive phrase"
        )
        # Simulate storage corruption/tampering while retaining the artifact ID.
        store._conn.execute(
            "UPDATE artifacts SET content=? WHERE artifact_id=?",
            (b"tampered", receipt.artifact_id),
        )
        with pytest.raises(MemoryIntegrityError):
            memory.build_capsule("distinctive")
    finally:
        store.close()


@pytest.mark.parametrize(
    "kwargs",
    [
        {"source_kind": "note", "title": "", "text": "body"},
        {"source_kind": "note", "title": "title", "text": ""},
        {"source_kind": "unknown", "title": "title", "text": "body"},
    ],
)
def test_invalid_capture_is_rejected(tmp_path, kwargs):
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        with pytest.raises(ValueError):
            MemoryArchive(store).capture_text(**kwargs)
        assert store.events_by_type("memory_source_saved") == []
    finally:
        store.close()


def test_capture_enforces_byte_limit(tmp_path):
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        memory = MemoryArchive(store, max_source_bytes=4)
        with pytest.raises(ValueError, match="maximum"):
            memory.capture_text(
                source_kind="note", title="too large", text="12345"
            )
    finally:
        store.close()


def test_uri_credentials_query_and_fragment_are_removed(tmp_path):
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        memory = MemoryArchive(store)
        receipt = memory.capture_text(
            source_kind="github_reference",
            title="repo ref",
            text="change intent",
            source_uri="https://user:password@example.com/repo?token=secret#L10",
        )
        hit = memory.search("change intent")[0]
        assert hit.source_uri == "https://example.com/repo"
        assert "secret" not in hit.source_uri
        assert "password" not in hit.source_uri
        assert receipt.source_id
    finally:
        store.close()


def test_capsule_is_deterministic_for_same_inputs(tmp_path):
    store = EventStore(tmp_path / "memory.sqlite3", now=lambda: 10)
    try:
        memory = MemoryArchive(store)
        memory.capture_text(
            source_kind="note", title="repeat", text="find this phrase"
        )
        first = memory.build_capsule("find phrase", budget_bytes=2048)
        second = memory.build_capsule("find phrase", budget_bytes=2048)
        assert first.capsule_id == second.capsule_id
        assert first.model_dump() == second.model_dump()
    finally:
        store.close()



def test_memory_cli_capture_search_and_capsule(tmp_path, capsys):
    from inference_factory.cli.main import main

    source = tmp_path / "note.txt"
    source.write_text(
        "Miniature memory archive should retrieve agent context.",
        encoding="utf-8",
    )
    db = tmp_path / "memory.sqlite3"
    capsule = tmp_path / "capsule.md"

    assert main([
        "memory", "capture-text", str(source),
        "--db", str(db), "--source-kind", "note",
        "--project-id", "miniature",
    ]) == 0
    captured = capsys.readouterr().out
    assert "source_id" in captured

    assert main([
        "memory", "search", "agent context",
        "--db", str(db), "--project-id", "miniature",
    ]) == 0
    search_output = capsys.readouterr().out
    assert "memory archive" in search_output

    assert main([
        "memory", "capsule", "agent context",
        "--db", str(db), "--project-id", "miniature",
        "--budget-bytes", "2048", "--out", str(capsule),
    ]) == 0
    assert "Context capsule" in capsule.read_text(encoding="utf-8")
