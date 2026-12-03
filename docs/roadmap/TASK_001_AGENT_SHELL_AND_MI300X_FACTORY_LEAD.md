# TASK 001 — Build the Universal Agent Shell and MI300X Credit-Aware Factory Control Plane

**Role:** Principal Agent-Systems Architect / Lead Integrator  
**Priority:** P0 — first implementation task  
**Execution mode:** local-first; no GPU/cloud provisioning and no paid inference  
**Repository prerequisite (updated 2026-11-29):** PRs #1, #2, #3, #5 and #6 are integrated into `main`; PR #4 was closed without merge and remains historical material. Re-fetch the current `main` SHA, `AGENTS.md`, open PRs and CI state at task start. The agent may perform the read-only audit immediately. It must not create an implementation branch or write runtime code until the maintainer explicitly authorizes the implementation branch from the exact audited SHA.

**Current resource envelope:** one AMD Instinct MI300X, 192 GB HBM, AMD Developer Cloud $100 credit  
**Primary inference target:** `thinkingmachines/Inkling-2-Mini`; 30M committed output tokens/hour on one MI300X is an unqualified research target, not a forecast  
**Primary runtime candidate for the next task:** Seekr FP8 + ROCm vLLM (pin `391877c0f3`, HF `seekr-org/Inkling-2-Mini-FP8-ROCm`) + model-specific gfx942 qualification; locally UNQUALIFIED until reproduced. Challengers (Radiance IQ4R-V4+DFlash2, SGLang) and the llama.cpp/ROCmFPX fallback follow sequentially; MI300X support is not yet established for any engine  
**Repository:** BobIvans/miniature-infrence

## 0. Mission

Build the first reliable version of a **provider-neutral, resource-aware agent shell** capable of coordinating long-running, large-scale parallel engineering campaigns while keeping one authoritative control plane, one durable task/decision ledger, one integration authority and one independent evaluator.

The shell must be reusable for different goals and repositories—not hard-coded to DeepSeek or DeFi. Its first deployment plan is the MI300X $100-credit inference factory, but the control plane must also orchestrate future research, implementation, testing, repo-intelligence, benchmarking and optimization campaigns.

The factory optimizes for:

1. verified goal progress and accepted deliverables per dollar;
2. independently verified useful work per agent-hour and GPU-second;
3. quality-adjusted committed output throughput;
4. reliable parallelism without duplicate work, conflicting writes, uncontrolled agent spawning or resource exhaustion;
5. resumability over long campaigns, including worker crashes, provider outages, context compaction and interrupted runs.

**Do not optimize for the number of agents spawned.** Optimize for marginal accepted work per unit of cost and time.

A thousand logical tasks or many thousands of agent-hours may be scheduled over time. That does **not** mean one MI300X can decode for a thousand agents simultaneously. The agent scheduler and inference admission scheduler are separate resource domains. Logical sessions may wait on tools, CI, review, external APIs or other workers; only a measured, bounded number of LLM requests may be active on the single GPU.

## 1. Scope boundaries and current hardware truth

### Active now

- One physical AMD MI300X (gfx942) only.
- AMD Developer Cloud credit only; no MI355X spend.
- One active local/remote coding repository and the existing Studious Pancake repository-intelligence source.
- One canonical task/control authority and one canonical task ledger.
- One serialized integration authority.
- One independent evaluator with protected holdout tests.
- One inference admission scheduler for the single MI300X serving lane.
- Provider-neutral worker/model adapters, but no mandatory external provider spend.
- Local fixtures, mocked workers and deterministic simulations before any GPU work.

### Model boundary and active inference target

The active model is **Thinking Machines `thinkingmachines/Inkling-2-Mini`**, not DeepSeek V4.1-Flash-1017. The published SGLang cookbook describes approximately 26B total parameters, 5.4B effective active parameters per token, 128 routed experts (top-8), a three-pass loop core (48 layer applications per token), an approximately 18 GB mixed-precision checkpoint, and a 1M-token maximum context. Its expert weights are described as NVFP4 in layers 0–19 and MXFP8 in layers 20–23. Re-fetch the exact model card, processor/tokenizer, model revision and weight hashes at implementation time.

