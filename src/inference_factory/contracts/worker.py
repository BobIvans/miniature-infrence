"""Worker capability declaration."""

from pydantic import Field

from inference_factory.contracts.base import VersionedModel


class WorkerCapability(VersionedModel):
    worker_id: str = Field(min_length=1)
    roles: tuple[str, ...] = Field(min_length=1)
    # A worker that can mutate files must declare it; read-only reviewers omit it.
    can_mutate_files: bool = False
    can_run_tests: bool = False
    can_access_inference: bool = False
    max_parallel_tasks: int = Field(default=1, ge=1)
    supported_task_classes: tuple[str, ...] = Field(default=())
