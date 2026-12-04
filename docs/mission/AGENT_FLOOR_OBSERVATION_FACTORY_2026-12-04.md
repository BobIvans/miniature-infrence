# Agent Floor Observation Factory and Iteration Handoff

**Mission:** CC-MASTER-2026-12-04  
**Owner:** Miniature control plane  
**Status:** Read-only projector and handoff compiler implemented with unit tests; host-process freshness and bounded handoff guards added. EventStore cursor adapter, worker instrumentation, host supervisor, authenticated API/SSE and browser wiring remain NOT IMPLEMENTED.

## 1. Decision

Build the first operator-visible capability around the existing canonical EventStore. Do not introduce a second agent database, scheduler, task registry or memory store.

The observation path is:

Canonical EventStore → bounded event query → Agent Floor projector → current-state snapshot → authenticated read API → server-sent event stream → browser Agent Inspector.

The next-iteration path is:

Prior task/run events + checkpoint/artifact/source/decision references → Iteration Handoff compiler → immutable handoff payload + content hash → append to canonical EventStore → authorized Context Resolver → bounded C0-C3 context capsule for the next worker.

The projector is a read model. It must never acquire leases, update task status, renew heartbeats, dispatch work or decide whether a Patch Bundle is accepted.

## 2. First delivered code slice

The reference implementation is in:

- src/inference_factory/observation/floor.py
- tests/observation/test_floor.py

It provides:

- build_floor_snapshot(events, now_unix, stale_after_seconds, mission_id)
- compile_iteration_handoff(events, task_id, max_prior_runs)

The floor projector accepts EventStore-style objects or mapping-shaped event records and emits typed AgentCard records grouped by stable session identity. It includes mission, run, task, agent, worker, phase, current activity/tool, repo/base SHA, worktree, owned paths, heartbeat age, host-process evidence, artifact references and latest event cursor.

The iteration handoff compiler emits bounded references to prior runs, source IDs, artifact IDs, latest checkpoint, decision IDs, blockers, exact evidence-event IDs and the task contract. It hashes the canonical handoff payload. It intentionally does not copy source archives, full prompts, credentials or private model reasoning.

The first test suite checks:
- dispatch and lease records do not become false RUNNING claims;
- RUNNING requires a fresh heartbeat;
- live_confirmed requires both a fresh heartbeat and a host-process observation;
- stale heartbeat is visible as STALE;
- terminal state remains terminal;
- two workers remain separate sessions;
- prior source/checkpoint/patch/decision references survive handoff compilation;
- absence of prior history is explicitly NO_PRIOR_CONTEXT.

This is a tested projection core, not a deployed observer service. It is not yet connected to an HTTP endpoint, event stream, host supervisor or the #87 browser UI.

## 3. Canonical event contract

Use stable dotted event names for new worker instrumentation:

| Event | Producer | Purpose |
|---|---|---|
| agent.session.started | worker host | A process/session actually began |
| agent.heartbeat | worker runtime | Session liveness and current phase |
| agent.process.observed | host supervisor | Independent process existence/exit evidence |
| agent.activity | worker runtime | Bounded human-readable activity label |
| agent.tool.started | tool adapter | Tool name and correlated operation ID |
| agent.tool.finished | tool adapter | Completion/result label and artifact references |
| agent.checkpoint.saved | worker runtime | Durable checkpoint artifact reference |
| agent.artifact.saved | artifact adapter | Immutable artifact reference |
| agent.session.finished | worker host | Normal process completion |
| agent.session.failed | worker host | Failure with stable reason code |
| agent.session.stopped | stop supervisor | Confirmed cancellation and process-tree reap |

Every event must carry schema_version, event_id, occurred_at, received_at, mission_id, task_id, run_id, session_id, agent_id, worker_id, lease_id, fencing_token, producer identity, idempotency key and trace/correlation ID where applicable. Include repo SHA, base SHA, worktree ID, owned paths, artifact/source references and sanitized payload fields when relevant.