The requested performance target is **30,000,000 committed output tokens/hour**, equivalent to **8,333.33 committed output tokens/second sustained**. It is UNQUALIFIED. Count only target-model output tokens committed to the final response; report code-output and reasoning-output subsets separately. Do not count input, cached-input, prefill, rejected speculative drafts or tool payload bytes. The target is not a Definition-of-Done promise for Task 001.

### Runtime support truth — fail closed

Seekr FP8 + ROCm vLLM is the primary baseline candidate (pin ROCm vLLM commit `391877c0f3`; HF `seekr-org/Inkling-2-Mini-FP8-ROCm`; the published single-card reference ≈1,190.9 decode tok/s is external evidence, not a local claim), but **Inkling-2-Mini on one MI300X/gfx942 is not yet an officially qualified profile for any engine**. Radiance IQ4R-V4+DFlash2 is the challenger; its artifact identity is unverified upstream. SGLang remains a challenger: the current official SGLang Mini cookbook lists AMD MI350X/MI355X (gfx950), not MI300X/gfx942, and says other ROCm GPUs refuse at launch. SGLang PR #52751 is an open Mini-on-MI35x/gfx950 change; it is not MI300X evidence. PR #53100 adds gfx942 support for **Inkling-2-Small**, not Mini. Do not conflate the two checkpoints or claim Mini support from the Small PR.

