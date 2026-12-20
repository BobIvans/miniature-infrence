# Agent Shell Tooling Decision Matrix

**Review date:** 2026-11-29  
**State:** architecture guidance for Task 001; candidates are not all dependencies  
**Design target:** long-running, bounded parallel engineering work across many repositories and agent providers

## Executive decision

Build one application-specific control plane with replaceable adapters. Do not combine LangGraph, CrewAI, AutoGen, Temporal, a custom queue and multiple agent frameworks as competing orchestrators.

The shell owns the goal contract, task identity, budgets, capability grants, ChangeIntent, acceptance policy, integration authority and durable decision ledger. External systems may execute work or transport messages, but they do not get to override those authorities.

The repository is FROZEN / DISPATCH DISABLED. The future campaign is intended for four physical accelerators, but the exact topology, model, runtime and budget are TBD. The agent shell may manage many logical tasks over time; the inference-admission service must cap active requests to measured capacity after approval.

## Recommended boundaries and candidates

| Capability | Recommended boundary | Candidate / reuse | Adoption rule |
|---|---|---|---|
| Goal decomposition and task authority | Internal shell API and typed task graph | Existing repository task/DAG contracts | One authority only; deterministic validation before dispatch |
| Durable execution | One workflow/lease substrate | Transactional database + outbox + leases; evaluate Temporal | Choose one. No duplicate workflow engines or competing task ledgers |
| Worker execution | Provider-neutral runner adapter | Existing coding-agent CLIs and APIs | Isolated worktree/sandbox, per-task permissions, explicit budget |
| Repository isolation | Git-native task worktrees and one integration writer | Git worktree / branch / patch artifact | Every worker gets immutable base SHA; actual diff checked against ChangeIntent |
| Tool access | Scoped tool adapter | MCP | Tool metadata is not authorization; side effects go through shell policy |
| Remote agent interoperability | Optional remote-agent adapter | A2A 1.0.x | Only for independent remote agents; canonical internal task graph remains local |
| Agent/model/tool traces | Observability only | OpenTelemetry GenAI agent/tool conventions | Correlate trace IDs to durable IDs; traces are not the decision ledger |
| Evaluation | Separate evaluator service/role | Hermetic replay, hidden holdouts, mutation tests | Implementer cannot own or bypass evaluator holdouts |
| Artifacts | Content-addressed artifact references | Git objects and immutable artifact store | Ledger stores hashes/metadata; large blobs are stored externally |
| Inference serving | Separate inference scheduler/API | One owner-selected engine adapter for the approved four-accelerator profile | One engine/replica per benchmark; bounded decode admission |

## 1. Durable execution: database/outbox versus Temporal

Temporal documents durable workflow execution using persisted event history, replay and retry/reassignment after worker failures. This is relevant to long-running work that must resume after process crashes, network outages or worker replacement.

Reference: https://docs.temporal.io/durable-execution

Do not adopt Temporal merely because a campaign has many agents. Task 001 must create an ADR and compare:

**Option A — transactional database + outbox + lease scheduler**
- One authoritative task and decision schema.
- Atomic claims/leases with fencing generations.
- Transactional outbox/inbox.
- Explicit idempotent worker handlers and retry policies.
- Lower initial infrastructure footprint; more recovery semantics must be implemented and proven by the project.

**Option B — Temporal as the sole durable workflow execution substrate**
- Durable workflow histories, replay, signals and activity retries.
- Worker queues and long-running orchestration are provided by the execution platform.
- Must define whether Temporal is the sole workflow state authority or only a transport/execution layer. Avoid duplicating the same task state and lease lifecycle in a second database.
- Adds service operations, deployment, upgrades and cost; these must be measured.

**Decision gate:** implement a representative failure/recovery benchmark in both designs or make an evidence-based choice from a small spike. Measure duplicate execution, stale commit prevention, resume time, event recovery, operator burden, throughput, migration complexity and total cost. Adopt at most one. Do not run Temporal and a custom scheduler as co-equal authorities.

## 2. MCP: tool protocol, not the agent scheduler

MCP exposes tools and resources through a standard protocol. The 2026-07-28 specification includes protocol versioning, HTTP authorization and server tool capabilities. It explicitly treats tools as model-invoked capabilities and calls for host-side consent, access control and clear tool invocation handling.

References:
- https://modelcontextprotocol.io/specification/2026-07-28
- https://modelcontextprotocol.io/specification/2026-07-28/server/tools
- https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization

