> **Current campaign scope (2026-11-29):** The protocol remains a reusable, provider-neutral design, but the active implementation sequence is [Task 001 — Universal Agent Shell](../roadmap/TASK_001_AGENT_SHELL_AND_MI300X_FACTORY_LEAD.md), followed by [Task 002 — Single-MI300X Inference Factory](../roadmap/TASK_002_MI300X_SINGLE_GPU_CREDIT_INFERENCE_FACTORY.md). Multi-node and multi-SKU language below describes future portability only; it does not authorize or queue MI355X, multi-GPU or remote-memory work under the current $100 MI300X credit campaign. See [active scope](../roadmap/ACTIVE_SCOPE_MI300X_CREDIT_100.md).

# Multi-Agent Workspace and Control-Plane Protocol

## 1. Design goal

Make parallel agents behave like a coordinated engineering organization rather than a crowd of independent chat sessions. The control plane must know:
- which task each agent owns;
- which tasks are blocked by dependencies;
- which files/interfaces are exclusively owned;
- what evidence each agent produced;
- whether a result passed independent evaluation;
- how to retry or recover after agent/provider failure.

The same protocol must work locally, on AMD Developer Cloud and across multiple rented nodes.

## 2. Logical architecture

**User objective → Coordinator → Task DAG / durable ledger → Capability router → Isolated workers**

Workers use:
- a repository snapshot and symbol/dependency index;
- an immutable task packet and scoped context;
- their own branch/worktree and test environment;
- shared tool adapters and artifact store;
- a typed event channel for task-state updates;
- a separate evaluation and integration path.

Suggested candidate components (keep behind interfaces until tested):
- **Durable ledger:** PostgreSQL or SQLite for a single-node prototype.
- **Event bus:** NATS/JetStream or Redis Streams for dispatch, lease renewal and status events.
- **Hot ephemeral state:** Redis only if measured need justifies it.
- **Artifact store:** filesystem initially; S3-compatible object store for multi-node scale.
- **Telemetry:** OpenTelemetry-compatible traces/metrics, Prometheus and Grafana adapters.
- **Repository intelligence:** deterministic parser/indexer, symbol graph, imports/callers, change-impact and test-impact graph.

A single-node MVP should prefer fewer moving parts. Do not install every candidate at once.

## 3. Task graph and scheduler

Represent work as a DAG. A task may start only when all required parent tasks have produced accepted artifacts.

Scheduler responsibilities:
- route tasks by capability, model, tools, context needs and hardware locality;
- apply priority, deadline, estimated cost and token budget;
- limit active decode pressure and reserve capacity for evaluation;
- use lease/heartbeat ownership with expiry and recovery;
- deduplicate identical work before dispatch;
- detect file overlap and serialize edits to canonical owners;
- cancel descendants when a parent is rejected or superseded;
- preserve completed artifacts so workers do not repeat expensive exploration.

Task lifecycle:

**PROPOSED → RESEARCHED → READY → CLAIMED → IMPLEMENTING → REVIEW → EVALUATING → ACCEPTED / REJECTED / BLOCKED**

Use explicit retry reasons (transient infrastructure, test failure, design rejection, dependency missing). Do not retry deterministic failures indefinitely.

## 4. Typed task packet

Every dispatched task should contain a small structured packet. Example:

~~~json
{
  "task_id": "INF-MEM-004",
  "parent_objective": "reduce cost per verified output token",
  "role": "memory-cache",
  "owner": "worker-id",
  "base_sha": "immutable-git-sha",
  "branch": "work/inf-mem-004",
  "dependencies": ["INF-ARCH-001", "INF-BENCH-002"],
  "scope": ["docs/strategy/memory-policy.md"],
  "exclusive_owners": ["memory-policy"],
  "hypothesis": "shared prefix reuse lowers repeated prefill cost",
  "acceptance": ["offline tests", "cache correctness", "matched replay"],
  "budget": {"max_runtime_minutes": 45, "max_cost_usd": 5},
  "artifacts_in": [],
  "artifact_out": [],
  "status": "CLAIMED"
}
~~~

The task packet should reference artifacts by immutable ID/hash rather than embed full files or huge logs in every agent prompt.

## 5. Agent roles and handoffs

