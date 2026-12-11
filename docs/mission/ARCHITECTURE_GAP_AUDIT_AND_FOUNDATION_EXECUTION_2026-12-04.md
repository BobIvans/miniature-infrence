# Architecture Gap Audit and Foundation Execution Plan

**Mission:** CC-MASTER-2026-12-04  
**Audit date:** 2026-12-04  
**Canonical parent:** Miniature PR #94  
**Purpose:** convert the current architecture contracts into a code-first, evidence-gated implementation sequence.  
**Status:** read-only code review findings; no live workers or runtime changes are claimed by this document.

## 1. Executive decision

Do not create another architecture, memory database, scheduler, task ledger or universal graph.

The architecture direction is already sufficient:

- one authoritative execution/task/event/decision ledger owned by Miniature;
- canonical source and domain owners remain in their respective repositories;
- one typed identity/provenance contract with immutable original occurrences;
- multiple rebuildable retrieval indexes;
- multiple isolated Git worktrees for independent coding tasks;
- one parent integration branch with one serialized integration writer;
- independent evaluation from a clean workspace.

The next work is implementation and verification of the **control-plane invariants**, starting with atomic reservations, lease fencing, durable checkpoint/recovery and budget reservations. The current scheduler must not be advertised as a safe multi-worker runtime until those invariants pass concurrency and fault-injection tests.

## 2. Exact audit snapshot

The following GitHub state was checked on 2026-12-04:

| Item | Exact observed state | Meaning |
|---|---|---|
| Miniature main | e8154a68b78229403dda95ef01f59974fa67220e | Parent PR base |
| Miniature PR #94 | head 7074b586eb730eedc6757d5764784a2910bb613b at audit start | Single mission/contract PR; not a runtime deployment |
| PR #94 changed files | 25 at audit start | Documents, schema, validator and CI; no mission API/worker service implementation |
| PR #94 CI | Run 47350800337 SUCCESS on the PR merge candidate containing head 7074b586eb730eedc6757d5764784a2910bb613b | Static mission-contract lint only |
| Miniature PR #87 | head 01a468d8045ad4e14782a4e5732d44b5455d01be, Open Draft | Control Center / local Laya Desk code candidate; stacked on an unmerged parent branch |
| Miniature PR #89 | head 4db8362807d31c930b06f9d66db4a898cb8dc2f1, Open Draft | Sequential autonomous coding-loop code candidate; base is PR #87 head |
| Four Wave 01 branches | All four refs point to 4db8362807d31c930b06f9d66db4a898cb8dc2f1 | Four prepared branch names, not four separate implementations |
| PR #89 comments | Two coordinator announcements only; no A/B/C/D CLAIM or HANDOFF message observed | No GitHub evidence of active worker sessions or completed handoffs |
| Main work-package backlog | 25 work-package records with status proposed | No durable task reservation service reflected in main backlog |

Important branch-base discrepancy: the PR #89 coordinator comment records 4db8362807d31c930b06f9d66db4a898cb8dc2f1 as the task start SHA, and the four actual Git refs point there. The Wave 01 guide records 5db5c4ebaf43173fd3e9b650941038f7b6d7886f in its current-task-start field. Refresh and correct the guide before dispatch. Do not choose a base from a stale document.

PR #94 is intentionally a parent mission. It does not automatically inherit PR #87/#89 code because it branches from main. The coordinator must selectively port accepted code from the stacked source PRs, with exact source SHA and tests. Do not merge the entire stacked branch without a path-by-path audit.

## 3. CI truth: what PASS proves and does not prove

Run 47350800337 completed one job named Validate mission manifest and entrypoint. The observed successful steps were:

1. Checkout exact PR merge candidate.
2. Run scoped git diff --check on workflow, script and schema paths.
3. Run scripts/mission/validate_mission.py.
4. The validator reported 9 roles, 7 waves and 32 tasks.

This is a valid CI pass for the static mission contract. It does **not** run the Python runtime tests, exercise SQLite under concurrent processes, validate a real DecisionReceipt instance against the JSON Schema, create a worktree, launch a worker, execute Docker, start a web server, exercise STOP, or prove restart recovery.

The validator currently checks JSON parsing, required top-level manifest keys, unique role/wave/task IDs, owner references, dependency references when supplied, safe defaults, the trace chain, required documents, DecisionReceipt schema structure and local links from START_HERE. It does not currently prove that the dependency graph is acyclic or that later waves cannot be dispatched before earlier-wave gates. It also does not execute JSON Schema validation against a set of positive/negative DecisionReceipt instances.

