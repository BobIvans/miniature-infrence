"""Role registry + evidence-backed selection tests."""

from __future__ import annotations

import pytest

from inference_factory.workers.roles import (
    ROLES,
    RoleRegistry,
    WorkerReliability,
    reliability_from_ledger,
)
from inference_factory.ledger.store import EventStore


def test_role_specs_are_conservative():
    registry = RoleRegistry()
    assert registry.spec("reviewer").can_mutate_files is False
    assert registry.spec("reviewer").can_run_tests is False
    assert registry.spec("explorer").can_mutate_files is False
    assert registry.spec("planner").can_mutate_files is False
    assert registry.spec("implementation").can_mutate_files is True
    assert registry.spec("implementation").can_run_tests is False
    assert registry.spec("test").can_run_tests is True
    assert registry.spec("test").can_mutate_files is False
    assert registry.spec("integration_authority").singleton is True
    assert set(ROLES) == set(("planner", "explorer", "implementation", "reviewer",
                              "test", "integration_authority"))


def test_unknown_role_fails_closed():
    registry = RoleRegistry()
    with pytest.raises(ValueError):
        registry.spec("super_coder")
    with pytest.raises(ValueError):
        registry.select("super_coder", {})


def test_capability_templates_enforce_read_only():
    registry = RoleRegistry()
    reviewer = registry.capability("rev-1", "reviewer")
    assert reviewer.can_mutate_files is False
    assert reviewer.roles == ("reviewer",)


def test_selection_requires_matching_role():
    registry = RoleRegistry()
    candidates = {
        "impl-1": registry.capability("impl-1", "implementation"),
        "rev-1": registry.capability("rev-1", "reviewer"),
    }
    chosen = registry.select("implementation", candidates)
    assert chosen == ["impl-1"]


def test_selection_prefers_measured_reliability():
    registry = RoleRegistry()
    candidates = {
        "w-lucky": registry.capability("w-lucky", "implementation"),
        "w-proven": registry.capability("w-proven", "implementation"),
    }
    reliability = {
        "w-lucky": WorkerReliability(worker_id="w-lucky", attempts=3, passed=0,
                                     failed=3),
        "w-proven": WorkerReliability(worker_id="w-proven", attempts=9, passed=8,
                                      failed=1),
    }
    chosen = registry.select("implementation", candidates, reliability=reliability)
    assert chosen == ["w-proven"]


def test_insufficient_evidence_sorts_after_proven():
    registry = RoleRegistry()
    candidates = {
        "w-new": registry.capability("w-new", "implementation"),
        "w-proven": registry.capability("w-proven", "implementation"),
    }
    reliability = {
        "w-new": WorkerReliability(worker_id="w-new", attempts=1, passed=1),  # < MIN_EVIDENCE
        "w-proven": WorkerReliability(worker_id="w-proven", attempts=5, passed=4, failed=1),
    }
    chosen = registry.select("implementation", candidates, reliability=reliability,
                             count=2)
    assert chosen == ["w-proven", "w-new"]  # deterministic, evidence first


def test_reliability_from_ledger_joins_attempts_to_verdicts(tmp_path, fixed_now):
    store = EventStore(tmp_path / "ledger.sqlite3", now=fixed_now)
    store.append(type="attempt_submitted", actor="w-a",
                 payload={"attempt_id": "att-1", "worker_id": "w-a"},
                 task_id="t1", ts_unix=fixed_now())
    store.append(type="attempt_submitted", actor="w-b",
                 payload={"attempt_id": "att-2", "worker_id": "w-b"},
                 task_id="t1", ts_unix=fixed_now())
    store.append(type="evaluation_recorded", actor="eval",
                 payload={"attempt_id": "att-1", "verdict": "PASS"},
                 task_id="t1", ts_unix=fixed_now())
    store.append(type="evaluation_recorded", actor="eval",
                 payload={"attempt_id": "att-2", "verdict": "FAIL"},
                 task_id="t1", ts_unix=fixed_now())
    # An evaluation without a matching attempt is ignored (no fabrication).
    store.append(type="evaluation_recorded", actor="eval",
                 payload={"attempt_id": "att-ghost", "verdict": "PASS"},
                 task_id="t1", ts_unix=fixed_now())
    reliability = reliability_from_ledger(store)
    assert reliability["w-a"].passed == 1
    assert reliability["w-b"].failed == 1
    assert "w-ghost" not in reliability
    store.close()
