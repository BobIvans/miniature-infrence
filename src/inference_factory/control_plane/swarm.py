"""Bounded sequential autonomous coding loop on the canonical control plane.

This orchestration layer reuses TaskGraph, EventStore, AgentScheduler,
BudgetGovernor, Worker, Evaluator and HaltSupervisor. It does not create a
second scheduler, ledger, memory store or repository graph.
"""
from __future__ import annotations

import hashlib
from dataclasses import asdict, dataclass
from typing import Sequence

from inference_factory.control_plane.governor import BudgetGovernor
from inference_factory.control_plane.halt import HaltSupervisor
from inference_factory.control_plane.runtime import run_task
from inference_factory.control_plane.scheduler import AgentScheduler
from inference_factory.contracts.task import TERMINAL_TASK_STATES, Task
from inference_factory.evaluation.base import Evaluator
from inference_factory.ledger.store import EventStore
from inference_factory.workers.base import Worker, WorkerError

MAX_TASKS_PER_RUN = 32


class SwarmError(RuntimeError):
    """The bounded swarm cannot safely begin or continue."""


@dataclass(frozen=True)
class SwarmRunReceipt:
    run_id: str
    goal_id: str
    repo_sha: str
    status: str
    execution_label: str
    processed_task_ids: tuple[str, ...]
    accepted_task_ids: tuple[str, ...]
    blocked_task_ids: tuple[str, ...]
    failed_task_ids: tuple[str, ...]
    remaining_task_ids: tuple[str, ...]
    reason_code: str

    def as_dict(self) -> dict:
        return asdict(self)


