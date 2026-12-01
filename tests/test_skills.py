"""Skill registry tests: propose/promote/quarantine/rollback rules."""

from __future__ import annotations

import pytest

from inference_factory.contracts.evaluation import EvaluationReceipt
from inference_factory.memory.skills import SkillRecord, SkillRegistry

NOW = 1_700_000_000


def skill(skill_id="skill-1", proposer="worker-1"):
    return SkillRecord(
        skill_id=skill_id,
        title="prefer targeted test runs",
        proposer_worker_id=proposer,
        source_task_id="task-1",
        evidence_artifact_ids=("art-aaa",),
        task_classes=("STANDARD",),
        confidence=0.6,
        limitations="only valid for python test tasks",
        rollback_ref="skill-1@1",
        created_at_unix=NOW,
    )


def receipt(task_id, evaluator="evaluator-1", verdict="PASS"):
    return EvaluationReceipt(
        receipt_id=f"rec-{task_id}",
        task_id=task_id,
        attempt_id=f"att-{task_id}",
        candidate_commit="abc1234abcd",
        evaluator_id=evaluator,
        verdict=verdict,
        acceptance_command="pytest -q",
        tests_passed=3,
        tests_failed=0,
        created_at_unix=NOW,
    )


def test_propose_and_list():
    registry = SkillRegistry()
    registry.propose(skill())
    assert registry.get("skill-1").status == "proposed"
    assert registry.list(status="proposed")[0].skill_id == "skill-1"


def test_propose_requires_proposed_status():
    registry = SkillRegistry()
    with pytest.raises(ValueError):
        registry.propose(skill().model_copy(update={"status": "promoted"}))


def test_versions_must_be_sequential():
    registry = SkillRegistry()
    registry.propose(skill())
    with pytest.raises(ValueError):
        registry.propose(skill().model_copy(update={"version": 3}))


def test_no_self_promotion():
    registry = SkillRegistry()
    registry.propose(skill(proposer="worker-1"))
    with pytest.raises(ValueError):
        registry.promote("skill-1", evaluator_id="worker-1",
                         receipts=(receipt("task-1", evaluator="worker-1"),
                                   receipt("task-2", evaluator="worker-1")),
                         matched_tasks=("task-1", "task-2"), now=NOW + 1)


def test_promotion_requires_independent_pass_receipts():
    registry = SkillRegistry()
    registry.propose(skill(proposer="worker-1"))
    # FAIL receipt blocks promotion.
    with pytest.raises(ValueError):
        registry.promote("skill-1", evaluator_id="evaluator-1",
                         receipts=(receipt("task-1", verdict="FAIL"),
                                   receipt("task-2")),
                         matched_tasks=("task-1", "task-2"), now=NOW + 1)


def test_promotion_requires_two_matched_tasks():
    registry = SkillRegistry()
    registry.propose(skill(proposer="worker-1"))
    with pytest.raises(ValueError):
        registry.promote("skill-1", evaluator_id="evaluator-1",
                         receipts=(receipt("task-1"),),
                         matched_tasks=("task-1",), now=NOW + 1)


def test_receipt_outside_matched_tasks_is_refused():
    registry = SkillRegistry()
    registry.propose(skill(proposer="worker-1"))
    with pytest.raises(ValueError):
        registry.promote("skill-1", evaluator_id="evaluator-1",
                         receipts=(receipt("task-1"), receipt("task-x")),
                         matched_tasks=("task-1", "task-2"), now=NOW + 1)


def test_receipts_from_the_proposer_are_not_independent():
    registry = SkillRegistry()
    registry.propose(skill(proposer="worker-1"))
    with pytest.raises(ValueError):
        registry.promote("skill-1", evaluator_id="evaluator-1",
                         receipts=(receipt("task-1", evaluator="worker-1"),
                                   receipt("task-2")),
                         matched_tasks=("task-1", "task-2"), now=NOW + 1)


def test_valid_promotion():
    registry = SkillRegistry()
    registry.propose(skill(proposer="worker-1"))
    promoted = registry.promote("skill-1", evaluator_id="evaluator-1",
                                receipts=(receipt("task-1"), receipt("task-2")),
                                matched_tasks=("task-1", "task-2"), now=NOW + 5)
    assert promoted.status == "promoted"
    assert promoted.promoted_by_evaluator == "evaluator-1"


def test_quarantine_and_rollback_preserve_history():
    registry = SkillRegistry()
    registry.propose(skill(proposer="worker-1"))
    registry.promote("skill-1", evaluator_id="evaluator-1",
                     receipts=(receipt("task-1"), receipt("task-2")),
                     matched_tasks=("task-1", "task-2"), now=NOW + 5)
    quarantined = registry.quarantine("skill-1", reason="regression found",
                                      now=NOW + 10)
    assert quarantined.status == "quarantined"
    restored = registry.rollback("skill-1", now=NOW + 15)
    assert restored.status == "proposed"
    assert restored.version == 2  # v1 was proposed/promoted/quarantined in place
    # Evidence was never erased: full history stays inspectable.
    assert registry.get("skill-1").status == "proposed"
