"""Tests for the bounded autonomous coding loop."""
from __future__ import annotations

import pytest

from inference_factory.contracts.budget import BudgetEnvelope
from inference_factory.contracts.goal import GoalContract
from inference_factory.contracts.task import Task, TaskGraph
from inference_factory.control_plane.governor import BudgetGovernor
from inference_factory.control_plane.halt import HaltSupervisor
from inference_factory.control_plane.scheduler import AgentScheduler
from inference_factory.control_plane.runtime import run_task
from inference_factory.control_plane.swarm import AutonomousCodingLoop, SwarmError
from inference_factory.evaluation.mock import MockEvaluator
from inference_factory.ledger.store import EventStore
from inference_factory.workers.base import WorkerError
from inference_factory.workers.mock import MockWorker


REPO_SHA = "abc1234abcd"
NOW = 1_700_000_000


def _setup(
    tmp_path,
    *,
    fail_note=None,
    halt_before_run=False,
    evaluator_id="evaluator-1",
):
    store = EventStore(tmp_path / "ledger.sqlite3", now=lambda: NOW)
    scheduler = AgentScheduler(store, repo_sha=REPO_SHA, now=lambda: NOW)
    goal = GoalContract(
        goal_id="goal-swarm",
        title="bounded two-task implementation",
        accountable_owner="operator",
        base_commit=REPO_SHA,
        budget=BudgetEnvelope(
            max_tokens=10_000,
            max_fanout=2,
            max_depth=2,
        ),
        acceptance_criteria=("both tasks are independently evaluated",),
        created_at_unix=NOW,
    )
    first = Task(
        task_id="task-one",
        goal_id=goal.goal_id,
        title="implement first module",
        owner="worker-1",
        base_commit=REPO_SHA,
        owned_paths=("src/one.py",),
        budget=BudgetEnvelope(max_tokens=1_000),
        acceptance_command="pytest -q tests/test_one.py",
        created_at_unix=NOW,
    )
    second = Task(
        task_id="task-two",
        goal_id=goal.goal_id,
        title="implement dependent module",
        owner="worker-1",
        base_commit=REPO_SHA,
        owned_paths=("src/two.py",),
        depends_on=("task-one",),
        budget=BudgetEnvelope(max_tokens=1_000),
        acceptance_command="pytest -q tests/test_two.py",
        created_at_unix=NOW,
    )
    scheduler.submit_plan(goal, TaskGraph(goal_id=goal.goal_id, tasks=(first, second)))
    governor = BudgetGovernor(goal.goal_id, goal.budget)
    worker = MockWorker(
        "worker-1",
        store,
        governor.child("worker-1", BudgetEnvelope(max_tokens=2_000)),
        fail_note=fail_note,
    )
    evaluator = MockEvaluator(evaluator_id, store)
    halt = HaltSupervisor(store, repo_sha=REPO_SHA)
    if halt_before_run:
        halt.halt(reason="test halt")
    loop = AutonomousCodingLoop(
        store=store,
        scheduler=scheduler,
        evaluator=evaluator,
        governor=governor,
        halt=halt,
        workers=(worker,),
        goal_id=goal.goal_id,
        repo_sha=REPO_SHA,
    )
    return store, scheduler, governor, halt, worker, evaluator, loop


def test_plan_only_is_default_and_does_not_change_task_state(tmp_path):
    store, scheduler, _, _, _, _, loop = _setup(tmp_path)

    receipt = loop.run(max_tasks=2)

    assert receipt.status == "PLAN_ONLY"
    assert receipt.execution_label == "NOT_EXECUTED"
    assert receipt.remaining_task_ids == ("task-one", "task-two")
    assert scheduler.task_status("task-one") == "READY"
    assert store.events_by_type("swarm_run_started") == []
    store.close()


def test_execute_requires_explicit_approval_reference(tmp_path):
    store, _, _, _, _, _, loop = _setup(tmp_path)

    with pytest.raises(SwarmError, match="approval_ref"):
        loop.run(max_tasks=2, execute=True)

    assert store.events_by_type("swarm_run_started") == []
    store.close()


def test_sequential_dag_runs_only_after_dependency_is_accepted(tmp_path):
    store, scheduler, governor, _, _, _, loop = _setup(tmp_path)

    receipt = loop.run(
        max_tasks=2,
        execute=True,
        approval_ref="operator-approval-sequential-001",
    )

    assert receipt.status == "COMPLETED"
    assert receipt.execution_label == "SIMULATED"
    assert receipt.processed_task_ids == ("task-one", "task-two")
    assert receipt.accepted_task_ids == ("task-one", "task-two")
    assert receipt.failed_task_ids == ()
    assert scheduler.task_status("task-one") == "ACCEPTED"
    assert scheduler.task_status("task-two") == "ACCEPTED"
    assert governor.usage.tokens == 240
    assert len(store.events_by_type("swarm_task_dispatched")) == 2
    assert len(store.events_by_type("evaluation_recorded")) == 2
    assert len(store.events_by_type("swarm_run_finished")) == 1
    store.close()


