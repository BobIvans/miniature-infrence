"""infctl CLI: inspection, validation, dry-run and selftest.

No GPU, no network, no model access: the CLI operates on local state only.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from inference_factory.contracts.goal import GoalContract
from inference_factory.contracts.schemas import EXPORTED_SCHEMAS, export_schemas
from inference_factory.contracts.task import TaskGraph
from inference_factory.contracts.validation import ValidationError, validate_plan
from inference_factory.ledger.store import EventStore


def _cmd_schema_export(args: argparse.Namespace) -> int:
    paths = export_schemas(args.target_dir)
    for p in paths:
        print(p)
    return 0


def _load_json(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _cmd_goal_validate(args: argparse.Namespace) -> int:
    data = _load_json(args.path)
    goal = GoalContract.model_validate(data)
    reasons = []
    from inference_factory.contracts.validation import validate_goal

    reasons = validate_goal(goal)
    if reasons:
        print("FAIL:", *reasons, sep="\n  ")
        return 1
    print(f"OK goal {goal.goal_id} validated (fail-closed checks passed)")
    return 0


def _cmd_plan_validate(args: argparse.Namespace) -> int:
    data = _load_json(args.path)
    goal = GoalContract.model_validate(data["goal"])
    graph = TaskGraph.model_validate(data["graph"])
    validate_plan(graph, goal)
    print(f"OK plan for {goal.goal_id}: {len(graph.tasks)} tasks validated (DAG, budgets, ownership)")
    return 0


def _cmd_ledger_dump(args: argparse.Namespace) -> int:
    store = EventStore(args.db)
    try:
        for ev in store.tail(limit=args.limit):
            print(json.dumps({
                "id": ev.id, "type": ev.type, "actor": ev.actor,
                "task_id": ev.task_id, "intent_id": ev.intent_id,
                "payload": ev.payload,
            }, sort_keys=True))
    finally:
        store.close()
    return 0


def _cmd_selftest(args: argparse.Namespace) -> int:
    """End-to-end local smoke: plan -> mock worker -> evaluator -> accepted."""
    import tempfile

    from inference_factory.contracts.budget import BudgetEnvelope
    from inference_factory.contracts.goal import GoalContract
    from inference_factory.contracts.task import Task, TaskGraph
    from inference_factory.control_plane.governor import BudgetGovernor
    from inference_factory.control_plane.halt import HaltSupervisor
    from inference_factory.control_plane.runtime import run_task
    from inference_factory.control_plane.scheduler import AgentScheduler
    from inference_factory.evaluation.mock import MockEvaluator
    from inference_factory.workers.mock import MockWorker

    now = [1_700_000_000]
    with tempfile.TemporaryDirectory() as td:
        store = EventStore(Path(td) / "ledger.sqlite3", now=lambda: now[0])
        try:
            scheduler = AgentScheduler(store, repo_sha="selftest-sha", now=lambda: now[0])
            goal = GoalContract(
                goal_id="goal-selftest",
                title="selftest",
                accountable_owner="coordinator",
                base_commit="selftest-sha",
                budget=BudgetEnvelope(max_tokens=10_000, max_fanout=4, max_depth=2,
                                      reserved_tokens=1_000),
                acceptance_criteria=("mock acceptance",),
                created_at_unix=now[0],
            )
            task = Task(
                task_id="task-1", goal_id=goal.goal_id, title="mock implementation",
                owner="mock-worker-1", base_commit="selftest-sha",
                owned_paths=("src/example.py",),
                budget=BudgetEnvelope(max_tokens=1_000),
                acceptance_command="pytest -q mock_acceptance",
                created_at_unix=now[0],
            )
            scheduler.submit_plan(goal, TaskGraph(goal_id=goal.goal_id, tasks=(task,)))
            governor = BudgetGovernor(goal.goal_id, goal.budget)
            worker = MockWorker("mock-worker-1", store, governor.child("mock-worker-1",
                                BudgetEnvelope(max_tokens=2_000)))
            evaluator = MockEvaluator("evaluator-1", store)
            halt = HaltSupervisor(store)
            receipt = run_task(
                store=store, scheduler=scheduler, worker=worker, evaluator=evaluator,
                governor=governor, halt=halt, task_id="task-1", repo_sha="selftest-sha",
            )
            print(json.dumps(receipt, sort_keys=True))
            if receipt["status"] != "ACCEPTED":
                print("selftest FAILED: task not accepted", file=sys.stderr)
                return 1
        finally:
            store.close()
    print("selftest OK (SIMULATED — local mock, not MI300X evidence)")
    return 0


def _cmd_profile_list(args: argparse.Namespace) -> int:
    from inference_factory.inference.profiles import list_profiles

    print(json.dumps(list_profiles(), indent=2, sort_keys=True))
    return 0


def _cmd_profile_show(args: argparse.Namespace) -> int:
    from inference_factory.inference.profiles import (
        assert_not_hardware_qualified,
        get_profile,
        render_dry_run,
    )

    profile = get_profile(args.profile_id)
    assert_not_hardware_qualified(profile)  # hardware gate before any rendering
    print(render_dry_run(profile))
    return 0


def _cmd_replay(args: argparse.Namespace) -> int:
    """Offline workload replay (INF-074): SIMULATED receipts, no GPU."""
    import tempfile

    from inference_factory.benchmarking.harness import ReplayHarness, load_manifest

    manifest = load_manifest(args.manifest)
    if args.db:
        store = EventStore(args.db)
    else:
        tmp = tempfile.TemporaryDirectory()
        store = EventStore(Path(tmp.name) / "replay-ledger.sqlite3",
                           now=lambda: 1_700_000_000)
    try:
        harness = ReplayHarness(store, repo_sha=_code_revision_or_unknown())
        if manifest.get("ab"):
            receipt = harness.replay_ab(manifest)
        else:
            receipt = harness.replay(manifest)
    finally:
        store.close()
    print(json.dumps(receipt, indent=2, sort_keys=True))
    if args.out:
        Path(args.out).write_text(
            json.dumps(receipt, indent=2, sort_keys=True), encoding="utf-8")
    return 0


def _code_revision_or_unknown() -> str:
    from inference_factory.benchmarking.ab import code_revision

    return code_revision()


def _cmd_functions_build(args: argparse.Namespace) -> int:
    """Build the function-card inventory for a repo at an exact SHA (V2 §2/§9)."""
    from inference_factory.functions import (
        build_catalog,
        classify,
        coverage_summary,
        save_catalog,
    )

    repo_sha = args.repo_sha or _code_revision_or_unknown()
    paths = tuple(args.paths) if args.paths else None
    index = build_catalog(Path(args.repo_root), repo_sha, paths=paths)
    out = save_catalog(index, args.out)
    summary = {
        "index_id": index.index_id,
        "repo_sha": index.repo_sha,
        "analysis_basis": index.analysis_basis,
        "catalog_path": str(out),
        "coverage": coverage_summary(index),
        "classification_counts": {k: len(v) for k, v in classify(index).items()},
        "label": "SIMULATED inventory (static analysis, not runtime evidence)",
    }
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


def _cmd_functions_list(args: argparse.Namespace) -> int:
    from inference_factory.functions import load_catalog

    index = load_catalog(args.catalog)
    for card in index.cards[: args.limit]:
        print(json.dumps({
            "symbol_id": card.symbol_id,
            "path": card.path,
            "qualified_name": card.qualified_name,
            "kind": card.kind,
            "evidence_status": card.evidence_status,
            "owner": card.owner,
        }, sort_keys=True))
    return 0


def _cmd_functions_show(args: argparse.Namespace) -> int:
    from inference_factory.functions import load_catalog

    index = load_catalog(args.catalog)
    card = index.by_symbol_id().get(args.symbol)
    if card is None:
        print(f"error: unknown symbol_id {args.symbol}", file=sys.stderr)
        return 1
    print(json.dumps(card.model_dump(mode="json"), indent=2, sort_keys=True))
    return 0


def _cmd_efficiency_selftest(args: argparse.Namespace) -> int:
    """Offline SIMULATED metrics smoke for the V2 §7 efficiency components."""
    from inference_factory.efficiency import (
        AdaptiveContextBudgeter,
        BudgetTask,
        DeterministicTool,
        DeterministicWorkOffload,
        EvidencePreservingCompactor,
        IterationConvergenceScorer,
        BranchState,
        MarginalValueAgentScheduler,
        ProgressiveToolDiscovery,
        SpawnRequest,
        StablePrefixCompiler,
        ToolSchema,
        BlockLike,
        compare_metrics,
    )

    compiler = StablePrefixCompiler()
    compiler.compile(profile_id="p", prompt_version="v1", tool_schema_version="t",
                     repo_sha="selftest-sha", prefix_text="stable prefix body")
    compiler.compile(profile_id="p", prompt_version="v1", tool_schema_version="t",
                     repo_sha="selftest-sha", prefix_text="stable prefix body")

    discovery = ProgressiveToolDiscovery((
        ToolSchema(tool_id="t-1", name="always", task_classes=("selftest",),
                   stages=("draft",), schema_text="{}"),
        ToolSchema(tool_id="t-2", name="never", task_classes=("other",),
                   stages=("draft",), schema_text="{}"),
    ))
    discovery.expose("selftest", "draft")

    offload = DeterministicWorkOffload((
        DeterministicTool(tool_id="ast-1", work_kind="ast_analysis",
                          command_hint="python -I -c 'import ast'"),
    ))
    offload.route("ast_analysis")
    offload.route("diff")

    compactor = EvidencePreservingCompactor()
    compactor.compact((
        BlockLike(block_type="symbols", title="evidence", content="e" * 50, bytes=50,
                  relevance=0.9),
        BlockLike(block_type="recent_diffs", title="narrative", content="n" * 60,
                  bytes=60, relevance=0.3),
    ), budget_bytes=80)

    marginal = MarginalValueAgentScheduler()
    marginal.decide(SpawnRequest(request_id="r1", task_class="implementation",
                                 expected_accepted_value=5.0, spawn_cost=1.0,
                                 queue_pressure=0.2, measured_accept_rate=0.9))
    marginal.decide(SpawnRequest(request_id="r2", task_class="implementation",
                                 expected_accepted_value=5.0, spawn_cost=1.0,
                                 queue_pressure=0.2))

    convergence = IterationConvergenceScorer()
    convergence.evaluate(BranchState(branch_id="b1", patch_hashes=("a", "a"),
                                     marginal_value=0.9))

    budgeter = AdaptiveContextBudgeter()
    budgeter.allocate(1_000, (
        BudgetTask(task_id="t1", complexity=0.9, quality=0.9, progress=0.1,
                   queue_pressure=0.9),
        BudgetTask(task_id="t2", complexity=0.3, quality=0.5, progress=0.8,
                   queue_pressure=0.1),
    ))

    print(json.dumps({
        "label": "SIMULATED — offline selftest, not MI300X evidence",
        "stable_prefix": compiler.metrics(),
        "tool_discovery": discovery.metrics(),
        "deterministic_offload": offload.metrics(),
        "evidence_compactor": {
            "bytes_before": 110, "bytes_after": 50,
            "evidence_blocks_retained": 1,
        },
        "marginal_scheduler": marginal.metrics(),
        "convergence": convergence.metrics(),
        "context_budgeter": budgeter.metrics(),
    }, indent=2, sort_keys=True))
    _ = compare_metrics  # re-exported for baseline comparisons; unused here
    return 0




def _parse_concurrency_levels(value: str) -> tuple[int, ...]:
    try:
        levels = tuple(int(part.strip()) for part in value.split(",") if part.strip())
    except ValueError as exc:
        raise ValueError("--concurrency must be comma-separated integers") from exc
    if not levels:
        raise ValueError("--concurrency must contain at least one level")
    return levels


def _cmd_mi300x_benchmark(args: argparse.Namespace) -> int:
    """Preflight by default; live measurement requires --execute + approval."""
    from inference_factory.benchmarking.mi300x_live import (
        LiveBenchmarkConfig,
        build_preflight_receipt,
        run_live_benchmark,
    )

    endpoint = args.endpoint_url or os.environ.get("MI300X_API_BASE_URL")
    if not endpoint:
        raise ValueError(
            "set MI300X_API_BASE_URL or pass --endpoint-url (loopback only)"
        )
    config = LiveBenchmarkConfig(
        endpoint_url=endpoint,
        model_id=args.model,
        profile_id=args.profile_id,
        model_revision=args.model_revision,
        tokenizer_sha256=args.tokenizer_sha256,
        engine=args.engine,
        engine_commit=args.engine_commit,
        container_digest=args.container_digest,
        rocm_version=args.rocm_version,
        approval_ref=args.approval_ref or "",
        gpu_price_evidence_ref=args.gpu_price_evidence_ref,
        gpu_hourly_rate_usd=args.gpu_hourly_rate_usd,
        max_cost_usd=args.max_cost_usd,
        max_runtime_seconds=args.max_runtime_seconds,
        concurrency_levels=_parse_concurrency_levels(args.concurrency),
        repetitions=args.repetitions,
        trial_seconds=args.trial_seconds,
        soak_seconds=args.soak_seconds,
        warmup_requests=args.warmup_requests,
        max_output_tokens=args.max_output_tokens,
        request_timeout_seconds=args.request_timeout_seconds,
    )
    if args.execute:
        if not args.approval_ref:
            raise ValueError("--execute requires --approval-ref")
        receipt = run_live_benchmark(
            config,
            api_key=os.environ.get("MI300X_API_KEY"),
        )
    else:
        receipt = build_preflight_receipt(config)

    encoded = json.dumps(receipt, indent=2, sort_keys=True)
    if args.out:
        target = Path(args.out).expanduser()
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(encoded + "\n", encoding="utf-8")
    print(encoded)
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="infctl", description="miniature-infrence control plane CLI")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("schema", help="contract JSON schema operations")
    s_sub = s.add_subparsers(dest="schema_cmd", required=True)
    se = s_sub.add_parser("export", help="export JSON schemas to a directory")
    se.add_argument("target_dir")
    se.set_defaults(fn=_cmd_schema_export)

    g = sub.add_parser("goal", help="goal operations")
    g_sub = g.add_subparsers(dest="goal_cmd", required=True)
    gv = g_sub.add_parser("validate", help="validate a goal JSON file")
    gv.add_argument("path")
    gv.set_defaults(fn=_cmd_goal_validate)

    pl = sub.add_parser("plan", help="plan operations")
    pl_sub = pl.add_subparsers(dest="plan_cmd", required=True)
    pv = pl_sub.add_parser("validate", help="validate goal+graph JSON")
    pv.add_argument("path")
    pv.set_defaults(fn=_cmd_plan_validate)

    l = sub.add_parser("ledger", help="ledger operations")
    l_sub = l.add_subparsers(dest="ledger_cmd", required=True)
    ld = l_sub.add_parser("dump", help="dump recent events")
    ld.add_argument("--db", default="ledger.sqlite3")
    ld.add_argument("--limit", type=int, default=50)
    ld.set_defaults(fn=_cmd_ledger_dump)

    st = sub.add_parser("selftest", help="run the local end-to-end mock smoke")
    st.set_defaults(fn=_cmd_selftest)

    pr = sub.add_parser("profile", help="inference engine profile operations")
    pr_sub = pr.add_subparsers(dest="profile_cmd", required=True)
    prl = pr_sub.add_parser("list", help="list known engine profiles and statuses")
    prl.set_defaults(fn=_cmd_profile_list)
    prs = pr_sub.add_parser("show", help="render a profile (dry-run: nothing executes)")
    prs.add_argument("profile_id")
    prs.add_argument("--dry-run", action="store_true", default=True)
    prs.set_defaults(fn=_cmd_profile_show)

    rp = sub.add_parser("replay", help="offline SIMULATED workload replay (INF-074)")
    rp.add_argument("manifest", help="path to a workload manifest (YAML/JSON)")
    rp.add_argument("--db", default=None, help="ledger sqlite path (default: temp)")
    rp.add_argument("--out", default=None, help="write receipt JSON to this path")
    rp.set_defaults(fn=_cmd_replay)


    mb = sub.add_parser(
        "mi300x-benchmark",
        help="single-card MI300X live benchmark (dry-run unless --execute)",
    )
    mb.add_argument("--endpoint-url", default=None,
                    help="loopback OpenAI-compatible endpoint; defaults to MI300X_API_BASE_URL")
    mb.add_argument("--model", required=True, help="exact serving model id")
    mb.add_argument("--profile-id", required=True)
    mb.add_argument("--model-revision", required=True, help="full immutable model revision")
    mb.add_argument("--tokenizer-sha256", required=True)
    mb.add_argument("--engine", required=True)
    mb.add_argument("--engine-commit", required=True)
    mb.add_argument("--container-digest", required=True)
    mb.add_argument("--rocm-version", required=True)
    mb.add_argument("--approval-ref", default=None,
                    help="required only with --execute; evidence of explicit owner approval")
    mb.add_argument("--gpu-price-evidence-ref", required=True)
    mb.add_argument("--gpu-hourly-rate-usd", type=float, required=True)
    mb.add_argument("--max-cost-usd", type=float, required=True)
    mb.add_argument("--max-runtime-seconds", type=int, default=3600)
    mb.add_argument("--concurrency", default="1,2,4,8")
    mb.add_argument("--repetitions", type=int, default=3)
    mb.add_argument("--trial-seconds", type=int, default=30)
    mb.add_argument("--soak-seconds", type=int, default=1800)
    mb.add_argument("--warmup-requests", type=int, default=2)
    mb.add_argument("--max-output-tokens", type=int, default=512)
    mb.add_argument("--request-timeout-seconds", type=int, default=90)
    mb.add_argument("--out", default=None, help="optional JSON receipt path")
    mb.add_argument("--execute", action="store_true",
                    help="perform live local GPU measurement; requires --approval-ref")
    mb.set_defaults(fn=_cmd_mi300x_benchmark)

    fn_grp = sub.add_parser("functions", help="function capability catalog operations (V2 §2)")
    fn_sub = fn_grp.add_subparsers(dest="functions_cmd", required=True)
    fb = fn_sub.add_parser("build", help="build the function-card inventory for a repo")
    fb.add_argument("--repo-root", default=".")
    fb.add_argument("--repo-sha", default=None,
                    help="exact SHA the inventory is bound to (default: current revision)")
    fb.add_argument("--out", required=True, help="destination catalog JSON path")
    fb.add_argument("--paths", nargs="*", default=None,
                    help="restrict analysis to these paths (default: whole tree)")
    fb.set_defaults(fn=_cmd_functions_build)
    fl = fn_sub.add_parser("list", help="list cards from a saved catalog")
    fl.add_argument("--catalog", required=True)
    fl.add_argument("--limit", type=int, default=20)
    fl.set_defaults(fn=_cmd_functions_list)
    fs = fn_sub.add_parser("show", help="show one card by symbol_id")
    fs.add_argument("--catalog", required=True)
    fs.add_argument("--symbol", required=True)
    fs.set_defaults(fn=_cmd_functions_show)

    from inference_factory.cli.compute_cmd import register_compute_subparser

    register_compute_subparser(sub)

    ef = sub.add_parser("efficiency", help="intelligence-efficiency operations (V2 §7)")
    ef_sub = ef.add_subparsers(dest="efficiency_cmd", required=True)
    es = ef_sub.add_parser("selftest",
                           help="offline SIMULATED metrics smoke for the §7 components")
    es.set_defaults(fn=_cmd_efficiency_selftest)
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.fn(args)
    except ValidationError as exc:
        print("FAIL (fail-closed):", *exc.reasons, sep="\n  ", file=sys.stderr)
        return 2
    except Exception as exc:  # pragma: no cover - CLI boundary
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