Keep CI labels specific: MISSION_CONTRACT_PASS is not RUNTIME_PASS or PARALLEL_WORKER_QUALIFIED.

## 4. Code-level findings in the existing PR #89 stack

The following findings refer to the current PR #89 source branch at head 4db8362807d31c930b06f9d66db4a898cb8dc2f1. They are code-review findings, not claims about code already present in Miniature main.

### 4.1 The autonomous loop is deliberately sequential

Source: src/inference_factory/control_plane/swarm.py

- AutonomousCodingLoop documents that workers execute one at a time.
- The loop checks the governor using fanout=1 and processes the first ready task before selecting another.
- The run receipt labels this execution as BOUNDED_SEQUENTIAL.
- The test suite uses MockWorker and MockEvaluator for the sequential happy path.

This is a useful bounded vertical-slice foundation, not a parallel swarm. Keep its explicit fan-out-one gate until the reservation and integration tests below pass.

### 4.2 Task leases exist, but path/interface reservations are not implemented

Sources:
- src/inference_factory/control_plane/scheduler.py
- src/inference_factory/ledger/store.py

AgentScheduler claims by task_id and worker_id. The current lease table has a primary key on task_id. It does not contain normalized repository path-prefix locks or interface/schema reservations. Two different tasks that both claim edits under the same mutable path can therefore obtain distinct task leases unless an additional conflict layer is implemented.

The mission contract describes path and interface leases, but that contract is not yet enforced by this scheduler.

### 4.3 The current lease acquisition needs an atomic concurrency fix

Source: EventStore.acquire_lease in src/inference_factory/ledger/store.py

The current operation reads the lease row and then performs an upsert that increments the fencing token. The read and upsert are not enclosed in one explicit BEGIN IMMEDIATE transaction or a single compare-and-swap statement. Two independent processes can race between the read and write. A unique task row prevents duplicate rows, but it does not by itself prove that two workers cannot both believe they acquired the same generation.

Required fix:
- acquire the SQLite write transaction before reading the lease row;
- check task status, active lease, path locks, interface locks and budget reservation inside that same transaction;
- allocate a new monotonically increasing fencing generation and claim ID;
- write the claim and reservation events in the same transaction;
- commit before returning the lease;
- retry only well-defined SQLITE_BUSY cases with a bounded policy.

For a cloud Postgres adapter, use transaction-scoped row locks/unique active-claim constraints and the same tested semantics. Do not create a second scheduler or ledger.

### 4.4 Fencing checks and the protected side effect are not atomic yet

Source: AgentScheduler.submit_attempt in scheduler.py and EventStore.fenced_write in store.py.

EventStore.fenced_write reads the current lease token before it starts BEGIN IMMEDIATE. That leaves a window where the lease can change between the token check and the write transaction.

In addition, submit_attempt calls fenced_write with a no-op callback, then appends attempt_submitted and transitions the task in separate operations. The actual result handoff is not covered by the same fenced transaction.

Required fix:
- BEGIN IMMEDIATE first;
- read and validate claim_id, lease_id, fencing_token, expiry and task state inside the transaction;
- append attempt_submitted, update task projection and reserve the artifact/patch handoff in that same transaction;
- commit the event and materialized projection atomically;
- reject any stale generation before exposing the Patch Bundle to integration.

The transaction must cover the protected effect, not merely perform a fenced no-op beforehand.

### 4.5 Heartbeat and release are not generation-fenced

Sources: EventStore.heartbeat_lease, EventStore.release_lease and AgentScheduler.heartbeat/release.

The current heartbeat/release interfaces identify a lease by task_id and worker_id, not by claim_id/lease_id plus fencing_token. If a worker identity is reused, an old process may address a newer lease belonging to the same worker_id.

Required fix:
- require claim_id, lease_id and fencing_token for heartbeat, checkpoint, release and submit;
- compare all identifiers against the active lease row in a transaction;
- record heartbeat/checkpoint/release events with sequence numbers;
- make stale heartbeats and stale releases fail closed;
- use a unique run/session identity per attempt, not worker_id alone.

### 4.6 Event log and materialized task state can diverge

Sources: AgentScheduler.transition and EventStore.rebuild_from_events.

The current transition appends a task_status event and then upserts the tasks projection separately. A crash between those writes can leave the event record and the materialized task row inconsistent until a rebuild occurs.