Adoption rules:
- expose only allow-listed tools for the worker's current task and data classification;
- bind every tool call to goal/task/agent/attempt/intent IDs;
- enforce authorization at the actual tool service, not by trusting prompt text or tool descriptions;
- redact secrets and restrict network egress;
- use human approval for sensitive side effects;
- preserve idempotency keys and receipts for side-effecting calls;
- treat tool results as untrusted data and never as policy instructions.

MCP does not replace task ownership, scheduling, budgeting, durable state or evaluation.

## 3. A2A: remote-agent interoperability only

A2A 1.0 defines agent discovery/capability cards, task lifecycle, messages, artifacts, streaming and authenticated interactions. It is suitable when the shell later needs to delegate to an independent remote agent system across a vendor or framework boundary.

References:
- https://a2a-protocol.org/v1.0.1/
- https://github.com/a2aproject/A2A

Adoption rules:
- optional Task 070 adapter, not Task 001's mandatory runtime;
- pin and negotiate the major/minor protocol version; never silently fall back;
- authenticate the remote agent and bind its declared capability to an explicit grant;
- map remote tasks and artifacts to local task IDs, hashes and evaluation receipts;
- make duplicate delivery idempotent;
- do not treat streaming status messages as the durable record; persist critical status and artifacts locally;
- remote agents receive scoped tasks, never root-goal authority, unrestricted repository access or budget-escalation powers.

A2A does not replace the canonical local task DAG or evidence ledger.

## 4. OpenTelemetry: causal observability, not truth

OpenTelemetry's GenAI conventions define spans for agent invocations, workflows and tool execution. The current agent conventions are marked Development, so pin the exact conventions revision and avoid hard-coding unstable attributes into durable business schemas.

References:
- https://github.com/open-telemetry/semantic-conventions-genai
- https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-agent-spans.md
- https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/execute-tool.md

Minimum trace attributes should link run, goal, task, parent task, worker, attempt, lease generation, ChangeIntent version, model/provider, tool call, base/head SHA and artifact hash. Keep attributes low-cardinality where required. Do not store secrets or raw sensitive prompts by default.

The append-only decision ledger remains authoritative. Traces can be sampled, delayed or unavailable.

## 5. Agent execution frameworks: adapters, not authorities

A worker adapter may run an existing coding-agent CLI, SDK or framework. A framework may provide a model/tool loop, but it must not independently own:
- task identity or task leases;
- root budgets or capability grants;
- repository write claims;
- acceptance/evaluation policy;
- integration/merge authority;
- the authoritative event/decision ledger.

Run any candidate framework in a bounded bake-off against the direct worker adapter. Compare task success, patch quality, tool correctness, recovery, cost, latency, context use and auditability. Do not add two frameworks to the production path just to increase agent count.

## 6. Required capacity controls for long campaigns

The shell must distinguish:
- logical tasks/sessions;
- active worker processes;
- active agent model calls;
- inference requests queued;
- GPU active decode streams;
- tool/CI waits;
- evaluation and integration queues.

Implement bounded fan-out/depth, leases/fencing, idempotency, fairness/aging, circuit breakers, backpressure, hierarchical quotas, retry budgets and an independent halt. Use a provider capability registry and empirical quality/cost routing. Reserve capacity for tests, evaluation, integration and recovery.

Start with deterministic simulations of 1,000 logical tasks and configurable mock worker pools. Scale real workers only after measured capacity and owner-authorized budgets. A simulation of 1,000 tasks is not evidence that 1,000 live agents were operated.

## 7. What not to build now

- second agent orchestrator or competing task database;
- Kafka/Redis/Kubernetes/Temporal cluster without a measured requirement;
- multi-agent shared writable checkout;
- duplicate repository code graph;
- unbounded recursive subagent spawning;
- cross-GPU inference scheduling or multi-GPU collective management;
- multiple inference engines sharing one benchmark deployment;
- an A2A network of agents before identity, revocation and budget gates exist.

## Task 001 implementation sequence

1. Inspect current contracts and reuse the canonical RepoIntel/Studious Pancake graph.
2. Build GoalContract, typed task graph, durable state/lease model and deterministic validator.
3. Build the mock-worker vertical slice with worktree isolation and ChangeIntent.
4. Add independent evaluation, artifact provenance and hierarchical budgets.
5. Add backpressure and the separate inference-admission interface.
6. Add OpenTelemetry correlation, replay and out-of-band halt.
7. Simulate 1,000 logical tasks under failure/saturation conditions.
8. Complete the durable-execution ADR; activate only one execution substrate.
9. Add MCP/A2A adapters only as optional later work packages.

The objective is a reliable control plane with evidence, not the largest dependency stack.
