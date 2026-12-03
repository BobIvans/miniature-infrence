"""Intelligence-efficiency functions: determinism, metrics, fail-closed rules."""

from __future__ import annotations

import pytest

from inference_factory.efficiency import (
    AdaptiveContextBudgeter,
    BudgetTask,
    BranchState,
    DeterministicTool,
    DeterministicWorkOffload,
    EvidencePreservingCompactor,
    IterationConvergenceScorer,
    MarginalValueAgentScheduler,
    ProgressiveToolDiscovery,
    SpawnRequest,
    StablePrefixCompiler,
    ToolSchema,
    BlockLike,
    compare_metrics,
)
from inference_factory.efficiency.context_budgeter import AllocationResult
from inference_factory.efficiency.evidence_compactor import CompactionResult
from inference_factory.efficiency.stable_prefix import StablePrefixRecord


# --------------------------------------------------------------- stable prefix
def test_stable_prefix_is_deterministic_and_reuse_aware() -> None:
    compiler = StablePrefixCompiler()
    args = dict(
        profile_id="seekr_fp8_rocm_v1", prompt_version="p1",
        tool_schema_version="ts1", repo_sha="abc1234def0", prefix_text="system prompt body",
    )
    first = compiler.compile(**args)
    second = compiler.compile(**args)
    assert first == second
    metrics = compiler.metrics()
    assert metrics["prefixes_compiled"] == 2
    assert metrics["distinct_identities"] == 1
    assert metrics["reuse_rate"] == 0.5
    # Any component change → new identity.
    changed = compiler.compile(**{**args, "repo_sha": "def456abc0"})
    assert changed.identity != first.identity
    assert changed.prefix_id != first.prefix_id


def test_stable_prefix_identity_governs_reuse_not_similarity() -> None:
    compiler = StablePrefixCompiler()
    a = compiler.compile(profile_id="p", prompt_version="v1", tool_schema_version="t",
                         repo_sha="abc1234def0", prefix_text="abc")
    # Similar-but-different text with SAME version inputs → same identity,
    # because identity covers versions, not content; content hash is recorded
    # separately and reuse still requires backend hit evidence downstream.
    b = compiler.compile(profile_id="p", prompt_version="v1", tool_schema_version="t",
                         repo_sha="abc1234def0", prefix_text="abd")
    assert a.identity == b.identity
    assert a.prefix_text_sha256 != b.prefix_text_sha256
    assert compiler.get(a.identity) is not None


def test_stable_prefix_record_is_hash_bound() -> None:
    compiler = StablePrefixCompiler()
    record = compiler.compile(profile_id="p", prompt_version="v", tool_schema_version="t",
                              repo_sha="abc1234def0", prefix_text="abc")
    data = record.model_dump(mode="json")
    data["prefix_id"] = "sp-tampered"
    with pytest.raises(ValueError, match="hash-bound"):
        StablePrefixRecord.model_validate(data)


# ------------------------------------------------------------ tool discovery
def _catalog() -> tuple[ToolSchema, ...]:
    return (
        ToolSchema(tool_id="t-search", name="repo_search", task_classes=("exploration",),
                   stages=("explore",), schema_text="{}"),
        ToolSchema(tool_id="t-tests", name="run_tests", task_classes=("implementation",),
                   stages=("test", "refine"), schema_text="{}"),
        ToolSchema(tool_id="t-review", name="read_diff", task_classes=("implementation",),
                   stages=("review",), schema_text="{}"),
        ToolSchema(tool_id="t-all", name="always_there", task_classes=("implementation",),
                   stages=("plan", "explore", "draft", "review", "test", "refine", "accept"),
                   schema_text="{}"),
    )


def test_tool_discovery_exposes_minimal_relevant_sets() -> None:
    discovery = ProgressiveToolDiscovery(_catalog())
    draft = discovery.expose("implementation", "draft")
    assert [t.tool_id for t in draft] == ["t-all"]
    review = discovery.expose("implementation", "review")
    assert [t.tool_id for t in review] == ["t-all", "t-review"]
    metrics = discovery.metrics()
    assert metrics["expose_calls"] == 2
    assert 0.0 < metrics["exposure_reduction"] < 1.0


def test_tool_discovery_fail_closed_on_unknown_stage() -> None:
    discovery = ProgressiveToolDiscovery(_catalog())
    with pytest.raises(ValueError, match="unknown stage"):
        discovery.expose("implementation", "deploy")


def test_tool_discovery_rejects_unknown_stages_in_catalog() -> None:
    with pytest.raises(ValueError, match="unknown flow stages"):
        ProgressiveToolDiscovery((ToolSchema(
            tool_id="bad", name="bad", task_classes=("x",), stages=("nope",),
            schema_text="{}",
        ),))