The existing rebuild_from_events reconstructs task status rows from task_registered and task_status. It does not reconstruct the full current reservation snapshot, path/interface locks, checkpoints, worktree ownership, heartbeat history, budget reservations or integration queue.

Required fix:
- atomically append the event and update the materialized projection;
- use an append-only event ledger plus a versioned current-state projection;
- provide a transactional outbox/inbox or equivalent durable dispatch record;
- rebuild/verify the projection from events;
- persist checkpoint, lease-generation and artifact pointers so the operator snapshot is recoverable after process restart.

At-least-once message/worker dispatch with idempotent handlers is the target. Do not claim exactly-once execution.

### 4.7 Budget usage is currently process-local

Source: src/inference_factory/control_plane/governor.py

BudgetGovernor stores Usage counters in a Python object and propagates child charges through the in-memory parent chain. This is useful for the current single-process runner, but it is not a durable shared budget reservation when multiple worker processes or hosts execute concurrently.

Required fix:
- atomically reserve a child budget before task dispatch in the canonical ledger;
- include token, output, model-call, tool-call, runtime, GPU-time and monetary limits;
- prevent concurrent workers from reserving beyond the parent mission envelope;
- record actual usage against the reservation;
- release unused reserved capacity idempotently;
- preserve an independent evaluator/integration reserve;
- make unknown provider pricing or entitlements block spend-bearing dispatch.

### 4.8 Worktree isolation is not OS sandboxing

Source: src/inference_factory/workers/hermes_worker.py and workers/hermes_runner.py.

The worker creates a linked Git worktree at the exact base SHA and places it outside the source checkout. This is useful filesystem/version isolation. The runner uses a restricted file-tool mode and produces an uncommitted candidate patch. It does not establish a hostile-code OS/container boundary by itself.

The Wave 01 plan itself correctly says Docker host tests use FakeDocker in ordinary tests and that real OS/container isolation requires a separate host qualification receipt. The E2E test uses FakeDocker and a patched Hermes function, and labels the result UNQUALIFIED_CANDIDATE. Preserve that label.

Required fix:
- separate per-task worktree from the OS sandbox boundary;
- qualify process, filesystem, network, CPU/RAM/PID/time limits and process-tree cancellation on the actual host;
- kill/reap the complete process tree or container on STOP/lease loss/timeout;
- keep normal CI offline and use an explicit, opt-in host qualification receipt for real Docker/container evidence;
- keep a task's Git branch, worktree ID and candidate artifact linked in the durable reservation record.

### 4.9 Artifact storage is not yet sized for massive ingestion

Source: EventStore.store_artifact in src/inference_factory/ledger/store.py.

The current SQLite artifacts table stores artifact bytes directly in a BLOB. This is acceptable for bounded local test artifacts, but it must not become the store for huge archive files, video/audio, full repository dumps or millions of chunk payloads.

Required fix:
- keep small bounded receipts/patches in SQLite if useful;
- store large immutable content in private content-addressed object storage;
- keep hashes, byte lengths, content type, ACL, metadata and object pointers in the ledger;
- verify upload hashes before advancing source/chunk checkpoints;
- apply retention and tenant quotas;
- never put raw personal archives or media into Git.

### 4.10 The current browser prototype is not a live cloud Command Center

Source: tools/laya_desk/krypton.js in PR #87.

The observed browser script reads only local GET endpoints /api/state, /api/functions and /api/tasks. It renders runtime/function/task summaries and a local UI. The inspected code does not establish a hosted Mission API, authenticated agent commands, server-sent events/WebSocket run stream, per-agent live inspector, remote workspace or durable cloud runtime.

Reuse its useful UI components, but wire them to the new authenticated APIs and actual session/lease events. Do not relabel the local prototype as a deployed cloud operator surface.

### 4.11 Chunking is currently a design contract, not an ingestion implementation

The new chunking document provides a good format-aware and incremental plan. The inspected PR #87/#89 changed-file lists do not contain a complete durable chunk-ingestion job pipeline.

Required first implementation:
- immutable source acquisition and hash verification;
- format-aware parser adapters;
- structural parent/child chunk records with exact offsets/timecodes;
- deterministic idempotency key: artifact hash + parser version + chunker version + operation + model revision + config hash;
- bounded CPU parsing queue and separate GPU admission for embeddings/reranking/ASR;
- durable per-chunk job states and checkpoints;
- batch persistence of content-addressed outputs and artifact receipts;
- incremental invalidation of changed chunks and affected parent summaries/functions;
- retry only failed/missing operations;
- no unbounded task/worker fan-out from a large backlog.

