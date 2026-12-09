"""Goal discovery tests: provenance, human review and non-execution."""

from __future__ import annotations

import pytest

from inference_factory.ledger.store import EventStore
from inference_factory.memory.archive import MemoryArchive
from inference_factory.memory.goals import (
    GoalDiscovery,
    GoalDiscoveryIntegrityError,
)


def test_discover_russian_and_english_goals_and_questions(tmp_path):
    store = EventStore(tmp_path / "memory.sqlite3", now=lambda: 1_700_000_000)
    try:
        archive = MemoryArchive(store)
        receipt = archive.capture_text(
            source_kind="telegram_export",
            title="Project discussion",
            text=(
                "Хочу реализовать автоматическое сохранение истории Telegram.\n"
                "Как восстановить старые цели?\n"
                "Today the weather is sunny."
            ),
            project_id="miniature",
            language="ru",
        )
        candidates = GoalDiscovery(store).discover(project_id="miniature")
        assert len(candidates) == 2
        by_type = {candidate.candidate_type: candidate for candidate in candidates}
        assert by_type["goal"].text.startswith("Хочу реализовать")
        assert by_type["question"].text == "Как восстановить старые цели?"
        assert by_type["goal"].source_id == receipt.source_id
        assert by_type["goal"].artifact_id == receipt.artifact_id
        assert by_type["goal"].content_sha256 == receipt.content_sha256
        assert by_type["goal"].review_state == "proposed"
    finally:
        store.close()


def test_discovery_supports_english_and_follow_up_phrases(tmp_path):
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        MemoryArchive(store).capture_text(
            source_kind="note",
            title="Next actions",
            text=(
                "We need to add a searchable context map.\n"
                "Follow up with the AI Factory partner next week.\n"
                "This sentence is only background."
            ),
            project_id="miniature",
            language="en",
        )
        found = GoalDiscovery(store).discover(project_id="miniature")
        assert {candidate.candidate_type for candidate in found} == {
            "goal", "follow_up"
        }
    finally:
        store.close()


def test_review_changes_candidate_state_but_never_creates_tasks(tmp_path):
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        MemoryArchive(store).capture_text(
            source_kind="note",
            title="Plan",
            text="Нужно добавить импорт Telegram в память проекта.",
            project_id="miniature",
            language="ru",
        )
        discovery = GoalDiscovery(store)
        candidate = discovery.discover(project_id="miniature")[0]

        accepted = discovery.review(candidate.candidate_id, "accept", note="approved")
        assert accepted.review_state == "accepted"
        assert accepted.created is True

        repeated = discovery.review(candidate.candidate_id, "accept", note="approved")
        assert repeated.created is False
        assert repeated.event_id == accepted.event_id

        deferred = discovery.review(candidate.candidate_id, "defer", note="later")
        assert deferred.review_state == "deferred"

        current = discovery.discover(project_id="miniature")[0]
        assert current.review_state == "deferred"
        assert current.review_note == "later"

        assert store.tasks() == []
        assert store.events_by_type("task_registered") == []
    finally:
        store.close()


def test_proposed_only_filter_and_retired_source_handling(tmp_path):
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        archive = MemoryArchive(store)
        first = archive.capture_text(
            source_kind="note", title="First",
            text="We should build a memory browser.", project_id="miniature",
        )
        second = archive.capture_text(
            source_kind="note", title="Second",
            text="How can we retrieve all saved ideas?", project_id="miniature",
        )
        discovery = GoalDiscovery(store)
        candidates = discovery.discover(project_id="miniature")
        discovery.review(candidates[0].candidate_id, "dismiss")
        proposed = discovery.discover(project_id="miniature", include_reviewed=False)
        assert all(candidate.review_state == "proposed" for candidate in proposed)

        archive.retire_source(second.source_id, reason="user requested removal from recall")
        remaining = discovery.discover(project_id="miniature")
        assert all(candidate.source_id != second.source_id for candidate in remaining)
        assert first.source_id in {candidate.source_id for candidate in remaining}
    finally:
        store.close()


def test_mind_map_contains_source_links_and_is_deterministic(tmp_path):
    store = EventStore(tmp_path / "memory.sqlite3", now=lambda: 20)
    try:
        MemoryArchive(store).capture_text(
            source_kind="chat_export",
            title="AI plans",
            text="We should create a Russian goal mind map.",
            source_uri="https://example.com/conversation/123?secret=hidden",
            project_id="miniature",
        )
        discovery = GoalDiscovery(store)
        first = discovery.build_map(project_id="miniature")
        second = discovery.build_map(project_id="miniature")
        assert first.map_id == second.map_id
        assert first.candidate_count == 1
        assert any(node.node_type == "project" for node in first.nodes)
        assert any(node.node_type == "source" for node in first.nodes)
        assert any(node.node_type == "goal" for node in first.nodes)
        assert any(edge.relation == "supported_by" for edge in first.edges)
        mermaid = first.to_mermaid()
        assert "flowchart TD" in mermaid
        assert "secret" not in mermaid
    finally:
        store.close()


def test_source_artifact_tampering_fails_closed(tmp_path):
    store = EventStore(tmp_path / "memory.sqlite3")
    try:
        archive = MemoryArchive(store)
        receipt = archive.capture_text(
            source_kind="note",
            title="Integrity",
            text="We need to verify the memory source hash.",
        )
        store._conn.execute(
            "UPDATE artifacts SET content=? WHERE artifact_id=?",
            (b"tampered", receipt.artifact_id),
        )
        with pytest.raises(GoalDiscoveryIntegrityError):
            GoalDiscovery(store).discover()
    finally:
        store.close()


def test_memory_goals_review_and_map_cli(tmp_path, capsys):
    from inference_factory.cli.main import main

    source = tmp_path / "goals.txt"
    source.write_text(
        "We should build a clickable memory map.\nHow can we export it?",
        encoding="utf-8",
    )
    db = tmp_path / "memory.sqlite3"
    map_file = tmp_path / "memory.mmd"

    assert main([
        "memory", "capture-text", str(source),
        "--db", str(db), "--project-id", "miniature",
    ]) == 0
    capsys.readouterr()

    assert main([
        "memory", "goals", "--db", str(db), "--project-id", "miniature",
    ]) == 0
    candidates = __import__("json").loads(capsys.readouterr().out)
    assert len(candidates) == 2
    candidate_id = candidates[0]["candidate_id"]

    assert main([
        "memory", "review-goal", candidate_id, "--decision", "accept",
        "--db", str(db), "--note", "keep for roadmap",
    ]) == 0
    reviewed = __import__("json").loads(capsys.readouterr().out)
    assert reviewed["review_state"] == "accepted"

    assert main([
        "memory", "map", "--db", str(db), "--project-id", "miniature",
        "--format", "mermaid", "--out", str(map_file),
    ]) == 0
    assert "flowchart TD" in map_file.read_text(encoding="utf-8")
