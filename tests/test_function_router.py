"""FunctionCapabilityRouter + registry + access gate: routing, gates, fail-closed."""

from __future__ import annotations

from pathlib import Path

import pytest

from inference_factory.contracts.budget import BudgetEnvelope
from inference_factory.contracts.evaluation import EvaluationReceipt
from inference_factory.contracts.goal import GoalContract
from inference_factory.functions import (
    FunctionAccessGate,
    FunctionCapabilityRouter,
    build_catalog,
)
from inference_factory.functions.registry import (
    FunctionReuseEntry,
    FunctionReuseRegistry,
)
from inference_factory.functions.router import RoutingRequest
from inference_factory.repo_intel.mock import MockRepoIntelligenceProvider
from inference_factory.repo_intel.provider import RepoIntelRequest

REPO_SHA = "abc1234def0"


@pytest.fixture()
def repo(tmp_path: Path) -> Path:
    pkg = tmp_path / "pkg"
    pkg.mkdir()
    (pkg / "store.py").write_text(
        "def persist_state(path: str, payload: str) -> None:\n"
        "    with open(path, 'w', encoding='utf-8') as handle:\n"
        "        handle.write(payload)\n"
        "\n"
        "\n"
        "def render_state(payload: str) -> str:\n"
        '    """Render state deterministically."""\n'
        "    return payload.strip()\n",
        encoding="utf-8",
    )
    return tmp_path


@pytest.fixture()
def goal() -> GoalContract:
    return GoalContract(
        goal_id="goal-route",
        title="route test",
        accountable_owner="coordinator",
        base_commit=REPO_SHA,
        budget=BudgetEnvelope(max_tokens=5_000, max_fanout=3, max_depth=1),
        acceptance_criteria=("pytest passes",),
        created_at_unix=1,
    )


def _request(**overrides) -> RoutingRequest:
    fields = dict(
        request_id="req-1",
        goal_id="goal-route",
        repo_sha=REPO_SHA,
        problem_class="code_change",
        task_class="state_persist",
        description="persist state safely",
        acceptance_command="pytest -q",
        created_at_unix=1,
    )
    fields.update(overrides)
    return RoutingRequest(**fields)


def test_unknown_problem_class_fails_closed(repo: Path, goal: GoalContract) -> None:
    router = FunctionCapabilityRouter(build_catalog(repo, REPO_SHA))
    with pytest.raises(ValueError, match="unknown problem class"):
        router.route(_request(problem_class="does_not_exist"), goal, now=1)


def test_repo_sha_must_match_goal_base_commit(repo: Path, goal: GoalContract) -> None:
    router = FunctionCapabilityRouter(build_catalog(repo, REPO_SHA))
    with pytest.raises(ValueError, match="base_commit"):
        router.route(_request(repo_sha="deadbeef123"), goal, now=1)


def test_reuse_adapt_build_priority(repo: Path, goal: GoalContract) -> None:
    idx = build_catalog(repo, REPO_SHA)
    registry = FunctionReuseRegistry()
    render = next(c for c in idx.cards if c.qualified_name == "render_state")
    registry.propose(FunctionReuseEntry(
        entry_id="e-render",
        symbol_id=render.symbol_id,
        card_id=render.card_id,
        repo_sha=REPO_SHA,
        task_classes=("state_persist",),
        owner="coordinator",
        proposed_by_worker_id="worker-1",
        created_at_unix=1,
    ))
    registry.verify("e-render", EvaluationReceipt(
        receipt_id="receipt-1", task_id="t", attempt_id="a", candidate_commit=REPO_SHA,
        evaluator_id="evaluator-9", verdict="PASS", acceptance_command="pytest -q",
        tests_passed=2, tests_failed=0, created_at_unix=1,
    ))
    router = FunctionCapabilityRouter(idx, registry=registry)
    plan = router.route(_request(), goal, now=1)
    actions = [o.action for o in plan.options]
    assert actions[0] == "REUSE"
    assert plan.options[0].symbol_id == render.symbol_id
    # Verified reuse adds no construction task.
    assert all(t.task_id.split(":")[1] != "reuse" for t in plan.tasks)


def test_registry_entry_missing_from_index_is_skipped_not_fabricated(
    repo: Path, goal: GoalContract,
) -> None:
    idx = build_catalog(repo, REPO_SHA)
    registry = FunctionReuseRegistry()
    registry.propose(FunctionReuseEntry(
        entry_id="e-ghost",
        symbol_id="fn-ghost",
        card_id="card-ghost",
        repo_sha=REPO_SHA,
        task_classes=("state_persist",),
        owner="coordinator",
        proposed_by_worker_id="worker-1",
        created_at_unix=1,
    ))
    registry.verify("e-ghost", EvaluationReceipt(
        receipt_id="r", task_id="t", attempt_id="a", candidate_commit=REPO_SHA,
        evaluator_id="e", verdict="PASS", acceptance_command="x",
        tests_passed=1, tests_failed=0, created_at_unix=1,
    ))
    router = FunctionCapabilityRouter(idx, registry=registry)
    plan = router.route(_request(), goal, now=1)
    assert all(o.action != "REUSE" for o in plan.options)


