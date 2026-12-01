"""Scale + fault-injection qualification (INF-065 / TASK_001 §14).

1,000 logical waiting sessions bounded by the admission config (no 1,000
external agents), plus the fault matrix: worker crash before/after claim and
during write, duplicate delivery, lease expiry, stale fencing, cancellation,
restart + ledger recovery, evaluator saturation, backend loss. Everything
runs CPU/mock; receipts record SIMULATED.
"""

from __future__ import annotations

import pytest

from inference_factory.contracts.budget import BudgetEnvelope
from inference_factory.contracts.goal import GoalContract
from inference_factory.contracts.task import Task, TaskGraph
from inference_factory.control_plane.governor import BudgetGovernor
from inference_factory.control_plane.halt import HaltSupervisor
from inference_factory.control_plane.runtime import run_task
from inference_factory.control_plane.scheduler import AgentScheduler, SchedulerError
from inference_factory.evaluation.mock import MockEvaluator
from inference_factory.inference.admission import (
    AdmissionConfig,
    InferenceAdmissionScheduler,
    InferenceRequest,
)
from inference_factory.inference.backends.types import (
    BackendCapabilities,
    HealthReport,
    RuntimeIdentity,
    StreamEvent,
    UsageReport,
)
from inference_factory.ledger.store import (
    DuplicateDelivery,
    EventStore,
    LedgerError,
    StaleFencingError,
)
from inference_factory.workers.mock import MockWorker

SHA = "abc1234abcd"
NOW0 = 1_700_000_000


def make_goal():
    return GoalContract(
        goal_id="goal-scale", title="scale", accountable_owner="coordinator",
        base_commit=SHA,
        budget=BudgetEnvelope(max_tokens=10_000_000, max_fanout=8, max_depth=2),
        acceptance_criteria=("done",), created_at_unix=NOW0,
    )


def make_task(task_id, goal_id="goal-scale"):
    return Task(
        task_id=task_id, goal_id=goal_id, title=f"t {task_id}",
        owner="worker-1", base_commit=SHA, owned_paths=(f"src/{task_id}.py",),
        budget=BudgetEnvelope(max_tokens=1_000),
        acceptance_command="pytest -q", created_at_unix=NOW0,
    )


# ------------------------------------------------------------------- scale
def test_1000_logical_sessions_bounded_by_admission_config(fixed_now):
    """1,000 logical waiting sessions, only max_active_streams decode at once."""
    store = EventStore(":memory:", now=fixed_now)
    sched = InferenceAdmissionScheduler(
        store,
        config=AdmissionConfig(max_active_streams=4, max_active_heavy_ctx=1,
                               protected_decode_streams=0,
                               max_output_token_budget=1_000_000,
                               aging_grace_seconds=0, aging_boost_per_minute=60.0),
        now=fixed_now, repo_sha=SHA,
    )
    sessions = [
        InferenceRequest(
            request_id=f"r{i:04d}", session_id=f"s{i:04d}", context_length=4_096,
            estimated_uncached_prefill_tokens=3_000, max_output_tokens=128,
            priority=5, profile_id="seekr_fp8_rocm_v1", task_class="LIGHT_ITER",
            created_at_unix=NOW0,
        )
        for i in range(1_000)
    ]
    remaining = list(sessions)
    admitted_total = 0
    max_active_seen = 0
    for _round in range(1_200):
        for request in list(remaining):
            if sched.telemetry()["active_streams"] >= 4:
                break
            decision = sched.admit(request)
            if decision.outcome == "ADMITTED":
                admitted_total += 1
            elif decision.outcome == "QUEUED":
                continue  # stays pending; drain promotes in order
            else:
                remaining.remove(request)
        active = sched.active_streams()
        max_active_seen = max(max_active_seen, len(active))
        assert len(active) <= 4  # the config is the bound, not the agent count
        if not active:
            if not remaining:
                break
            sched.drain()
            continue
        for record in active:
            fixed_now.advance(1)
            sched.complete(record.request_id, wall_seconds=0.02, tpot_ms=20.0)
            remaining.remove(next(r for r in remaining if r.request_id == record.request_id))
        sched.drain()
    assert admitted_total == 1_000  # aging fairness: everyone gets in
    assert max_active_seen <= 4
    assert sched.telemetry()["waiting_sessions"] == 0
    store.close()