| Role | Owns | Handoff |
|---|---|---|
| Coordinator / architect | interfaces, DAG, ownership and integration plan | frozen contracts and assignments |
| Research | official docs, papers, repos, compatibility and license | source dossier with exact version, commit, evidence and open questions |
| Runtime | serving engine and API adapter | pinned runbook and service health evidence |
| Kernel | AITER/CK/Triton/FlyDSL/TileLang candidates | correctness, microbench and end-to-end result |
| Model/precision | quantization and speculative decode | quality and acceptance receipts |
| Memory/cache | KV placement, tiering, shared cache | hit rate, capacity and transfer-latency measurements |
| Scheduler/distributed | batching, parallelism and routing | load-test and utilization report |
| Agent systems/repo intelligence | task graph, tools, state and repository graph | replayable task and artifact contracts |
| Evaluation | benchmark, hidden tests and independent review | signed-off scorecard; cannot change candidate code |
| Security/reliability | isolation, permissions, failure recovery | threat and resilience report |
| Economics | provider SKU, TCO and cost per accepted task | spend and cost model |
| Integration | cross-worker conflict resolution and release | merged test evidence and final receipt |

## 6. Fast inter-agent data connection

Do not make every agent continuously transmit full context to every other agent. That creates network load, duplicated tokens and synchronization noise.

Use a hub-and-spoke pattern:
- coordinator emits task events;
- workers subscribe only to tasks and dependencies they own;
- workers publish typed status and artifact references;
- evaluator reads immutable candidate artifacts independently;
- integration worker consumes only accepted outputs.

Within one host, local IPC/shared memory can carry hot event traffic. Across nodes, use a measured low-latency network and explicit transport (for example RDMA/NIXL/MoRI where supported). Keep bulk data in the artifact/cache plane and send references over the event bus.

Do not call an Internet-connected Web3 GPU a "shared-memory bus". Remote HBM or DRAM is accessed through network/storage protocols and incurs transfer latency. Only use cross-node KV reuse when the serving engine, transport, topology and cache identity have been proven together.

## 7. Helping and verification loop

For every non-trivial implementation:
1. owner reproduces the problem and records baseline;
2. owner implements the narrow change in its isolated worktree;
3. owner runs focused tests and publishes a patch plus evidence;
4. independent reviewer checks design, edge cases and scope;
5. Evaluation Agent runs the prescribed benchmark and hidden tests;
6. owner fixes failures; evaluator repeats the same tests;
7. integration checks cross-branch compatibility and full CI;
8. human approves merge.

A helper agent may analyze, critique, generate a test, or reproduce a bug, but must not silently take over another task's files.

## 8. Context and memory policy

Keep distinct stores for:
- **working context:** current prompt and active decode KV;
- **semantic memory:** indexed repository facts, docs, strategies and tools;
- **episodic memory:** prior task results, decisions and failures;
- **procedural memory:** verified recipes, commands and workflows;
- **artifact store:** exact source, patch, logs and benchmark data.

Retrieve exact code ranges and relevant graph neighbors. Use summaries with source pointers, not ungrounded summaries. Give long-context capacity only to tasks whose evaluation shows it improves correctness.

## 9. Security, reliability and budget

- Least privilege by role; read-only by default for research and evaluation.
- Worker containers isolated from host secrets and unrelated workloads.
- Tool allowlists, egress controls, artifact scanning and secret redaction.
- Per-task and per-run budget ceilings; coordinator must stop dispatch when exhausted.
- Heartbeats, bounded retries, idempotent handlers and explicit cancellation.
- Immutable artifacts and audit trail for task, model, source and code SHAs.
- No production promotion merely because a worker reports success.


## 10. Goal hierarchy and bounded delegation

Keep the goal graph separate from the task DAG. A goal records the desired outcome, baseline, success threshold, constraints, allowed capabilities, total budget, expiry and stop conditions. The task DAG is the validated execution plan beneath that goal.

The coordinator may propose bounded child coordinators for large epics. A deterministic scheduler validates the proposed decomposition and enforces global maximum depth, fan-out, active workers, retries, runtime and aggregate budget. Child coordinators cannot raise inherited limits or grant new permissions. Cycles, duplicate goals, missing acceptance criteria and over-budget plans are rejected before dispatch.

Workers are selected from a versioned capability registry using measured task quality, tool support, model compatibility, latency, cost and current capacity. The planner proposes team composition; the scheduler admits the smallest sufficient team. A worker cannot spawn peers or provision infrastructure directly.

## 11. ChangeIntent and deterministic admission

Before any repository mutation, the worker must submit a versioned ChangeIntent bound to the exact base SHA. It includes goal/task IDs, owner, paths and symbols in scope, dependency versions, permitted operation classes, capabilities, required tests, budget and expiry.

