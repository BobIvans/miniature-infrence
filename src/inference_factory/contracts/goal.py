"""GoalContract: top-level objective with budgets and fan-out caps."""

from pydantic import Field

from inference_factory.contracts.base import VersionedModel
from inference_factory.contracts.budget import BudgetEnvelope


class GoalContract(VersionedModel):
    """A constrained goal decomposed into a task DAG.

    Every goal names one accountable owner, carries budgets/fan-out/depth caps
    and inheritance rules, and records the exact repository base SHA it was
    created against.
    """

    goal_id: str = Field(min_length=1)
    title: str = Field(min_length=1)
    accountable_owner: str = Field(min_length=1)
    base_commit: str = Field(min_length=7, description="Exact git SHA the goal targets")
    budget: BudgetEnvelope
    acceptance_criteria: tuple[str, ...] = Field(default=())
    protected_paths: tuple[str, ...] = Field(
        default=(),
        description="Paths no worker prompt may override (evaluator, ledger, halt, policy)",
    )
    created_at_unix: int = Field(ge=0)
