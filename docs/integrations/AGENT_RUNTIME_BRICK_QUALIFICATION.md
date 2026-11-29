# Agent Runtime Brick Qualification

**Review date:** 2026-11-29  
**Repository:** BobIvans/miniature-infrence  
**Review type:** read-only source and architecture qualification  
**Status:** candidates evaluated; no upstream code is vendored or approved as a production dependency by this document.

This report identifies each candidate by its canonical repository and an immutable commit reviewed on 2026-11-29. Re-check the commit, license, dependency closure, security policy, supported platforms, and tests before implementation.

## Executive decisions

1. **Do not combine several complete orchestrators.** Vibey, Paperclip, and Orchestrator.inc each provide a substantial control-plane/workflow product. Select one canonical scheduler/ledger, or implement a very small application-specific authority over a qualified worker runner. Never run two task schedulers that both believe they own claims, retries, budgets, or integration.
2. **Treat worker execution as a replaceable adapter.** BichengWang/multi-agents is the most directly scoped candidate for patch-producing worker teams and per-worker Git worktrees. It is not the durable task ledger.
3. **Treat AgentSync as awareness, not authority.** Its own documentation says it warns about overlapping claims but never blocks Git. It cannot provide fencing, admission, or a security boundary.
4. **Preserve Studious Pancake RepoIntel as the canonical repository graph.** Nexum Graph is an optional semantic-impact/merge-risk experiment only. Do not install a second graph database or make two code graphs authoritative.
5. **Use trace utilities for evidence, not as the task database.** Agent TraceBench is a lightweight JSONL trace analyzer and regression comparator. Retrace is interesting but explicitly pre-alpha.
6. **Keep DeFi execution in Studious Pancake.** miniature-infrence may supply specialist role packs and read-only adapters; it must not acquire a second trading graph, market database, signer, or financial execution authority.

## Candidate registry

