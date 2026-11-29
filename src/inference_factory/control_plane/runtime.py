"""Local runtime driver: runs one task end-to-end through the control plane.

Used by tests, the CLI selftest and (later) the mock scale harness. Enforces
the canonical sequence: claim -> execute (budget+halt aware) -> fenced submit
-> independent evaluation -> integration-ready evidence.
"""

from __future__ import annotations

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
    """Execute one task attempt and its evaluation. Returns a receipt dict."""
    if halt.is_halted():
        raise WorkerError("halted before claim")
    lease = scheduler.claim(task_id, worker.capability.worker_id)
    scheduler.transition(task_id, "RUNNING", actor=worker.capability.worker_id,
                         reason="worker_started")
    if halt.is_halted():
        scheduler.release(lease)
        raise WorkerError("halted during execution")
    try:
        task_row = store._conn.execute(
            "SELECT payload FROM events WHERE type='task_registered' AND task_id=?"
            " ORDER BY id DESC LIMIT 1",
            (task_id,),
        ).fetchone()
        import json

        task = _task_from_payload(json.loads(task_row["payload"])["task"]) if task_row else None
        if task is None:
            raise SchedulerError(f"task {task_id} not registered")
        result = worker.execute(
            task,
            lease,
            repo_sha=repo_sha,
            halt_check=lambda: halt.is_halted(),
        )
        if not result.ok:
            scheduler.transition(task_id, "FAILED_RETRYABLE", actor=worker.capability.worker_id,
                                 reason=result.notes)
            return {"task_id": task_id, "status": "FAILED_RETRYABLE", "attempt_id": result.attempt_id}
        scheduler.submit_attempt(
            task_id,
            worker_id=worker.capability.worker_id,
            fencing_token=lease.fencing_token,
            artifact_ids=result.artifact_ids,
            attempt_id=result.attempt_id,
        )
        receipt = evaluator.evaluate(
            task_id=task_id,
            attempt_id=result.attempt_id,
            candidate_commit=repo_sha,
            artifact_ids=result.artifact_ids,
            acceptance_command=task.acceptance_command,
        )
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
        # A crashed worker does NOT release its lease: recovery happens through
        # lease expiry so the fencing token advances for the next owner.
        raise


def _task_from_payload(payload: dict):
    from inference_factory.contracts.task import Task

    return Task.model_validate(payload)
