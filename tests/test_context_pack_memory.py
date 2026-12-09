"""Memory evidence is included in context packs only when explicitly requested."""

from __future__ import annotations

import json

import pytest

from inference_factory.context.context_pack_builder import ContextPackBuilder, PackRequest
from inference_factory.ledger.store import EventStore
from inference_factory.memory.archive import MemoryArchive, MemoryIntegrityError
from inference_factory.repo_intel.mock import MockRepoIntelligenceProvider

SHA = "abc1234abcd"


def _request(**overrides):
    fields = {
        "request_id": "memory-req-1",
        "task_id": "memory-task-1",
        "repo_sha": SHA,
        "owned_paths": ("src/inference_factory/context/context_pack_builder.py",),
        "budget_bytes": 8_000,
    }
    fields.update(overrides)
    return PackRequest(**fields)


def test_memory_evidence_is_opt_in_and_source_linked(tmp_path, fixed_now):
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        archive = MemoryArchive(store)
        receipt = archive.capture_text(
            source_kind="chat_export",
            title="Miniature context decisions",
            text=(
                "We decided to use one canonical EventStore for task and memory provenance. "
                "Context capsules must cite original source hashes."
            ),
            source_uri="chatgpt://conversation/conversation-1",
            project_id="miniature",
            language="en",
            tags=("context", "architecture"),
        )
        builder = ContextPackBuilder(
            MockRepoIntelligenceProvider(entries={}),
            memory_archive=archive,
        )

        default_pack = builder.build(_request(), now=fixed_now())
        assert "memory_evidence" not in [block.block_type for block in default_pack.blocks]

        pack = builder.build(
            _request(
                include_memory=True,
                memory_query="canonical EventStore memory provenance",
                memory_project_id="miniature",
                memory_source_kinds=("chat_export",),
            ),
            now=fixed_now(),
        )
        blocks = [block for block in pack.blocks if block.block_type == "memory_evidence"]
        assert len(blocks) == 1
        block = blocks[0]
        body = json.loads(block.content)
        assert body["source_id"] == receipt.source_id
        assert body["artifact_id"] == receipt.artifact_id
        assert body["content_sha256"] == receipt.content_sha256
        assert block.provenance.source_ref == f"memory:{receipt.source_id}:{receipt.artifact_id}"
        assert block.provenance.content_hash == receipt.content_sha256
        assert block.provenance.provider_status == "LOCAL_MEMORY"
        assert block.provenance.freshness == "unknown"
        assert pack.total_bytes <= pack.budget_bytes
        assert pack.pack_id.startswith("pack-")
    finally:
        store.close()


def test_memory_is_not_accessed_or_sent_when_not_requested(tmp_path, fixed_now):
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        archive = MemoryArchive(store)
        archive.capture_text(
            source_kind="note", title="Private project plan",
            text="We should keep this memory out of unrelated task prompts.",
            project_id="private-project",
        )
        builder = ContextPackBuilder(None, memory_archive=archive)
        pack = builder.build(_request(), now=fixed_now())
        assert "memory_evidence" not in [block.block_type for block in pack.blocks]
        assert "Private project plan" not in json.dumps(
            [block.model_dump(mode="json") for block in pack.blocks]
        )
    finally:
        store.close()


def test_memory_query_requires_explicit_opt_in():
    with pytest.raises(ValueError, match="requires include_memory"):
        _request(memory_query="some history")
    with pytest.raises(ValueError, match="requires memory_query"):
        _request(include_memory=True)


def test_memory_archive_missing_is_explicitly_reported(fixed_now):
    builder = ContextPackBuilder(None, memory_archive=None)
    pack = builder.build(
        _request(include_memory=True, memory_query="prior project decisions"),
        now=fixed_now(),
    )
    assert "memory_evidence" not in [block.block_type for block in pack.blocks]
    assert "local memory archive unavailable" in pack.notes


