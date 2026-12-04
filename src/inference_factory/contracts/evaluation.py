"""Independent evaluation receipts."""

from pydantic import Field

from inference_factory.contracts.base import VersionedModel

VERDICTS = ("PASS", "FAIL", "INCONCLUSIVE")


class EvaluationReceipt(VersionedModel):
    """Produced only by the independent evaluator; worker claims never count."""

    receipt_id: str = Field(min_length=1)
    task_id: str = Field(min_length=1)
    attempt_id: str = Field(min_length=1)
    candidate_commit: str = Field(min_length=7)
    evaluator_id: str = Field(min_length=1, description="Must differ from worker id")
    verdict: str
    acceptance_command: str = Field(min_length=1)
    tests_passed: int = Field(ge=0)
    tests_failed: int = Field(ge=0)
    evidence_artifact_ids: tuple[str, ...] = Field(default=())
    notes: str = ""
    created_at_unix: int = Field(ge=0)
    # Optional immutable provenance emitted by real sandbox evaluators.
    base_commit: str | None = None
    candidate_patch_sha256: str | None = None
    evaluator_image_digest: str | None = None
    exit_code: int | None = None
    duration_seconds: float | None = Field(default=None, ge=0)
    log_sha256: str | None = None

    def model_post_init(self, __context) -> None:  # noqa: ANN001
        if self.verdict not in VERDICTS:
            raise ValueError(f"unknown verdict {self.verdict!r}")
