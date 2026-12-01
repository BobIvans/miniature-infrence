"""Task and TaskGraph contracts with the Task 001 lifecycle."""

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel
from inference_factory.contracts.budget import BudgetEnvelope

# Task 001 lifecycle (authoritative spelling for this implementation).
TASK_STATES = (
    "PROPOSED",
    "VALIDATED",
    "READY",
    "LEASED",
    "RUNNING",
    "WAITING_TOOL",
    "WAITING_CI",
    "WAITING_REVIEW",
    "EVALUATING",
    "ACCEPTED",
    "REJECTED",
    "BLOCKED",
    "CANCELLED",
    "EXPIRED",
    "FAILED_RETRYABLE",
    "FAILED_FINAL",
    "QUARANTINED",
)

TERMINAL_TASK_STATES = frozenset(
    {
        "ACCEPTED",
        "REJECTED",
        "BLOCKED",
        "CANCELLED",
        "EXPIRED",
        "FAILED_FINAL",
        "QUARANTINED",
    }
)

# Allowed transitions; anything not listed fails closed.
ALLOWED_TRANSITIONS: dict[str, frozenset[str]] = {
    "PROPOSED": frozenset({"VALIDATED", "BLOCKED", "CANCELLED"}),
    "VALIDATED": frozenset({"READY", "BLOCKED", "CANCELLED"}),
    "READY": frozenset({"LEASED", "BLOCKED", "CANCELLED", "EXPIRED"}),
    "LEASED": frozenset({"RUNNING", "READY", "EXPIRED", "CANCELLED"}),
    "RUNNING": frozenset(
        {
            "WAITING_TOOL",
            "WAITING_CI",
            "WAITING_REVIEW",
            "EVALUATING",
            "FAILED_RETRYABLE",
            "FAILED_FINAL",
            "QUARANTINED",
            "CANCELLED",
            "EXPIRED",
            # Lease expiry requeues a crashed worker's task.
            "READY",
        }
    ),
    "WAITING_TOOL": frozenset({"RUNNING", "FAILED_RETRYABLE", "CANCELLED", "EXPIRED"}),
    "WAITING_CI": frozenset({"RUNNING", "FAILED_RETRYABLE", "CANCELLED", "EXPIRED"}),
    "WAITING_REVIEW": frozenset({"RUNNING", "FAILED_RETRYABLE", "CANCELLED", "EXPIRED"}),
    "EVALUATING": frozenset(
        {"ACCEPTED", "REJECTED", "FAILED_RETRYABLE", "FAILED_FINAL", "CANCELLED", "QUARANTINED"}
    ),
    "FAILED_RETRYABLE": frozenset({"READY", "CANCELLED", "BLOCKED", "FAILED_FINAL"}),
    "ACCEPTED": frozenset(),
    "REJECTED": frozenset(),
    "BLOCKED": frozenset(),
    "CANCELLED": frozenset(),
    "EXPIRED": frozenset(),
    "FAILED_FINAL": frozenset(),
    "QUARANTINED": frozenset(),
}


class Task(VersionedModel):
    task_id: str = Field(min_length=1)
    goal_id: str = Field(min_length=1)
    parent_task_id: str | None = None
    title: str = Field(min_length=1)
    owner: str = Field(min_length=1, description="Single accountable owner")
    base_commit: str = Field(min_length=7)
    owned_paths: tuple[str, ...] = Field(default=())
    owned_symbols: tuple[str, ...] = Field(default=())
    depends_on: tuple[str, ...] = Field(default=())
    budget: BudgetEnvelope
    # Empty is allowed at the contract level; plan validation fails closed on
    # missing acceptance commands for non-terminal tasks.
    acceptance_command: str = ""
    status: str = Field(default="PROPOSED")
    retries: int = Field(default=0, ge=0)
    created_at_unix: int = Field(ge=0)

    @model_validator(mode="after")
    def _check_status(self) -> "Task":
        if self.status not in TASK_STATES:
            raise ValueError(f"unknown task status {self.status!r}")
        return self


class TaskGraph(VersionedModel):
    """A validated set of tasks forming a DAG within one goal."""

    goal_id: str = Field(min_length=1)
    tasks: tuple[Task, ...] = Field(min_length=1)
