"""Deterministic plan validation: DAG, budgets, ownership (fail closed)."""

import pytest

from inference_factory.contracts.budget import BudgetEnvelope
from inference_factory.contracts.task import Task, TaskGraph
from inference_factory.contracts.validation import ValidationError, validate_plan


def _task(goal, task_id, **over):
    base = dict(
        task_id=task_id,
        goal_id=goal.goal_id,
        title=task_id,
        owner=f"worker-{task_id}",
        base_commit=goal.base_commit,
        owned_paths=(f"src/{task_id}.py",),
        depends_on=(),
        budget=BudgetEnvelope(max_tokens=100),
        acceptance_command="pytest -q",
        created_at_unix=0,
    )
    base.update(over)
    return Task(**base)


def test_valid_plan_passes(goal):
    t1 = _task(goal, "task-1")
    t2 = _task(goal, "task-2", depends_on=("task-1",))
    validate_plan(TaskGraph(goal_id=goal.goal_id, tasks=(t1, t2)), goal)


def test_cycle_fails_closed(goal):
    t1 = _task(goal, "task-1", depends_on=("task-2",))
    t2 = _task(goal, "task-2", depends_on=("task-1",))
    with pytest.raises(ValidationError) as e:
        validate_plan(TaskGraph(goal_id=goal.goal_id, tasks=(t1, t2)), goal)
    assert any("cycle" in r for r in e.value.reasons)


def test_unknown_dependency_fails(goal):
    t1 = _task(goal, "task-1", depends_on=("ghost",))
    with pytest.raises(ValidationError) as e:
        validate_plan(TaskGraph(goal_id=goal.goal_id, tasks=(t1,)), goal)
    assert any("unknown task" in r for r in e.value.reasons)


def test_child_budget_exceeding_parent_fails(goal):
    child = _task(goal, "child", parent_task_id="parent",
                  budget=BudgetEnvelope(max_tokens=5_000))
    parent = _task(goal, "parent", budget=BudgetEnvelope(max_tokens=100))
    with pytest.raises(ValidationError) as e:
        validate_plan(
            TaskGraph(goal_id=goal.goal_id, tasks=(parent, child)), goal
        )
    assert any("exceeds parent" in r for r in e.value.reasons)


def test_protected_path_collision_fails(goal):
    t = _task(goal, "task-1", owned_paths=("src/inference_factory/ledger/store.py",))
    with pytest.raises(ValidationError) as e:
        validate_plan(TaskGraph(goal_id=goal.goal_id, tasks=(t,)), goal)
    assert any("protected path" in r for r in e.value.reasons)


def test_missing_acceptance_command_fails(goal):
    t = _task(goal, "task-1", acceptance_command="")
    with pytest.raises(ValidationError) as e:
        validate_plan(TaskGraph(goal_id=goal.goal_id, tasks=(t,)), goal)
    assert any("acceptance_command" in r for r in e.value.reasons)


def test_duplicate_ids_fail(goal):
    t1 = _task(goal, "task-1")
    t2 = _task(goal, "task-1", owned_paths=("src/other.py",))
    with pytest.raises(ValidationError) as e:
        validate_plan(TaskGraph(goal_id=goal.goal_id, tasks=(t1, t2)), goal)
    assert any("duplicate" in r for r in e.value.reasons)