| Component | Reviewed source pin and license | Useful function | Decision for this factory |
|---|---|---|---|
| [the-vibey-project/vibey](https://github.com/the-vibey-project/vibey) | develop: 9864f698cb6835dea8227e8b359a9f5cb66b24d3; MIT; v0.4.0/WIP pre-1.0; Python >=3.12; macOS/Linux only (Windows unsupported); PostgreSQL/asyncpg and a broad dependency set | Queue-based delivery workflow, append-only PostgreSQL ledger, jobs/leases/reaping, worktree manager, review loopback, budget functions, Codex/Claude/local engine adapters, serialized integration via PostgreSQL advisory lock | **P0 control-plane donor audit.** Strongest source-level match for ledger/queue mechanics. Do not adopt blindly: its SECURITY.md says worktree isolation is the active boundary; OCI container execution exists but is not wired into dispatch, and command/scope guards are implemented/tested but not active on all runtime paths. Verify each control on the real dispatch path. The develop branch is the reviewed source pin, not a promise that the current PyPI release has identical code. The upstream README also explicitly marks the project work-in-progress and pre-1.0. |
| [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | master: 629281b1e8a4bae014d682a99aa6cd790508414d; MIT | Full agent-company control plane: task checkout, persistent work context, approval workflows, execution policies, token/cost budgets and sandbox-provider adapters | **P0 alternative control-plane bake-off only.** It is a full application, not a small worker library. Evaluate as a possible replacement for a custom control plane, not as a second scheduler next to one. |
| [OrchestratorInc/agent-orchestrator](https://github.com/OrchestratorInc/agent-orchestrator) | main: e571787fd44794768e0a6f8658fcfe5b5512cdb1; Apache-2.0 | Local desktop fleet manager; task-specific branches/worktrees; agent selection; CI and review feedback routed back to workers; Go backend and TypeScript frontend | **P0 alternative workflow/control-plane bake-off.** This is the current canonical owner of the previously cited ComposioHQ/agent-orchestrator project. Evaluate its local-first model and extension points; do not assume it is a headless library or add it beside another task authority. |
| [BichengWang/multi-agents](https://github.com/BichengWang/multi-agents) | main: 2d6440d3cd0225e18e26dfa72aa4a5e7f00c401c; MIT; Alpha; Python >=3.10; Linux/macOS classifiers | Solo, coder-reviewer, parallel best-of-N, and planner/team topologies; each worker gets a Git worktree; returns a patch and a JSON run receipt with token/time/cost data; patch application is opt-in; its README documents a safe-permissions mode, while its SDK harness has no permission system | **P0 worker-runner candidate.** Use only behind the shell's task/lease authority. Use solo/review/best as bounded worker topologies only after conformance tests; do not delegate canonical DAG planning, budgets, claims, or merge ownership to its planner. Its documented max-cost option stops starting new runs but parallel runs already in flight can finish and overshoot. Verify the Codex CLI and local OpenAI-compatible AMD endpoint path; Windows is not a declared platform in its package classifiers. |
| [dipakkr/agentsync](https://github.com/dipakkr/agentsync) | main: ea40b7513556d1248d092d5ef31b472346c3ede4; MIT; Node >=22 | WebSocket/MCP presence, task board, file-glob claims, chat and overlap warnings | **P1 optional awareness adapter.** Its own documentation explicitly says Git owns code and AgentSync only owns awareness; it does not block Git. State history is ephemeral unless a persistent volume is configured. Project separation is organizational, and one shared hub token is not a hard security boundary. Never treat its claims as a lease or authorization. |
| [NexumCorpus/Nexum-Graph](https://github.com/NexumCorpus/Nexum-Graph) | main: 54c2904021ee60633ad930451c9609a8b7c13cca; MIT; v0.2.0 release described in README | Rust semantic graph, intent/semantic locks, dependency-aware change checks, event log/replay, CLI and GitHub PR gate; README reports 326 tests; TypeScript, Python and Rust extractors | **P2 optional merge-risk experiment.** Potentially useful for semantic caller/dependency conflict detection. It does not replace Studious RepoIntel; evaluate incremental value and coverage first. It currently does not list Solidity or Move extractors. A semantic check is advisory evidence, never authority to auto-merge. |
| [dsifry/metaswarm](https://github.com/dsifry/metaswarm) | main: 268373e1ffb8c92467a92773c900799f49b309e4; MIT | Role/skill recipes, spec-first workflow, TDD, adversarial review, PR shepherding and learning rituals | **P1 process/role reference.** Reuse patterns and rubrics where portable. It is a coding-agent plugin workflow with external prerequisites (including BEADS); its current install matrix describes Codex parallel execution as sequential. Do not make it the durable scheduler. |
| [aivinay/agent-tracebench](https://github.com/aivinay/agent-tracebench) | main: e8066edd4823c42d50e1ccbd083ac40d9c0c2830; MIT; Python 3.10+ | JSONL trace validation, summary, replay-event display, baseline/candidate regression comparison, token/cost/latency reports, redaction and OpenTelemetry-compatible export | **P1 lightweight trace-analysis candidate.** It explicitly does not run agents, start a collector, or maintain a durable event ledger. Consider as a CI/reporting adapter over our trace receipts. |
| [arnpal961/retrace](https://github.com/arnpal961/retrace) | main: 4edeee229173012a5ccdb0855762286f62667ebe; Apache-2.0 | Tamper-evident agent-run record/replay and causal diff | **P2 research only.** Its README labels the release pre-alpha 0.1.0. Prototype against deterministic mock tools first; do not rely on it for critical recovery or evaluator truth yet. |
| [PrimeIntellect-ai/prime-agent](https://github.com/PrimeIntellect-ai/prime-agent) | main: 546aacfa3ed50e89bea6bd535909b74f2eb2d189; MIT | Persistent coding/research agent REPL, subagents, daemon continuity and evidence-backed refinement of skills/memory | **P2 optional agent/harness experiment.** Not a replacement for the factory's task ledger, worker sandbox, or independent evaluator. |
| [greyhaven-ai/autocontext](https://github.com/greyhaven-ai/autocontext) | main: f8711194be3d1ba8a408f2fb3698bdd94934c128; license/dependency closure to be rechecked at adoption | Recursive/self-improving harness experiments and evaluation-driven candidate refinement | **P2 offline research only.** Compare against Prime Agent on sealed tasks; no live self-modification or authority changes. |
| [viitorohit/sitrep](https://github.com/viitorohit/sitrep) | main: 9e3476a014c99d0478f7fd895f7b8b116c0939ff; license to be rechecked before reuse | Local continuity, session cost and progress/nudge layer | **Optional operator UX reference**, not a task/lease engine or hard real-time coordination authority. |

## What should not be adopted as-is

- **AgentSync file claims are not locks.** Use the shell ledger's lease, fencing token and ChangeIntent service as the enforcement boundary. AgentSync can mirror approved status for awareness only.
- **A Git worktree is not a sandbox.** It prevents agents from editing the same checkout; it does not stop reading host secrets, accessing the network, or running destructive host commands. A runtime sandbox must be demonstrably wired into every process launch.
- **Do not install Paperclip + Vibey + Orchestrator.inc together.** They overlap as full workflow/control-plane products. The donor bake-off must end with one owner.
- **Do not make Nexum Graph a second canonical repository graph.** Compare it against the existing Studious intelligence owners; adopt only a narrow adapter if it measurably improves impact analysis without duplicate authority.
- **Do not treat JSONL replay as deterministic recovery by itself.** Side-effecting tools need recorded inputs/outputs, idempotency keys, redaction, and explicit replay policy. A trace viewer is not an authoritative event store.
- **Do not add graph databases (Agrama/KGFlow/Graphiti/etc.) to the MVP.** The current Studious graph is the canonical code-intelligence source. Only revisit after a measured gap is demonstrated.

## Names that remain unqualified

The earlier notes mention lodestar-cli, regista, loco-agent, governor, taskflow, claim-plane, KGFlow, Agrama-v2, DEFAI-MCP, and AuditGraph. This review did not establish a single canonical repository, immutable revision, license, supported API, and relevant test suite for each exact name. They are **not approved dependencies**; supply the exact owner/repository URL and qualify them before any use.

## DeFi/flashloan boundary

FlashArb-AI/contracts is a real public repository, but its README describes a narrow Balancer V2 / Uniswap V3-compatible arbitrage prototype, includes key-based broadcast examples, and lists missing slippage protection plus planned audits. It is not an approved runtime or security reference for Studious Pancake. If studied, use it only as historical research in an isolated read-only worktree.

The factory should provide a DeFi specialist role pack and a read-only adapter to canonical Studious Pancake sources. Fork/replay fixtures, economic Monte Carlo, protocol invariants, MEV-to-inclusion models, and any DEX/flash-borrow adapters belong in Studious Pancake's domain owners, not in a second financial system inside miniature-infrence.

## Required adoption gate

Before code is copied, vendored, or added as a dependency, the implementing agent must produce:
- exact commit and license evidence;
- relevant source/test paths and the exact behavior to reuse;
- dependency and platform compatibility;
- threat-boundary analysis, including controls that are implemented but not wired;
- a minimal adapter/conformance test;
- benchmark against the in-repo alternative;
- rollback plan and one-owner map.

No candidate in this document has passed that entire adoption gate yet.
