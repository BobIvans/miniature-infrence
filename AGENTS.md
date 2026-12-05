# Coding-agent operating contract

This repository is intended to be developed by a coordinated engineering team of coding agents. Read this file before changing files.

## Start protocol

1. Read README.md and all four documents linked in its "Read this first" section.
2. Fetch the latest main SHA, open PRs, CI state and worktree state. Record the exact base SHA in the task receipt.
3. Read docs/integrations/REPOSITORY_BRICK_MATRIX.md, docs/architecture/MVP_SHELL_DESIGN.md, docs/integrations/STUDIOUS_PANCAKE_GAP_MAP.md, docs/agents/ROLE_ASSIGNMENT_PLAYBOOK.md and docs/roadmap/MVP_WORKSTREAMS.json.
4. Inspect active hardware/model recipes and current upstream releases. Do not rely on old handoffs or cached benchmark claims.
5. Select one task from the task graph. Check ownership and dependencies before editing.
6. Use one isolated branch/worktree per worker and one canonical owner per shared interface. Never let multiple agents concurrently edit the same file or contract.
7. Submit one narrow, reviewable PR per independently verifiable task unless the active mission explicitly declares a single-parent-PR integration campaign. For mission `CC-MASTER-2026-12-04`, follow the single-parent override below.

## Single-parent mission override — CC-MASTER-2026-12-04

When working on the canonical mission in `docs/mission/START_HERE_SINGLE_PR_SWARM.md`, the mission contract overrides the default one-PR-per-task workflow:

- Keep exactly one parent integration PR in Miniature for this campaign.
- Each worker still receives a unique task ID, immutable base SHA, isolated worktree/branch, explicit path ownership lease, dependency set, budget and acceptance commands.
- Workers do not create child PRs and never push to the parent PR branch. They return immutable Patch Bundles (base SHA, changed paths, patch/commit hashes, tests, logs, artifacts and blockers).
- Only M1-000 / the designated integration writer may apply accepted Patch Bundles to the parent PR branch, serially, with expected-head SHA compare-and-swap.
- One active writer per mutable path/interface. Shared schemas, migrations and overlapping UI surfaces are serialized.
- Duplicate claims are idempotent. A unique task-generation claim and monotonic fencing token prevent two agents from becoming authoritative writers for the same task. Expired workers are fenced before reassignment.
- M1-008 evaluates the integrated result from a clean checkout and must not author the patch being evaluated.
- Cross-repository source changes remain owned by the target repository and require that repository's own integration/PR; this Miniature parent PR records the exact external commit/PR receipt.
- If the host cannot spawn independent subagents and isolated worktrees, report that limitation and run only the available read-only audit. Never report simulated workers as real parallelism.

## Agent roles

| Role | Responsibility |
|---|---|
| Architecture / coordinator | Freeze interfaces, task graph, ownership, integration order and global capacity policy |
| Research | Verify official documentation, papers, repositories, licenses, hardware support and version drift |
| Runtime / engine | vLLM, SGLang, ATOM, serving API, health and lifecycle |
| GPU kernel | AITER, Composable Kernel, Triton/Gluon, FlyDSL, TileLang and custom kernels |
| Model / precision | Checkpoint, tokenizer, quantization, DSpark/MTP, draft models and quality drift |
| Memory / cache | HBM, host DRAM, UVA, KV cache, prefix reuse, MoRI UMBP, remote cache and NVMe |
| Scheduler / distributed systems | Batching, TP/EP/DP/DEP/CP, prefill/decode, routing and transport |
| Agent systems / repository intelligence | Task DAG, leases, durable state, tools, repo graph, retrieval and agent memory |
| Evaluation (independent) | Benchmark design, hidden tests, replay, quality gates and reproduction |
| Security / reliability | Sandbox, permissions, supply chain, fault recovery, data isolation and secrets |
| Economics / operations | Provider SKU/pricing, budget, GPU utilization, egress, cost per useful output and rollback |
| Integration / release | Resolve cross-branch conflicts, verify full system, package evidence and prepare release |

One agent may temporarily cover several roles. For every material optimization, however, implementation and independent evaluation must remain separate.

## Task states and ownership

Use this lifecycle:

**PROPOSED → RESEARCHED → READY → CLAIMED → IMPLEMENTING → REVIEW → EVALUATING → ACCEPTED / REJECTED / BLOCKED**

Every task must have:
- stable task ID and one accountable owner;
- parent objective and dependency IDs;
- exact repository base SHA and branch/worktree;
- files and interfaces owned;
- hypothesis and expected measurable effect;
- acceptance tests and independent evaluator;
- artifacts, logs and benchmark receipt;
- cost/time budget and rollback plan.

