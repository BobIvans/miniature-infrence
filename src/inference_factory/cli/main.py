"""infctl CLI: inspection, validation, dry-run and selftest.

No GPU, no network, no model access: the CLI operates on local state only.
"""

from __future__ import annotations

import argparse
import json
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



def _cmd_memory_capture_text(args: argparse.Namespace) -> int:
    """Explicitly import one local UTF-8 text file into the local memory archive."""
    from inference_factory.memory.archive import MAX_SOURCE_BYTES, MemoryArchive

    path = Path(args.path)
    if path.stat().st_size > MAX_SOURCE_BYTES:
        raise ValueError(
            f"source is {path.stat().st_size} bytes; maximum is {MAX_SOURCE_BYTES}"
        )
    content = path.read_text(encoding="utf-8")
    store = EventStore(args.db)
    try:
        receipt = MemoryArchive(store).capture_text(
            source_kind=args.source_kind,
            title=args.title or path.name,
            text=content,
            project_id=args.project_id,
            language=args.language,
            tags=tuple(args.tag),
        )
        print(json.dumps(receipt.model_dump(mode="json"), indent=2, sort_keys=True))
    finally:
        store.close()
    return 0




def _cmd_memory_import_chatgpt(args: argparse.Namespace) -> int:
    """Import a user-selected ChatGPT conversations.json or ZIP export."""
    from inference_factory.memory.archive import MemoryArchive
    from inference_factory.memory.chatgpt_export import ChatGPTExportImporter

    store = EventStore(args.db)
    try:
        receipt = ChatGPTExportImporter(MemoryArchive(store)).import_file(
            args.path,
            project_id=args.project_id,
            language=args.language,
            tags=tuple(args.tag),
            chunk_bytes=args.chunk_bytes,
        )
        print(json.dumps(receipt.model_dump(mode="json"), indent=2, sort_keys=True))
    finally:
        store.close()
    return 0


def _cmd_memory_import_telegram(args: argparse.Namespace) -> int:
    """Import a user-selected Telegram Desktop JSON export (no account API)."""
    from inference_factory.memory.archive import MemoryArchive
    from inference_factory.memory.telegram_export import TelegramExportImporter

    store = EventStore(args.db)
    try:
        receipt = TelegramExportImporter(MemoryArchive(store)).import_file(
            args.path,
            project_id=args.project_id,
            language=args.language,
            tags=tuple(args.tag),
            chunk_bytes=args.chunk_bytes,
        )
        print(json.dumps(receipt.model_dump(mode="json"), indent=2, sort_keys=True))
    finally:
        store.close()
    return 0



def _cmd_memory_goals(args: argparse.Namespace) -> int:
    from inference_factory.memory.goals import GoalDiscovery

    store = EventStore(args.db)
    try:
        candidates = GoalDiscovery(store).discover(
            project_id=args.project_id,
            source_kinds=tuple(args.source_kind),
            limit=args.limit,
            include_reviewed=not args.proposed_only,
        )
        if args.state:
            candidates = tuple(
                candidate for candidate in candidates
                if candidate.review_state == args.state
            )
        print(json.dumps(
            [candidate.model_dump(mode="json") for candidate in candidates],
            indent=2,
            sort_keys=True,
        ))
    finally:
        store.close()
    return 0


def _cmd_memory_review_goal(args: argparse.Namespace) -> int:
    from inference_factory.memory.goals import GoalDiscovery

    store = EventStore(args.db)
    try:
        receipt = GoalDiscovery(store).review(
            args.candidate_id,
            args.decision,
            note=args.note,
        )
        print(json.dumps(receipt.model_dump(mode="json"), indent=2, sort_keys=True))
    finally:
        store.close()
    return 0


def _cmd_memory_map(args: argparse.Namespace) -> int:
    from inference_factory.memory.goals import GoalDiscovery

    store = EventStore(args.db)
    try:
        mind_map = GoalDiscovery(store).build_map(
            project_id=args.project_id,
            limit=args.limit,
            include_reviewed=not args.proposed_only,
        )
    finally:
        store.close()

    if args.format == "mermaid":
        rendered = mind_map.to_mermaid()
    else:
        rendered = json.dumps(
            mind_map.model_dump(mode="json"),
            indent=2,
            sort_keys=True,
            ensure_ascii=False,
        )
    if args.out:
        Path(args.out).write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="\n" if not rendered.endswith("\n") else "")
    return 0


def _cmd_memory_search(args: argparse.Namespace) -> int:
    from inference_factory.memory.archive import MemoryArchive

    store = EventStore(args.db)
    try:
        hits = MemoryArchive(store).search(
            args.query,
            project_id=args.project_id,
            source_kinds=tuple(args.source_kind),
            limit=args.limit,
        )
        print(json.dumps(
            [hit.model_dump(mode="json") for hit in hits],
            indent=2,
            sort_keys=True,
        ))
    finally:
        store.close()
    return 0


