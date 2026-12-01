"""Control-plane fault injection: leases, fencing, duplicate delivery, halt,
crashes, overlapping intents, integration gates."""

import pytest

from inference_factory.contracts.budget import BudgetEnvelope
from inference_factory.contracts.change_intent import ChangeIntent, IntentScope
from inference_factory.contracts.goal import GoalContract
from inference_factory.contracts.task import Task, TaskGraph
from inference_factory.control_plane.governor import BudgetGovernor
from inference_factory.control_plane.halt import HaltSupervisor
from inference_factory.control_plane.integration import (
    IntentAdmission,
    IntegrationAuthority,
    QuarantineError,
)
from inference_factory.control_plane.runtime import run_task
from inference_factory.control_plane.scheduler import AgentScheduler, SchedulerError
from inference_factory.evaluation.mock import MockEvaluator
from inference_factory.ledger.store import EventStore
from inference_factory.workers.base import WorkerError
from inference_factory.workers.mock import MockWorker


@pytest.fixture()
def env(tmp_path, fixed_now, goal, task):
    store = EventStore(tmp_path / "l.db", now=fixed_now)
    scheduler = AgentScheduler(store, repo_sha=goal.base_commit, now=fixed_now)
    scheduler.submit_plan(goal, TaskGraph(goal_id=goal.goal_id, tasks=(task,)))
    governor = BudgetGovernor(goal.goal_id, goal.budget)
    halt = HaltSupervisor(store, repo_sha=goal.base_commit)
    return store, scheduler, governor, halt


def test_happy_path_accepts(env):
    store, scheduler, governor, halt = env
    worker = MockWorker("worker-1", store, governor.child("worker-1", BudgetEnvelope(max_tokens=5_000)))
    evaluator = MockEvaluator("evaluator-1", store)
    receipt = run_task(store=store, scheduler=scheduler, worker=worker, evaluator=evaluator,
                       governor=governor, halt=halt, task_id="task-1",
                       repo_sha="abc1234abcd")
    assert receipt["status"] == "ACCEPTED"
    assert receipt["verdict"] == "PASS"


def test_worker_crash_after_claim_leases_expire_and_requeue(env, fixed_now):
    store, scheduler, governor, halt = env
    worker = MockWorker("worker-1", store, governor.child("w", BudgetEnvelope()),
                        crash_after_claim=True)
    evaluator = MockEvaluator("evaluator-1", store)
    with pytest.raises(WorkerError):
        run_task(store=store, scheduler=scheduler, worker=worker, evaluator=evaluator,
                 governor=governor, halt=halt, task_id="task-1", repo_sha="abc1234abcd")
    # Lease expires -> task returns to READY and a new worker can claim it.
    fixed_now.advance(400)
    expired = scheduler.expire_stale_leases()
    assert expired == ["task-1"]
    assert store.task_status("task-1") == "READY"
    worker2 = MockWorker("worker-2", store, governor.child("w2", BudgetEnvelope()))
    receipt = run_task(store=store, scheduler=scheduler, worker=worker2, evaluator=evaluator,
                       governor=governor, halt=halt, task_id="task-1", repo_sha="abc1234abcd")
    assert receipt["status"] == "ACCEPTED"


def test_stale_fencing_token_write_rejected_and_quarantines(env, fixed_now):
    store, scheduler, governor, halt = env
    worker1 = MockWorker("worker-1", store, governor.child("w", BudgetEnvelope()))
    lease1 = scheduler.claim("task-1", "worker-1")
    scheduler.transition("task-1", "RUNNING", actor="worker-1")
    fixed_now.advance(400)
    scheduler.expire_stale_leases()
    lease2 = scheduler.claim("task-1", "worker-2")
    scheduler.transition("task-1", "RUNNING", actor="worker-2")
    assert lease2.fencing_token > lease1.fencing_token
    # The stale worker attempts to submit its attempt with the old token.
    with pytest.raises(Exception):
        scheduler.submit_attempt(
            "task-1", worker_id="worker-1", fencing_token=lease1.fencing_token,
            artifact_ids=[], attempt_id="attempt-stale",
        )
    assert store.task_status("task-1") == "QUARANTINED"