The admission service must return an explicit parallel, serialized, denied or replan decision. Stale base state, unknown ownership, missing structural evidence or ambiguous overlap fail closed. Any scope expansion requires a new intent version and fresh admission. The integration queue checks the actual staged diff against the admitted scope and dependency assumptions before accepting a patch.

The first implementation should use isolated worktrees and one serialized integration writer. Do not claim file claims are atomic merely because a coordination dashboard displays them. Advisory overlap detection is useful for awareness, but it does not replace an authoritative admission mechanism, OS-level isolation and final diff verification.

## 12. Commitment ledger and evidence precedence

Use append-only records for:
- goal creation, revision, completion and cancellation;
- task plans and approved decomposition;
- ChangeIntent admission, denial, amendment and expiry;
- ownership transfers, approvals and dependency invalidation;
- evidence, evaluator verdicts, promotions and rollbacks.

Each decision binds its actor, timestamp, base SHA, inputs, rule/policy version and evidence hashes. Corrections supersede prior records; they do not erase them.

Resolve conflicting facts using explicit provenance classes and freshness policy. Human-approved policy and decisions outrank independently reproduced tests/measurements, which outrank source-verified claims, which outrank agent assertions. Same-tier contradictions remain unresolved and block dependent high-impact actions until adjudicated. Do not use last-writer-wins for safety, financial or architecture-critical facts.

## 13. Protected memory and compaction

Safety constraints, permissions, approved intents, action limits and human approvals must be stored outside the model's compactable context. Every tool adapter checks the current policy and intent version before performing a side effect. Context summaries may compress task history but may not grant permissions or supersede the protected policy record.

A compacted summary must preserve exact source/artifact references, hashes, task state, unresolved questions and dependency versions. If a constraint is absent, stale or ambiguous after compaction, the worker is read-only until the control plane restores the authoritative state.

## 14. Budget and admission control

Apply hierarchical limits at root-goal, epic, task, agent, model-call and tool-call levels. Reserve budget for independent evaluation, integration and recovery. The scheduler records input, cached-input, output, reasoning and code-output tokens separately, along with runtime, queue time, GPU time and cost.

Budget transfers must be explicit, bounded and recorded. Reallocation is based on measured priority and marginal accepted-task yield; a model's self-reported confidence is not enough to unlock additional spend. Hard stops are enforced by the scheduler and runtime wrappers, not by prompt instructions.

## 15. Independent halt and sensitive-action gate

The halt supervisor must run outside the worker runtime and outside recursive coordinator processes. It can stop new dispatch, revoke worker/tool credentials, block network egress and terminate isolated workers without agent cooperation. Workers cannot edit the supervisor, modify its policy or restart disabled capabilities.

High-impact actions require approval before execution at the service that performs the action. Human approval cannot be represented only as text in a prompt. The current Studious Pancake integration remains read-only for research and simulation and must not expose signing, sending, borrowing, deployment, withdrawal, spending or live-trading authority to the swarm.

## 16. Causal tracing and replay

Emit correlated spans/events for coordinator decisions, model calls, retrieval, tool execution, worker handoffs, reviews, evaluation and integration. Propagate run, goal, task, parent-task, agent, intent-version, model, tool-call, base/head SHA and artifact-hash identifiers.

Keep the durable task/decision ledger as the source of truth; traces are observability data and may be sampled or unavailable. Redact secrets and avoid raw prompt/tool payload capture by default. A replay fixture must pin tool responses, clocks, random inputs, repository state and model metadata. Replaying a recorded model response is deterministic; re-calling a stochastic model is not assumed to be.

## 17. Harness and skill promotion

Capture both successful and failed trajectories with explicit outcome labels and provenance. A proposed skill must have a narrow applicability contract, versioned instructions, typed inputs/outputs, tests, maintainer and rollback. Promotion requires repeated evidence and independent evaluation, not one successful run.

Changes to prompts, role definitions, tools, routing, memory or scheduler policies are candidate harness releases. Test them in isolated environments against a pinned baseline and evaluator-owned holdouts. The candidate must pass regression, safety, correctness and cost gates. A failed candidate is quarantined with its evidence; the active harness remains unchanged.

## 18. Component lifecycle

Use explicit lifecycle states such as CANDIDATE, EXPERIMENTAL, ACTIVE, QUARANTINED, DORMANT and ARCHIVED. Promotion and demotion require measurable evidence, owner approval and a reversible versioned manifest.

Optional model, cache, retrieval, orchestration and memory components may be made dormant or archived when they fail their cost/quality gates. Never automatically archive or bypass policy enforcement, security controls, evaluator-owned tests, evidence provenance, financial safety gates, halt control or canonical repository/market data owners.
