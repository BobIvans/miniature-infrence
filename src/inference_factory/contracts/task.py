"""Task and TaskGraph contracts with the Task 001 lifecycle."""
from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel
from inference_factory.contracts.budget import BudgetEnvelope

TASK_STATES = (
    "PROPOSED", "VALIDATED", "READY", "LEASED", "RUNNING", "WAITING_TOOL",
    "WAITING_CI", "WAITING_REVIEW", "EVALUATING", "ACCEPTED", "REJECTED",
    "BLOCKED", "CANCELLED", "EXPIRED", "FAILED_RETRYABLE", "FAILED_FINAL",
    "QUARANTINED",
)
TERMINAL_TASK_STATES = frozenset({
    "ACCEPTED", "REJECTED", "BLOCKED", "CANCELLED", "EXPIRED", "FAILED_FINAL", "QUARANTINED"
})

ALLOWED_TRANSITIONS: dict[str, frozenset[str]] = {
    "PROPOSED": frozenset({"VALIDATED", "BLOCKED", "CANCELLED"}),
    "VALIDATED": frozenset({"READY", "BLOCKED", "CANCELLED"}),
    "READY": frozenset({"LEASED", "BLOCKED", "CANCELLED", "EXPIRED"}),
    "LEASED": frozenset({"RUNNING", "READY", "EXPIRED", "CANCELLED"}),
    "RUNNING": frozenset({
        "WAITING_TOOL", "WAITING_CI", "WAITING_REVIEW", "EVALUATING",
        "FAILED_RETRYABLE", "FAILED_FINAL", "QUARANTINED", "CANCELLED", "EXPIRED", "READY",
    }),
    "WAITING_TOOL": frozenset({"RUNNING", "FAILED_RETRYABLE", "CANCELLED", "EXPIRED"}),
    "WAITING_CI": frozenset({"RUNNING", "FAILED_RETRYABLE", "CANCELLED", "EXPIRED"}),
    "WAITING_REVIEW": frozenset({"RUNNING", "FAILED_RETRYABLE", "CANCELLED", "EXPIRED"}),
    "EVALUATING": frozenset({
        "ACCEPTED", "REJECTED", "FAILED_RETRYABLE", "FAILED_FINAL",
        "CANCELLED", "QUARANTINED",
    }),
    "FAILED_RETRYABLE": frozenset({"READY", "CANCELLED", "BLOCKED", "FAILED_FINAL"}),
    "ACCEPTED": frozenset(), "REJECTED": frozenset(), "BLOCKED": frozenset(),
    "CANCELLED": frozenset(), "EXPIRED": frozenset(), "FAILED_FINAL": frozenset(),
    "QUARANTINED": frozenset(),
}


class Task(VersionedModel):
    task_id: str = Field(min_length=1)
    goal_id: str = Field(min_length=1)
    parent_task_id: str | None = None
    title: str = Field(min_length=1)
    owner: str = Field(min_length=1, description="Single accountable owner")
    repository_id: str = Field(default="miniature-infrence", min_length=1,
                               description="Allowlisted repository this task may modify")
    context_repositories: tuple[str, ...] = Field(
        default=(), description="Additional exact-commit RepoIntel views, including open PR branch aliases"
    )
    base_commit: str = Field(min_length=7)
    owned_paths: tuple[str, ...] = Field(default=())
    owned_symbols: tuple[str, ...] = Field(default=())
    depends_on: tuple[str, ...] = Field(default=())
    budget: BudgetEnvelope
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

    @model_validator(mode="after")
    def _check_graph(self) -> "TaskGraph":
        ids = [t.task_id for t in self.tasks]
        if len(ids) != len(set(ids)):
            raise ValueError("duplicate task ids")
        if any(t.goal_id != self.goal_id for t in self.tasks):
            raise ValueError("all tasks must share graph goal_id")
        if any(t.task_id in t.depends_on for t in self.tasks):
            raise ValueError("task cannot depend on itself")
        return self
