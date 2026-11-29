"""ChangeIntent: versioned pre-write admission contract.

Field set follows docs/architecture/CHANGE_INTENT_AND_COMMITMENT_PROTOCOL.md.
Immutable once admitted; changes require a new version referencing the prior
intent. Exact machine-readable JSON Schema lives in this runtime PR
(contracts/schemas.py).
"""

from pydantic import Field

from inference_factory.contracts.base import VersionedModel
from inference_factory.contracts.budget import BudgetEnvelope

ADMISSION_OUTCOMES = ("ADMITTED_PARALLEL", "ADMITTED_SERIAL", "DENIED", "NEEDS_REPLAN")

OPERATION_CLASSES = ("create", "edit", "delete", "generated_output", "tests", "config")


class IntentScope(VersionedModel):
    """Allowed paths / path prefixes and optional structural symbols."""

    paths: tuple[str, ...] = Field(default=())
    symbols: tuple[str, ...] = Field(default=())


class ChangeIntent(VersionedModel):
    contract_version: str = Field(default="1.0.0")
    intent_id: str = Field(min_length=1)
    intent_version: int = Field(ge=1)
    prior_intent_version: int | None = Field(default=None, ge=1)
    goal_id: str = Field(min_length=1)
    task_id: str = Field(min_length=1)
    parent_task_id: str | None = None
    worker_id: str = Field(min_length=1)
    accountable_owner: str = Field(min_length=1)
    base_commit: str = Field(min_length=7)
    scope: IntentScope
    dependencies: tuple[str, ...] = Field(
        default=(), description="Dependency resource IDs with expected versions/hashes"
    )
    operations: tuple[str, ...] = Field(min_length=1)
    capabilities: tuple[str, ...] = Field(default=())
    acceptance_command: str = Field(min_length=1)
    budget: BudgetEnvelope
    expires_at_unix: int = Field(ge=0)
    policy_version: str = Field(min_length=1)

    def overlaps(self, other: "ChangeIntent") -> bool:
        """Conservative path-prefix overlap check.

        Path prefixes overlap when either prefix is a prefix of the other.
        Symbol overlap is reported separately; the first release conservatively
        serializes all same-file edits regardless of symbol analysis.
        """

        def _prefix_hit(a: tuple[str, ...], b: tuple[str, ...]) -> bool:
            for pa in a:
                for pb in b:
                    na, nb = pa.rstrip("/"), pb.rstrip("/")
                    if na == nb or na.startswith(nb + "/") or nb.startswith(na + "/"):
                        return True
            return False

        return _prefix_hit(self.scope.paths, other.scope.paths)
