"""Agent task scheduler: durable task lifecycle, leases, cancellation.

Distinct from the GPU inference admission scheduler (inference/admission/,
Slice 3): separate state, limits and telemetry.
"""

from __future__ import annotations

import json
import time
from typing import Callable

from inference_factory.contracts.change_intent import ADMISSION_OUTCOMES, ChangeIntent
from inference_factory.contracts.goal import GoalContract
from inference_factory.contracts.lease import Lease
from inference_factory.contracts.task import (
    ALLOWED_TRANSITIONS,
    TERMINAL_TASK_STATES,
    Task,
    TaskGraph,
)
from inference_factory.contracts.validation import ValidationError, validate_plan
from inference_factory.ledger.store import EventStore, LedgerError, StaleFencingError

LEASE_TTL_SECONDS = 300


class SchedulerError(Exception):
    pass


class AgentScheduler:
    """Owns the task DAG and lifecycle transitions on top of the EventStore."""

    def __init__(
        self,
        store: EventStore,
        *,
        repo_sha: str = "unknown",
        now: Callable[[], int] | None = None,
        lease_ttl_seconds: int = LEASE_TTL_SECONDS,
    ) -> None:
        self.store = store
        self.repo_sha = repo_sha
        self._now = now or (lambda: int(time.time()))
        self.lease_ttl = lease_ttl_seconds

    # -------------------------------------------------------------- plan intake
    def submit_plan(self, goal: GoalContract, graph: TaskGraph) -> list[str]:
        """Deterministically validate then durably register goal+tasks.

        LLM planning may propose; this code validates. Invalid plans fail
        closed and nothing is written.
        """
        validate_plan(graph, goal)  # raises ValidationError
        self.store.append(
            type="goal_registered",
            actor="coordinator",
            goal_id=goal.goal_id,
            repo_sha=self.repo_sha,
            payload=goal.model_dump(mode="json"),
            idempotency_key=f"goal:{goal.goal_id}",
        )
        registered: list[str] = []
        for task in graph.tasks:
            eid, created = self.store.append(
                type="task_registered",
                actor="coordinator",
                goal_id=goal.goal_id,
                task_id=task.task_id,
                repo_sha=self.repo_sha,
                payload={
                    "task": task.model_dump(mode="json"),
                    "initial_status": "READY" if task.status == "PROPOSED" else task.status,
                },
                idempotency_key=f"task-reg:{task.task_id}",
            )
            self.store.upsert_task(
                task_id=task.task_id,
                goal_id=goal.goal_id,
                parent_task_id=task.parent_task_id,
                status="READY" if task.status == "PROPOSED" else task.status,
                ts_unix=self._now(),
            )
            registered.append(task.task_id)
        return registered

    # -------------------------------------------------------------- transitions
    def transition(
        self,
        task_id: str,
        to_status: str,
        *,
        actor: str,
        reason: str = "",
        idempotency_key: str | None = None,
    ) -> None:
        current = self.store.task_status(task_id)
        if current is None:
            raise SchedulerError(f"unknown task {task_id}")
        if current not in ALLOWED_TRANSITIONS:
            raise SchedulerError(f"task {task_id} in ungoverned state {current}")
        if to_status not in ALLOWED_TRANSITIONS[current]:
            raise SchedulerError(
                f"illegal transition {task_id}: {current} -> {to_status}"
            )
        self.store.append(
            type="task_status",
            actor=actor,
            task_id=task_id,
            repo_sha=self.repo_sha,
            payload={"from_status": current, "to_status": to_status, "reason": reason},
            idempotency_key=idempotency_key or f"status:{task_id}:{to_status}:{reason}:{self._now()}",
        )
        self.store.upsert_task(
            task_id=task_id,
            goal_id=self._goal_of(task_id) or "unknown",
            parent_task_id=None,
            status=to_status,
            ts_unix=self._now(),
        )

    def _goal_of(self, task_id: str) -> str | None:
        row = self.store._conn.execute(
            "SELECT goal_id FROM tasks WHERE task_id=?", (task_id,)
        ).fetchone()
        return row["goal_id"] if row is not None else None

    def ready_tasks(self) -> list[str]:
        return [
            t["task_id"]
            for t in self.store.tasks()
            if t["status"] == "READY" and t["task_id"] not in _blocked_by_deps(self.store)
        ]

    # -------------------------------------------------------------- claiming
    def claim(self, task_id: str, worker_id: str) -> Lease:
        """Lease a READY task to a worker (lease-based claim, AGENTS.md).

        Expired claims return to the queue: claiming over an expired lease
        succeeds with a new fencing token; an active foreign lease is rejected.
        """
        status = self.store.task_status(task_id)
        if status not in ("READY", "LEASED"):
            raise SchedulerError(f"task {task_id} not claimable (status={status})")
        ts = self._now()
        lease = self.store.acquire_lease(
            task_id=task_id, worker_id=worker_id, ttl_seconds=self.lease_ttl, ts_unix=ts
        )
        self.store.append(
            type="task_leased",
            actor=worker_id,
            task_id=task_id,
            repo_sha=self.repo_sha,
            payload={
                "fencing_token": lease.fencing_token,
                "expires_at_unix": lease.expires_at_unix,
            },
            idempotency_key=f"lease:{task_id}:{lease.fencing_token}",
        )
        if status == "READY":
            self.transition(task_id, "LEASED", actor=worker_id,
                            idempotency_key=f"status-lease:{task_id}:{lease.fencing_token}")
        return Lease(
            task_id=task_id,
            worker_id=worker_id,
            fencing_token=lease.fencing_token,
            acquired_at_unix=lease.acquired_at_unix,
            expires_at_unix=lease.expires_at_unix,
            heartbeat_at_unix=lease.heartbeat_at_unix,
        )

    def heartbeat(self, lease: Lease) -> Lease:
        row = self.store.heartbeat_lease(
            task_id=lease.task_id,
            worker_id=lease.worker_id,
            ttl_seconds=self.lease_ttl,
            ts_unix=self._now(),
        )
        return Lease(
            task_id=row.task_id, worker_id=row.worker_id,
            fencing_token=row.fencing_token, acquired_at_unix=row.acquired_at_unix,
            expires_at_unix=row.expires_at_unix, heartbeat_at_unix=row.heartbeat_at_unix,
        )

    def release(self, lease: Lease) -> None:
        self.store.release_lease(task_id=lease.task_id, worker_id=lease.worker_id,
                                 ts_unix=self._now())

    def expire_stale_leases(self) -> list[str]:
        """Return tasks whose lease expired; their tasks go back to READY."""
        expired: list[str] = []
        ts = self._now()
        for row in self.store._conn.execute(
            "SELECT task_id FROM leases WHERE active=1 AND expires_at_unix<=?", (ts,)
        ).fetchall():
            task_id = row["task_id"]
            self.store._conn.execute(
                "UPDATE leases SET active=0 WHERE task_id=?", (task_id,)
            )
            status = self.store.task_status(task_id)
            if status in ("LEASED", "RUNNING"):
                # Expired claims return to the queue (AGENTS.md lease policy).
                self.transition(
                    task_id, "READY",
                    actor="coordinator",
                    reason="lease_expired",
                    idempotency_key=f"expire:{task_id}:{ts}",
                )
            expired.append(task_id)
        return expired

    # -------------------------------------------------------------- lifecycle
    def submit_attempt(self, task_id: str, *, worker_id: str, fencing_token: int,
                       artifact_ids: list[str], attempt_id: str) -> str:
        """Worker finished implementing; move to evaluation (fenced write)."""
        status = self.store.task_status(task_id)
        if status != "RUNNING":
            raise SchedulerError(f"task {task_id} not RUNNING (status={status})")
        try:
            self.store.fenced_write(
                task_id=task_id,
                fencing_token=fencing_token,
                write=lambda conn: conn.execute(
                    "SELECT 1"  # fenced no-op: proves token validity before side effects
                ),
            )
        except StaleFencingError:
            self.transition(task_id, "QUARANTINED", actor="coordinator",
                            reason="stale_fencing_token_write")
            raise
        self.store.append(
            type="attempt_submitted",
            actor=worker_id,
            task_id=task_id,
            repo_sha=self.repo_sha,
            payload={"attempt_id": attempt_id, "artifact_ids": artifact_ids,
                     "fencing_token": fencing_token},
            idempotency_key=f"attempt:{attempt_id}",
        )
        self.transition(task_id, "EVALUATING", actor=worker_id,
                        idempotency_key=f"status-eval:{attempt_id}")
        return attempt_id

    def record_evaluation(self, task_id: str, *, verdict: str, evaluator_id: str,
                          attempt_id: str, receipt_payload: dict) -> None:
        if verdict == "PASS":
            self.transition(task_id, "ACCEPTED", actor=evaluator_id,
                            reason=f"evaluator:{attempt_id}")
        elif verdict == "FAIL":
            self.transition(task_id, "REJECTED", actor=evaluator_id,
                            reason=f"evaluator:{attempt_id}")
        else:  # INCONCLUSIVE — evaluator saturation causes backpressure, not failure
            self.transition(task_id, "FAILED_RETRYABLE", actor=evaluator_id,
                            reason=f"evaluator_inconclusive:{attempt_id}")
        self.store.append(
            type="evaluation_recorded",
            actor=evaluator_id,
            task_id=task_id,
            repo_sha=self.repo_sha,
            payload={"attempt_id": attempt_id, **receipt_payload},
            idempotency_key=f"eval:{attempt_id}",
        )

    def cancel(self, task_id: str, *, reason: str) -> None:
        """Out-of-band cancellation from any non-terminal state."""
        status = self.store.task_status(task_id)
        if status in TERMINAL_TASK_STATES:
            if status != "CANCELLED":
                raise SchedulerError(f"task {task_id} already terminal ({status})")
            return
        self.transition(task_id, "CANCELLED", actor="coordinator", reason=reason,
                        idempotency_key=f"cancel:{task_id}:{reason}")

    def retry(self, task_id: str, *, reason: str) -> None:
        status = self.store.task_status(task_id)
        if status != "FAILED_RETRYABLE":
            raise SchedulerError(f"task {task_id} not retryable (status={status})")
        row = self.store._conn.execute(
            "SELECT retries FROM tasks WHERE task_id=?", (task_id,)
        ).fetchone()
        retries = int(row["retries"]) + 1 if row else 1
        self.store._conn.execute(
            "UPDATE tasks SET retries=? WHERE task_id=?", (retries, task_id)
        )
        self.transition(task_id, "READY", actor="coordinator",
                        reason=f"retry:{reason}", idempotency_key=f"retry:{task_id}:{retries}")


def _blocked_by_deps(store: EventStore) -> set[str]:
    """Task ids whose dependencies are not ACCEPTED yet."""
    all_tasks = {t["task_id"]: t for t in store.tasks()}
    blocked: set[str] = set()
    for tid, t in all_tasks.items():
        # Dependencies are encoded in events; simplest is the tasks table + graph events.
        # TaskGraph deps live in the registered payload:
        reg = store._conn.execute(
            "SELECT payload FROM events WHERE type='task_registered' AND task_id=?"
            " ORDER BY id DESC LIMIT 1",
            (tid,),
        ).fetchone()
        if reg is None:
            continue
        deps = json.loads(reg["payload"]).get("task", {}).get("depends_on", ())
        for dep in deps:
            dep_status = all_tasks.get(dep, {}).get("status")
            if dep != tid and dep_status != "ACCEPTED":
                blocked.add(tid)
                break
    return blocked