# --------------------------------------------------------- deterministic offload
def test_offload_prefers_deterministic_tools() -> None:
    offload = DeterministicWorkOffload((
        DeterministicTool(tool_id="ast-1", work_kind="ast_analysis",
                          command_hint="python -I -m ast"),
        DeterministicTool(tool_id="lint-1", work_kind="lint", command_hint="ruff check"),
    ))
    assert offload.route("ast_analysis").use_tool is True
    decision = offload.route("diff")
    assert decision.use_tool is False and decision.tool_id is None
    metrics = offload.metrics()
    assert metrics["offloads"] == 1
    assert metrics["agent_spawns_avoided"] == 1
    assert metrics["needs_agent"] == 1


def test_offload_fails_closed_on_unknown_kind() -> None:
    offload = DeterministicWorkOffload(())
    with pytest.raises(ValueError, match="unknown work_kind"):
        offload.route("vibe_coding")


def test_offload_rejects_nondeterministic_tools() -> None:
    with pytest.raises(ValueError, match="deterministic"):
        DeterministicWorkOffload((DeterministicTool(
            tool_id="llm-1", work_kind="lint", command_hint="ask a model",
            deterministic=False,
        ),))


# --------------------------------------------------------- evidence compactor
def _blocks() -> list[BlockLike]:
    return [
        BlockLike(block_type="task_scope", title="scope", content="s" * 100, bytes=100,
                  relevance=1.0),
        BlockLike(block_type="symbols", title="symbols", content="y" * 400, bytes=400,
                  relevance=0.9),
        BlockLike(block_type="recent_diffs", title="narrative-a", content="a" * 200,
                  bytes=200, relevance=0.6),
        BlockLike(block_type="accepted_patterns", title="narrative-b", content="b" * 150,
                  bytes=150, relevance=0.4),
        BlockLike(block_type="accepted_patterns", title="narrative-c", content="c" * 120,
                  bytes=120, relevance=0.5),
    ]


def test_compactor_never_drops_evidence_even_over_budget() -> None:
    compactor = EvidencePreservingCompactor()
    result = compactor.compact(_blocks(), budget_bytes=450)
    assert result.evidence_blocks_before == result.evidence_blocks_after == 2
    assert result.evidence_over_budget_retained is True
    types = {b.block_type for b in result.blocks}
    assert {"task_scope", "symbols"} <= types
    assert result.bytes_after <= result.bytes_before


def test_compactor_drops_low_relevance_narrative_deterministically() -> None:
    compactor = EvidencePreservingCompactor()
    result = compactor.compact(_blocks(), budget_bytes=900)
    # 500 evidence + narrative-a (200, rel 0.6) + narrative-c (120, rel 0.5) = 820;
    # narrative-b (150) would push to 970 > 900 → dropped.
    assert result.dropped == ("narrative-b",)
    assert result.bytes_after == 820
    again = compactor.compact(_blocks(), budget_bytes=900)
    assert again.compaction_id == result.compaction_id


def test_compaction_id_is_hash_bound() -> None:
    compactor = EvidencePreservingCompactor()
    result = compactor.compact(_blocks(), budget_bytes=900)
    data = result.model_dump(mode="json")
    data["bytes_after"] += 1
    with pytest.raises(ValueError):
        CompactionResult.model_validate(data)


# -------------------------------------------------------- marginal scheduler
def test_marginal_scheduler_fails_closed_without_evidence() -> None:
    scheduler = MarginalValueAgentScheduler()
    decision = scheduler.decide(SpawnRequest(
        request_id="r1", task_class="implementation",
        expected_accepted_value=100.0, spawn_cost=1.0, queue_pressure=0.1,
    ))
    assert decision.approved is False
    assert "no measured" in decision.reason


def test_marginal_scheduler_approves_on_measured_value() -> None:
    scheduler = MarginalValueAgentScheduler(value_margin=2.0)
    denied = scheduler.decide(SpawnRequest(
        request_id="r2", task_class="implementation", expected_accepted_value=1.0,
        spawn_cost=1.0, queue_pressure=0.1, measured_accept_rate=0.9,
    ))
    assert denied.approved is False and denied.value_cost_ratio == 1.0
    approved = scheduler.decide(SpawnRequest(
        request_id="r3", task_class="implementation", expected_accepted_value=5.0,
        spawn_cost=1.0, queue_pressure=0.5, measured_accept_rate=0.9,
    ))
    assert approved.approved is True
    metrics = scheduler.metrics()
    assert metrics["approved"] == 1 and metrics["denied"] == 1


def test_marginal_scheduler_pressure_cap_and_low_accept_rate() -> None:
    scheduler = MarginalValueAgentScheduler()
    capped = scheduler.decide(SpawnRequest(
        request_id="r4", task_class="implementation", expected_accepted_value=10.0,
        spawn_cost=1.0, queue_pressure=0.95, measured_accept_rate=0.9,
    ))
    assert capped.approved is False and "pressure" in capped.reason
    low_rate = scheduler.decide(SpawnRequest(
        request_id="r5", task_class="implementation", expected_accepted_value=10.0,
        spawn_cost=1.0, queue_pressure=0.1, measured_accept_rate=0.05,
    ))
    assert low_rate.approved is False and "accept rate" in low_rate.reason


