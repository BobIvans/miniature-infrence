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