class AutonomousCodingLoop:
    """Sequential DAG dispatcher with one explicit operator grant per run.

    Plan-only is the default. Execution requires an approval reference, exact
    repository SHA, distinct evaluator identity and a bounded task count.
    Workers execute one at a time; dependent tasks become eligible only after
    their dependencies receive an ACCEPTED evaluator verdict.

    This class orchestrates supplied adapters; it does not certify their
    isolation. Hermes' linked Git worktree is not an OS/container sandbox.
    Live worker use remains blocked until a separate sandbox and real evaluator
    are qualified. Mock adapters are always labelled SIMULATED.
    """

    def __init__(
        self,
        *,
        store: EventStore,
        scheduler: AgentScheduler,
        evaluator: Evaluator,
        governor: BudgetGovernor,
        halt: HaltSupervisor,
        workers: Sequence[Worker],
        goal_id: str,
        repo_sha: str,
    ) -> None:
        if not goal_id.strip() or not repo_sha.strip():
            raise ValueError("goal_id and repo_sha are required")
        if scheduler.repo_sha != repo_sha:
            raise SwarmError("scheduler repository SHA differs from loop SHA")
        if not workers:
            raise SwarmError("at least one worker must be registered")

        worker_ids = [worker.capability.worker_id for worker in workers]
        if len(set(worker_ids)) != len(worker_ids):
            raise SwarmError("worker_id values must be unique")
        if evaluator.evaluator_id in set(worker_ids):
            raise SwarmError("evaluator identity must differ from every worker")

        self.store = store
        self.scheduler = scheduler
        self.evaluator = evaluator
        self.governor = governor
        self.halt = halt
        self.workers = tuple(workers)
        self.goal_id = goal_id
        self.repo_sha = repo_sha
        self._worker_cursor = 0

    def _goal_rows(self) -> list[dict]:
        return [
            row for row in self.store.tasks()
            if row["goal_id"] == self.goal_id
        ]

    def _goal_ready_ids(self) -> list[str]:
        goal_ids = {row["task_id"] for row in self._goal_rows()}
        return [
            task_id for task_id in self.scheduler.ready_tasks()
            if task_id in goal_ids
        ]

    def _remaining_ids(self) -> tuple[str, ...]:
        return tuple(
            row["task_id"] for row in self._goal_rows()
            if row["status"] not in TERMINAL_TASK_STATES
        )

    def _task(self, task_id: str) -> Task:
        events = self.store.events_for_task(task_id)
        registrations = [
            event for event in events
            if event.type == "task_registered"
        ]
        if not registrations:
            raise SwarmError(f"task {task_id} has no task_registered event")
        payload = registrations[-1].payload.get("task")
        if not isinstance(payload, dict):
            raise SwarmError(f"task {task_id} registration payload is malformed")
        task = Task.model_validate(payload)
        if task.goal_id != self.goal_id:
            raise SwarmError(f"task {task_id} belongs to another goal")
        return task

    def _select_worker(self) -> Worker | None:
        compatible = [
            worker for worker in self.workers
            if worker.capability.can_mutate_files
            and "implementation" in worker.capability.roles
            and worker.capability.max_parallel_tasks >= 1
        ]
        if not compatible:
            return None
        compatible.sort(key=lambda item: item.capability.worker_id)
        selected = compatible[self._worker_cursor % len(compatible)]
        self._worker_cursor += 1
        return selected

    def _execution_label(self, worker: Worker) -> str:
        # MockEvaluator only checks artifact existence; it does not run tests.
        if (
            worker.__class__.__module__.endswith(".mock")
            or self.evaluator.__class__.__module__.endswith(".mock")
        ):
            return "SIMULATED"
        return "UNQUALIFIED_CANDIDATE"

    def _run_id(self, approval_ref: str) -> str:
        digest = hashlib.sha256(
            f"{self.goal_id}:{self.repo_sha}:{approval_ref}".encode("utf-8")
        ).hexdigest()[:20]
        return f"swarm-{digest}"

    def run(
        self,
        *,
        max_tasks: int = 1,
        execute: bool = False,
        approval_ref: str | None = None,
    ) -> SwarmRunReceipt:
        """Plan or execute up to max_tasks sequential task attempts.

        Reusing an approval reference is rejected. No automatic retry, commit,
        push, PR creation or merge occurs in this loop.
        """
        if not 1 <= max_tasks <= MAX_TASKS_PER_RUN:
            raise ValueError(
                f"max_tasks must be between 1 and {MAX_TASKS_PER_RUN}"
            )
        # The loop is deliberately sequential: concurrency fan-out is one.
        if not self.governor.can_spawn(fanout=1, depth=1):
            raise SwarmError("goal budget does not admit worker execution")

        ready = self._goal_ready_ids()
        if not execute:
            return SwarmRunReceipt(
                run_id=f"plan-{self.goal_id}",
                goal_id=self.goal_id,
                repo_sha=self.repo_sha,
                status="PLAN_ONLY",
                execution_label="NOT_EXECUTED",
                processed_task_ids=(),
                accepted_task_ids=(),
                blocked_task_ids=(),
                failed_task_ids=(),
                remaining_task_ids=self._remaining_ids(),
                reason_code="execute_flag_not_enabled",
            )

        if not isinstance(approval_ref, str) or not approval_ref.strip():
            raise SwarmError("an explicit, non-empty approval_ref is required")
        run_id = self._run_id(approval_ref)
        if self.halt.is_halted():
            return self._receipt(
                run_id=run_id,
                status="HALTED",
                label="NOT_EXECUTED",
                processed=(),
                accepted=(),
                blocked=(),
                failed=(),
                reason="halt_active_before_start",
            )

        approval_sha = hashlib.sha256(
            approval_ref.encode("utf-8")
        ).hexdigest()
        _, created = self.store.append(
            type="swarm_run_started",
            actor="operator",
            goal_id=self.goal_id,
            repo_sha=self.repo_sha,
            payload={
                "run_id": run_id,
                "max_tasks": max_tasks,
                "execution_mode": "BOUNDED_SEQUENTIAL",
                "approval_ref_sha256": approval_sha,
                "auto_retry": False,
                "auto_commit": False,
                "auto_push": False,
                "auto_pr": False,
                "auto_merge": False,
            },
            idempotency_key=f"swarm-start:{run_id}",
            strict=False,
        )
        if not created:
            raise SwarmError("approval_ref has already been consumed")

        processed: list[str] = []
        accepted: list[str] = []
        blocked: list[str] = []
        failed: list[str] = []
        labels: list[str] = []
        status = "COMPLETED"
        reason = "all_goal_tasks_terminal_or_accepted"

        while len(processed) < max_tasks:
            if self.halt.is_halted():
                status, reason = "HALTED", "halt_issued_during_run"
                break

            ready = self._goal_ready_ids()
            if not ready:
                rows = self._goal_rows()
                states = [row["status"] for row in rows]
                if rows and all(
                    state in TERMINAL_TASK_STATES for state in states
                ):
                    status = (
                        "COMPLETED"
                        if all(state == "ACCEPTED" for state in states)
                        else "STOPPED_WITH_TERMINAL_TASKS"
                    )
                    reason = "goal_tasks_terminal"
                elif any(state == "FAILED_RETRYABLE" for state in states):
                    status, reason = (
                        "PAUSED_RETRYABLE",
                        "retry_requires_separate_operator_action",
                    )
                else:
                    status, reason = (
                        "WAITING_FOR_DEPENDENCIES_OR_REVIEW",
                        "no_ready_task",
                    )
                break

            task_id = ready[0]
            task = self._task(task_id)
            if task.base_commit != self.repo_sha:
                self.scheduler.transition(
                    task_id,
                    "BLOCKED",
                    actor="coordinator",
                    reason="task_base_sha_mismatch",
                )
                blocked.append(task_id)
                continue
            if not task.owned_paths:
                self.scheduler.transition(
                    task_id,
                    "BLOCKED",
                    actor="coordinator",
                    reason="implementation_task_missing_owned_paths",
                )
                blocked.append(task_id)
                continue

            worker = self._select_worker()
            if worker is None:
                status, reason = (
                    "BLOCKED_NO_IMPLEMENTER",
                    "no_mutating_implementation_worker",
                )
                break

            dispatch_key = f"swarm-dispatch:{run_id}:{task_id}"
            _, dispatch_created = self.store.append(
                type="swarm_task_dispatched",
                actor="coordinator",
                goal_id=self.goal_id,
                task_id=task_id,
                repo_sha=self.repo_sha,
                payload={
                    "run_id": run_id,
                    "worker_id": worker.capability.worker_id,
                    "owned_paths": list(task.owned_paths),
                    "approval_ref_sha256": approval_sha,
                },
                idempotency_key=dispatch_key,
                strict=False,
            )
            if not dispatch_created:
                status, reason = (
                    "STOPPED_DUPLICATE_DISPATCH",
                    "dispatch_event_already_exists",
                )
                break

            labels.append(self._execution_label(worker))
            try:
                result = run_task(
                    store=self.store,
                    scheduler=self.scheduler,
                    worker=worker,
                    evaluator=self.evaluator,
                    governor=self.governor,
                    halt=self.halt,
                    task_id=task_id,
                    repo_sha=self.repo_sha,
                )
            except WorkerError as exc:
                current = self.store.task_status(task_id)
                if self.halt.is_halted():
                    if current != "READY":
                        processed.append(task_id)
                    status, reason = "HALTED", "halt_during_worker_execution"
                    break
                processed.append(task_id)
                failed.append(task_id)
                status, reason = "WORKER_INTERRUPTED", type(exc).__name__
                break
            except Exception as exc:
                processed.append(task_id)
                failed.append(task_id)
                status, reason = "EXECUTION_ERROR", type(exc).__name__
                break

            processed.append(task_id)
            if result["status"] == "ACCEPTED":
                accepted.append(task_id)
                continue
            if result["status"] == "FAILED_RETRYABLE":
                failed.append(task_id)
                status, reason = (
                    "PAUSED_RETRYABLE",
                    "candidate_not_accepted_retry_requires_review",
                )
                break
            failed.append(task_id)
            status, reason = (
                "STOPPED_AFTER_NON_ACCEPTED_VERDICT",
                "evaluator_did_not_accept",
            )
            break

        remaining = self._remaining_ids()
        if (
            status == "COMPLETED"
            and len(processed) >= max_tasks
            and remaining
        ):
            status, reason = "YIELDED_MAX_TASKS", "run_task_limit_reached"

        label = (
            "NOT_EXECUTED"
            if not labels
            else (
                "SIMULATED"
                if all(item == "SIMULATED" for item in labels)
                else (
                    "MIXED_OR_UNQUALIFIED"
                    if "SIMULATED" in labels
                    else "UNQUALIFIED_CANDIDATE"
                )
            )
        )
        receipt = self._receipt(
            run_id=run_id,
            status=status,
            label=label,
            processed=tuple(processed),
            accepted=tuple(accepted),
            blocked=tuple(blocked),
            failed=tuple(failed),
            reason=reason,
        )
        self.store.append(
            type="swarm_run_finished",
            actor="coordinator",
            goal_id=self.goal_id,
            repo_sha=self.repo_sha,
            payload=receipt.as_dict(),
            idempotency_key=f"swarm-finish:{run_id}",
        )
        return receipt

    def _receipt(
        self,
        *,
        run_id: str,
        status: str,
        label: str,
        processed: tuple[str, ...],
        accepted: tuple[str, ...],
        blocked: tuple[str, ...],
        failed: tuple[str, ...],
        reason: str,
    ) -> SwarmRunReceipt:
        return SwarmRunReceipt(
            run_id=run_id,
            goal_id=self.goal_id,
            repo_sha=self.repo_sha,
            status=status,
            execution_label=label,
            processed_task_ids=processed,
            accepted_task_ids=accepted,
            blocked_task_ids=blocked,
            failed_task_ids=failed,
            remaining_task_ids=self._remaining_ids(),
            reason_code=reason,
        )
