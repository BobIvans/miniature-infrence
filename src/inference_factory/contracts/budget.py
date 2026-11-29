"""Hierarchical budget envelopes.

Budgets are required fields on goals and tasks (values may be None meaning
"unset but must be inherited"), and children can never exceed parents.
Hard stops are enforced by schedulers, not prompts
(docs/architecture/AGENT_WORKSPACE_PROTOCOL.md).
"""

from pydantic import Field

from inference_factory.contracts.base import VersionedModel


class BudgetEnvelope(VersionedModel):
    """Resource limits at goal, task, worker and call level."""

    max_tokens: int | None = Field(default=None, ge=0)
    max_input_tokens: int | None = Field(default=None, ge=0)
    max_output_tokens: int | None = Field(default=None, ge=0)
    max_tool_calls: int | None = Field(default=None, ge=0)
    max_model_calls: int | None = Field(default=None, ge=0)
    max_runtime_minutes: int | None = Field(default=None, ge=0)
    max_cost_usd: float | None = Field(default=None, ge=0)
    max_fanout: int | None = Field(default=None, ge=1)
    max_depth: int | None = Field(default=None, ge=1)
    # Reserved for evaluation/integration/recovery; unavailable to workers.
    reserved_tokens: int = Field(default=0, ge=0)

    def covers(self, child: "BudgetEnvelope") -> bool:
        """True when no child limit exceeds this (parent) limit.

        None on the parent means unconstrained for that dimension; None on the
        child inherits the parent. Equal limits are allowed.
        """
        for dim in (
            "max_tokens",
            "max_input_tokens",
            "max_output_tokens",
            "max_tool_calls",
            "max_model_calls",
            "max_runtime_minutes",
            "max_fanout",
            "max_depth",
        ):
            parent_v = getattr(self, dim)
            child_v = getattr(child, dim)
            if parent_v is not None and child_v is not None and child_v > parent_v:
                return False
        if self.max_cost_usd is not None and child.max_cost_usd is not None:
            if child.max_cost_usd > self.max_cost_usd:
                return False
        return True