def test_duplicate_attempt_delivery_is_idempotent(env):
    store, scheduler, governor, halt = env
    worker = MockWorker("worker-1", store, governor.child("w", BudgetEnvelope()),
                        duplicate_attempt_id="attempt-dup")
    evaluator = MockEvaluator("evaluator-1", store)
    r1 = run_task(store=store, scheduler=scheduler, worker=worker, evaluator=evaluator,
                  governor=governor, halt=halt, task_id="task-1", repo_sha="abc1234abcd")
    attempt_events = store.events_by_type("attempt_submitted")
    assert len(attempt_events) == 1
    assert r1["status"] == "ACCEPTED"


def test_halt_blocks_execution_and_survives_restart(tmp_path, fixed_now, goal, task):
    db = tmp_path / "l.db"
    store = EventStore(db, now=fixed_now)
    scheduler = AgentScheduler(store, repo_sha=goal.base_commit, now=fixed_now)
    scheduler.submit_plan(goal, TaskGraph(goal_id=goal.goal_id, tasks=(task,)))
    governor = BudgetGovernor(goal.goal_id, goal.budget)
    halt = HaltSupervisor(store, repo_sha=goal.base_commit)
    worker = MockWorker("worker-1", store, governor.child("w", BudgetEnvelope()))
    evaluator = MockEvaluator("evaluator-1", store)

    halt.halt(reason="owner stop")
    assert halt.is_halted()
    with pytest.raises(WorkerError):
        run_task(store=store, scheduler=scheduler, worker=worker, evaluator=evaluator,
                 governor=governor, halt=halt, task_id="task-1", repo_sha="abc1234abcd")
    # Restart: halt state is durable (replayed from the ledger).
    store.close()
    store2 = EventStore(db, now=fixed_now)
    halt2 = HaltSupervisor(store2, repo_sha=goal.base_commit)
    assert halt2.is_halted()
    halt2.resume(reason="owner resumed")
    assert not halt2.is_halted()
    store2.close()


def test_cancel_from_running(env):
    store, scheduler, governor, halt = env
    scheduler.claim("task-1", "worker-1")
    scheduler.transition("task-1", "RUNNING", actor="worker-1")
    scheduler.cancel("task-1", reason="operator")
    assert store.task_status("task-1") == "CANCELLED"
    with pytest.raises(SchedulerError):
        scheduler.claim("task-1", "worker-2")


def test_illegal_transition_fails_closed(env):
    store, scheduler, governor, halt = env
    with pytest.raises(SchedulerError):
        scheduler.transition("task-1", "ACCEPTED", actor="worker-1")  # READY -> ACCEPTED


def test_dependencies_block_readiness(fixed_now, goal, task):
    store = EventStore(":memory:", now=fixed_now)
    scheduler = AgentScheduler(store, repo_sha=goal.base_commit, now=fixed_now)
    t1 = task.model_copy(update={"task_id": "dep", "owned_paths": ("src/dep.py",)})
    t2 = task.model_copy(update={"task_id": "main", "owned_paths": ("src/main.py",),
                                 "depends_on": ("dep",)})
    scheduler.submit_plan(goal, TaskGraph(goal_id=goal.goal_id, tasks=(t1, t2)))
    assert scheduler.ready_tasks() == ["dep"]
    scheduler.claim("dep", "worker-1")
    scheduler.transition("dep", "RUNNING", actor="worker-1")
    scheduler.transition("dep", "EVALUATING", actor="worker-1", reason="done")
    scheduler.record_evaluation("dep", verdict="PASS", evaluator_id="eval-1",
                                attempt_id="a1", receipt_payload={"ok": True})
    assert scheduler.ready_tasks() == ["main"]
    store.close()