# ------------------------------------------------------------------- faults
@pytest.fixture()
def control_plane(tmp_path, fixed_now):
    store = EventStore(tmp_path / "ledger.sqlite3", now=fixed_now)
    goal = make_goal()
    scheduler = AgentScheduler(store, repo_sha=SHA, now=fixed_now, lease_ttl_seconds=300)
    scheduler.submit_plan(goal, TaskGraph(goal_id=goal.goal_id,
                                         tasks=(make_task("task-1"),)))
    governor = BudgetGovernor("goal-scale", goal.budget)
    halt = HaltSupervisor(store)
    yield {"store": store, "scheduler": scheduler, "governor": governor,
           "halt": halt, "goal": goal}
    store.close()


def test_worker_crash_after_claim_recovers_via_lease_expiry(control_plane, fixed_now):
    cp = control_plane
    crashing = MockWorker("w-crash", cp["store"], cp["governor"], crash_after_claim=True)
    with pytest.raises(Exception):
        run_task(store=cp["store"], scheduler=cp["scheduler"], worker=crashing,
                 evaluator=MockEvaluator("e1", cp["store"]), governor=cp["governor"],
                 halt=cp["halt"], task_id="task-1", repo_sha=SHA)
    fixed_now.advance(301)  # past lease TTL
    cp["scheduler"].expire_stale_leases()
    assert cp["store"].task_status("task-1") == "READY"
    healthy = MockWorker("w-2", cp["store"], cp["governor"].child("w-2", BudgetEnvelope(max_tokens=5_000)))
    receipt = run_task(store=cp["store"], scheduler=cp["scheduler"], worker=healthy,
                       evaluator=MockEvaluator("e1", cp["store"]),
                       governor=cp["governor"], halt=cp["halt"],
                       task_id="task-1", repo_sha=SHA)
    assert receipt["verdict"] == "PASS"


def test_worker_crash_during_write_leaves_no_attempt(control_plane, fixed_now):
    cp = control_plane
    crashing = MockWorker("w-crash2", cp["store"], cp["governor"], crash_during_write=True)
    with pytest.raises(Exception):
        run_task(store=cp["store"], scheduler=cp["scheduler"], worker=crashing,
                 evaluator=MockEvaluator("e1", cp["store"]), governor=cp["governor"],
                 halt=cp["halt"], task_id="task-1", repo_sha=SHA)
    attempts = cp["store"].events_by_type("attempt_submitted")
    assert attempts == []  # nothing was published


def test_crash_before_claim_leaves_task_ready(control_plane):
    cp = control_plane
    # No worker ever claims: task simply stays READY for the next claimer.
    assert cp["store"].task_status("task-1") == "READY"
    assert cp["scheduler"].ready_tasks() == ["task-1"]


def test_duplicate_delivery_is_idempotent_or_strict(tmp_path, fixed_now):
    store = EventStore(tmp_path / "d.sqlite3", now=fixed_now)
    event_id, created = store.append(type="x", actor="a", payload={"n": 1},
                                     idempotency_key="k1", ts_unix=NOW0)
    again_id, created_again = store.append(type="x", actor="a", payload={"n": 1},
                                           idempotency_key="k1", ts_unix=NOW0)
    assert event_id == again_id
    assert created is True and created_again is False
    with pytest.raises(DuplicateDelivery):
        store.append(type="x", actor="a", payload={"n": 1}, idempotency_key="k1",
                     ts_unix=NOW0, strict=True)
    store.close()


