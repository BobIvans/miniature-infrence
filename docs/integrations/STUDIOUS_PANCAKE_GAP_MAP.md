# Studious Pancake Integration Gap Map

Audit basis: BobIvans/studious-pancake main at 0a0c8ad9b58d866eab3e8dbac5e7b9d6c241fb54 (reviewed 2026-11-29). Re-fetch current SHA and files before implementation. This is a targeted integration map, not a claim that every runtime path is production-qualified.

## Reuse — do not rebuild

| Existing owner | Existing capability found | Factory should do |
|---|---|---|
| src/intelligence/repo_snapshot.py | Git-SHA-pinned resumable snapshot; exact byte/hash receipts; protected secret/symlink handling | Call the snapshot API/CLI and bind all context to snapshot_id and repo_sha. |
| src/intelligence/repo_manifest.py | Deterministic manifest projection, validation and atomic publication | Reuse as the canonical inventory manifest. |
| src/intelligence/repo_source.py | Python AST symbols, imports, import graph and reverse imports; non-Python is explicitly unsupported | Extend behind the existing parser contract; do not make a parallel parser registry. |
| src/intelligence/repo_groups.py | SCC grouping, bounded logical segments, oversized-group reporting and related test/contract path hints | Use SCC/logical groups for default task scopes. Improve heuristic test linking only with measured evidence. |
| src/intelligence/repo_history.py | Snapshot history, bounded deltas and affected-dependent traversal | Invalidate stale context/claims when the base SHA changes. |
| src/intelligence/repo_coverage.py | Explicit inventory and analysis gaps | Show unsupported/failed/oversized paths as unknown, not as analyzed. |
| src/intelligence/context_pack.py | Snapshot-bound resumable byte-budgeted packs: whole repo, runtime path, test impact, tech debt and delta | Build task-specific context; pass source refs rather than full repository dumps. |
| src/intelligence/context_benchmark.py | Exact-byte retrieval and context-pack integrity checks | Reuse for integrity; add a separate semantic/usefulness benchmark. |
| src/mega_context_wave3.py | Existing offline evidence/context primitives and language classification | Audit before copying any cross-language functionality. |
| docs/strategy/local-intelligence-v2/ | Function backlog, implementation roadmap, storage/retention and market retrospective design | Treat as the canonical roadmap for repo-intelligence work; reconcile existing PRs before opening duplicate tasks. |
| docs/roadmap/agent-execution-master-2026-11-13/ | Whole-repo workstream plan, task index, code-owner map, parallel agent and merge rules | Reuse as the engineering governance source for Studious changes. |

The trade/product layer already has canonical owners for asset identity, Dynamic Universe, research graph, relation generators, correlation ledger, flash-capital graph, quote/build/simulation and paper lifecycle. The factory must not introduce another owner for any of these.

## Missing or not established in the inspected code

1. **External MCP adapter for repository intelligence.** The local intelligence CLI/functions exist, but this review did not establish a stable MCP service that a remote worker can query for symbol/context/impact/test targets.
2. **Live agent presence and claims.** Studious docs define worktree ownership, parallel tasks and merge policy. A running presence/claim hub tied to AgentSync was not established in the inspected source.
3. **Cross-language structural graph.** repo_source.py explicitly analyzes Python and returns UNSUPPORTED_LANGUAGE for other suffixes. mega_context_wave3.py classifies more languages but is not evidence of full AST/call-graph support for them.
4. **Automated merge queue consuming repo ownership and evaluator receipts.** Existing docs describe one lead/merge queue; the adapter and enforcement need to be proven.
5. **Swarm-level paired quality measurement connected to real project outcomes.** multi-agents records worker runs and costs, but MVP must compare the same tasks against a solo baseline and use protected tests and human review.

## MVP integration contract

- Factory calls Studious repo intelligence read-only through a versioned API/CLI/MCP adapter.
- Every request includes exact repo SHA, task ID, goal, constraints, context budget and requested context mode.
- Every response includes path, symbol/range, byte/hash or manifest reference, index version, coverage and staleness.
- Missing language support, partial inventory, stale index or oversized graph groups are returned explicitly.
- AgentSync claims/messages are advisory coordination; the task runner still gives each implementation worker an isolated Git worktree.
- Only a clean-checkout evaluator and authorized integration owner can promote a candidate patch.
- No graph DB migration is part of MVP. First measure whether the local snapshot/import/SCC/context-pack system is insufficient.

## First integration tasks

1. Build a thin RepoIntelligenceProvider interface with a Studious adapter; read only.
2. Add a Tree-sitter parser adapter behind repo_source.py for one missing language at a time; retain Python AST as baseline.
3. Add a test-impact and blast-radius query over existing dependency edges; preserve unknown edges and incomplete coverage.
4. Add AgentSync MCP and multi-agents worker adapters; correlate task IDs with the repo snapshot and run receipts.
5. Verify the complete path on real, bounded Studious work packages without changing canonical trading code owners.
