# Parallel Launch Plan — Browser Command Center

**Date:** 2026-12-04  
**Parent mission:** docs/mission/COMMAND_CENTER_MASTER_CONTEXT_2026-12-04.md  
**Memory seed:** Studious Pancake PR #731  
**Existing execution work:** Miniature PR #87 and #89  
**Existing roadmap owners:** INF-081 and INF-082  
**Browser/desktop owner to reuse:** `BobIvans/scaling-chrome-extensions` main `2bda32d0b3b51ceb98db09fb1591100a843fabff`

## 1. Goal of one coordinated launch

Start one coordinated campaign with parallel, non-overlapping work packages. The campaign must produce a working vertical slice rather than multiple unrelated demos.

The launch can create all independent task nodes at once. Actual concurrency is limited by available worker slots, inference capacity, provider quotas, disk/CPU and evaluator throughput. Do not create hundreds of simultaneously decoding agents on a single MI300X.

Start with one real coding worker and one deterministic evaluator process; independent read-only research, model/backend audits and disjoint infrastructure tasks may proceed in parallel under their own task contracts. The first raw Inkling GPU baseline runs as soon as its own model, durable-receipt, STOP/destroy and spend gates pass; it does not wait for two-worker coding qualification. Increase coding worker concurrency only after isolated worktrees, leases, queue behavior and accepted-work lift are measured.

## 2. Stable agent roster

### M1-000 — Mission Coordinator
Owns the goal contract, task DAG, interface freeze, worktree allocation, conflict detection, integration plan and status handoff. Does not implement all work itself and cannot bypass safety gates.

### M1-001 — History Capture and Recovery
Owns the audit and implementation plan for INF-081 source capture: immutable message occurrences, archive manifests, import cursors, idempotency, checkpoint/restart and coverage receipts.

### M1-002 — Topic and Idea Registry
Owns canonical topic/idea IDs, lifecycle classifications, language normalization, semantic duplicate review, aliases and temporal relations. Must preserve source occurrences and distinct code functions.

### M1-003 — Context Retrieval Compiler
Owns source-linked retrieval and bounded context packets across selected messages, topics, repository evidence and task history. Reuse existing memory/context owners; no second task ledger.

### M1-004 — Local Runtime and Browser Operator
Audits existing local/browser capabilities and implements only missing scoped adapters. Browser/screen observation must bind to an explicit selected context and produce actual events/artifacts.

### M1-005 — Command Center UI and Agent Inspector
Owns the live operator surface under INF-082: real agent roster, clickable inspectors, status/events, browser/sandbox preview, diffs, evaluator receipts, themes and STOP controls. Reuse PR #87 UI and existing APIs.

### M1-006 — Repository / Function Intelligence
Owns the Miniature-to-Studious context bridge, exact-SHA function selection and task creation. Reuse Studious RepoIntel and capsule contract; do not fork the graph.

### M1-007 — Inference and GPU Router
Owns model/provider registry integration, queue/admission metrics, model routing, local MI300X qualification and cost/quality reporting. Keep the current one-card credit scope unless separately re-authorized.

### M1-008 — Independent Security and Evaluation
Owns threat model, redaction, ACL tests, event provenance, STOP/cancellation tests, real-vs-simulated labelling and independent acceptance evidence. Must not be the same worker that authors the patch under evaluation.

## 3. Dependency graph

Phase A — parallel audit:
- M1-001: inspect current source/import owners and INF-081.
- M1-002: inspect IDs, topic/idea and current dedup primitives.
- M1-004: audit and extend `scaling-chrome-extensions` local/browser surfaces; verify exact main SHA, native-host installation, Windows behavior and authorization boundaries. Do not assume historical handoff claims are currently qualified.
- M1-005: audit Miniature PR #87 and available event APIs; connect them to the Scaling Chrome Extensions local/browser runtime rather than creating duplicate browser/Library owners.
- M1-006: audit Studious #723 capsule producer and Miniature consumer.
- M1-007: inspect inference gateway and MI300X active profile.
- M1-008: inspect trust boundary and tests.

Phase B — freeze contracts:
- M1-000 coordinates schemas for source/message/topic/idea/context pack/event/inspector.
- M1-008 reviews permission, secret, privacy and cancellation requirements.
- No parallel worker may independently redefine shared canonical models.

Phase C — independent implementation:
- History ingestion/checkpoint changes in the memory owner.
- Topic/idea identity and dedup projection tests.
- Context retrieval and source-linked packet compilation.
- UI/inspector changes over real Miniature event/session APIs.
- Local/browser adapter tests in `scaling-chrome-extensions`, including real Windows/Chrome native-host verification when the target device is available.
- Studious context resolver and exact-SHA verification.
- Inference provider/node telemetry and budget wiring.

Every code task gets one accountable owner, one branch/worktree, exact base SHA, declared paths, dependencies, acceptance commands, budget and artifact contract.

Phase D — integrated vertical slice:
1. Import the current three-message seed from Studious PR #731 using an explicit exact revision.
2. Retrieve one message by MSG ID and one topic by TOP ID.
3. Select an existing repository and exact function.
4. Create a SHA-bound Task Contract.
5. Run one real isolated worker.
6. Stream events to the clickable agent inspector.
7. Review patch and independent evaluator receipt.
8. Stop a second test task and verify no further dispatch.
9. Restart the runtime and recover run state and source context.