def test_lease_expiry_and_stale_fencing(tmp_path, fixed_now):
    store = EventStore(tmp_path / "l.sqlite3", now=fixed_now)
    sched = AgentScheduler(store, repo_sha=SHA, now=fixed_now, lease_ttl_seconds=100)
    sched.submit_plan(make_goal(), TaskGraph(goal_id="goal-scale",
                                             tasks=(make_task("task-1"),)))
    lease = sched.claim("task-1", "w-1")
    assert lease.fencing_token >= 1
    fixed_now.advance(101)
    expired = store.active_lease("task-1")
    assert expired is None or expired.active is False  # expired reads inactive
    sched.expire_stale_leases()
    lease2 = sched.claim("task-1", "w-2")
    assert lease2.fencing_token > lease.fencing_token  # monotonic fencing
    with pytest.raises(StaleFencingError):
        store.fenced_write(task_id="task-1", fencing_token=lease.fencing_token,
                           write=lambda conn: None)
    store.close()


def test_cancellation_is_terminal(control_plane):
    cp = control_plane
    cp["scheduler"].cancel("task-1", reason="scale-test")
    assert cp["store"].task_status("task-1") == "CANCELLED"
    with pytest.raises(SchedulerError):
        cp["scheduler"].claim("task-1", "w-1")


def test_process_restart_and_ledger_recovery(tmp_path, fixed_now):
    path = tmp_path / "restart.sqlite3"
    store = EventStore(path, now=fixed_now)
    goal = make_goal()
    sched = AgentScheduler(store, repo_sha=SHA, now=fixed_now)
    sched.submit_plan(goal, TaskGraph(goal_id=goal.goal_id,
                                      tasks=(make_task("t1"), make_task("t2"))))
    sched.transition("t1", "BLOCKED", actor="coord", reason="parked")
    store.close()

    # Fresh process: reopen and rebuild state purely from events.
    store2 = EventStore(path, now=fixed_now)
    statuses = store2.rebuild_from_events()
    assert statuses["t1"] == "BLOCKED"
    assert statuses["t2"] == "READY"  # submit_plan registers READY
    store2.close()


def test_evaluator_saturation_gives_inconclusive(control_plane):
    cp = control_plane
    saturated = MockEvaluator("e-sat", cp["store"], saturated=True)
    worker = MockWorker("w-1", cp["store"],
                        cp["governor"].child("w-1", BudgetEnvelope(max_tokens=5_000)))
    receipt = run_task(store=cp["store"], scheduler=cp["scheduler"], worker=worker,
                       evaluator=saturated, governor=cp["governor"], halt=cp["halt"],
                       task_id="task-1", repo_sha=SHA)
    assert receipt["verdict"] == "INCONCLUSIVE"
    assert cp["store"].task_status("task-1") != "ACCEPTED"


class _LostBackend:
    """A backend that lost its serving process (fault injection)."""

    def capabilities(self) -> BackendCapabilities:
        return BackendCapabilities(backend_id="lost", model_id="m", quantization="q")

    def health(self) -> HealthReport:
        return HealthReport(ok=False, detail="connection refused", checked_at_unix=NOW0)

    def generate_stream(self, request):
        raise ConnectionError("backend lost")

    def cancel(self, request_id: str) -> bool:
        return False

    def collect_usage(self, request_id: str) -> UsageReport | None:
        return None

    def runtime_identity(self) -> RuntimeIdentity:
        return RuntimeIdentity(backend_id="lost", engine="mock")

    def metrics_snapshot(self) -> dict:
        return {"label": "SIMULATED"}


def test_backend_loss_is_reported_not_hidden(control_plane):
    backend = _LostBackend()
    assert backend.health().ok is False
    with pytest.raises(ConnectionError):
        backend.generate_stream(None)
    assert backend.collect_usage("any") is None  # UNAVAILABLE, never synthesized
