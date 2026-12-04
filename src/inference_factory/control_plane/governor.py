"""Hierarchical budget governor with hard enforcement.

Hard stops are enforced by schedulers/services, not prompts
(docs/architecture/AGENT_WORKSPACE_PROTOCOL.md). Children can never exceed
parents; the evaluation/integration reserve (reserved_tokens) is unavailable
to workers.
"""

from __future__ import annotations

from dataclasses import dataclass

from inference_factory.contracts.budget import BudgetEnvelope


class BudgetExceeded(Exception):
    def __init__(
        self, scope: str, dimension: str, requested: object, limit: object
    ) -> None:
        self.scope = scope
        self.dimension = dimension
        super().__init__(
            f"budget exceeded at {scope}: {dimension} "
            f"requested={requested} limit={limit}"
        )


class ChildBudgetExceedsParent(BudgetExceeded):
    def __init__(self, child_scope: str, parent_scope: str) -> None:
        super().__init__(
            child_scope,
            "envelope",
            "child",
            f"exceeds parent {parent_scope}",
        )


@dataclass
class Usage:
    tokens: int = 0
    output_tokens: int = 0
    tool_calls: int = 0
    model_calls: int = 0
    runtime_minutes: float = 0.0
    cost_usd: float = 0.0

    def as_dict(self) -> dict:
        return {
            "tokens": self.tokens,
            "output_tokens": self.output_tokens,
            "tool_calls": self.tool_calls,
            "model_calls": self.model_calls,
            "runtime_minutes": self.runtime_minutes,
            "cost_usd": self.cost_usd,
        }


class BudgetGovernor:
    """Tracks usage against a BudgetEnvelope; creates bounded children."""

    def __init__(
        self,
        scope: str,
        budget: BudgetEnvelope,
        parent: "BudgetGovernor | None" = None,
    ) -> None:
        if parent is not None and not parent._effective_budget().covers(budget):
            raise ChildBudgetExceedsParent(scope, parent.scope)
        self.scope = scope
        self.budget = budget
        self.parent = parent
        self.usage = Usage()
        self.children: list[str] = []

    def _effective_budget(self) -> BudgetEnvelope:
        """Own limits, inheriting unset dimensions from the parent chain."""
        updates: dict[str, object] = {}
        fields = (
            "max_tokens", "max_input_tokens", "max_output_tokens", "max_tool_calls",
            "max_model_calls", "max_runtime_minutes", "max_fanout", "max_depth",
            "max_cost_usd",
        )
        for f in fields:
            if getattr(self.budget, f) is None and self.parent is not None:
                updates[f] = getattr(self.parent._effective_budget(), f)
        return self.budget.model_copy(update=updates) if updates else self.budget

    def _check(self, dimension: str, requested: float) -> None:
        limit = getattr(self._effective_budget(), dimension)
        if limit is None:
            return
        current = {
            "max_tokens": self.usage.tokens,
            "max_input_tokens": self.usage.tokens - self.usage.output_tokens,
            "max_output_tokens": self.usage.output_tokens,
            "max_tool_calls": self.usage.tool_calls,
            "max_model_calls": self.usage.model_calls,
            "max_runtime_minutes": self.usage.runtime_minutes,
        }[dimension]
        if current + requested > limit:
            raise BudgetExceeded(self.scope, dimension, current + requested, limit)

    def charge(
        self,
        *,
        tokens: int = 0,
        output_tokens: int = 0,
        tool_calls: int = 0,
        model_calls: int = 0,
        runtime_minutes: float = 0.0,
        cost_usd: float = 0.0,
    ) -> None:
        """Charge usage; raises before recording anything on any breach.

        Charges propagate up the parent chain so every level enforces hard
        stops (child spend also consumes the parent's envelope).
        """
        checks: list[tuple[str, float]] = []
        if tokens:
            checks.append(("max_tokens", tokens))
        if output_tokens:
            checks.append(("max_output_tokens", output_tokens))
        if tool_calls:
            checks.append(("max_tool_calls", tool_calls))
        if model_calls:
            checks.append(("max_model_calls", model_calls))
        if runtime_minutes:
            checks.append(("max_runtime_minutes", runtime_minutes))
        if cost_usd:
            limit = self._effective_budget().max_cost_usd
            if limit is not None and self.usage.cost_usd + cost_usd > limit:
                raise BudgetExceeded(
                    self.scope, "max_cost_usd", self.usage.cost_usd + cost_usd, limit
                )
        for dim, req in checks:
            self._check(dim, req)
        # All checks passed at this level: record, then propagate upward.
        self.usage.tokens += tokens
        self.usage.output_tokens += output_tokens
        self.usage.tool_calls += tool_calls
        self.usage.model_calls += model_calls
        self.usage.runtime_minutes += runtime_minutes
        self.usage.cost_usd += cost_usd
        if self.parent is not None:
            self.parent.charge(
                tokens=tokens,
                output_tokens=output_tokens,
                tool_calls=tool_calls,
                model_calls=model_calls,
                runtime_minutes=runtime_minutes,
                cost_usd=cost_usd,
            )

    def can_spawn(self, *, fanout: int, depth: int) -> bool:
        eff = self._effective_budget()
        if eff.max_fanout is not None and fanout > eff.max_fanout:
            return False
        if eff.max_depth is not None and depth > eff.max_depth:
            return False
        if self.parent is not None:
            return self.parent.can_spawn(fanout=fanout, depth=depth)
        return True

    def child(self, scope: str, budget: BudgetEnvelope) -> "BudgetGovernor":
        child = BudgetGovernor(scope, budget, parent=self)
        self.children.append(scope)
        return child

    def child_bounded(
        self, scope: str, requested: BudgetEnvelope
    ) -> "BudgetGovernor":
        """Create a child whose limits are the intersection of parent and request.

        A task may tighten a worker budget but can never widen it. Unset child
        dimensions inherit the parent; unset parent dimensions accept the
        requested child limit. The reserved-token pool is never passed down.
        """
        parent = self._effective_budget()
        dimensions = (
            "max_tokens",
            "max_input_tokens",
            "max_output_tokens",
            "max_tool_calls",
            "max_model_calls",
            "max_runtime_minutes",
            "max_cost_usd",
            "max_fanout",
            "max_depth",
        )
        limits: dict[str, object] = {"reserved_tokens": 0}
        for dimension in dimensions:
            parent_limit = getattr(parent, dimension)
            child_limit = getattr(requested, dimension)
            if parent_limit is None:
                limits[dimension] = child_limit
            elif child_limit is None:
                limits[dimension] = parent_limit
            else:
                limits[dimension] = min(parent_limit, child_limit)
        bounded = requested.model_copy(update=limits)
        return self.child(scope, bounded)

    def worker_budget(self) -> BudgetEnvelope:
        """The worker-visible envelope: the reserve is carved out."""
        max_tokens = self.budget.max_tokens
        if max_tokens is not None:
            max_tokens = max(0, max_tokens - self.budget.reserved_tokens)
        return self.budget.model_copy(update={"max_tokens": max_tokens})