Identity meanings must stay distinct:

- mission_id: user objective and budget boundary;
- task_id: independently claimable unit of work;
- run_id: one coordinator execution/attempt;
- session_id: one concrete worker process lifecycle;
- agent_id: logical agent identity/profile;
- worker_id: runtime worker instance;
- lease_id + fencing_token: current authority to act on a claimed task.

Never use worker_id alone as a session key. A restarted process receives a new session_id. A reclaimed task receives a new lease generation.

### Evidence levels shown in the UI

- PLANNED: a task/worker assignment exists.
- DISPATCHED: coordinator recorded a dispatch request.
- CLAIMED: the ledger has an active lease.
- STARTED_UNCONFIRMED: worker start event exists but no fresh heartbeat is available.
- RUNNING: fresh worker heartbeat exists.
- LIVE_CONFIRMED: fresh heartbeat plus independent host-process observation.
- STALE: heartbeat or start evidence exceeded its TTL.
- SUBMITTED: worker handed off a candidate; evaluator has not necessarily accepted it.
- COMPLETED / FAILED / STOPPED: terminal worker-session result.

A UI must not label a planned role, Git branch, worker registration, model call or dispatch request as a running agent. A worker heartbeat alone is not independent proof that the OS process remains alive. The host supervisor supplies that additional evidence.

## 4. Event storage and stream semantics

The EventStore remains the durable source of operational truth. Add a bounded query method such as events_after(cursor, limit, filters), backed by the event primary key and mission/task/time indexes. Do not read the entire event table for each refresh.

Required semantics:

1. Event IDs or an equivalent per-mission sequence provide monotonic cursors.
2. Delivery is at-least-once; clients deduplicate by event_id/idempotency_key.
3. Snapshot responses include cursor_after. The client then subscribes from that cursor.
4. A reconnect replays events after the last acknowledged cursor.
5. The event log is append-only. Current AgentCard state is a rebuildable projection.
6. Heartbeat updates are rate-bounded. Persist a last-heartbeat projection and emit audit events at a controlled cadence; do not make an LLM call per heartbeat.
7. Events and their current-state projection/outbox update are committed atomically.
8. The API returns an explicit stale/unknown state when the source has stopped reporting.

Initial browser transport: authenticated REST for snapshot/history plus Server-Sent Events for one-way live updates. Add WebSocket only when bidirectional interactive terminal/streaming requirements justify it. STOP/pause/resume remain authenticated command endpoints, never UI-only state toggles.

## 5. Iteration handoff and memory retrieval

For every new task attempt, request a task-scoped handoff rather than loading the full archive.

The handoff contains:
- task contract, exact repository/base SHA and owned paths;
- the last bounded number of prior run IDs;
- exact source/message/artifact IDs and hashes;
- latest checkpoint artifact reference;
- prior patch and evaluator receipt references;
- previous DecisionReceipt IDs and explicit supersession/conflict links;
- unresolved blockers, failed test references and retry count;
- retrieval coverage and explicit omissions;
- a content hash and schema version.

The Context Resolver must then:
1. enforce tenant/source ACL before retrieval;
2. resolve exact IDs and hashes first;
3. perform deterministic metadata/time/SHA filters;
4. query lexical FTS/BM25;
5. expand through exact AST/function/caller/test relations;
6. add optional vector retrieval only for paraphrase recall;
7. rerank a bounded candidate pool only when needed;
8. return a C0-C3 capsule with source locators, hashes, uncertainty, missing coverage and token budget.

The handoff is a set of references and compact state, not a second archive. Resolve the actual source bytes through the owner API/object store. Persist the compiled handoff as an append-only event or immutable artifact receipt in the canonical ledger. Do not put raw user conversation archives in Git.

## 6. Infrastructure fundamentals to freeze

