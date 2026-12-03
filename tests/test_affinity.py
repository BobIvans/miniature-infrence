"""Session affinity tests: reuse across tool turns, fail-closed movement."""

from __future__ import annotations

import pytest

from inference_factory.inference.admission.affinity import SessionAffinityTable


def test_bind_and_lookup_reuse():
    table = SessionAffinityTable()
    table.bind("s1", "pfx-aaa", "seekr_fp8_rocm_v1", now=100)
    record = table.bind("s1", "pfx-aaa", "seekr_fp8_rocm_v1", now=200)
    assert record.turns == 2  # second tool turn on the same identity
    assert record.bound_at_unix == 100
    assert record.last_used_unix == 200
    assert table.lookup("s1").prefix_identity == "pfx-aaa"


def test_identity_change_rebinds():
    table = SessionAffinityTable()
    table.bind("s1", "pfx-aaa", "seekr_fp8_rocm_v1", now=100)
    record = table.bind("s1", "pfx-bbb", "seekr_fp8_rocm_v1", now=200)
    assert record.prefix_identity == "pfx-bbb"
    assert record.turns == 1  # new binding, not a continuation


def test_same_identity_movement_is_reuse():
    table = SessionAffinityTable()
    table.bind("s1", "pfx-aaa", "seekr_fp8_rocm_v1", now=100)
    plan = table.plan_movement("s1", "pfx-aaa")
    assert plan.reuse is True
    assert plan.requires_handoff is False


def test_movement_without_handoff_or_cost_fails_closed():
    table = SessionAffinityTable()
    table.bind("s1", "pfx-aaa", "seekr_fp8_rocm_v1", now=100)
    with pytest.raises(ValueError):
        table.plan_movement("s1", "pfx-bbb")


def test_movement_with_declared_miss_cost_is_allowed():
    table = SessionAffinityTable()
    table.bind("s1", "pfx-aaa", "seekr_fp8_rocm_v1", now=100)
    plan = table.plan_movement("s1", "pfx-bbb", declared_miss_tokens=8_192)
    assert plan.reuse is False
    assert plan.declared_miss_tokens == 8_192
    assert plan.requires_handoff is False


def test_movement_with_safe_handoff_is_allowed():
    table = SessionAffinityTable()
    table.bind("s1", "pfx-aaa", "seekr_fp8_rocm_v1", now=100)
    plan = table.plan_movement("s1", "pfx-bbb", handoff_ok=True)
    assert plan.requires_handoff is True


def test_forget_removes_affinity():
    table = SessionAffinityTable()
    table.bind("s1", "pfx-aaa", "seekr_fp8_rocm_v1", now=100)
    table.forget("s1")
    assert table.lookup("s1") is None
    # Movement from no affinity is allowed (nothing to hand off).
    plan = table.plan_movement("s1", "pfx-bbb")
    assert plan.from_identity is None
