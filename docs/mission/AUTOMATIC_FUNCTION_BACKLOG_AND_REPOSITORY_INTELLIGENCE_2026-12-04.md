# Automatic Function Backlog and Repository Intelligence

**Mission:** CC-MASTER-2026-12-04  
**Owner:** Miniature control plane; canonical repository intelligence remains with each owning repository (Studious RepoIntel is the current cross-repository graph producer).  
**Status:** implementation contract plus first pure-function prototypes; not a deployed continuous service.

## 1. Reflection: close the promise-to-delivery gap

The failure mode this document prevents is **reflection being mistaken for completion**:

1. A user asks to save, implement, integrate, research, or create something.
2. An assistant explains a plan or says that it will do the work.
3. The conversation moves on without a persisted source-linked request, task, artifact, or test receipt.
4. A later assistant recalls the explanation and describes the feature as saved or implemented.

The system must not rely on conversational memory or the assistant's self-report to decide whether work happened. The request becomes a durable intent/action record; every asserted action is matched to action-specific delivery evidence. Missing evidence remains an open gap.

### DeliveryGuard

The first pure implementation is:

- `src/inference_factory/intent_reconciliation/delivery_guard.py`
- `reconcile_request_delivery(requests, delivery_receipts)`
- tests: `tests/intent_reconciliation/test_delivery_guard.py`

It returns `DELIVERED_VERIFIED`, `ACTION_REQUIRED`, `UNVERIFIED_DELIVERY`, `BLOCKED`, or `UNSUPPORTED_ACTION`. The required evidence varies by action: saving to a repository needs repository, commit SHA, path and content hash; implementation also needs test and independent evaluation receipts. The words DONE/SAVED/IMPLEMENTED are never evidence.

This first function is a deterministic, read-only projection. It does **not** yet capture every chat turn automatically or persist the gap. W2-12 must wire it to imported user IntentRecords, assistant action/claim records, ArtifactReceipt/EvaluationReceipt and the canonical EventStore/task graph. A user request and an assistant's proposed plan remain distinct authored records.

The operational rule is: **never tell the user that an action is complete unless its required receipt exists and validates**. When no receipt exists, retain an explicit actionable gap and its source IDs.

## 2. Continuously refreshed candidate pool

Maintain one canonical task DAG and one source/provenance graph. The next-action pool is a rebuildable projection, not a second task database or scheduler.

### Candidate inputs

- User-originated requests and explicit save/build/integrate/automate instructions from authorised, successfully imported chat and file sources.
- Assistant commitments and proposed follow-up actions, stored separately from user requests.
- Repository changes: commits, changed files, symbols, dependency/call graph deltas, TODO/FIXME markers where useful, broken imports, stale contracts and missing tests.
- CI, test, build, type-check, runtime, security, provider and resource-health failures.
- Existing task, run, artifact, evaluation and decision receipts.
- Verified changes in upstream models, libraries, APIs and technical standards, with a dated source and a compatibility/impact explanation.

A candidate must preserve its source occurrence IDs, source hashes and locators, authorship, original language, first-seen time, repository/commit scope where relevant, and extraction method/confidence. Semantic similarity may propose a canonical link, but must never erase the original request or conflate distinct function versions.

### Candidate lifecycle

`OBSERVED → NORMALIZED → LINKED → DEDUP_CANDIDATE → REVIEWED → READY / BLOCKED / DEFERRED → TASK_CREATED → CLAIMED → EVALUATED → ACCEPTED / REJECTED`

A new request can update an existing task or create a new candidate. Conflicts create an explicit relationship and review requirement; they must not silently overwrite an earlier request or approved decision.

### Self-refresh triggers

Recompute only when useful facts change: a new source/import receipt, Git commit or index generation, CI/test failure, runtime incident, dependency completion, evaluator outcome, provider/compute capacity change, consent/grant change, or a scheduled low-cost freshness audit. Do not have an LLM repeatedly poll the entire library or repository.

The compiler may automatically save normalized candidates and refresh their links/priority projections. Creating an executable TaskSpec and dispatching work remain subject to the canonical task admission, ownership, permissions and budget policies.

## 3. Explainable next-action ranking

The initial deterministic function is:

- `src/inference_factory/planning/priority.py`
- `rank_next_actions(tasks, completed_task_ids, blocked_task_ids, limit)`
- tests: `tests/planning/test_priority.py`