def test_marginal_scheduler_rejects_zero_cost() -> None:
    from pydantic import ValidationError

    with pytest.raises(ValidationError):
        SpawnRequest(request_id="r6", task_class="t", expected_accepted_value=1.0,
                     spawn_cost=0.0, queue_pressure=0.0, measured_accept_rate=0.9)


# ------------------------------------------------------------- convergence
def test_convergence_stops_on_duplicate_patch() -> None:
    scorer = IterationConvergenceScorer()
    verdict = scorer.evaluate(BranchState(
        branch_id="b1", patch_hashes=("p1", "p2", "p1"), marginal_value=0.9,
    ))
    assert verdict.verdict == "repeated_identical_patch"
    assert scorer.metrics()["stopped"] == 1


def test_convergence_stops_on_stagnation_and_low_value() -> None:
    scorer = IterationConvergenceScorer(value_floor=0.1)
    stagnant = scorer.evaluate(BranchState(
        branch_id="b2", patch_hashes=("p1", "p2", "p3", "p4"),
        score_deltas=(0.001, 0.0005), marginal_value=0.9,
    ))
    assert stagnant.verdict == "stagnation"
    low_value = scorer.evaluate(BranchState(
        branch_id="b3", patch_hashes=("p1",), score_deltas=(), marginal_value=0.01,
    ))
    assert low_value.verdict == "low_value"


def test_convergence_continues_on_productive_branches() -> None:
    scorer = IterationConvergenceScorer(value_floor=0.05)
    verdict = scorer.evaluate(BranchState(
        branch_id="b4", patch_hashes=("p1", "p2"), score_deltas=(0.2,), marginal_value=0.5,
    ))
    assert verdict.verdict == "continue"
    # One continue out of four evaluations in this test session's fresh scorer
    # (the earlier stop tests used their own scorers; this one only saw b4).
    assert scorer.metrics()["continue_rate"] == 1.0


# ---------------------------------------------------------- context budgeter
def test_budgeter_respects_total_and_floors() -> None:
    budgeter = AdaptiveContextBudgeter()
    result = budgeter.allocate(1_000, (
        BudgetTask(task_id="t1", complexity=0.9, quality=0.9, progress=0.0,
                   queue_pressure=0.9, min_bytes=100),
        BudgetTask(task_id="t2", complexity=0.2, quality=0.2, progress=0.9,
                   queue_pressure=0.1, min_bytes=100),
    ))
    assert result.allocated_bytes <= 1_000
    by_id = {a.task_id: a.allocated_bytes for a in result.allocations}
    assert by_id["t1"] > by_id["t2"]  # complexity/urgency dominate
    assert by_id["t1"] >= 100 and by_id["t2"] >= 100


def test_budgeter_caps_and_deterministic_ids() -> None:
    budgeter = AdaptiveContextBudgeter()
    tasks = (
        BudgetTask(task_id="t1", complexity=1.0, quality=1.0, progress=0.0,
                   queue_pressure=1.0, max_bytes=400),
        BudgetTask(task_id="t2", complexity=1.0, quality=1.0, progress=0.0,
                   queue_pressure=1.0, min_bytes=300),
    )
    result = budgeter.allocate(1_000, tasks)
    by_id = {a.task_id: a.allocated_bytes for a in result.allocations}
    assert by_id["t1"] == 400  # hard cap
    # The clamp remainder is redistributed deterministically by weight order
    # (equal weights → task-id order) without exceeding the total.
    assert result.allocated_bytes == 1_000 and by_id["t2"] == 600
    again = budgeter.allocate(1_000, tasks)
    assert again.allocation_id == result.allocation_id


def test_budgeter_rejects_empty_and_reports_metrics() -> None:
    budgeter = AdaptiveContextBudgeter()
    with pytest.raises(ValueError, match="at least one task"):
        budgeter.allocate(1_000, ())
    budgeter.allocate(500, (BudgetTask(task_id="t", complexity=0.5, quality=0.5,
                                       progress=0.5, queue_pressure=0.5),))
    metrics = budgeter.metrics()
    assert metrics["allocation_rounds"] == 1
    assert 0.0 <= metrics["utilization"] <= 1.0


# ------------------------------------------------------------------ compare
def test_compare_metrics_reports_deltas_on_shared_keys() -> None:
    deltas = compare_metrics(
        {"offloads": 5.0, "needs_agent": 2.0, "only_candidate": 1.0},
        {"offloads": 3.0, "needs_agent": 3.0, "only_baseline": 9.0},
    )
    assert deltas == {"needs_agent": -1.0, "offloads": 2.0}