def _intent(tmp_intent_id, paths, base="abc1234abcd", worker="worker-1"):
    return ChangeIntent(
        intent_id=tmp_intent_id, intent_version=1, goal_id="goal-1", task_id="task-1",
        worker_id=worker, accountable_owner=worker, base_commit=base,
        scope=IntentScope(paths=paths), operations=("edit",),
        acceptance_command="pytest -q", budget=BudgetEnvelope(max_tokens=100),
        expires_at_unix=1_800_000_000, policy_version="p1",
    )


def test_intent_admission_serializes_overlaps_and_denies_stale(fixed_now):
    store = EventStore(":memory:", now=fixed_now)
    admission = IntentAdmission(store)
    a = admission.admit(_intent("i1", ("src/module/",)), current_commit="abc1234abcd")
    assert a.outcome == "ADMITTED_PARALLEL"
    b = admission.admit(_intent("i2", ("src/module/sub/",)), current_commit="abc1234abcd")
    assert b.outcome == "ADMITTED_SERIAL" and b.conflict_ids == ("i1",)
    stale = admission.admit(_intent("i3", ("src/other/",), base="old1234old"),
                            current_commit="abc1234abcd")
    assert stale.outcome == "DENIED" and "stale_base_commit" in stale.reason_codes
    protected = admission.admit(
        _intent("i4", ("src/inference_factory/ledger/store.py",)),
        current_commit="abc1234abcd",
    )
    assert protected.outcome == "DENIED"
    store.close()


def test_integration_authority_gates(fixed_now):
    store = EventStore(":memory:", now=fixed_now)
    admission = IntentAdmission(store)
    ia = IntegrationAuthority(store, admission, repo_sha="abc1234abcd")
    passing = {"candidate_commit": "abc1234abcd", "verdict": "PASS", "evaluator_id": "eval-1"}

    # Valid path integrates and frees the slot (first, while still admitted).
    intent0 = _intent("i0", ("src/module0/",))
    assert admission.admit(intent0, current_commit="abc1234abcd").outcome == "ADMITTED_PARALLEL"
    ok = ia.integrate(intent0, diff_paths=["src/module0/x.py"], evaluator_receipt=passing)
    assert ok.startswith("int-i0")
    assert "i0" not in admission.active

    # Out-of-scope diff quarantines.
    intent1 = _intent("i1", ("src/module/",))
    assert admission.admit(intent1, current_commit="abc1234abcd").outcome == "ADMITTED_PARALLEL"
    with pytest.raises(QuarantineError):
        ia.integrate(intent1, diff_paths=["src/elsewhere.py"], evaluator_receipt=passing)
    assert "i1" not in admission.active

    # Non-passing evaluator receipt quarantines.
    intent2 = _intent("i2", ("src/module2/",))
    admission.admit(intent2, current_commit="abc1234abcd")
    with pytest.raises(QuarantineError):
        ia.integrate(intent2, diff_paths=["src/module2/x.py"],
                     evaluator_receipt={"candidate_commit": "abc1234abcd", "verdict": "FAIL",
                                        "evaluator_id": "eval-1"})

    # Worker self-approval quarantines.
    intent3 = _intent("i3", ("src/module3/",))
    admission.admit(intent3, current_commit="abc1234abcd")
    with pytest.raises(QuarantineError):
        ia.integrate(intent3, diff_paths=["src/module3/x.py"],
                     evaluator_receipt={"candidate_commit": "abc1234abcd", "verdict": "PASS",
                                        "evaluator_id": "worker-1"})

    # Unadmitted intent cannot integrate at all.
    with pytest.raises(QuarantineError):
        ia.integrate(_intent("i9", ("src/module9/",)), diff_paths=["src/module9/x.py"],
                     evaluator_receipt=passing)

    quarantined = store.events_by_type("candidate_quarantined")
    assert len(quarantined) == 3
    store.close()