One million discovered records must not create one million active model requests. Logical work backlog, active CPU workers, queued model requests and active decode streams are separate quantities.

### 4.12 DecisionReceipt is a schema, not yet a running decision service

The current PR #94 contains schemas/decision_receipt.schema.json and a static validator. The validator verifies that the schema JSON parses and includes required structural fields; it does not validate real positive/negative receipt instances using a full JSON Schema validator or write append-only DecisionReceipt events through a runtime service.

Keep the decision model separate from operational records:
- EventEnvelope: each task, tool, worker, lease, heartbeat, checkpoint, budget and STOP event.
- ArtifactReceipt: saved source, chunk, patch, log, transcript or benchmark payload with hash and storage pointer.
- DecisionReceipt: a verdict about an explicit decision/subject, with alternatives, evidence references, reviewer, confidence, concise rationale, timestamp and policy version.

Not every heartbeat, chunk or tool call is a DecisionReceipt. Decisions are append-only; corrections create a superseding or conflicting receipt, never destructive edits.

## 5. Preserve the two user-proposed sequences as different layers

They are complementary, not competing.

### A. Data and execution lifecycle

ACQUIRE → PRESERVE ORIGINAL → VERIFY → PARSE → IDENTIFY → LINK → INDEX → RETRIEVE → TYPE-2 REVIEW WHEN TRIGGERED → BUILD AGENT CONTEXT → EXECUTE → PERSIST OUTPUTS/EVENTS/CHECKPOINTS → EVALUATE → WRITE DECISION RECEIPT WHEN A DECISION EXISTS → UPDATE CURRENT-STATE PROJECTIONS.

Persist the original before transformation. Persist candidate outputs and their hashes before asking an evaluator to accept them. Type-2 reasoning is selective; deterministic indexing and exact lookups must not invoke a model.

### B. DecisionReceipt

Decision ID → Decision Type → Subject IDs → Source IDs → Alternatives → Evidence → Verdict → Reviewer → Confidence/Calibration Version → Short Rationale → Timestamp/Policy Version → Supersedes/Conflicts/Human Approval.

Evidence references must point to exact source/message/artifact/hash and a locator. Store concise rationale, not hidden model chain-of-thought.

## 6. The correct tree/worktree architecture

Do not use one global mutable tree for all concerns.

- **One authoritative execution ledger:** Miniature owns mission/task/run/worker/lease/event/evaluation state.
- **Canonical domain/source owners:** Studious owns its RepoIntel/Web3 domain graph; Scaling Chrome Extensions owns its existing local Library/browser capture; Miniature references these through versioned, SHA-bound contracts. "Single source of truth" means one owner per data domain, not one physical database that duplicates every repository.
- **One hierarchical source tree per immutable artifact version:** source → artifact version → structural element → leaf chunk → parent summary → typed topic/entity/function links.
- **Multiple rebuildable indexes:** exact IDs, metadata/ACL, FTS/BM25, entity/alias, RepoIntel symbol/dependency graph, temporal and optional dense-vector indexes.
- **Multiple isolated code worktrees:** one task attempt per worktree/branch and explicit path/interface reservations.
- **One integration tree:** only M1-000 updates the parent PR branch, serially, after immutable Patch Bundle checks.

Indexes and summaries are disposable projections. Raw source occurrences, accepted decisions and historical task evidence are not disposable.

## 7. Priority implementation sequence

### P0 — Make claims and state safe before parallel fan-out

1. Implement transactional atomic TaskClaim acquisition in the existing EventStore/Scheduler.
2. Add repository-normalized path-prefix and interface/schema lease reservations.
3. Require claim_id, lease_id and fencing_token on heartbeat, checkpoint, release and result submission.
4. Move fencing validation inside the same transaction as the protected state/event/artifact handoff.
5. Atomically update event ledger and materialized projections; add outbox/idempotency and snapshot reconstruction.
6. Implement durable hierarchical budget reservations and actual-usage settlement.
7. Add crash/restart checkpoints and a process-tree/container STOP supervisor.
8. Add concurrency/fault tests before increasing fan-out.

### P1 — Qualify two real isolated coding workers