Phase E — scale:
- Demonstrate two independent workers actually overlapping before enabling the parallel-swarm label.
- Benchmark 3–5 workers first.
- Add more only when the integration/evaluation queue remains healthy and accepted-task throughput rises.
- Separate model-generation concurrency from logical agent/task concurrency.

## 4. Required worktree and merge discipline

- Never let all agents edit one shared branch or one shared working tree.
- Freeze interfaces before parallel implementation.
- Use isolated branches/worktrees and explicit file ownership.
- Serialize overlapping changes to canonical schemas and UI components.
- Keep one integration writer.
- Evaluator consumes immutable candidate patch and exact base SHA.
- Keep all PRs Draft until tests and security review pass.
- Do not merge automatically.

## 5. Shared status vocabulary

Every capability and work package must be marked exactly as one of:

PLANNED, IMPLEMENTED, TESTED, VERIFIED, SIMULATED, BLOCKED, UNKNOWN, NOT_IMPLEMENTED, SUPERSEDED.

A capability may have multiple evidence levels; do not collapse simulated test success into real-world qualification.

## 6. Required handoff at every stopping point

Report:

- exact repo, branch, base SHA and head SHA;
- changed files and responsible agent IDs;
- task/run IDs and current statuses;
- commands run and actual results;
- tests not run;
- hashes and artifact links;
- real vs mocked/simulated evidence;
- unresolved blockers and dependencies;
- resource and token consumption;
- exact next task and command.

The mission-context documents and Studious PR #731 are durable handoff material. Future chats and agents should read them before asking the user to repeat their requirements.


## 7. Wave cadence and inference resource policy

Read [INFERENCE_FACTORY_WAVE_SCHEDULER_AND_LIFECYCLE_2026-12-04.md](INFERENCE_FACTORY_WAVE_SCHEDULER_AND_LIFECYCLE_2026-12-04.md) before launching implementation or GPU experiments.

- Control Center UI receives pushed events; do not make a model call for every status refresh.
- Scheduler admission is event-triggered with a 1–2 second fallback wake while work is pending.
- Safety/permissions/budgets are enforced at every tool boundary and via an out-of-band immediate halt.
- GPU/node telemetry starts at 2–5 seconds while serving and 15–30 seconds when idle.
- Strategy model calls are milestone-driven: new goal, wave completed, material blocker, repeated failure, resource/quality shift or explicit user request.
- Cloud reconciliation runs every 30–60 seconds and on provider events.
- Use one initial real coding worker, one coordinator and one deterministic evaluator process. Run model/runtime research and independent non-conflicting infrastructure work in parallel. Expand coding concurrency toward 2, then 4–8 only after genuine overlap, isolated worktrees and accepted-task goodput are measured.
- Separate logical agent sessions from active model decode streams and inference queue depth.
- Keep the current active budget at one physical MI300X. Inkling 2 Mini is the first small model to qualify; 30M output tokens/hour is an unmeasured target requiring 8,333 committed output tokens/sec.
- At idle, flush and verify artifacts, then destroy an approved GPU instance; powering it off is not sufficient to stop billing on AMD Developer Cloud. Do not provision or increase spend without an explicit owner-approved cap.
- Keep 300M aggregate token budget distinct from tokens/hour. No billions of granted coding tokens are assumed.

The full wave exit criteria, model routing, data-store separation, throughput metrics, instance lifecycle states and acceptance tests are in the linked policy document.


## 8. Typed memory, Type-2 review and retrieval-efficiency qualification

Read [MEMORY_RETRIEVAL_TYPE2_BENCHMARK_PLAN_2026-12-04.md](MEMORY_RETRIEVAL_TYPE2_BENCHMARK_PLAN_2026-12-04.md) before implementing M1-001, M1-002 or M1-003.

The plan keeps the typed source/topic/idea/decision/function ledger as canonical truth and adds hybrid retrieval around it. It defines exact-ID, metadata, BM25/FTS, entity, RepoIntel graph, optional vector and temporal retrieval, plus query-time token-budget packing.

Workstream obligations:

- **M1-001:** preserve source occurrences and raw object hashes; public Git may store only sanitized projections. Maintain completeness receipts and immutable private source objects.
- **M1-002:** use stable TOP/IDEA/DATA/DEC/FUNC identities; classify NEW/EXISTING/REVIVAL/EVOLUTION/CONFLICT/UNKNOWN; dedupe by links/aliases, never delete source messages, repeated words or distinct functions.
- **M1-003:** implement exact → lexical/entity → graph/vector → temporal reranking → bounded context packing, preserving source pointers and ACLs.
- **M1-008:** independently validate Type-2 outcomes, false merges/splits, citation/source accuracy, permissions and benchmark scores.

Type-2 review is reserved for ambiguous or high-impact decisions. Persist concise evidence-linked DecisionReceipts, not hidden model chain-of-thought. Routine extraction and status updates use deterministic or lower-cost paths; the strategic model is reserved for material ambiguity and replanning.

Benchmark current typed-ledger retrieval against raw-context, hybrid retrieval and hybrid-plus-Type-2 configurations on the same fixed corpus. Report source-grounded accuracy, Recall@K, false-merge/split rates, p50/p95 latency, tokens/query, cost/query, ingest/recovery correctness and downstream accepted-task rate. Do not claim SOTA gains until this same-corpus comparison is complete.
