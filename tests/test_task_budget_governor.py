"""Task-budget intersection and propagation tests."""
from __future__ import annotations

import pytest

from inference_factory.contracts.budget import BudgetEnvelope
from inference_factory.control_plane.governor import BudgetExceeded, BudgetGovernor


def test_task_budget_is_intersected_with_worker_and_goal_limits():
    goal = BudgetGovernor(
        "goal",
        BudgetEnvelope(
            max_tokens=1_000,
            max_output_tokens=500,
            max_model_calls=5,
            max_runtime_minutes=10,
        ),
    )
    worker = goal.child(
        "worker",
        BudgetEnvelope(
            max_tokens=800,
            max_output_tokens=400,
            max_model_calls=3,
            max_runtime_minutes=8,
        ),
    )
    task = worker.child_bounded(
        "task",
        BudgetEnvelope(
            max_tokens=1_200,
            max_output_tokens=250,
            max_model_calls=2,
            max_runtime_minutes=20,
        ),
    )

    task.charge(tokens=200, output_tokens=100, model_calls=1, runtime_minutes=1)

    assert task.usage.tokens == 200
    assert worker.usage.tokens == 200
    assert goal.usage.tokens == 200
    assert task._effective_budget().max_tokens == 800
    assert task._effective_budget().max_output_tokens == 250
    assert task._effective_budget().max_model_calls == 2
    assert task._effective_budget().max_runtime_minutes == 8

    with pytest.raises(BudgetExceeded):
        task.charge(tokens=601)

    # A rejected charge is atomic at every level.
    assert task.usage.tokens == 200
    assert worker.usage.tokens == 200
    assert goal.usage.tokens == 200


def test_task_cannot_exceed_a_tighter_worker_budget():
    goal = BudgetGovernor("goal", BudgetEnvelope(max_tokens=500))
    worker = goal.child("worker", BudgetEnvelope(max_tokens=100))
    task = worker.child_bounded("task", BudgetEnvelope(max_tokens=2_000))

    with pytest.raises(BudgetExceeded):
        task.charge(tokens=101)

    assert task.usage.tokens == 0
    assert worker.usage.tokens == 0
    assert goal.usage.tokens == 0


def test_task_cannot_use_parent_reserved_tokens():
    goal = BudgetGovernor(
        "goal",
        BudgetEnvelope(max_tokens=1_000, reserved_tokens=200),
    )
    worker = goal.child("worker", goal.worker_budget())
    task = worker.child_bounded(
        "task",
        BudgetEnvelope(max_tokens=1_000, reserved_tokens=500),
    )

    assert task._effective_budget().max_tokens == 800
    assert task.budget.reserved_tokens == 0