def test_memory_blocks_obey_context_byte_budget(tmp_path, fixed_now):
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        archive = MemoryArchive(store)
        for index in range(5):
            archive.capture_text(
                source_kind="note",
                title=f"Agent memory design {index}",
                text=(
                    f"Agent memory architecture decision {index}. "
                    + ("Relevant context and source evidence. " * 25)
                ),
                project_id="miniature",
            )
        builder = ContextPackBuilder(None, memory_archive=archive)
        pack = builder.build(
            _request(
                include_memory=True,
                memory_query="agent memory architecture",
                memory_project_id="miniature",
                memory_limit=5,
                budget_bytes=1200,
            ),
            now=fixed_now(),
        )
        assert pack.total_bytes <= 1200
        assert pack.blocks[0].block_type == "task_scope"
        assert pack.truncated is True
        assert len([b for b in pack.blocks if b.block_type == "memory_evidence"]) < 5
    finally:
        store.close()


def test_tampered_memory_source_fails_context_assembly_closed(tmp_path, fixed_now):
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        archive = MemoryArchive(store)
        receipt = archive.capture_text(
            source_kind="note",
            title="Trusted decision",
            text="The context builder must verify the memory source hash.",
            project_id="miniature",
        )
        store._conn.execute(
            "UPDATE artifacts SET content=? WHERE artifact_id=?",
            (b"tampered", receipt.artifact_id),
        )
        builder = ContextPackBuilder(None, memory_archive=archive)
        with pytest.raises(MemoryIntegrityError):
            builder.build(
                _request(
                    include_memory=True,
                    memory_query="context builder memory source hash",
                    memory_project_id="miniature",
                ),
                now=fixed_now(),
            )
    finally:
        store.close()



def test_context_pack_selects_relevant_middle_paragraph_not_source_prefix(tmp_path, fixed_now):
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        archive = MemoryArchive(store)
        archive.capture_text(
            source_kind="chat_export",
            title="Long conversation",
            text=(
                "This is a long opening about unrelated personal notes and background. "
                "It does not describe the feature we need.\n\n"
                "The key decision is to preserve cached_input_tokens, "
                "uncached_prefill_tokens and output_tokens from exact backend usage reports.\n\n"
                "Another unrelated closing paragraph talks about scheduling."
            ),
            project_id="miniature",
        )
        pack = ContextPackBuilder(None, memory_archive=archive).build(
            _request(
                include_memory=True,
                memory_query="cached input tokens uncached prefill backend usage",
                memory_project_id="miniature",
                budget_bytes=8000,
            ),
            now=fixed_now(),
        )
        blocks = [b for b in pack.blocks if b.block_type == "memory_evidence"]
        assert len(blocks) == 1
        body = json.loads(blocks[0].content)
        assert "cached_input_tokens" in body["excerpt"]
        assert "unrelated personal notes" not in body["excerpt"]
        assert len(body["excerpt"].encode("utf-8")) <= 1200
    finally:
        store.close()


def test_relevant_excerpt_obeys_utf8_bytes_and_verifies_hash(tmp_path):
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        archive = MemoryArchive(store)
        receipt = archive.capture_text(
            source_kind="note",
            title="Unicode memory",
            text="Нерелевантный абзац.\n\nНужно сохранить контекст и доказательства. " * 20,
            project_id="miniature",
        )
        hit = archive.search("сохранить контекст доказательства", project_id="miniature")[0]
        excerpt = archive.relevant_excerpt(hit, "сохранить контекст доказательства", max_bytes=160)
        assert len(excerpt.encode("utf-8")) <= 160
        assert "контекст" in excerpt

        store._conn.execute(
            "UPDATE artifacts SET content=? WHERE artifact_id=?",
            (b"tampered", receipt.artifact_id),
        )
        with pytest.raises(MemoryIntegrityError):
            archive.relevant_excerpt(hit, "сохранить контекст", max_bytes=160)
    finally:
        store.close()