It returns a sorted list with readiness, missing/unknown dependency references, an explainable score breakdown and explicit `dispatch_authorized=false`. Its current score factors are priority band, urgency, impact, confidence in acceptance, downstream tasks unblocked, estimated effort and risk. Missing estimates remain unknown rather than being fabricated. A blocked item stays visible, but cannot outrank a ready item or become dispatchable.

Production scoring should add calibrated signals for incident severity, user goal alignment, repeated failure, stale knowledge, test coverage, security/consequence tier, repo ownership, resource fit, estimated time-to-value, and opportunity cost. Each score and each ranking explanation must be reproducible from a versioned policy and input snapshot. Model/LLM scores are advisory inputs only.

Use deterministic hard gates for:
- unresolved dependencies and stale base SHAs;
- missing source, code ownership or interface reservations;
- missing user permission, consent, budget or resource capacity;
- required tests/evaluator/rollback criteria;
- high-consequence approvals.

Type-2 review is triggered for ambiguous or conflicting intent, high-impact architectural change, security/privacy/commercial decisions, or a significant ranking disagreement. It reviews evidence and alternatives; it must not store hidden chain-of-thought.

The priority compiler updates the existing task DAG and function-priority graph; it never creates another scheduler, event store, library or function registry.

## 4. Repository intelligence: parse once, index incrementally

The goal is a **private, source-pinned code intelligence layer**, not a second copy of GitHub or a vector database containing every source file.

### Multi-scale source map

Represent a repository at multiple useful scales:

`Repository → Commit → Project/Package → Directory/Module → File → Symbol/Class/Function → Block/Callsite/Test`

Keep parent and child chunks as references into the immutable source snapshot, with path, exact commit SHA, content hash, byte/line spans and parser/indexer version. Preserve both small symbol/function context and larger module/file context. Do not split source solely into arbitrary token windows when syntax-aware boundaries exist.

For each symbol/function record, retain:
- qualified name, signature, language, file path and exact commit SHA;
- source span and content hash;
- callers/callees, imports, type/reference/implementation edges when the indexer can prove them;
- test relations, ownership, interfaces, runtime entry points and configuration dependencies;
- linked ideas, user intents, task IDs, PRs, run IDs and evaluator receipts;
- parser/index coverage and the exact evidence method behind each edge.

### SOTA indexing stack — use layered evidence, not LLM guesses as truth

1. **Tree-sitter** is the incremental, language-aware syntax front-end. It provides concrete syntax structure and can update syntax trees after edits. It is not, on its own, a complete semantic call graph or proof that two same-named symbols resolve to the same target.
2. **SCIP or native compiler/language-server indexes** provide precise symbol definitions, references, implementations and cross-file relationships where supported. Prefer these semantic indexes over name matching. Pin indexer version and repository revision; record language coverage and unresolved references.
3. **Compiler/build/test metadata and dependency manifests** supplement static navigation with package, build target, generated-code and test relationships.
4. **Lexical/FTS/BM25 and exact-ID search** provide robust fallback for prose, configs, logs and unsupported languages.
5. **Graph traversal** finds callers, callees, dependency neighborhoods, ownership and affected tests.
6. **Optional vector retrieval/reranking** is used only for fuzzy questions or natural-language intent matching, after exact and lexical filtering. It is a rebuildable retrieval projection and must pass paired recall/precision/cost benchmarks before becoming a default.

Every relationship is labeled with provenance, for example `COMPILER_EXACT`, `SCIP_INDEXED`, `AST_STRUCTURAL`, `LEXICAL_HEURISTIC`, or `MODEL_SUGGESTED`. Model-suggested edges remain unverified candidates; they cannot be treated as exact callers, dependencies or implementation proof.

The existing canonical graph producer remains the owning RepoIntel implementation (currently Studious Pancake). Miniature stores the verified capsule/reference, index generation, repository SHA and retrieval receipt. Do not create a competing cross-repository graph in Miniature.

### Incremental update and trouble-shooting

On each repository change:
1. Pin the new commit and compare with the prior indexed commit.
2. Hash changed and deleted files; parse only changed/missing files.
3. Rebuild changed symbol records and their reverse-dependency/affected-test neighborhoods.
4. Invalidate stale edges/capsules by repository SHA and indexer version.
5. Re-run only affected deterministic tests/checks where dependency evidence is available.
6. Emit an IndexDelta, coverage receipt and a ranked repair/verification candidate list.
7. Periodically run a full consistency snapshot to detect missed updates or parser drift.

If indexing fails or language coverage is incomplete, report an explicit partial state. Do not substitute text search or an LLM summary and label it a complete semantic graph.