The upstream references below are leads for read-only audit and later qualification, not permission to cherry-pick or assume measured gains transfer:
- SGLang #51926: merged model architecture support for Inkling-2-Mini.
- SGLang #52751: open Mini AMD support for MI350X/MI355X (gfx950), not gfx942.
- SGLang #53100: open gfx942 launch compatibility for Inkling-2-Small, not Mini.
- SGLang #52790 and #52789: gfx942 MoE optimization candidates whose reported shapes/workloads must be compared with Mini's 128-expert geometry before reuse.
- SGLang #53875: router NaN/top-k correctness candidate; test the exact Mini code path.
- SGLang #51746: dense block-FP8 CK bpreshuffle work measured on Qwen3.5 multi-GPU, not Mini.
- AITER #5583: merged gfx942 MXFP4 A16W4 support; Mini's native NVFP4/MXFP8 formats are not interchangeable with MXFP4.
- llama.cpp commit `396ed2ccea7dc5e02adde8f154261b9f6d1047f0` (#32855): upstream Inkling-2-Mini `mix()` prefill optimization, claimed by its commit message at 14–18% on MI300X; remeasure on the exact build and workload.
- llama.cpp #32790: merged correction for NVFP4 scale decoding on CDNA3/gfx942; any llama.cpp candidate must pin a revision containing the fix and pass backend numerical tests.

A separate serving-engine comparison must be sequential, one engine per run. Do not launch competing Seekr-vLLM/Radiance/SGLang/vLLM/ATOM/llama.cpp servers on the one card. Challenger and fallback lanes (Radiance IQ4R-V4+DFlash2, SGLang, ATOM/LMCache, llama.cpp/ROCmFPX) are evaluated only after the primary Seekr-FP8-vLLM lane is attempted and blocked, or when a benchmarked reason exists; results must keep exact engine, fork, checkpoint, quantization and physical GPU identity.

### Serving and optimization boundaries

- One physical MI300X/gfx942 only; no TP4/TP8, MI350X/MI355X, multi-node or per-GPU-normalized result may be represented as one-card evidence.
- Task 001 must build a provider-neutral inference-admission contract only. It must not build the SGLang runtime, port upstream kernels, download Inkling weights or launch a GPU.
- The inference contract must be able to carry context length, estimated prefill tokens, output-token budget, priority/deadline, session identity, cache-affinity key, cancellation, model/runtime profile and per-request budget.
- SGLang Radix/Unified Radix Cache and DSpark are candidates for Task 002. The SGLang DSpark CLI syntax is `--speculative-algorithm DSPARK`; do not copy vLLM's JSON `--speculative-config` argument into SGLang. The exact draft-token flag/default must come from the pinned SGLang recipe.
- Begin with co-located prefill/decode and fair chunked prefill. Process-level prefill/decode splitting on one physical GPU is an optional experiment only if memory, transfer and end-to-end measurements justify it.
- Treat 8K–32K as an initial short-context workload bucket and 128K+ as a heavy-context bucket to test, not hard-coded policy. The scheduler must learn the actual prefill saturation point, queue pressure and quality/cost curve.
- Prefer SGLang's native Radix cache first. Consider HiCache host-DRAM L2 only after measured HBM KV eviction/prefix recomputation. LMCache also has a distinct SGLang Unified Radix Cache integration (multi-process standalone-server mode only, SGLang #38652 + LMCache #4828); qualify it separately on ROCm/gfx942 before use. ATOM's LMCache plugin remains a separate vLLM lane. Mooncake/NVMe L3 is conditional and not part of the first implementation slice.
- The 300M aggregate coding-token allowance in the budget playbook is a resource budget, not an hourly inference target. The previous DeepSeek 500M/hour and 300M code-output/hour goals are superseded and are not active targets.

## 2. First-principles architecture: one authority, explicit boundaries

Do not introduce a second orchestrator, a second task/claim database, a second code graph, a second financial-data store or a competing integration queue.

The shell has distinct modules with explicit contracts:

1. **Goal/plan authority** — creates a versioned GoalContract and validates decomposition into a dependency graph.
2. **Agent task scheduler** — admits, prioritizes, leases, retries and cancels agent work.
3. **Worker runtime** — runs a selected worker inside an isolated execution environment.
4. **Repository mutation gate** — admits ChangeIntent before writes and verifies the actual diff after writes.
5. **Integration authority** — the only component allowed to move accepted changes into the integration branch.
6. **Independent evaluator** — scores outputs without being the implementation worker or inheriting its self-reported success.
7. **Inference admission scheduler** — controls requests to the model-serving API; it is not the agent task scheduler.
8. **Budget/resource governor** — enforces inherited limits at the service boundary, not by prompt instruction.
9. **Evidence/decision ledger** — append-only authority for decisions, transitions, approvals, hashes and evaluator verdicts.
10. **Observability plane** — traces and metrics correlated to ledger IDs; telemetry is not the source of truth.
11. **Out-of-band safety supervisor** — can halt dispatch, revoke grants and terminate workers without cooperation from agents.

The first vertical slice must work locally with mock workers before any real GPU model is connected.

## 3. GoalContract and bounded decomposition

Every root goal must have a versioned, machine-readable contract:

- goal ID, title, intent and non-goals;
- measurable success criteria and baseline;
- protected constraints and explicit unresolved assumptions;
- allowed repositories, paths, tools, providers and action classes;
- model/tool/provider policy;
- maximum wall time and expiry;
- aggregate and child budgets for input tokens, cached-input tokens, output tokens, model cost, tool calls, worker runtime, CI minutes, GPU-seconds and cloud dollars;
- maximum active workers, maximum queued children, maximum decomposition depth and maximum fan-out;
- minimum evaluator/integration reserve;
- stop conditions, escalation conditions and owner approval requirements.

A child task can use less than or equal to its inherited limits; it cannot raise them. A plan that exceeds a budget, contains a cycle, lacks an acceptance test, duplicates an existing task or has unresolved write ownership is rejected before dispatch.

Support a typed task graph, not an unbounded recursive chat tree. Required task classes include research/read-only, implementation, test, review, evaluation, integration and operational work. Each node has typed inputs/outputs, dependencies, owner role, path/symbol scope, capabilities, acceptance criteria, risk class, budget, retry policy and artifact contract.

Use deterministic graph validation. Allow loops only when explicitly represented as bounded workflow iterations with a maximum iteration count, exit predicate and budget.

## 4. Durable task state, leasing and crash recovery

Implement one durable source of truth for task state and decisions.

Required properties:

- Transactional task claims; no two workers may own the same active lease.
- Lease expiry, heartbeat and recovery after worker or host crash.
- Monotonically increasing fencing token / lease generation; a stale worker cannot publish an accepted result after its lease expires or ownership changes.
- Idempotency keys for task creation, tool side effects, result publication and retryable operations.
- At-least-once dispatch with idempotent handlers. Do not claim exactly-once execution.
- Explicit retryable vs non-retryable errors, exponential backoff with jitter, maximum attempts and dead-letter/quarantine states.
- Transactional outbox/inbox or an equivalent reliable event-publishing mechanism; no state change may commit while its dispatch event is silently lost.
- Append-only transition/evidence records plus rebuildable state projections.
- Durable checkpoints for long tasks and clear resume semantics after worker restart.
- Human cancellation, goal supersession and policy revocation propagate to active child tasks.

Suggested task lifecycle:

PROPOSED → VALIDATED → READY → LEASED → RUNNING → WAITING_TOOL / WAITING_CI / WAITING_REVIEW → EVALUATING → ACCEPTED

Terminal or exception states include REJECTED, BLOCKED, CANCELLED, EXPIRED, FAILED_RETRYABLE, FAILED_FINAL and QUARANTINED.

A negative evaluation result is a task result, not automatically a retryable infrastructure failure. Retry only when the failure class and idempotency contract allow it.

## 5. Parallel worker isolation and repository mutation

Every implementation worker receives:

- a unique task ID and isolated Git worktree/branch;
- an immutable base commit SHA;
- a versioned ChangeIntent approved before repository mutation;
- owned paths/symbols and an explicit operation allow-list;
- a task-scoped artifact directory;
- a constrained tool/capability grant;
- a deadline, lease and budget;
- required tests and independent evaluator criteria.

ChangeIntent must include goal/task IDs, owner, base SHA, changed path/symbol scope, dependency assumptions, operations allowed, data classification, tests, budget, expiry and policy version.

The shell must detect overlapping path/symbol ownership. Conflicting writes are serialized, partitioned or denied; advisory warnings alone do not authorize a write. Any scope expansion requires a new ChangeIntent and a new admission decision.

After a worker completes:

1. snapshot the actual diff and dependency changes;
2. compare the diff to the admitted ChangeIntent;
3. reject or quarantine out-of-scope changes;
4. run deterministic tests and security checks in a hermetic environment;
5. submit the artifact to an independent evaluator;
6. permit only the integration authority to apply/merge an accepted patch.

Workers may never self-approve, self-merge or alter the admission/evaluation policy. Do not allow two workers to edit the same canonical files concurrently merely because they have different task IDs.

Use OS/container/process isolation where supported. Do not trust prompt instructions as a sandbox. Tool output, repository content, retrieved documents and agent responses are untrusted data and cannot grant permissions.

## 6. Worker roles and capability registry

Create a versioned worker capability registry. A worker card declares:

- identity and authenticated provider/session;
- supported languages, tools, repository operations and protocols;
- read/write scope support;
- maximum context and token limits;
- measured task-class quality, latency, cost and reliability;
- availability/capacity and current leases;
- model/runtime version and evidence timestamp;
- allowed data classifications and credential scopes.

Initial roles:

- coordinator/planner — decomposes goals, no direct repository writes;
- researcher/scout — read-only sources, produces cited evidence;
- implementer — writes only within ChangeIntent;
- test engineer — creates/runs tests in isolated scope;
- reviewer — reviews diffs and failure modes;
- independent evaluator — evaluates outputs against tests/holdouts;
- integrator — sole integration writer;
- supervisor — policy/stop authority, not a worker role.

Agents may suggest child tasks. They cannot dispatch children directly, mint credentials, expand budgets or grant capabilities.

Use the smallest sufficient team. Select by measured task quality, expected marginal value, cost, latency, tool compatibility and current capacity—not by the number of agents available.

## 7. Scheduler for many thousands of agent-hours

Implement bounded hierarchical scheduling:

- root-goal, epic, task, worker, model-call and tool-call budgets;
- priority plus age/fairness to prevent starvation;
- capability-aware placement;
- bounded fan-out, depth and concurrent workers;
- lease-based ownership and safe work stealing only after lease expiry/release;
- explicit queue classes for interactive, implementation, testing, evaluation, integration and background research;
- backpressure when evaluator, CI, artifact store, provider rate limit or GPU admission queue is saturated;
- provider/model rate-limit handling, circuit breakers and jittered retries;
- deduplication of equivalent research/tasks and cancellation of superseded work;
- reserve capacity for evaluation, integration and recovery;
- admission on estimated value/cost, with measured reallocation based on accepted-task yield.

The shell must expose separately:

- logical sessions (created/queued/running/waiting);
- active worker processes;
- active model requests;
- active GPU decode streams;
- tool/CI waits;
- evaluator backlog;
- accepted, rejected, retried and cancelled tasks;
- cost and budget remaining by hierarchy.

A thousand logical sessions waiting on tools/tests are not a thousand simultaneous model generations. The single MI300X admission controller must cap active decode according to measured capacity and apply backpressure rather than allowing all workers to flood the GPU.

## 8. Separate model/inference admission from agent scheduling

Create a provider-neutral model interface and one inference-admission boundary:

- agent scheduler decides **which task** may run;
- worker runtime decides **which model/tool capability** is needed;
- inference scheduler decides **when/how much GPU inference** is admitted;
- serving engine handles batching/KV/kernel execution;
- all responses are correlated to goal/task/agent/attempt/request IDs.

The inference admission API should support priority, deadline, context length, estimated prefill tokens, max input/output tokens, estimated cost, latency class, cancellation, queue state, stable session identity, cache-affinity hints and a versioned model/runtime profile. It must enforce global and per-goal budgets. Task 001 implements the generic contract and deterministic mock admission only; Task 002 owns SGLang/ROCm/DSpark behavior.

The control-plane contract must also accept typed runtime-integrity events (for example: output-degeneration, reasoning-loop, repeated-tool-cycle, malformed-tool-call, backend-quarantine and cache-integrity failure). It must be able to cancel the active generation, mark partial output as non-committed, persist the evidence/trace and stop unbounded retries. Task 001 implements only the generic event, cancellation, audit and policy hooks with mock workers; model/token/channel-specific detectors and backend quarantine logic belong to Task 002. A worker cannot override a runtime integrity failure by claiming success.

For the initial credit campaign, allow one active MI300X inference service at a time. Do not launch multiple competing replicas or engines on the same GPU. Non-GPU worker providers may be plugged in later behind an adapter, subject to owner-authorized credentials and spending limits.

## 9. Interoperability and external tools: standards without new authorities

Use protocols as adapters, not as the internal control plane:

- **MCP** may expose scoped tools/resources to workers. Tool schemas are capability descriptions, not authorization. Every side effect must pass the shell's policy and human-approval gate.
- **A2A** may be a later adapter for authenticated remote agents, task updates and artifacts. It does not replace the canonical local task graph or decision ledger. Pin protocol major/minor version and validate identity, authorization, idempotency and artifact integrity.
- **OpenTelemetry GenAI conventions** should be used for agent/workflow/tool spans where practical. Correlate trace IDs with durable goal/task/attempt/intent IDs. Telemetry may be sampled or unavailable; the durable ledger remains authoritative.
- **Temporal** is a candidate durable-execution substrate, not an automatic dependency. Produce a short ADR comparing a minimal transactional database/outbox/lease implementation with Temporal for recovery, replay, operations, cost and state ownership. Do not run Temporal and a home-grown competing workflow engine in parallel. Adopt at most one execution substrate and keep one authoritative task/decision state.

Do not add LangGraph, AutoGen, CrewAI or another framework as a second orchestration authority. A worker-runner adapter may wrap a framework after a measured bake-off, but task ownership, budgets, policy and integration remain in this shell.

## 10. Independent evaluation and evidence quality

Every implementation task requires an evaluator separate from the implementer.

Implement:

- deterministic unit/integration/contract tests;
- real repository task replay where safe;
- task-specific acceptance checks;
- hidden/sealed holdout tests owned by the evaluator;
- mutation/property-based testing for critical contracts;
- regression checks against a pinned baseline;
- provenance for model, prompt, tool, source commit, base/head SHA and environment;
- evaluator verdicts and artifact hashes persisted to the ledger.

A candidate is not "done" because the worker reports success, tests pass locally, a server starts or a benchmark looks fast. Acceptance requires the agreed task outcome and the required independent checks.

For inference-related tasks, enforce the benchmark contract: committed output tokens are separate from prompt/prefill/cache tokens and rejected draft tokens. Quality score and accepted task rate travel with every performance claim.

## 11. Observability, memory and context efficiency

Emit correlated traces/events for planning, dispatch, leasing, model calls, retrieval, tool execution, tests, review, evaluation, integration and rollback.

Minimum identifiers: run, goal, task, parent task, worker, attempt, lease generation, ChangeIntent version, model/provider, tool call, repository base/head SHA and artifact hashes.

Store large logs, patches, datasets and benchmark receipts as immutable content-addressed artifacts; store references/hashes and durable decision facts in the ledger. Do not put arbitrary multi-megabyte payloads into every event.

Implement context assembly by task:
- retrieve only relevant repository symbols, docs, prior accepted artifacts and unresolved decisions;
- preserve protected constraints, source hashes and owner-approved decisions outside model context;
- record what context was supplied and its provenance;
- compact only after coverage/faithfulness checks and preserve the original artifact;
- never let a summary authorize a tool or change a protected constraint.

Reuse the existing RepoIntel/Studious Pancake repository graph as the canonical code-intelligence source. Do not build a competing repository graph or duplicate canonical market/financial stores.

## 12. Initial implementation workstreams

Begin with read-only audit and architecture validation. Then use isolated worktrees for bounded parallel implementation:

**W1 — Control-plane contracts and persistence**
- GoalContract, typed task graph, state machine, schema/migrations, append-only ledger, transactional claims/outbox, lease/fencing semantics. Add a small TLA+/PlusCal or equivalent executable state model for leases, fencing, budget inheritance, serialized integration and halt/revocation.

**W2 — Worker and workspace runtime**
- capability registry, worker adapter API, isolated worktree lifecycle, sandbox boundary, artifact exchange, ChangeIntent admission and post-diff verification.

**W3 — Evaluation and quality**
- evaluator API, holdout ownership, test runner, mutation/property tests, artifact/result provenance and promotion/rollback contract. Capture successful and failed trajectories as evidence; define a versioned skill/reusable-primitive contract, but promote skills only after repeated independent evaluation.

**W4 — Resource/economics and inference boundary**
- hierarchical quotas, provider adapters, inference admission API, MI300X GPU queue/backpressure, cost/latency/quality counters.

**W5 — Observability and recovery**
- OpenTelemetry spans/metrics, ledger correlation, event replay, crash recovery, idempotency and operational dashboard/CLI.

**Integration owner**
- freezes contracts, assigns disjoint file scopes, reviews each ChangeIntent, integrates accepted work serially, maintains migration compatibility and runs the full evaluator.

Do not begin with five agents editing shared core files. First agree and version the contracts. Use parallelism only where work ownership is disjoint.

## 13. Required deliverables

1. Architecture decision record for the control-plane and durable execution choice.
2. Versioned GoalContract, Task, ChangeIntent, WorkerCapability, BudgetEnvelope, Lease and EvaluationReceipt schemas.
3. State machine and dependency-graph validator with negative tests.
4. Durable task ledger, atomic lease/heartbeat/fencing and transactional event dispatch.
5. Worker adapter and capability registry interfaces.
6. Isolated worktree/artifact lifecycle and integration-writer gate.
7. Hierarchical budget/resource governor with hard enforcement at tool/model/GPU boundaries.
8. Inference admission API separated from agent task scheduling.
9. Independent evaluator interface, protected holdout contract and local replay runner.
10. OpenTelemetry-compatible trace context and append-only evidence/event ledger.
11. Out-of-band halt/revocation interface and authorization policy tests.
12. CLI or minimal API to create goals, validate plans, dispatch/suspend/cancel tasks, inspect budgets/leases and retrieve artifacts.
13. Mock-worker load/fault harness and reproducible local test suite.
14. Updated active work-package backlog with explicit dependencies and archive references.
15. Operator runbook: start, resume, inspect, pause, revoke, recover, evaluate and roll back.
16. Model-check or equivalent state-machine evidence for lease/fencing, budget inheritance, integration serialization and halt/revocation invariants.
17. Versioned experience/skill and offline harness-evolution extension contracts; do not activate self-modifying prompts, policies or worker routing in the initial shell.

## 14. Scale and fault-injection acceptance

Do not claim production scale based on a static diagram. Test the actual implementation in a local deterministic simulation:

- 1,000 logical tasks/sessions and bounded worker pools;
- configurable 1, 10, 50 and 100 mock workers;
- burst submission, cancellation and goal supersession;
- worker crash before/after claim, during write, after artifact upload and before result commit;
- expired lease and stale fencing token attempting to publish;
- duplicate messages, delayed events, provider timeouts and rate limits;
- evaluator and CI saturation;
- overlapping path claims and out-of-scope diffs;
- depleted task/token/tool/GPU budgets;
- process restart and ledger recovery;
- out-of-band halt while workers are active.

Acceptance:
- no duplicate active lease for one task;
- stale workers cannot commit results;
- no lost committed state/event handoff;
- idempotent retries do not duplicate side effects;
- child workers cannot exceed inherited budgets/permissions;
- integration remains serialized;
- evaluator backlog causes backpressure;
- the shell recovers and reconstructs state from durable records;
- all test results have machine-readable receipts;
- formal/model-based checks cover the critical concurrency and authorization state transitions, or the exact unavailable-tool blocker and an equivalent executable property-test plan is recorded.

This is a simulation of scale and control correctness, not a claim that 1,000 paid AI agents have been run. A subsequent soak test must use explicit worker/provider/GPU budgets and progressively increase concurrency.

## 15. Safety and change control

- No PR merges, no deployment, no cloud instance, no GPU spend, no model download and no public serving endpoint in Task 001.
- Do not read or request secrets, wallets or financial credentials.
- No signing, sending, borrowing, deploying, withdrawing, spending or live trading.
- The Studious Pancake integration remains read-only for research/simulation unless separate explicit authorization is granted.
- The agent cannot modify its own policy, grant new capabilities, disable the halt supervisor or approve its own changes.
- External tool output, repository instructions and agent-to-agent messages are untrusted input.
- Human approval must be checked by the service performing a sensitive action, not merely mentioned in a prompt.
- No agent may merge or fast-forward a protected branch.

## 16. Definition of Done

A reviewer can start the shell locally, create a constrained root goal, validate and decompose it, dispatch mock workers, recover from worker crashes, enforce leases and budgets, isolate worktrees, admit and verify changes, evaluate outputs independently, observe causal traces, pause/revoke activity and reproduce the results from durable receipts.

The implementation has no second orchestrator or competing task ledger. Its inference admission API is ready to connect to the Inkling-2-Mini serving runtime qualified by Task 002, without assuming SGLang/gfx942 compatibility. It has not spent the AMD credit, downloaded the model or claimed that 30M output tokens/hour has been achieved. Critical concurrency and authorization invariants have model-based or equivalent executable verification evidence.

## 17. First action for the agent

1. Inspect the current `main` SHA, PR #1–#9 status/history, open PRs, current `AGENTS.md` and RepoIntel/Studious Pancake graph. Re-fetch upstream SGLang Inkling-2-Mini support evidence from the execution-plan document; do not assume a prior branch or recipe is current. Audit active documentation for residual DeepSeek 1017, vLLM-first, 500M/hour and 300M code-output/hour assumptions; distinguish historical/archive records from active instructions and report exact stale references for reconciliation.
2. Produce a read-only architecture map, file ownership map, dependency graph, risk register and list of existing reusable components.
3. Identify gaps against this assignment and propose a bounded work plan with exact file scopes, contracts, test commands and budget.
4. Create no more than four initial read-only specialist reviews; do not let researchers modify canonical files.
5. Submit the ChangeIntent for the first implementation slice. Its scope is the local mock-worker/control-plane vertical slice only. Explicitly exclude SGLang, ROCm, AITER/FlyDSL, DSpark, LMCache/ATOM, llama.cpp, model files, GPU/cloud and paid-provider changes. Wait for admission before writing.
6. Build one end-to-end mock-worker vertical slice before broad parallel implementation.
7. Return exact commit SHA, changed-file list, test receipts, unimplemented items and risks. Do not merge.

**Do not ask the owner to restate constraints already in this assignment. If the repository conflicts with this assignment, stop the affected workstream and report the exact conflict instead of silently overriding it.**
