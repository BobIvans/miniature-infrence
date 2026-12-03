"""Budget governor: hard enforcement, inheritance, fan-out/depth caps."""

import pytest

from inference_factory.contracts.budget import BudgetEnvelope
from inference_factory.control_plane.governor import (
    BudgetExceeded,
    BudgetGovernor,
    ChildBudgetExceedsParent,
)


def test_charge_within_budget():
    g = BudgetGovernor("t", BudgetEnvelope(max_tokens=100))
    g.charge(tokens=40, tool_calls=1)
    assert g.usage.as_dict()["tokens"] == 40


def test_charge_exceeds_budget_raises_and_records_nothing():
    g = BudgetGovernor("t", BudgetEnvelope(max_tokens=100))
    g.charge(tokens=90)
    with pytest.raises(BudgetExceeded):
        g.charge(tokens=20)
    assert g.usage.as_dict()["tokens"] == 90  # nothing recorded on breach


def test_child_charge_propagates_to_parent():
    parent = BudgetGovernor("goal", BudgetEnvelope(max_tokens=100))
    child = parent.child("task", BudgetEnvelope(max_tokens=60))
    child.charge(tokens=50)
    assert parent.usage.as_dict()["tokens"] == 50
    with pytest.raises(BudgetExceeded):
        child.charge(tokens=60)  # hits parent's 100 cap via propagation


def test_child_envelope_exceeding_parent_rejected():
    parent = BudgetGovernor("goal", BudgetEnvelope(max_tokens=100))
    with pytest.raises(ChildBudgetExceedsParent):
        parent.child("task", BudgetEnvelope(max_tokens=200))


def test_reserved_tokens_unavailable_to_workers():
    g = BudgetGovernor("goal", BudgetEnvelope(max_tokens=100, reserved_tokens=30))
    assert g.worker_budget().max_tokens == 70


def test_fanout_depth_caps_inherited():
    parent = BudgetGovernor("goal", BudgetEnvelope(max_fanout=2, max_depth=2))
    child = parent.child("task", BudgetEnvelope())
    assert child.can_spawn(fanout=2, depth=2)
    assert not child.can_spawn(fanout=3, depth=1)
    assert not child.can_spawn(fanout=1, depth=3)


def test_unset_dimensions_inherit_from_parent():
    parent = BudgetGovernor("goal", BudgetEnvelope(max_tokens=500))
    child = parent.child("task", BudgetEnvelope())
    with pytest.raises(BudgetExceeded):
        child.charge(tokens=600)  # must fail at parent limit
    assert parent.usage.as_dict()["tokens"] == 0  # nothing recorded on breach