## 5. Agent-scale scheduling: backlog size is not worker count

A system that may eventually coordinate a thousand agents cannot depend on this chat steering each action. The chat is an operator interface and source of high-level intent; it is not the real-time scheduler.

Keep distinct counters for:
- candidate tasks in the backlog;
- admitted logical agent sessions;
- active CPU/tool/browser workers;
- queued and active model requests;
- active decode streams per serving engine;
- evaluator slots;
- integration-writer slots;
- physical nodes, CPU cores, host RAM, GPU HBM and storage.

Use one event-driven hierarchical admission control plane:
- global mission queue and budget;
- repository/domain lanes with separate fairness and concurrency quotas;
- dependency-ready task queues;
- per-node execution and resource admission;
- model/provider queues with their own rate, cost and capacity controls.

The DAG and task/event ledger remain canonical. Hierarchical coordinators are scheduling projections with one accountable owner per task, not independent ledgers. A million candidates must remain queued/lazy; a task is dispatched only when its dependencies, ownership, exact base SHA, budget, permission, worker and evaluator capacity are ready.

The dispatcher wakes on events rather than LLM polling. Apply per-tenant fairness, per-repo concurrency, per-model/provider limits, path/interface leases, isolated worktrees, fencing tokens, retry/idempotency rules and durable checkpoints. Reserve capacity for integration, evaluation, incident response and recovery. Apply backpressure when queues or evaluator latency grow; stop admitting work before it becomes unreviewable.

Scale in evidence-based stages: one worker, two overlapping workers, then 4/8/16 and beyond only if independently accepted task goodput improves without correctness, cost, recovery or queue-tail regressions. A thousand logical sessions do not mean a thousand concurrent GPU decodes.

## 6. Host RAM placement and resource accounting

The first pure planner is:

- `src/inference_factory/resources/ram_allocator.py`
- `plan_ram_reservation(nodes, active_reservations, ...)`
- tests: `tests/resources/test_ram_allocator.py`

It chooses one healthy node, applies a system reserve, checks fresh heartbeat and current OS-free RAM, deducts active node-local reservations, and uses deterministic best-fit placement. It returns `PLANNED` or `BLOCKED_CAPACITY`; it never combines RAM from unrelated computers.

**Important boundary:** this planner is not the production reservation transaction. W2-13 must persist the resulting reservation atomically with the task/lease claim in Miniature's canonical EventStore, enforce idempotency, expiry, reclaim, pause and revoke, and reject concurrent overcommit. A successful planning result alone does not reserve RAM.

Keep resource types distinct:
- host DRAM/RAM is local to one physical node;
- GPU HBM/VRAM is local to a specific GPU and model/runtime;
- NVMe/disk cache is storage, not RAM;
- network transfer or remote paging is a separate distributed-memory/transport design with measured latency and failure semantics.

Do not promise a single coherent RAM pool across machines merely because they are connected to the same scheduler. Distributed memory is a later, separately qualified architecture, not a property of the host-RAM allocator.

All contributed resources require an accepted, purpose-specific offer and consent. The contributor can cap, pause and withdraw capacity; resource metering and any compensation have immutable receipts. Host activity and minimum available RAM constraints must be honoured.

## 7. Inference plane and resource-aware routing

The inference router should be independent of the number of logical agents. Agent/task scheduling decides *what can run*; the inference scheduler decides *which qualified model and serving capacity handles a model request*.

Core sequence:
`TaskSpec → Model Capability Match → Policy/Consent Check → Queue Admission → Prefix/KV Cache Decision → Batch/Schedule → Generate → Validate/Cancel → Usage Receipt`

Required capabilities to benchmark:
- capability-aware model/provider routing, including local Inkling and authorised external providers;
- continuous/iteration batching and bounded queue admission;
- stable tenant/priority fairness and provider-specific rate/cost caps;
- prefix caching and exact cache-identity checks;
- separation of prefill, decode, tool-wait and evaluator capacity;
- cache/KV affinity when supported and safe;
- admission/backpressure, cancellation, deadline and usage accounting;
- model/runtime/checkpoint/quantization compatibility pinned to the target device.

Inkling's trained three-pass internal architecture remains unchanged. It can be selected as one model route while the external agent loop, task admission and budgets remain controlled separately. Strong/experimental models should be available for difficult or unusual requirements where policy and capacity permit; complexity alone is not a reason to block a task.