Claims must be lease-based so crashed agents do not permanently reserve work. A worker renews its lease while active. Expired claims return to the queue only after the coordinator checks for an existing branch or partial result.

## Coordination rules

- The coordinator owns the durable task ledger and dependency DAG.
- Agents exchange typed status messages and immutable artifact references, not entire prompts, full repository dumps or token-by-token chatter.
- Store large outputs (patches, test logs, benchmark JSON, traces) as immutable artifacts and pass their IDs and hashes.
- Use a low-latency event bus for task transitions and a durable store for task state. NATS/JetStream, Redis Streams and PostgreSQL are candidates, not mandatory dependencies. Benchmark the simplest viable combination.
- Route work to the agent with the required capability and current context. Use shared repository indexes, symbol/dependency graphs and targeted retrieval to avoid repeated full-tree reads.
- Detect overlapping file ownership and dependency conflicts before dispatch. Shared canonical interfaces are changed serially by the designated owner.
- Keep per-agent context local. Reuse shared model prefix/KV caches only when supported by the selected serving engine and when cache identity is exact.
- Agents may help each other by reviewing artifacts, reproducing failures or preparing dependent work, but only the task owner edits the owned implementation surface.
- A failed worker must leave a durable status, branch reference and artifact pointer so another worker can resume rather than restart the research blindly.

## Required PR receipt

Every implementation PR must include:
1. exact base and head SHA;
2. changed paths and ownership;
3. hypothesis, prior baseline and measured before/after;
4. source/version/license pins for new external components;
5. positive, negative, regression and offline replay tests;
6. output TPS and total TPS reported separately;
7. quality/correctness results and cost per useful result;
8. failure modes, known limitations and rollback instructions.

Do not claim a benchmark gain from synthetic acceptance data, a cached-input counter, a short peak-only run or a different GPU count.

## Safety and merge policy

- No cloud spend, paid deployment, public exposure, provider enablement or credential access without an explicit budget and permission.
- No secrets in prompts, source files, logs, artifacts or benchmark traces.
- Run workloads in isolated, non-privileged containers where possible.
- Pin container image digests, packages, ROCm versions, model revisions and benchmark datasets.
- Fail closed on missing model/runtime capabilities; never silently fall back to CPU or another precision and still report the run as the intended configuration.
- Do not merge implementation PRs without explicit human approval.
- The evaluation agent owns its test set and scorecard. It must not implement the optimization it evaluates or modify hidden evaluation cases.


## MVP assembly rules

- Do not clone or vendor every repository in the brick matrix. Follow its P0/P1/P2 decisions and consume stable APIs or pinned packages behind adapters.
- vLLM plus AITER is the first AMD baseline. ATOM and SGLang are separate, measured alternatives; do not activate several serving engines in one replica.
- Treat multi-agents as an Alpha worktree/worker harness. Treat AgentSync claims as advisory overlap signals, not hard Git locks. The clean-checkout evaluator and single merge queue remain authoritative.
- Reuse the existing Studious Pancake src/intelligence snapshot, manifest, parser, SCC, history, coverage and context-pack owners. Do not create another repository graph, market graph, evidence journal, trading database or transaction/execution authority.
- Add Tree-sitter only behind the existing parser contract, one unsupported language at a time.
- The factory is a developer-side code-generation service. It must not receive production signing, sender, borrowing or funds-spending authority.
- A component may be proposed for dormant/archive only with task-class-matched evidence, minimum sample counts, dependency checks and rollback/resurrection metadata. Protected security, financial, evidence-integrity, testing and merge gates are never archive candidates.
- Compare teams against solo runs on matched tasks. A larger swarm is not assumed to be more correct or cheaper.
- Never count cached prompt, prefill or rejected speculative tokens as generated code output.

## Upstream integration and licences

Every dependency addition must record exact repository, commit/tag, licence, transitive/runtime role, model/GPU compatibility, test evidence and rollback. A repository existing on GitHub is not sufficient justification to include it.


## Mission contract validation

Before changing the master mission manifest or mission docs, run:

```bash
python3 scripts/mission/validate_mission.py
```

The same dependency-free validator is wired into `.github/workflows/mission-contract.yml`. It validates mission IDs, role/task ownership, wave references, safe launch defaults and the START_HERE local links. A passing lint validates static contracts only; it does not prove that the Cloud Mission API, workers, leases, UI, inference or GPU runtime is deployed.

For data ingestion and retrieval, read `docs/mission/CHUNKED_INGESTION_AND_MULTI_INDEX_RETRIEVAL_2026-12-04.md`. For active reservations and resumption, read `docs/mission/AGENT_RESERVATION_AND_WORKTREE_STATE_CONTRACT_2026-12-04.md`. The current authoritative claim state belongs in the runtime task ledger, not in Git branch names or static markdown.