def test_halt_prevents_worker_dispatch(tmp_path):
    store, scheduler, _, _, _, _, loop = _setup(
        tmp_path, halt_before_run=True
    )

    receipt = loop.run(
        max_tasks=2,
        execute=True,
        approval_ref="operator-approval-halted-001",
    )

    assert receipt.status == "HALTED"
    assert receipt.processed_task_ids == ()
    assert scheduler.task_status("task-one") == "READY"
    assert store.events_by_type("swarm_task_dispatched") == []
    store.close()


def test_non_accepted_candidate_stops_loop_and_releases_lease(tmp_path):
    store, scheduler, _, _, _, _, loop = _setup(
        tmp_path, fail_note="mock worker reports an incomplete patch"
    )

    receipt = loop.run(
        max_tasks=2,
        execute=True,
        approval_ref="operator-approval-failure-001",
    )

    assert receipt.status == "PAUSED_RETRYABLE"
    assert receipt.failed_task_ids == ("task-one",)
    assert scheduler.task_status("task-one") == "FAILED_RETRYABLE"
    assert store.active_lease("task-one") is None
    assert scheduler.task_status("task-two") == "READY"
    store.close()


def test_approval_reference_is_single_use(tmp_path):
    store, _, _, _, _, _, loop = _setup(tmp_path)
    approval = "operator-approval-once-001"

    loop.run(max_tasks=1, execute=True, approval_ref=approval)
    with pytest.raises(SwarmError, match="already been consumed"):
        loop.run(max_tasks=1, execute=True, approval_ref=approval)

    assert len(store.events_by_type("swarm_run_started")) == 1
    store.close()


def test_evaluator_identity_must_differ_from_every_worker(tmp_path):
    store, scheduler, governor, halt, worker, _, _ = _setup(
        tmp_path, evaluator_id="worker-1"
    )

    with pytest.raises(SwarmError, match="evaluator identity"):
        AutonomousCodingLoop(
            store=store,
            scheduler=scheduler,
            evaluator=MockEvaluator("worker-1", store),
            governor=governor,
            halt=halt,
            workers=(worker,),
            goal_id="goal-swarm",
            repo_sha=REPO_SHA,
        )
    store.close()


def test_run_task_limit_is_bounded(tmp_path):
    store, _, _, _, _, _, loop = _setup(tmp_path)

    with pytest.raises(ValueError, match="max_tasks"):
        loop.run(max_tasks=33)

    store.close()


def test_halt_after_claim_returns_task_to_ready_and_releases_lease(tmp_path):
    store, scheduler, governor, _, worker, evaluator, _ = _setup(tmp_path)

    class HaltAfterClaim:
        calls = 0

        def is_halted(self):
            self.calls += 1
            return self.calls >= 2

    halt = HaltAfterClaim()
    with pytest.raises(WorkerError, match="halted during execution"):
        run_task(
            store=store,
            scheduler=scheduler,
            worker=worker,
            evaluator=evaluator,
            governor=governor,
            halt=halt,
            task_id="task-one",
            repo_sha=REPO_SHA,
        )

    assert scheduler.task_status("task-one") == "READY"
    assert store.active_lease("task-one") is None
    store.close()


def test_evaluator_exception_pauses_run_and_releases_lease(tmp_path):
    store, scheduler, governor, halt, worker, _, _ = _setup(tmp_path)

    class BrokenEvaluator:
        evaluator_id = "broken-evaluator"
        saturated = False

        def evaluate(self, **kwargs):
            raise RuntimeError("evaluator unavailable")

    loop = AutonomousCodingLoop(
        store=store,
        scheduler=scheduler,
        evaluator=BrokenEvaluator(),
        governor=governor,
        halt=halt,
        workers=(worker,),
        goal_id="goal-swarm",
        repo_sha=REPO_SHA,
    )

    receipt = loop.run(
        max_tasks=2,
        execute=True,
        approval_ref="operator-approval-evaluator-error-001",
    )

    assert receipt.status == "PAUSED_RETRYABLE"
    assert scheduler.task_status("task-one") == "FAILED_RETRYABLE"
    assert store.active_lease("task-one") is None
    assert scheduler.task_status("task-two") == "READY"
    store.close()