Prefill/decode disaggregation, multi-node serving, alternate schedulers and advanced cache routing are optional benchmark arms, not mandatory baseline dependencies. For example, vLLM documents disaggregated prefill as experimental; promote it only after matched end-to-end TTFT/ITL, throughput, memory, failure-recovery and quality tests. Ray Serve LLM, vLLM and SGLang are serving options/adapters to benchmark against the exact AMD/NVIDIA hardware and model, not universal interchangeable binaries.

Measure accepted goodput and cost per independently accepted task, not raw token throughput alone. Keep input/prefill, cached input, committed output, code output, reasoning output and rejected speculative tokens separate. A model that produces more tokens but does not produce correct, accepted work has not improved the factory.

## 8. Required receipts and Definition of Done

A future production system must emit:
- source/import coverage receipts and immutable content hashes;
- repository snapshot and symbol-index generation receipts;
- parser/SCIP/compiler coverage and unresolved-reference counts;
- IndexDelta and affected-test receipts;
- IntentReconciliationReceipt and NextActionCandidate links;
- versioned score explanation and ranking snapshot;
- TaskSpec, permission grant and budget admission receipts;
- per-node RAM/GPU/storage reservation and usage/settlement receipts;
- worker events, checkpoints, Patch Bundles and independent evaluation receipts;
- scheduler queue/latency/fairness/backpressure metrics;
- inference route/model/runtime and usage receipts.

Acceptance:
1. A user request remains traceable from its original source span to candidate/task and final evidence.
2. An assistant completion claim without a valid receipt is surfaced as an open gap.
3. New repository commits cause incremental index refresh; unchanged source hashes are not reparsed unnecessarily.
4. Every graph edge distinguishes exact semantic evidence from heuristic/model suggestions.
5. Candidate ranking is reproducible and explainable; blocked work remains visible but is not dispatchable.
6. Queue refresh is event-driven and does not invoke an LLM for every worker event.
7. Large backlogs do not instantiate large numbers of workers or model generations.
8. Two workers cannot reserve overlapping paths or overcommit the same node's RAM.
9. RAM reservations are idempotent, expiring, reclaimable and committed atomically with task/lease state.
10. The system can pause/revoke resource offers, reject further admission and recover checkpoints.
11. Inference scaling is qualified using accepted tasks and cost/quality, not raw throughput alone.
12. Inkling's internal three-pass computation is unchanged.
13. A missing provider, indexer, model or runtime capability is shown as BLOCKED/UNKNOWN, never silently replaced and marked successful.

## 9. Implementation work packages

- **W2-12 — Delivery Guard and Self-Updating Next-Action Backlog Compiler:** implement the deterministic delivery guard and priority projection; connect them later to W2-10 source reconciliation and the canonical task/event graph.
- **W2-13 — Per-Node RAM Reservation and Resource Admission:** turn the pure placement plan into an atomic, durable, per-node reservation service; connect to task claims and resource-offer consent.
- **W2-14 — Hierarchical Event-Driven Task Admission:** implement global/repository/domain ready queues, capacity/fairness controls and lazy dispatch through the existing canonical scheduler and ledger.
- **W2-04 — Repository/Function Graph Integration:** qualify the canonical RepoIntel source, consume exact-SHA capsules, and expose incremental symbol/function/test relationships without creating a duplicate graph.
- **W6-05 — User Resource Contribution:** consume W2-13 reservations; meter CPU/GPU/RAM/storage/network separately and settle only under accepted consent/offer terms.

These are future implementation contracts. The pure functions and unit tests added in this parent PR are a first deterministic slice, not proof that the history importer, RepoIntel indexer, durable allocator, scheduler, agent swarm or inference cluster is deployed.

## 10. Technical references (checked 2026-12-04)

- Tree-sitter documentation: https://tree-sitter.github.io/tree-sitter/
- SCIP protocol: https://scip.dev/
- Sourcegraph precise code navigation and indexing: https://sourcegraph.com/docs/code-search/code-navigation
- vLLM disaggregated prefill: https://docs.vllm.ai/en/latest/features/disagg_prefill/
- vLLM engine arguments and prefix cache options: https://docs.vllm.ai/en/latest/configuration/engine_args/
- Ray Serve LLM: https://docs.ray.io/en/latest/serve/llm/index.html
- Temporal workflow execution and replay: https://docs.temporal.io/workflow-execution

Upstream status, language support, serving-engine features, prices and hardware compatibility must be re-verified at execution time. These references are candidates and design inputs, not mandatory dependencies or claims of deployment.