| Boundary | First implementation | Scale-up gate |
|---|---|---|
| Execution truth | Existing SQLite EventStore for single-host qualification | PostgreSQL transaction semantics before multi-host shared claims |
| Large immutable content | Content-addressed artifact pointers; bounded small receipts only in SQLite | Private object storage, hash verification and tenant quotas |
| Retrieval | Exact IDs + indexed relational filters + SQLite FTS5/BM25 | Same-corpus benchmark before vectors/rerankers or alternate engines |
| Observer read model | Pure projection from EventStore rows | Versioned snapshot rebuild + incremental cursor |
| Browser updates | Authenticated REST snapshot + SSE | WebSocket only for interactive bidirectional streams |
| Worker identity | mission/task/run/session/agent/worker/lease IDs | Signed host attestations and cross-host fencing |
| Context handoff | Source/artifact/decision refs + SHA-256 manifest | ACL-filtered progressive C0-C3 resolver |
| Decisions | Separate append-only DecisionReceipt | Confidence calibration and consequence-specific approval policy |
| Recovery | Event replay + checkpoint references | Fault-injection and multi-process recovery receipts |
| Security | Least privilege, ACL checks, redaction, explicit capture | Tenant-isolation tests, key rotation, audit and retention controls |

SQLite is appropriate for the first single-host qualification path because the existing code already uses it. Do not declare it a multi-host database or use it for concurrent cloud claims without transaction tests. Move the authoritative shared ledger to PostgreSQL when the runtime crosses to multiple hosts; preserve the same event, idempotency and fencing semantics.

## 7. Language and performance choice

Use Python for the first implementation. It reuses the existing EventStore, scheduler and worker contracts, avoiding a rewrite and keeping the observation projection close to the source of truth.

The hot path is mostly indexed database retrieval, JSON decoding, bounded projection and network delivery. Rewriting it in Rust before measuring would not solve missing indexes, unbounded scans, absent heartbeats, poor event identity or network latency.

Use:
- Python for the current control plane, event projection, retrieval orchestration and worker adapters;
- SQL/SQLite FTS5 first for exact and lexical retrieval;
- TypeScript/JavaScript for the browser Command Center;
- Rust only for a separately benchmarked CPU-bound parser/indexer if profiling shows it is the bottleneck.

Do not pass full histories to the model. Retrieve by exact task/function/source IDs and progressively expand only when evidence requires it. GPU inference is reserved for embeddings, reranking, transcription or synthesis; ordinary event observation and exact retrieval should not invoke an LLM.

## 8. Decision-making under uncertainty and consequence

Confidence is not a permission grant. Every consequential decision must carry:

- evidence source IDs, hashes, exact locators and freshness;
- claim/proposition being evaluated;
- alternatives considered;
- evidence supporting and contradicting each alternative;
- confidence plus calibration method/version;
- consequence severity and reversibility;
- policy version, reviewer and approval requirement;
- verdict: ACCEPT, REJECT, DEFER, UNKNOWN or CONFLICT.

Policy gates:
- low consequence + reversible + verified evidence: deterministic automation may proceed within the task's permissions and budget;
- material ambiguity or conflicting evidence: trigger selective Type-2 review;
- high consequence, irreversible, privacy-sensitive, financial, security or externally visible action: require explicit authorized human approval;
- missing source, stale lease, unknown budget, unknown permission or low coverage: fail closed or return UNKNOWN/PARTIAL.

Never convert an LLM confidence score directly into a destructive or spend-bearing action.

## 9. Qualification metrics

The first Observer Factory evaluation should report:

- projector p50/p95 latency by event batch size;
- events scanned vs returned and cursor replay gap;
- duplicate/reordered event behavior;
- false-live rate: sessions marked LIVE_CONFIRMED without both required signals (target zero);
- stale-detection delay after heartbeat loss;
- snapshot/event-stream convergence after reconnect;
- handoff source-ID and artifact-ID preservation;
- handoff hash determinism;
- retrieval latency and tokens in the resulting context capsule;
- accepted-task rate and rework after a handoff, compared with a no-handoff baseline.