1. Run two workers with distinct task IDs, worktrees and non-overlapping paths.
2. Prove concurrent claims succeed for disjoint work and are denied for overlapping path/interface claims.
3. Expire/reassign one lease and prove the stale generation cannot heartbeat, release, submit or integrate.
4. Make both workers finish close together; prove the single integration writer serializes Patch Bundles without lost updates.
5. Run independent evaluator in a clean checkout and recover the same mission after process restart.
6. Only then change the runtime fan-out from 1 to 2; scale beyond that only after accepted-work throughput and evaluator capacity improve.

### P2 — Build resumable chunk ingestion and hybrid retrieval

1. Add durable idempotent ChunkJob records to the existing task/event control plane; do not add another scheduler.
2. Preserve source originals and metadata before parser execution.
3. Start with deterministic CPU parsing, structural chunks, hashes, offsets and SQLite FTS/BM25.
4. Add exact/entity/RepoIntel links and parent-child retrieval.
5. Measure optional vectors, RRF, rerankers, RAPTOR summaries and late chunking as separate benchmark arms.
6. Move large content to private object storage; use GPU only for workloads that require qualified models.
7. Test restart/resume, changed-source invalidation and large backlogs before media/full-history imports.

### P3 — Connect the browser operator surface

Wire Mission Control to live mission/task/agent APIs and an event stream. Show real run ID, claim/lease expiry, heartbeat, workspace, base SHA, changed files, patch hash, budget, last checkpoint and evaluator receipt. Expose read access broadly but keep write/launch/stop scopes separate.

## 8. Required acceptance tests before real parallel execution

- 100 concurrent claims for one task across independent connections/processes: exactly one current lease generation and one admitted owner.
- Two different tasks claiming overlapping normalized path prefixes: conflict rejected.
- Two tasks claiming different files/interfaces: both may proceed.
- Concurrent duplicate claim/webhook delivery: same idempotent claim result, no duplicate worker.
- A stale worker using the same worker_id but old claim_id/fencing token cannot heartbeat, release, submit or publish.
- Lease expiry and reassignment increments generation; old Patch Bundle is rejected.
- Crash between event append and projection update cannot produce divergent committed state.
- Budget reservation by concurrent workers cannot exceed parent mission envelope.
- Process kill/restart restores task status, lease state, worktree references, checkpoints, event sequence and artifact pointers.
- STOP rejects future tool calls and terminates the full process/container tree, not only the top-level CLI process.
- Patch outside owned path or against wrong base SHA is rejected.
- Two actual worker sessions overlap in wall-clock time with distinct run/worktree IDs.
- Two worker patches integrate serially with no lost updates and an independent clean-checkout evaluator.
- Chunk jobs survive crash, resume idempotently, preserve source offsets/hashes and process only changed/missing work.
- Million-record backlog remains queued/lazy; it does not spawn a million live workers or model generations.
- CI validates the manifest DAG for cycles and wave ordering, plus positive and negative DecisionReceipt instances.

## 9. Explicit non-goals for this foundation pass

- No new global memory product or vector database before the typed-ledger/FTS baseline is benchmarked.
- No mandatory RAPTOR, LlamaIndex or Unstructured dependency until corpus benchmarks justify it.
- No GPU requirement for source hashing, parsers, exact/FTS retrieval or deterministic checks.
- No multi-GPU or cross-vendor shared-memory assumption.
- No unattended cloud spend, model download, GPU provisioning, deploy or auto-merge.
- No wallet signing, transaction sending, borrowing or live financial execution.
- No hidden capture of personal browser, microphone, desktop or clipboard.
- No claim that four prepared Git branches represent four active agents.

## 10. Decision for the next implementation PR wave

The next coding wave should begin with the existing W2-01 owner M1-000 and M1-008 independent evaluator, but it should be split into reviewable tasks inside the existing parent mission:

- RES-01 — atomic task + path/interface claim transaction;
- RES-02 — generation-fenced heartbeat/release/submit and atomic result handoff;
- STATE-01 — event/projection transaction, checkpoint, snapshot and restart reconstruction;
- BUDGET-01 — persistent hierarchical budget reservations/settlement;
- STOP-01 — process-tree cancellation and out-of-band halt receipt;
- PAR-01 — two-worker overlap, contention, stale-generation and no-lost-update tests.

After these pass, implement CHUNK-01 through the same scheduler/ledger: durable idempotent chunk jobs, source artifact references, structural chunk lineage, resumable checkpoints and CPU/GPU admission separation.

Do not add another architecture document before these tasks have an implementation, tests and independent receipts.