def test_adapt_risks_and_per_path_dedup(repo: Path, goal: GoalContract) -> None:
    idx = build_catalog(repo, REPO_SHA)
    router = FunctionCapabilityRouter(idx)
    plan = router.route(_request(description="persist state"), goal, now=1)
    name_of = {c.symbol_id: c.qualified_name for c in idx.cards}
    adapt_options = [o for o in plan.options if o.action == "ADAPT"]
    assert adapt_options
    persist = next(o for o in adapt_options
                   if name_of.get(o.symbol_id or "") == "persist_state")
    assert "requires_typed_adapter_for_effects" in persist.risks
    assert persist.requires_typed_adapter is True
    # Both candidates share one path → one adapt task per path.
    adapt_tasks = [t for t in plan.tasks if ":adapt:" in t.task_id]
    paths = [t.owned_paths for t in adapt_tasks]
    assert len(paths) == len({p for owned in paths for p in owned})


def test_build_option_when_nothing_matches(repo: Path, goal: GoalContract) -> None:
    idx = build_catalog(repo, REPO_SHA)
    router = FunctionCapabilityRouter(idx)
    plan = router.route(
        _request(description="quantum flux capacitor alignment"), goal, now=1,
    )
    assert [o.action for o in plan.options] == ["BUILD"]
    assert plan.tasks and plan.tasks[0].owned_paths[0].startswith("src/proposed/")


def test_plan_is_hash_bound_and_dag_validated(repo: Path, goal: GoalContract) -> None:
    idx = build_catalog(repo, REPO_SHA)
    router = FunctionCapabilityRouter(idx)
    plan = router.route(_request(), goal, now=1)
    assert plan.dag_validated is True
    assert plan.plan_id.startswith("route-")
    # Any content change would break the hash-bound identity (validated by the model).


def test_provider_statuses_propagate(repo: Path, goal: GoalContract) -> None:
    idx = build_catalog(repo, REPO_SHA)
    provider = MockRepoIntelligenceProvider()
    router = FunctionCapabilityRouter(idx, provider=provider)
    plan = router.route(_request(), goal, now=1)
    assert plan.provider_statuses
    assert provider.queries  # the provider was actually queried
    request: RepoIntelRequest = provider.queries[0]
    assert request.mode == "symbols"
    assert request.repo_sha == REPO_SHA


def test_access_gate_fails_closed_without_grants(repo: Path) -> None:
    idx = build_catalog(repo, REPO_SHA)
    gate = FunctionAccessGate()
    persist = next(c for c in idx.cards if c.qualified_name == "persist_state")
    # Declared effect but no grant → denied.
    decision = gate.check(persist, "write_fs")
    assert decision.allowed is False
    # Unknown side effects are never exposed.
    render = next(c for c in idx.cards if c.qualified_name == "render_state")
    assert gate.check(render, "unknown").allowed is False
    assert gate.check(render, "write_fs").allowed is False  # not declared at all
    # An explicit typed grant allows exactly the declared operation.
    gate.grant(persist.symbol_id, ("write_fs",), granted_by="coordinator")
    assert gate.check(persist, "write_fs").allowed is True
    # A function cannot grant itself.
    with pytest.raises(ValueError, match="own capabilities"):
        gate.grant(persist.symbol_id, ("write_fs",), granted_by=persist.symbol_id)


def test_registry_promotion_rules(repo: Path) -> None:
    idx = build_catalog(repo, REPO_SHA)
    registry = FunctionReuseRegistry()
    render = next(c for c in idx.cards if c.qualified_name == "render_state")
    registry.propose(FunctionReuseEntry(
        entry_id="e-1", symbol_id=render.symbol_id, card_id=render.card_id,
        repo_sha=REPO_SHA, task_classes=("state_persist",), owner="coord",
        proposed_by_worker_id="worker-1", created_at_unix=1,
    ))

    def _receipt(verdict: str, evaluator: str) -> EvaluationReceipt:
        return EvaluationReceipt(
            receipt_id=f"r-{verdict}-{evaluator}", task_id="t", attempt_id="a",
            candidate_commit=REPO_SHA, evaluator_id=evaluator, verdict=verdict,
            acceptance_command="pytest -q", tests_passed=1, tests_failed=0,
            created_at_unix=1,
        )

    with pytest.raises(ValueError, match="differ from proposer"):
        registry.verify("e-1", _receipt("PASS", "worker-1"))
    with pytest.raises(ValueError, match="PASS"):
        registry.verify("e-1", _receipt("FAIL", "evaluator-1"))
    verified = registry.verify("e-1", _receipt("PASS", "evaluator-1"))
    assert verified.status == "verified"
    assert [e.entry_id for e in registry.query("state_persist")] == ["e-1"]
    # SHA mismatch excludes the entry.
    assert registry.query("state_persist", repo_sha="f" * 12) == []
    registry.deprecate("e-1", "superseded by v2")
    assert registry.query("state_persist") == []
    with pytest.raises(ValueError, match="reason"):
        registry.deprecate("e-1", "")