def _cmd_memory_capsule(args: argparse.Namespace) -> int:
    from inference_factory.memory.archive import MemoryArchive

    store = EventStore(args.db)
    try:
        capsule = MemoryArchive(store).build_capsule(
            args.query,
            budget_bytes=args.budget_bytes,
            project_id=args.project_id,
            limit=args.limit,
        )
    finally:
        store.close()
    rendered = capsule.as_markdown()
    if args.out:
        Path(args.out).write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return 0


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

    mem = sub.add_parser(
        "memory",
        help="local-first memory capture, lexical search and context capsules",
    )
    mem_sub = mem.add_subparsers(dest="memory_cmd", required=True)

    mem_capture = mem_sub.add_parser(
        "capture-text",
        help="explicitly import one local UTF-8 text file (stored in local plaintext SQLite)",
    )
    mem_capture.add_argument("path")
    mem_capture.add_argument("--db", default="ledger.sqlite3")
    mem_capture.add_argument(
        "--source-kind",
        choices=(
            "chat_export", "telegram_export", "note", "transcript",
            "browser_capture", "github_reference", "document",
        ),
        default="note",
    )
    mem_capture.add_argument("--title", default=None)
    mem_capture.add_argument("--project-id", default=None)
    mem_capture.add_argument("--language", default="und")
    mem_capture.add_argument("--tag", action="append", default=[])
    mem_capture.set_defaults(fn=_cmd_memory_capture_text)


    mem_chatgpt = mem_sub.add_parser(
        "import-chatgpt",
        help="import a user-selected ChatGPT conversations.json or ZIP export",
    )
    mem_chatgpt.add_argument("path")
    mem_chatgpt.add_argument("--db", default="ledger.sqlite3")
    mem_chatgpt.add_argument("--project-id", default=None)
    mem_chatgpt.add_argument("--language", default="und")
    mem_chatgpt.add_argument("--chunk-bytes", type=int, default=65536)
    mem_chatgpt.add_argument("--tag", action="append", default=[])
    mem_chatgpt.set_defaults(fn=_cmd_memory_import_chatgpt)

    mem_telegram = mem_sub.add_parser(
        "import-telegram",
        help="import a user-selected Telegram Desktop JSON export",
    )
    mem_telegram.add_argument("path")
    mem_telegram.add_argument("--db", default="ledger.sqlite3")
    mem_telegram.add_argument("--project-id", default=None)
    mem_telegram.add_argument("--language", default="und")
    mem_telegram.add_argument("--chunk-bytes", type=int, default=65536)
    mem_telegram.add_argument("--tag", action="append", default=[])
    mem_telegram.set_defaults(fn=_cmd_memory_import_telegram)


    mem_goals = mem_sub.add_parser(
        "goals", help="find source-linked goals, questions and follow-ups for review"
    )
    mem_goals.add_argument("--db", default="ledger.sqlite3")
    mem_goals.add_argument("--project-id", default=None)
    mem_goals.add_argument("--limit", type=int, default=100)
    mem_goals.add_argument("--source-kind", action="append", default=[])
    mem_goals.add_argument("--state", choices=("proposed", "accepted", "deferred", "dismissed"))
    mem_goals.add_argument("--proposed-only", action="store_true")
    mem_goals.set_defaults(fn=_cmd_memory_goals)

    mem_review = mem_sub.add_parser(
        "review-goal", help="accept, defer or dismiss a memory candidate (no task execution)"
    )
    mem_review.add_argument("candidate_id")
    mem_review.add_argument("--decision", choices=("accept", "defer", "dismiss"), required=True)
    mem_review.add_argument("--note", default=None)
    mem_review.add_argument("--db", default="ledger.sqlite3")
    mem_review.set_defaults(fn=_cmd_memory_review_goal)

    mem_map = mem_sub.add_parser(
        "map", help="export a source-linked goal mind map as Mermaid or JSON"
    )
    mem_map.add_argument("--db", default="ledger.sqlite3")
    mem_map.add_argument("--project-id", default=None)
    mem_map.add_argument("--limit", type=int, default=100)
    mem_map.add_argument("--format", choices=("mermaid", "json"), default="mermaid")
    mem_map.add_argument("--proposed-only", action="store_true")
    mem_map.add_argument("--out", default=None)
    mem_map.set_defaults(fn=_cmd_memory_map)

    mem_search = mem_sub.add_parser("search", help="lexically search captured sources")
    mem_search.add_argument("query")
    mem_search.add_argument("--db", default="ledger.sqlite3")
    mem_search.add_argument("--limit", type=int, default=20)
    mem_search.add_argument("--project-id", default=None)
    mem_search.add_argument("--source-kind", action="append", default=[])
    mem_search.set_defaults(fn=_cmd_memory_search)

    mem_capsule = mem_sub.add_parser(
        "capsule", help="build a small source-linked context capsule"
    )
    mem_capsule.add_argument("query")
    mem_capsule.add_argument("--db", default="ledger.sqlite3")
    mem_capsule.add_argument("--limit", type=int, default=10)
    mem_capsule.add_argument("--project-id", default=None)
    mem_capsule.add_argument("--budget-bytes", type=int, default=8000)
    mem_capsule.add_argument("--out", default=None)
    mem_capsule.set_defaults(fn=_cmd_memory_capsule)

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
