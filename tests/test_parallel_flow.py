"""Parallel flow tests: ownership serialization, bounded fan-out, stop conditions."""

from __future__ import annotations

import pytest

from inference_factory.contracts.budget import BudgetEnvelope
from inference_factory.contracts.goal import GoalContract
from inference_factory.control_plane.governor import (
    BudgetExceeded,
    BudgetGovernor,
    ChildBudgetExceedsParent,
)
from inference_factory.control_plane.integration import IntentAdmission
from inference_factory.ledger.store import EventStore
from inference_factory.workers.parallel_flow import (
    ExecutorOutcome,
    FlowConfig,
    FlowError,
    FlowPlan,
    ParallelFlowManager,
    SubtaskSpec,
)
from inference_factory.workers.scoring import IterationEvidence
from inference_factory.workers.worktree import SideEffectBlocked, WriteDenied

SHA = "abc1234abcd"


def goal():
    return GoalContract(
        goal_id="goal-1",
        title="flow goal",
        accountable_owner="coordinator",
        base_commit=SHA,
        budget=BudgetEnvelope(max_tokens=100_000, max_fanout=4, max_depth=2,
                              reserved_tokens=1_000),
        acceptance_criteria=("tests pass",),
        created_at_unix=1_700_000_000,
    )


def spec(subtask_id, *, paths=("src/a.py",), worker="worker-1",
         budget=None, role="implementation", depends_on=()):
    return SubtaskSpec(
        subtask_id=subtask_id,
        title=f"subtask {subtask_id}",
        role=role,
        owned_paths=paths,
        owned_symbols=("func_a",),
        depends_on=depends_on,
        budget=budget or BudgetEnvelope(max_tokens=5_000),
        worker_id=worker,
    )


def plan(*subtasks, plan_id="plan-1"):
    return FlowPlan(plan_id=plan_id, goal_id="goal-1", repo_sha=SHA,
                    subtasks=tuple(subtasks))


@pytest.fixture()
def flow(tmp_path, fixed_now):
    store = EventStore(tmp_path / "ledger.sqlite3", now=fixed_now)
    governor = BudgetGovernor("goal-1", goal().budget)
    manager = ParallelFlowManager(
        store, governor, IntentAdmission(store), tmp_path / "scratch",
        config=FlowConfig(max_iterations=3, max_fanout=2),
        now=fixed_now, repo_sha=SHA,
    )
    yield manager
    store.close()


def test_flow_accepts_with_simulated_executor(flow):
    receipt = flow.run(plan(spec("s1")), goal())
    assert receipt.simulated is True
    assert receipt.subtasks[0].status == "ACCEPTED"
    assert receipt.subtasks[0].stop_reason == "accepted_tests"
    stages = [stage for sid, stage in flow.execution_log]
    for expected in ("EXPLORE", "DRAFT", "REVIEW"):
        assert expected in stages


def test_receipt_refuses_measured_flip():
    from pydantic import ValidationError

    with pytest.raises(ValidationError):
        from inference_factory.workers.parallel_flow import FlowReceipt, SubtaskOutcome
        FlowReceipt(flow_id="f1", simulated=False,
                    subtasks=(SubtaskOutcome(subtask_id="s", status="ACCEPTED",
                                             admission_outcome="ADMITTED_PARALLEL"),))


def test_conflicting_ownership_is_detected_and_serialized(flow):
    receipt = flow.run(plan(spec("s1", paths=("src/a.py",)),
                            spec("s2", paths=("src/a.py",), worker="worker-2")), goal())
    outcomes = {o.subtask_id: o for o in receipt.subtasks}
    assert outcomes["s2"].serialized is True
    assert outcomes["s2"].admission_outcome == "ADMITTED_SERIAL"
    # The serialized subtask executes after the parallel one.
    exec_order = [sid for sid, stage in flow.execution_log if stage == "DRAFT"]
    assert exec_order.index("s1") < exec_order.index("s2")


def test_non_overlapping_subtasks_run_parallel(flow):
    receipt = flow.run(plan(spec("s1", paths=("src/a.py",)),
                            spec("s2", paths=("src/b.py",), worker="worker-2")), goal())
    outcomes = {o.subtask_id: o for o in receipt.subtasks}
    assert outcomes["s1"].serialized is False
    assert outcomes["s2"].serialized is False
    assert outcomes["s1"].admission_outcome == "ADMITTED_PARALLEL"


def test_out_of_scope_staged_files_are_rejected(flow):
    def rogue_executor(stage, spec, worktree, governor):
        return ExecutorOutcome(ok=True, staged_files={"docs/evil.md": "out of scope"},
                               notes="attempted scope expansion")

    flow._executor = rogue_executor
    wt = flow._worktrees
    receipt = flow.run(plan(spec("s1")), goal())
    assert receipt.subtasks[0].status in ("ACCEPTED", "STOPPED")
    opened = wt.get("s1")
    assert opened.read("docs/evil.md") == ""  # never entered the workspace


def test_read_only_role_subtask_cannot_produce_side_effects(flow):
    def explorer_executor(stage, spec, worktree, governor):
        if stage == "DRAFT":
            # Even the canonical owner cannot trigger effects pre-gate; a
            # read-only explorer never legitimately passes the gates.
            with pytest.raises((WriteDenied, SideEffectBlocked)):
                worktree.execute_tool(spec.worker_id, "mutate_repo")
        return ExecutorOutcome(ok=True, staged_files={}, notes="read-only")

    flow._executor = explorer_executor
    receipt = flow.run(plan(spec("s1", role="explorer", worker="explorer-1")), goal())
    assert receipt.subtasks[0].status in ("STOPPED", "ACCEPTED")


