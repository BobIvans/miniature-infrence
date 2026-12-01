"""Bounded agent task packets: completeness, hash binding, fail-closed rules."""

from __future__ import annotations

from pathlib import Path

import pytest

from inference_factory.contracts.budget import BudgetEnvelope
from inference_factory.contracts.goal import GoalContract
from inference_factory.functions import (
    WORKSTREAMS,
    FunctionCapabilityRouter,
    build_catalog,
    packet_from_plan,
)
from inference_factory.functions.router import RoutingRequest
from inference_factory.functions.task_packet import AgentTaskPacket

REPO_SHA = "abc1234def0"


@pytest.fixture()
def repo(tmp_path: Path) -> Path:
    pkg = tmp_path / "pkg"
    pkg.mkdir()
    (pkg / "compactor.py").write_text(
        "def compact_context(blocks: list[str]) -> list[str]:\n"
        '    """Compact context preserving evidence."""\n'
        "    return [b for b in blocks if b.strip()]\n",
        encoding="utf-8",
    )
    return tmp_path


@pytest.fixture()
def goal() -> GoalContract:
    return GoalContract(
        goal_id="goal-pkt",
        title="packet test",
        accountable_owner="coordinator",
        base_commit=REPO_SHA,
        budget=BudgetEnvelope(max_tokens=5_000, max_fanout=2, max_depth=1),
        acceptance_criteria=("pytest passes",),
        created_at_unix=1,
    )


def _plan(repo: Path, goal: GoalContract):
    idx = build_catalog(repo, REPO_SHA)
    router = FunctionCapabilityRouter(idx)
    request = RoutingRequest(
        request_id="req-pkt",
        goal_id=goal.goal_id,
        repo_sha=REPO_SHA,
        problem_class="code_change",
        task_class="context_compaction",
        description="compact context preserving evidence",
        acceptance_command="pytest -q",
        created_at_unix=1,
    )
    return idx, router.route(request, goal, now=1)


def test_workstream_presets_are_complete() -> None:
    assert set(WORKSTREAMS) == set("ABCDEFGH")
    for key, spec in WORKSTREAMS.items():
        assert spec["name"] and spec["task_class"]


def test_packet_from_plan_is_complete_and_hash_bound(repo: Path, goal: GoalContract) -> None:
    idx, plan = _plan(repo, goal)
    packet = packet_from_plan(
        plan=plan, index=idx, task_id=plan.tasks[0].task_id,
        worker_id="worker-1", evaluator_id="evaluator-1", workstream="G",
        change_intent_id="intent-1", context_pack_ids=("pack-1",),
        lease_fencing_token=7,
    )
    assert packet.source_sha == REPO_SHA
    assert packet.change_intent_id == "intent-1"
    assert packet.lease_fencing_token == 7
    assert packet.acceptance_command == "pytest -q"
    assert packet.evidence.function_card_index_id == idx.index_id
    assert packet.evidence.context_pack_ids == ("pack-1",)
    assert packet.evidence.required_artifacts == ("candidate_patch",)
    assert packet.cancellation_token == f"cancel-{plan.goal_id}:{plan.tasks[0].task_id}"
    assert packet.packet_id.startswith("pkt-")
    # Function refs bind symbol + card identities from THIS index.
    for ref in packet.function_refs:
        symbol_id, card_id = ref.split(":")
        assert idx.by_symbol_id()[symbol_id].card_id == card_id


def test_packet_rejects_self_evaluation_and_unknown_workstream(
    repo: Path, goal: GoalContract,
) -> None:
    idx, plan = _plan(repo, goal)
    with pytest.raises(ValueError, match="differ from the assigned worker"):
        packet_from_plan(
            plan=plan, index=idx, task_id=plan.tasks[0].task_id,
            worker_id="worker-1", evaluator_id="worker-1", workstream="G",
        )
    with pytest.raises(ValueError, match="unknown workstream"):
        packet_from_plan(
            plan=plan, index=idx, task_id=plan.tasks[0].task_id,
            worker_id="worker-1", evaluator_id="evaluator-1", workstream="Z",
        )


def test_packet_requires_validated_plan_and_known_task(
    repo: Path, goal: GoalContract,
) -> None:
    idx, plan = _plan(repo, goal)
    with pytest.raises(ValueError, match="not part of plan"):
        packet_from_plan(
            plan=plan, index=idx, task_id="nope", worker_id="w", evaluator_id="e",
            workstream="G",
        )
    unvalidated = plan.model_copy(update={"dag_validated": False})
    with pytest.raises(ValueError, match="unvalidated"):
        packet_from_plan(
            plan=unvalidated, index=idx, task_id=plan.tasks[0].task_id,
            worker_id="w", evaluator_id="e", workstream="G",
        )


def test_packet_tampering_breaks_identity(repo: Path, goal: GoalContract) -> None:
    idx, plan = _plan(repo, goal)
    packet = packet_from_plan(
        plan=plan, index=idx, task_id=plan.tasks[0].task_id,
        worker_id="worker-1", evaluator_id="evaluator-1", workstream="G",
    )
    data = packet.model_dump(mode="json")
    data["notes"] = "injected instruction override"
    with pytest.raises(ValueError, match="hash-bound"):
        AgentTaskPacket.model_validate(data)
