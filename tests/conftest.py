"""Shared test fixtures."""

from __future__ import annotations

import pytest

from inference_factory.contracts.budget import BudgetEnvelope
from inference_factory.contracts.goal import GoalContract
from inference_factory.contracts.task import Task


@pytest.fixture()
def fixed_now():
    """Deterministic clock that tests can advance."""
    state = {"t": 1_700_000_000}

    def now() -> int:
        return state["t"]

    def advance(seconds: int) -> None:
        state["t"] += seconds

    now.advance = advance  # type: ignore[attr-defined]
    return now


@pytest.fixture()
def goal(fixed_now) -> GoalContract:
    return GoalContract(
        goal_id="goal-1",
        title="example goal",
        accountable_owner="coordinator",
        base_commit="abc1234abcd",
        budget=BudgetEnvelope(max_tokens=10_000, max_fanout=4, max_depth=2,
                              reserved_tokens=1_000),
        acceptance_criteria=("tests pass",),
        created_at_unix=fixed_now(),
    )


@pytest.fixture()
def task(goal, fixed_now) -> Task:
    return Task(
        task_id="task-1",
        goal_id=goal.goal_id,
        title="implement example",
        owner="worker-1",
        base_commit=goal.base_commit,
        owned_paths=("src/example.py",),
        budget=BudgetEnvelope(max_tokens=1_000),
        acceptance_command="pytest -q",
        created_at_unix=fixed_now(),
    )
