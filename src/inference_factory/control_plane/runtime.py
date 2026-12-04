"""Local runtime driver: runs one task end-to-end through the control plane.

The canonical sequence is claim -> execute -> fenced submit -> independent
evaluation. Worker crashes retain their lease for expiry/fencing recovery;
known non-crash exits release the lease after recording a retryable state.
"""
from __future__ import annotations

import json

from inference_factory.control_plane.governor import BudgetGovernor
from inference_factory.control_plane.halt import HaltSupervisor
from inference_factory.control_plane.scheduler import AgentScheduler, SchedulerError
from inference_factory.evaluation.base import Evaluator
from inference_factory.ledger.store import EventStore
from inference_factory.workers.base import Worker, WorkerError


def run_task(
    *,
    store: EventStore,
    scheduler: AgentScheduler,
    worker: Worker,
    evaluator: Evaluator,
    governor: BudgetGovernor,
    halt: HaltSupervisor,
    task_id: str,
    repo_sha: str,
) -> dict:
    """Execute one task attempt and its evaluation; return a durable receipt."""
    if halt.is_halted():
        raise WorkerError("halted before claim")

    worker_governor = getattr(worker, "governor", None)
    if not isinstance(worker_governor, BudgetGovernor):
        raise WorkerError("worker has no BudgetGovernor for task-level charging")
    cursor = worker_governor
    while cursor is not None and cursor is not governor:
        cursor = cursor.parent
    if cursor is None:
        raise WorkerError("worker BudgetGovernor is not linked to the goal governor")

    lease = scheduler.claim(task_id, worker.capability.worker_id)
    scheduler.transition(
        task_id,
        "RUNNING",
        actor=worker.capability.worker_id,
        reason="worker_started",
    )

    if halt.is_halted():
        scheduler.transition(
            task_id,
            "READY",
            actor="coordinator",
            reason="halt_before_worker_start",
        )
        scheduler.release(lease)
        raise WorkerError("halted during execution")

    try:
        task_row = store._conn.execute(
            "SELECT payload FROM events WHERE type='task_registered' AND task_id=? "
            "ORDER BY id DESC LIMIT 1",
            (task_id,),
        ).fetchone()
        if task_row is None:
            scheduler.transition(
                task_id,
                "FAILED_FINAL",
                actor="coordinator",
                reason="task_registration_event_missing",
            )
            scheduler.release(lease)
            raise SchedulerError(f"task {task_id} not registered")

        task = _task_from_payload(json.loads(task_row["payload"])["task"])
        result = worker.execute(
            task,
            lease,
            repo_sha=repo_sha,
            halt_check=lambda: halt.is_halted(),
        )

        if not result.ok:
            scheduler.transition(
                task_id,
                "FAILED_RETRYABLE",
                actor=worker.capability.worker_id,
                reason=result.notes,
            )
            scheduler.release(lease)
            return {
                "task_id": task_id,
                "status": "FAILED_RETRYABLE",
                "attempt_id": result.attempt_id,
            }

        scheduler.submit_attempt(
            task_id,
            worker_id=worker.capability.worker_id,
            fencing_token=lease.fencing_token,
            artifact_ids=result.artifact_ids,
            attempt_id=result.attempt_id,
        )

        try:
            receipt = evaluator.evaluate(
                task_id=task_id,
                attempt_id=result.attempt_id,
                candidate_commit=repo_sha,
                artifact_ids=result.artifact_ids,
                acceptance_command=task.acceptance_command,
            )
        except Exception as exc:
            scheduler.transition(
                task_id,
                "FAILED_RETRYABLE",
                actor="coordinator",
                reason=f"evaluator_unavailable:{type(exc).__name__}",
            )
            scheduler.release(lease)
            return {
                "task_id": task_id,
                "status": "FAILED_RETRYABLE",
                "attempt_id": result.attempt_id,
                "reason": "evaluator_unavailable",
            }

        scheduler.record_evaluation(
            task_id,
            verdict=receipt.verdict,
            evaluator_id=evaluator.evaluator_id,
            attempt_id=result.attempt_id,
            receipt_payload=receipt.model_dump(mode="json"),
        )
        scheduler.release(lease)
        return {
            "task_id": task_id,
            "status": store.task_status(task_id),
            "attempt_id": result.attempt_id,
            "receipt_id": receipt.receipt_id,
            "verdict": receipt.verdict,
        }
    except WorkerError:
        # A crashed worker does NOT release its lease. Expiry/recovery advances
        # the fencing token before another worker can claim the task.
        raise


def _task_from_payload(payload: dict):
    from inference_factory.contracts.task import Task

    return Task.model_validate(payload)
