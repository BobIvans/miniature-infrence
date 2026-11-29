"""Contract-level tests: budgets, ChangeIntent overlap, immutability, schemas."""

import json

import pytest
from pydantic import ValidationError as PydanticValidationError

from inference_factory.contracts.budget import BudgetEnvelope
from inference_factory.contracts.change_intent import ChangeIntent, IntentScope
from inference_factory.contracts.schemas import export_schemas


def _intent(**over):
    base = dict(
        intent_id="intent-1",
        intent_version=1,
        goal_id="goal-1",
        task_id="task-1",
        worker_id="worker-1",
        accountable_owner="worker-1",
        base_commit="abc1234abcd",
        scope=IntentScope(paths=("src/module/",)),
        operations=("edit",),
        acceptance_command="pytest -q",
        budget=BudgetEnvelope(max_tokens=100),
        expires_at_unix=1_800_000_000,
        policy_version="p1",
    )
    base.update(over)
    return ChangeIntent(**base)


def test_budget_child_cannot_exceed_parent():
    parent = BudgetEnvelope(max_tokens=100, max_fanout=2, max_depth=1)
    ok_child = BudgetEnvelope(max_tokens=100, max_fanout=2, max_depth=1)
    bad_child = BudgetEnvelope(max_tokens=101)
    assert parent.covers(ok_child)
    assert not parent.covers(bad_child)


def test_budget_none_inherits_parent_dimension():
    parent = BudgetEnvelope(max_tokens=50)
    child = BudgetEnvelope()  # all unset -> inherits
    assert parent.covers(child)


def test_change_intent_overlap_prefixes():
    a = _intent()
    b = _intent(intent_id="intent-2", scope=IntentScope(paths=("src/module/sub/",)))
    c = _intent(intent_id="intent-3", scope=IntentScope(paths=("src/other/",)))
    assert a.overlaps(b)
    assert not a.overlaps(c)


def test_contract_forbids_unknown_fields():
    with pytest.raises(PydanticValidationError):
        _intent(motivation="not in the protocol schema")


def test_change_intent_requires_operations():
    with pytest.raises(PydanticValidationError):
        _intent(operations=())


def test_schema_export_roundtrip(tmp_path):
    written = export_schemas(tmp_path)
    assert written, "no schemas exported"
    data = json.loads((tmp_path / "schemas" / "ChangeIntent.schema.json").read_text("utf-8"))
    assert data["properties"]["intent_id"]["type"] == "string"
