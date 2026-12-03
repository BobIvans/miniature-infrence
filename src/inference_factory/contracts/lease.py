"""Lease contract with monotonic fencing tokens."""

from pydantic import Field

from inference_factory.contracts.base import VersionedModel


class Lease(VersionedModel):
    """Transactional claim over a task.

    ``fencing_token`` is monotonically increasing per task. A write carrying a
    token older than the current lease's token is rejected (stale worker).
    """

    task_id: str = Field(min_length=1)
    worker_id: str = Field(min_length=1)
    fencing_token: int = Field(ge=1)
    acquired_at_unix: int = Field(ge=0)
    expires_at_unix: int = Field(ge=0)
    heartbeat_at_unix: int = Field(ge=0)
    active: bool = True