def test_stop_on_budget_exhaustion(tmp_path, fixed_now):
    store = EventStore(tmp_path / "b.sqlite3", now=fixed_now)
    parent = BudgetGovernor("goal-1", goal().budget)
    manager = ParallelFlowManager(
        store, parent, IntentAdmission(store), tmp_path / "scratch",
        config=FlowConfig(max_iterations=5), now=fixed_now, repo_sha=SHA,
    )

    def bankrupt_executor(stage, spec, worktree, governor):
        governor.charge(tokens=10_000_000)  # blows through the child budget
        return ExecutorOutcome(ok=True)

    manager._executor = bankrupt_executor
    receipt = manager.run(plan(spec("s1")), goal())
    assert receipt.subtasks[0].stop_reason == "budget_exhausted"
    store.close()


def test_stop_on_repeated_identical_patch(tmp_path, fixed_now):
    store = EventStore(tmp_path / "r.sqlite3", now=fixed_now)
    parent = BudgetGovernor("goal-1", goal().budget)
    manager = ParallelFlowManager(
        store, parent, IntentAdmission(store), tmp_path / "scratch",
        config=FlowConfig(max_iterations=4), now=fixed_now, repo_sha=SHA,
    )

    def identical_executor(stage, spec, worktree, governor):
        # Same files every iteration -> identical candidate hashes; tests fail
        # so acceptance never stops the loop first.
        evidence = IterationEvidence(patch_hash="pending", files_changed=1,
                                     diff_changed_bytes=100, tests_passed=1,
                                     tests_failed=1, evaluator_verdict="FAIL")
        return ExecutorOutcome(ok=True, staged_files={"src/a.py": "same"},
                               evidence=evidence)

    manager._executor = identical_executor
    receipt = manager.run(plan(spec("s1")), goal())
    assert receipt.subtasks[0].stop_reason == "repeated_identical_patch"
    store.close()


def test_stop_on_cancellation(tmp_path, fixed_now):
    store = EventStore(tmp_path / "c.sqlite3", now=fixed_now)
    parent = BudgetGovernor("goal-1", goal().budget)
    manager = ParallelFlowManager(
        store, parent, IntentAdmission(store), tmp_path / "scratch",
        config=FlowConfig(max_iterations=5), now=fixed_now, repo_sha=SHA,
    )
    manager.cancel("s1")
    receipt = manager.run(plan(spec("s1")), goal())
    assert receipt.subtasks[0].stop_reason == "cancelled"
    store.close()


def test_stop_on_stagnation(tmp_path, fixed_now):
    store = EventStore(tmp_path / "s.sqlite3", now=fixed_now)
    parent = BudgetGovernor("goal-1", goal().budget)
    manager = ParallelFlowManager(
        store, parent, IntentAdmission(store), tmp_path / "scratch",
        config=FlowConfig(max_iterations=6), now=fixed_now, repo_sha=SHA,
    )
    counter = {"n": 0}

    def flat_executor(stage, spec, worktree, governor):
        counter["n"] += 1
        evidence = IterationEvidence(patch_hash="pending", files_changed=1,
                                     diff_changed_bytes=100,
                                     tests_passed=1, tests_failed=1,
                                     static_issues=0, evaluator_verdict="FAIL")
        return ExecutorOutcome(ok=True,
                               staged_files={"src/a.py": f"iter {counter['n']}"},
                               evidence=evidence)

    manager._executor = flat_executor
    receipt = manager.run(plan(spec("s1")), goal())
    assert receipt.subtasks[0].stop_reason == "stagnation"
    store.close()


def test_fanout_is_bounded_by_config(flow):
    subtasks = [spec(f"s{i}", paths=(f"src/m{i}.py",), worker=f"w{i}")
                for i in range(4)]
    receipt = flow.run(plan(*subtasks), goal())
    assert all(size <= flow._config.max_fanout for size in receipt.fanout_batches)
    assert sum(receipt.fanout_batches) >= len(subtasks)  # every subtask covered


def test_budget_inheritance_caps_recursion(tmp_path, fixed_now):
    """A child envelope exceeding the parent is refused; deep flows fail."""
    parent = BudgetGovernor("goal-1", goal().budget)
    with pytest.raises(ChildBudgetExceedsParent):
        parent.child("child-overflow",
                     BudgetEnvelope(max_tokens=goal().budget.max_tokens + 1))
    store = EventStore(tmp_path / "d.sqlite3", now=fixed_now)
    tight = BudgetGovernor("tight", BudgetEnvelope(max_tokens=1_000, max_depth=1,
                                                   max_fanout=1))
    manager = ParallelFlowManager(
        store, tight, IntentAdmission(store), tmp_path / "scratch",
        config=FlowConfig(max_depth=1), now=fixed_now, repo_sha=SHA,
    )
    with pytest.raises(FlowError):
        manager.run(plan(spec("s1")), goal(), depth=2)
    store.close()


def test_invalid_plan_fails_closed(flow):
    cyclic = plan(spec("s1", depends_on=("s2",)),
                  spec("s2", paths=("src/b.py",), worker="worker-2",
                       depends_on=("s1",)))
    from inference_factory.contracts.validation import ValidationError

    with pytest.raises(ValidationError):
        flow.run(cyclic, goal())
