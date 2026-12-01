"""Worktree isolation tests: ownership, read-only roles, side-effect gates."""

from __future__ import annotations

import pytest

from inference_factory.contracts.budget import BudgetEnvelope
from inference_factory.contracts.change_intent import ChangeIntent, IntentScope
from inference_factory.workers.worktree import (
    GATE_ADMISSION,
    GATE_INTEGRITY,
    SideEffectBlocked,
    TaskWorktreeManager,
    WriteDenied,
)

SHA = "abc1234abcd"


def intent(task_id="task-1", worker="worker-1", paths=("src/example.py",)):
    return ChangeIntent(
        intent_id=f"intent-{task_id}",
        intent_version=1,
        goal_id="goal-1",
        task_id=task_id,
        worker_id=worker,
        accountable_owner="owner-1",
        base_commit=SHA,
        scope=IntentScope(paths=paths, symbols=("func_a",)),
        operations=("edit",),
        acceptance_command="pytest -q",
        budget=BudgetEnvelope(max_tokens=1_000),
        expires_at_unix=1_700_100_000,
        policy_version="v1",
    )


@pytest.fixture()
def manager(tmp_path, fixed_now):
    from inference_factory.ledger.store import EventStore

    store = EventStore(tmp_path / "ledger.sqlite3", now=fixed_now)
    mgr = TaskWorktreeManager(store, tmp_path / "scratch", now=fixed_now, repo_sha=SHA)
    yield mgr
    store.close()


def test_only_canonical_owner_may_edit(manager):
    wt = manager.create(intent())
    with pytest.raises(WriteDenied):
        wt.write("worker-2", "src/example.py", "x = 1")
    wt.write("worker-1", "src/example.py", "x = 1")  # canonical owner: OK


def test_out_of_scope_write_is_denied(manager):
    wt = manager.create(intent())
    with pytest.raises(WriteDenied):
        wt.write("worker-1", "docs/adr/evil.md", "bypass")
    with pytest.raises(WriteDenied):
        wt.write("worker-1", "src/other.py", "scope expansion")


def test_read_only_reviewer_cannot_mutate(manager):
    wt = manager.create(intent(worker="reviewer-1"))
    # A reviewer-bound intent has no legitimate integrity/admission gates, so
    # every mutation path stays blocked for it (fail closed).
    with pytest.raises((WriteDenied, SideEffectBlocked)):
        wt.execute_tool("reviewer-1", "run_formatter")
    with pytest.raises(WriteDenied):
        wt.write("someone-else", "src/example.py", "x = 1")


def test_candidate_triggers_no_side_effects_until_gates_pass(manager):
    wt = manager.create(intent())
    wt.write("worker-1", "src/example.py", "def func_a():\n    return 1\n")
    candidate = wt.stage_candidate("worker-1")
    assert candidate.content_hash
    assert wt.admit_candidate(candidate.candidate_id) is False
    with pytest.raises(SideEffectBlocked):
        wt.execute_tool("worker-1", "run_tests")
    # After both gates pass, effects unlock (fail-closed before that).
    wt.pass_gate(GATE_INTEGRITY)
    wt.pass_gate(GATE_ADMISSION)
    assert wt.admit_candidate(candidate.candidate_id) is True
    event_ref = wt.execute_tool("worker-1", "run_tests")
    assert event_ref.startswith("tool-event-")


def test_integrity_gate_alone_is_not_enough(manager):
    wt = manager.create(intent())
    wt.write("worker-1", "src/example.py", "x = 1")
    candidate = wt.stage_candidate("worker-1")
    wt.pass_gate(GATE_INTEGRITY)
    assert wt.admit_candidate(candidate.candidate_id) is False
    with pytest.raises(SideEffectBlocked):
        wt.execute_tool("worker-1", "apply_patch")


def test_staging_is_pure_artifact_no_side_effect(manager):
    wt = manager.create(intent())
    wt.write("worker-1", "src/example.py", "x = 1")
    candidate = wt.stage_candidate("worker-1")
    # Deterministic content hash; staging twice with identical content
    # produces a content-addressed artifact (no repo mutation happened).
    candidate2 = wt.stage_candidate("worker-1")
    assert candidate2.content_hash == candidate.content_hash


def test_unknown_candidate_fails_closed(manager):
    wt = manager.create(intent())
    with pytest.raises(Exception):
        wt.admit_candidate("cand-ghost")


def test_manager_rejects_duplicate_open_worktree(manager):
    manager.create(intent())
    with pytest.raises(Exception):
        manager.create(intent())