Do not report agents/hour, parallel goodput or model efficiency from synthetic fixtures. The unit tests qualify projection semantics only. A host-integrated observer requires real process events, durable heartbeat/checkpoint events, authenticated API/SSE, browser inspector and restart/replay tests.

## 10. Next integration sequence

The canonical mission manifest makes the following implementation units executable only after their TaskSpecs are compiled, source-pinned, approved and validated:

- **W1-07 — Reference projection and bounded handoff:** read-only AgentCards, truthful liveness, source/artifact/decision/checkpoint references, hard reference limits and explicit truncation coverage.
- **W1-08 — EventStore cursor queries:** bounded indexed `events_after(cursor, limit, filters)`, deterministic replay and at-least-once delivery.
- **W1-09 — Worker event instrumentation:** unique run/session identity, durable start/heartbeat/activity/tool/checkpoint/artifact/terminal EventEnvelope records.
- **W1-10 — Host supervisor:** independent process observation, process-exit evidence and confirmed process-tree stop.
- **W1-11 — Observer API and SSE:** authenticated read-only snapshot/history API, cursor replay and reconnect.
- **W1-12 — TaskSpec compiler and dispatch gate:** immutable exact-SHA worker packets; incomplete or unapproved packets are blocked.
- **W1-13 — Durable Agent Floor projection:** incremental materialized read model and projection watermark in the canonical EventStore database; bounded batches, atomic cursor+projection commits and deterministic rebuild.
- **W1-14 — Independent observer qualification:** two local OS worker processes, EventStore append, supervisor, projection, authenticated snapshot, SSE reconnect and restart/rebuild. This proves local process integration only, not cloud worker qualification.

The browser Agent Inspector task **W2-05** must wait for the required projection, observer API and independent qualification. It cannot manufacture agent states or substitute mock cards for worker telemetry.

### Machine-readable contracts

- `schemas/agent_event_envelope.schema.json` — durable event identity, mission-scoped monotonic sequence, timestamps, producer, idempotency key and typed correlation/lease references.
- `schemas/task_spec.schema.json` — exact-base, source-grounded, ownership-scoped, security- and budget-bounded worker packet.
- `schemas/decision_receipt.schema.json` — evidence-linked decision outcome with alternatives, verdict, reviewer, confidence and concise rationale.

A mission manifest row is a plan, not an executable worker packet. Before dispatch, the coordinator must compile a TaskSpec with exact repository/base SHA, ACL-filtered source IDs and hashes, prior run/checkpoint/decision references, owned paths and interface locks, tool/network/sandbox policy, acceptance criteria, bounded resource ceilings and explicit budget approval. Missing or stale fields produce `BLOCKED_SPEC_INCOMPLETE`; agents must not guess or silently default them.

### Implementation and qualification order

1. Add atomic bounded `events_after(cursor, limit, filters)` to the canonical EventStore.
2. Instrument worker start, heartbeat, tool start/finish, checkpoint, artifact and terminal events with unique session/run/lease/fencing identity.
3. Add independent host process observations and confirmed process-tree STOP receipts.
4. Build the materialized Agent Floor projection in the same canonical EventStore database; atomically commit each projection page and its watermark.
5. Expose authenticated snapshot/history APIs and SSE replay from a returned cursor.
6. Compile and validate TaskSpec before any dispatch command can start a worker.
7. Wire the existing local Control Center UI to real snapshot and SSE contracts; label local-only and hosted modes separately.
8. Independently run two local OS worker processes, reconnect SSE, restart the observer, rebuild projections and compare canonical snapshot hashes.
9. Only after local qualification, adapt the same contracts to cloud Postgres and multi-host workers; prove transactions, fencing, isolation, ACLs and recovery again.
10. Benchmark Python projection, SQL query plans, event batch sizes and p50/p95 latency. Introduce Rust or NATS only if measured bottlenecks justify them.

Do not claim a live Agent Operations Floor, cloud multi-agent parallelism or production STOP until W1-14 and the subsequent cloud qualification gates have produced their receipts.
