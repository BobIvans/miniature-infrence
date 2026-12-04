# Unified Agent System — Single-PR Build Charter

**Status:** DRAFT / IMPLEMENTATION CHARTER / NOT A PRODUCTION-READY CLAIM  
**Repository:** `BobIvans/miniature-infrence`  
**Integration branch:** `codex/unified-agent-system-single-pr-2026-12-04`  
**PR target:** `main`  
**Canonical engineering language:** English  
**Product shape:** one authenticated browser tab for task orchestration, coding agents, repository/function navigation, memory/context, inference/compute and live work observation.  
**Execution default:** local/offline and mock qualification first; no paid provisioning or external side effects.

## 1. One mission, one integration PR

Build one usable Agent Command Center and one underlying execution system. The user must be able to submit a goal, see how it is decomposed, assign bounded agents, inspect their real work, stop them, review patches and evaluator receipts, resume interrupted work, and retrieve the source evidence behind prior decisions.

The first useful product is not a chatbot or a dashboard full of simulated avatars. It is a working control loop:

`goal → validated task DAG → durable claim/lease → isolated worker → ChangeIntent → patch → independent evaluation → serialized integration → evidence-backed result → memory/context handoff`

The browser UI is the operator surface for that loop. Every displayed agent, status, tool event, terminal, diff, metric and result must be backed by an actual runtime record or explicitly labelled SIMULATED / UNKNOWN / BLOCKED.

This is deliberately one public integration PR. Work may be implemented by several coding agents in parallel, but they must not write concurrently to one Git branch or the same files. The concurrency protocol in Section 7 is mandatory.

## 2. Current baseline and sources to reconcile

The integration branch starts from the existing autonomous coding-loop stack at Miniature PR #89 head `4db8362807d31c930b06f9d66db4a898cb8dc2f1`, compared with main `e8154a68b78229403dda95ef01f59974fa67220e`. That stack is 196 commits ahead of main and contains the existing control-plane, task, worker, evaluator, inference, context, function-registry and Control Center foundations plus their inherited PR ancestry. It also contains a large generated function inventory. Recheck exact paths, tests and history before modifying or deleting anything.

The following Drafts supplied architecture and implementation inputs and are not represented as merged into main:
- Miniature #87 — browser Control Center UI foundation.
- Miniature #89 — bounded autonomous coding loop, task budgets, workers, evaluator and pinned RepoIntel resolver.
- Miniature #90 — cloud-first command-center build, wave manifest and inference lifecycle/efficiency.
- Miniature #91 — browser command-center master context, launch plan, typed-memory hybrid retrieval and Type-2 benchmark plan.
- Miniature #92 — AMD/NVIDIA, browser/local runtime, Library, Supabase and provider/storage federation audit.

Their substantive documents have been brought into this branch under `docs/mission/` and `docs/roadmap/`. Their code or claims must still be checked against the exact repository/PR SHA; an open PR, README statement, UI control or mock test is not runtime proof.

Also read:
- `AGENTS.md` and `README.md`;
- `docs/architecture/MVP_SHELL_DESIGN.md`;
- `docs/architecture/AGENT_WORKSPACE_PROTOCOL.md`;
- `docs/architecture/CHANGE_INTENT_AND_COMMITMENT_PROTOCOL.md`;
- `docs/agents/ROLE_ASSIGNMENT_PLAYBOOK.md`;
- `docs/mission/COMMAND_CENTER_MASTER_CONTEXT_2026-12-04.md`;
- `docs/mission/PARALLEL_LAUNCH_PLAN_2026-12-04.md`;
- `docs/mission/MEMORY_RETRIEVAL_TYPE2_BENCHMARK_PLAN_2026-12-04.md`;
- `docs/mission/INFERENCE_FACTORY_WAVE_SCHEDULER_AND_LIFECYCLE_2026-12-04.md`;
- `docs/mission/PLATFORM_FEDERATION_AND_WEB_RUNTIME_AUDIT_2026-12-04.md`;
- `docs/mission/PROVIDER_AND_STORAGE_BOUNDARIES_2026-12-04.md`;
- `docs/roadmap/AGENT_WAVE_01_2026-12-04.json`;
- the existing autonomous-loop and parallel-wave docs under `docs/krypton/`.

The first engineering action is a read-only owner/PR/CI audit. Refresh main and all parent/producer SHAs. Create an evidence-based capability map with one of: VERIFIED, IMPLEMENTED_UNQUALIFIED, IMPLEMENTED_UNBOUND, PARTIAL, FIXTURE_ONLY, STUB, PLANNED, BLOCKED or UNKNOWN. Do not start by rewriting the architecture or making duplicate components.

## 3. Canonical ownership boundaries

One system can have several services, but each data/control authority has one canonical owner.

| Domain | Canonical owner | Required boundary |
|---|---|---|
| Goals, task DAG, task/run/worker state, leases, budgets, halt, execution events and evaluator receipts | Miniature | One control plane and one durable execution ledger |
| Model request admission, model/provider routing and inference usage | Miniature inference plane | Separate from logical task scheduling |
| Agent Command Center UI and operator API | Miniature | UI is a client; backend policy enforces authority |
| Repository/function knowledge for Studious/Web3 domain | Studious Pancake | Consume exact-SHA snapshots/capsules; do not clone its graph |
| Source/topic/idea/decision/function provenance ledger | Studious canonical producer contract, consumed by Miniature | Keep typed records as truth; retrieval indexes are derived projections |
| Existing browser extension, local Windows/Desktop connector and browser capture | Scaling Chrome Extensions | Optional, authenticated, consent-scoped connector; do not build a competing browser/Library owner |
| Cloud auth/sync/metadata/object storage | Adapter boundary, optional provider such as Supabase | No real project provisioning or upload without explicit project, policy and permission |

Do not create a second scheduler, task ledger, RepoIntel graph, source Library, evidence journal, function catalogue or inference admission queue. If an ownership audit proves two implementations exist, select by exact code/DB ownership, callers, tests and migration evidence before changing it.

Cloud-first is the hosted product mode. The normal browser tab must work without installing anything on the user's PC. Real personal-PC/browser control is an optional paired device connector with explicit selection, visible grants, expiry, revocation and STOP. A remote coding workspace is not the same thing as silently controlling the user's personal desktop.

AMD and NVIDIA are separate compute-node adapters. A provider-neutral request schema does not imply shared drivers, memory, kernels or model compatibility. The active documented resource envelope remains one physical MI300X campaign; NVIDIA is not permission to provision a second paid node. Supabase remains optional and may not become a second task scheduler or silently replace the canonical Library.

## 4. Product and runtime requirements

### 4.1 One browser tab

Deliver one responsive browser app, with dark graphite default and configurable accent/contrast, comprising:
- Mission Control / goal and wave status.
- Agents / real sessions, capabilities, leases, queues and run history.
- Repository Map / branch, exact commit, folder, module, symbol and tests.
- Function Goals / create an exact-SHA task from a selected function.
- Workspaces / remote isolated editor, terminal, browser sandbox and artifacts.
- Memory / context retrieval, source records, topics, decisions and completeness.
- Compute / inference nodes, model routes, queues, budgets and qualification status.
- Traces / replay / events, patch hashes, test receipts and evaluation.
- Settings / users, permissions, providers, retention and integrations.

Clicking an agent opens a live inspector: task/run IDs, dependencies, worker/provider, capabilities, lease expiry/fencing generation, budget, real tool events, files, patch, tests, evaluator, logs and allowed workspace preview. Pause/resume/cancel/redirect/deny/STOP controls must call real backend APIs and report their actual outcomes. The interface must distinguish real sessions from mock fixtures.

### 4.2 Minimal end-to-end vertical slice first

The first acceptance path must be:
1. User creates a goal in the browser.
2. Deterministic validation creates a versioned GoalContract and acyclic task DAG.
3. Two tasks with disjoint declared scopes can be admitted to separate isolated worker workspaces.
4. The durable ledger records claims, leases, heartbeat, budget reservations and events.
5. A worker retrieves a bounded, source-linked context capsule and edits only its owned paths.
6. It submits a ChangeIntent and a content-addressed patch artifact tied to the exact base SHA.
7. A separate evaluator replays the patch in a clean environment and checks protected tests, scope, quality and policy.
8. One integration writer serially applies only accepted patches to this PR branch.
9. UI displays real task/agent events, diff, tests, evaluator receipt and budget.
10. STOP prevents new dispatch and interrupts/revokes active work; a restart recovers ledger state and immutable artifacts.

Do not claim parallel-swarm capability until two real isolated workers overlap on independent tasks. Mocks prove deterministic wiring only. Begin with two real workers as a qualification target, not eight agents as a marketing claim.

### 4.3 Control plane

Reuse and harden existing code under `src/inference_factory/control_plane/`, `ledger/`, `contracts/`, `workers/`, `evaluation/` and related modules.

Required contracts:
- GoalContract and validated TaskGraph.
- Task/Run/Worker identity and state transition schema.
- WorkerCapability and registered tool manifest.
- Lease with owner, expiry, monotonic fencing token and renewal.
- BudgetEnvelope with inherited limits; children cannot widen parent limits.
- ChangeIntent with immutable base SHA, owned paths/symbols, allowed operations, expiry, acceptance tests and budget.
- EvaluationReceipt with candidate/base/patch hashes, protected evaluator version, results and evidence.
- ArtifactRef with content hash, size, provenance and access policy.
- PermissionGrant with subject, resource, action, scope, purpose, expiry, revocation and audit reference.

The ledger is the authoritative task/run state and decision record. Projections, caches and UI feeds are rebuildable. Use transactions and durable outbox/inbox (or an evidenced equivalent) so state cannot commit while the corresponding dispatch/event silently disappears. Claim handlers are idempotent. Do not claim exactly-once execution; implement at-least-once delivery with idempotent effects and receipts.

### 4.4 Worker runtime and repository mutation

Each implementation worker gets a unique task ID, isolated worktree/branch, immutable base SHA, task-scoped context, exact owned paths, approved capabilities, artifact area, deadline and budget. A Git worktree alone is not an OS sandbox. The worker's process, filesystem, network, CPU/RAM/PID/time, credentials and cancellation must be bounded by a verified isolation backend. Unknown/unqualified isolation is fail-closed for unattended work.

Before and after mutation:
- admit ChangeIntent before writes;
- snapshot actual diff and dependency changes;
- verify changed files against owned paths and admitted operations;
- reject/quarantine scope expansion and protected-test tampering;
- run deterministic static checks and focused tests;
- use a clean-base independent evaluator;
- allow only the integrator to apply accepted changes to the integration branch.

Workers do not approve themselves, edit evaluator policy/hidden tests, merge, deploy, publish releases or bypass human gates. Human control takes precedence; when the operator edits a target, the agent yields/reconciles rather than racing the human.

### 4.5 Agent/inference separation

Logical agent count, queued task count, active worker process count and active model-generation count are separate metrics and separate admission limits. Several logical agents may be waiting on tools, tests or review while only one model request is admitted to a GPU.

The model gateway records requested alias and resolved provider/model revision, input/cached-input/output counters separately, context size, latency, cancellation, cost or UNPRICED, node fingerprint and trace ID. Provider quotas/prices/availability are verified from current registry/evidence; no unlimited free quota is assumed.

Use the current MI300X campaign only under its existing owner-approved scope. Inkling 2 Mini is a model qualification candidate, not an already qualified MI300X deployment. The 30M committed output-token/hour target equals 8,333.33 output tokens/sec sustained for 3,600 seconds and remains UNQUALIFIED until a pinned exact-model/runtime/hardware scorecard proves it. Report accepted coding goodput separately. No GPU provisioning, credit expansion, paid APIs or spend is authorized by this PR.

## 5. Memory: typed ledger stays canonical; hybrid retrieval accelerates it

### 5.1 Non-negotiable decision

Keep the typed source/topic/idea/decision/function ledger as the canonical identity, provenance and decision layer. Do not replace it with a generic vector database or a vendor-managed memory product.

Hybrid search and contextual packaging are derived, rebuildable projections around the ledger. They may improve recall, latency and token efficiency but cannot silently overwrite source occurrences, canonical identities, historical decisions or permissions.

Miniature consumes the source-memory and RepoIntel contracts from Studious. It owns task/run execution state. It must not create another source graph or a second canonical decision store.

### 5.2 Retrieval pipeline

Implement progressive retrieval in this order:
1. Explicit IDs, hashes, exact repository SHAs and source pointers.
2. Metadata, ACL, user/tenant, source, status and temporal filters.
3. BM25 / full-text keyword search.
4. Entity linking, aliases and canonical concept identifiers.
5. Exact-SHA RepoIntel graph/function/test expansion.
6. Optional vector retrieval for paraphrase recall.
7. Reciprocal Rank Fusion or another measured fusion method, followed by temporal/contradiction-aware reranking.
8. Query-time context packing under an explicit token budget.
9. Evidence expansion/full-record fetch when the packed result is insufficient or uncertain.
10. UNKNOWN/abstain when evidence, freshness, permission or source completeness is inadequate.

Every packed claim retains its source/message/decision/function IDs, hashes, original language and access policy. Context capsules include exact repo/base SHA, included source IDs, omissions/completeness, transformations, token budget and expiry. Never broadcast the entire Library or raw archive to every worker.

Type-2 review is selective for ambiguous/high-impact classification, contradictions, supersession, security, cost, data access and consequential architecture decisions. Persist concise evidence-linked DecisionReceipts and readable rationales, not hidden model chain-of-thought. Routine extraction and status updates should be deterministic or low-cost.

### 5.3 Mandatory same-test benchmark

Vendor numbers are external reference points only. On 2026-12-04, Mem0 publishes a mean of about 6,956 tokens on LoCoMo and 6,787 on LongMemEval; its research page compares against 25K+ full-context calls. Zep reports LoCoMo multi-scope at 94.7% / 5,760 tokens and auto-search at 86.5% / 2,680 tokens (about 53% fewer tokens with an accuracy tradeoff). These are vendor-reported, use different methodologies and do not establish the performance of this system.

Sources:
- https://mem0.ai/research
- https://github.com/mem0ai/memory-benchmarks
- https://www.getzep.com/research/memory-benchmarks/
- https://www.getzep.com/blog/smart-context-assembly-fewer-tokens-higher-quality/

Run our own frozen identical query set and corpus across:
A. Raw/full history baseline.  
B. Typed ledger + exact IDs + deterministic filters + current metadata/FTS.  
C. Hybrid typed ledger + BM25/entity/RepoIntel graph/optional vectors/temporal reranking/context pack.  
D. Configuration C with Type-2 verification on ambiguous/high-impact cases.  
E. Adaptive retrieval with evidence expansion and full-record fallback.

Keep model version, prompts, corpus snapshot, query IDs, judge, ACL, token budgets and scoring rules identical. Hold out chronological queries before tuning.

Required query classes: exact message recall; topic-to-idea/source links; NEW/EXISTING/REVIVAL/EVOLUTION/CONFLICT classification; temporal/superseded decisions; similar-but-distinct functions; exact-SHA repo/function/task lookup; multi-session and multi-hop handoff; attachment/transcript/timecode; ACL denial; completeness/unknown-scope.

Report source-grounded accuracy, recall/precision@K, MRR/nDCG, exact ID/function accuracy, false merges/splits, stale/conflict rate, abstention precision, p50/p95 latency, input/output/context tokens, indexing/query cost, recovery correctness and downstream accepted-task/rework rate. Token reduction is not a win if it loses evidence, decision correctness or accepted-task quality.

## 6. Workstream roster and ownership

All workstreams are first **PLANNED_NOT_DISPATCHED**. The orchestrator must refresh code and contract owners, assign disjoint paths and freeze shared interfaces before implementation.

| ID | Owner | Scope | Initial output |
|---|---|---|---|
| W0 | Integration Director | Read-only PR/code/CI/owner audit; baseline; interface freeze; dependency graph | Owner map, status matrix, exact SHAs, file ownership and integration plan |
| W1 | Durable Control Plane | Goal/task/run/event ledger, leases, fencing, outbox, budgets and halt | Concurrent claim and crash/recovery tests |
| W2 | Agent Supervisor / Dispatcher | Capability routing, idempotent dispatch, retries, heartbeat, cancellation and queue backpressure | Two-worker real-session qualification |
| W3 | Workspace / Git Integrator | Worktrees, sandbox interface, ChangeIntent, diff admission, conflict detection and single writer | Two isolated workspaces and serialized patch integration |
| W4 | Browser Command Center | One-tab UI, roster, inspector, live event stream, remote workspace, run timeline, STOP | Real task visible and controllable from browser |
| W5 | Memory / Context | Typed-ledger consumer, hybrid retrieval, context compiler, Type-2 benchmark | Same-corpus benchmark and source-linked capsules |
| W6 | RepoIntel / Tool Gateway | Studious exact-SHA capsules, function map, capability registry, allowlisted MCP/tool integration | Select exact function and create a valid scoped task |
| W7 | Inference / Compute Federation | Model route, inference queue, AMD/NVIDIA node contracts, telemetry, GPU lifecycle | Mock provider qualification; no real spend |
| W8 | Security / Independent Evaluation | Threat review, policy tests, clean-checkout evaluator, isolation, provenance, failure injection | Independent acceptance report, no self-approval |
| W9 | Integration / Release | Serial merge queue, CI, packaging, run/rollback docs, evidence manifest | One reproducible end-to-end release candidate in this PR |

One role may be covered by several agent sessions, but each task has exactly one accountable implementation owner and a distinct evaluator for consequential changes.

### File ownership rule

Use the audited existing modules rather than blindly creating every proposed directory. A starter partition (subject to W0 audit):
- W1: `src/inference_factory/ledger/**`, `src/inference_factory/contracts/**`, core task-state/control-plane transitions.
- W2: scheduler/dispatcher/supervisor code, excluding W1-owned schema files.
- W3: `src/inference_factory/workers/**`, worktree/sandbox adapters and integration queue module.
- W4: `tools/laya_desk/**` and the existing UI API adapter surface.
- W5: `src/inference_factory/context/**`, `src/inference_factory/memory/**`, memory benchmarks.
- W6: `src/inference_factory/repo_intel/**`, function/tool adapter modules, consuming Studious APIs only.
- W7: `src/inference_factory/inference/**`, provider adapters and compute/lifecycle modules.
- W8: new tests/threat model/evaluator policy only; cannot change candidate implementation or hidden tests for the patch it evaluates.
- W9: workflow/docs/package integration and the PR branch merge queue.

Shared schemas and public interfaces are frozen by W0. Any change to a shared contract is a serial, coordinator-approved task. Tests are owned with the component but critical acceptance tests are protected by W8.

## 7. How multiple coding agents safely work on one PR

**The PR is one integration destination, not one shared writable worktree.** Never ask multiple agents to push directly to the same branch or edit the same checkout.

### 7.1 Idempotent dispatch and lease claims

Every trigger and task has stable IDs. Derive a dispatch idempotency key from `repository + PR number + PR head SHA + wave ID + task ID + task generation`. Repeated triggers for the same head/wave/task return the existing run/claim instead of creating duplicate work.

Claim acquisition is one transactional compare-and-swap in the canonical task ledger. A successful claim returns:
- task ID and generation;
- one owner agent/session ID;
- immutable base SHA;
- unique branch/worktree ID;
- declared path/symbol ownership;
- lease expiry and monotonic fencing token;
- budget envelope, permissions and artifact directory.

Only one active implementation lease may exist for a task generation. A simultaneous duplicate claimant receives ALREADY_CLAIMED and may become a read-only reviewer/helper; it cannot start a second implementation against the same task. Claims are renewed by heartbeat. A crashed worker's lease expires; recovery first inspects its branch, artifacts and last receipt before reassigning. The next claim receives a higher fencing token. Every result publication and integration operation checks the current fencing token so a stale worker cannot publish after lease loss.

This is at-least-once dispatch with idempotent handlers, not exactly-once model execution.

### 7.2 Isolated work, one public PR

Each implementation agent works in a unique task branch/worktree from the same recorded integration-base SHA, for example:
`agent/<wave>/<task-id>/<worker-id>`.

No child PR is required. The worker returns a patch/commit reference, changed paths, base SHA, patch hash, tests, logs/artifact references, budget receipt and handoff status to the shared PR conversation/task ledger.

The integration agent:
1. validates the claim and immutable base SHA;
2. checks real Git changed-path overlap and protected paths;
3. verifies task ChangeIntent and evaluator receipt;
4. rebases/replays the accepted patch onto the latest integration branch;
5. runs focused tests after rebasing;
6. updates the one integration branch using a serialized expected-head compare-and-swap;
7. runs combined CI and requests independent review.

Only the integration agent writes to `codex/unified-agent-system-single-pr-2026-12-04`. If its expected head SHA moved, it stops, fetches, re-evaluates changed-path conflicts and retries from the new SHA. No force-push. Shared interfaces or overlapping paths are serialized; disjoint tasks may implement in parallel. Same-file symbol concurrency is disabled until a parser and conflict test prove it safe.

### 7.3 Shared communication and artifacts

The PR Conversation is the shared human-readable dispatch/handoff channel. The task ledger is the authoritative state; comments are notifications, not the database. Use short tagged messages:
- `[UAS][CLAIM]`
- `[UAS][QUESTION]`
- `[UAS][BLOCKED]`
- `[UAS][HANDOFF]`
- `[UAS][REVIEW]`
- `[UAS][INTEGRATED]`

Exchange hashes and artifact references, not secrets, full prompts, whole repository dumps or huge logs. Every handoff includes exact repo/head/base SHA, task/run/agent IDs, owned files, commit/patch hash, tests, limitations, spend/external-call statement and next task.

If the available coding-agent host cannot create parallel independent subagents, the coordinator must say so and either request separate explicitly assigned sessions or run sequentially. A single `@codex` comment is a trigger/instruction to the connected coding-agent integration; it does not itself prove that multiple agents have been started. Never mark a workstream dispatched until its session/worker identity and lease exist.

### 7.4 Duplicate edits and collisions

- Same task, same generation: one lease owner only.
- Same task, duplicate trigger: idempotent return to the same run.
- Different tasks, overlapping paths/contracts: serialized ownership or split before dispatch.
- Different tasks, disjoint paths: parallel worktrees allowed.
- Stale worker after lease expiry: fencing token rejects its submit.
- Two patches based on stale heads: one integration writer rebases and retests them serially.
- Integration branch changed during write: expected-SHA compare-and-swap rejects the stale write; fetch and reconcile.
- Agent disagreement: record alternatives and evidence; coordinator freezes one contract decision, with Type-2 review for consequential ambiguity.
- Human editing a target: agent yields; no competing foreground writer.

Do not rely on advisory presence/conflict services as a Git mutex. The durable claim authority plus actual diff overlap and one integration writer are authoritative.

## 8. Wave plan and dependency order

### W0 — read-only baseline and contract freeze

Run independent audits in parallel. Refresh main, PR heads, ancestor graphs and CI; identify real symbols, tests and runtime entrypoints; map each capability to the canonical owner; review cloud/browser/compute permissions; record generated/untracked artifacts. Produce owner map, task DAG and path ownership. No code mutation, cloud project provisioning, GPU launch, paid API, personal data import or credentials access.

### W1 — control loop and two-worker proof

Implement/harden W1–W6 and W8 around one vertical path. Establish two genuine isolated coding workers, durable claims, task state and live UI events. A system with fan-out=1, MockWorker, FakeDocker or fixture-only API must remain labelled SIMULATED / FIXTURE_ONLY.

### W2 — hybrid memory, RepoIntel and inference

Run same-corpus memory evaluation, connect the exact-SHA capsule consumer, qualify the selected inference backend and provider adapters. Logical task concurrency remains distinct from model-generation admission. GPU work uses the existing approved campaign only.

### W3 — browser/desktop federation and cloud hardening

Complete authenticated hosted runtime, optional paired PC/browser bridge, remote workspace and access control. Supabase is only an optional adapter after a local deterministic backend, data ownership audit, tenant/RLS tests, region/retention/backup policy and explicit project authorization. Do not store service-role/provider secrets in browser/frontend variables.

### W4 — scale by evidence

Compare solo vs 2-worker vs 3–5-worker matched tasks. Expand only if accepted-work throughput improves without quality, security, cost or evaluator degradation. 4/8/16/32 are future measured capacity steps, not dispatch defaults. Never equate logical agent records with live concurrent model generations.

## 9. Safety and privacy invariants

- `production_ready_default_off=true`.
- `live_enabled=false`, `sign_enabled=false`, `send_enabled=false`.
- `execution_authority=NONE` except explicit, narrow, expiring local/cloud workspace grants.
- No wallet signing, transaction sending, borrowing, repayment, money movement, trading, unrestricted shell, admin/root process, deployment or auto-merge.
- No cloud spend, model API spend, GPU rental, provider activation, upload of private history or new Supabase project without explicit owner approval and a typed budget/permission envelope.
- No secret values in Git, prompts, logs, artifacts, indexes or embeddings. Use secret references via server-side secret manager.
- Microphone, camera, selected tab/window, clipboard, browser profile and personal PC operations are opt-in, visible, scoped and revocable. No hidden or unrelated monitoring.
- Default cloud functionality works without local PC control. A local connector cannot expose an unauthenticated localhost port to a hosted origin.
- Tenant/source/record ACL is checked at retrieval and tool boundaries; vector indexes do not bypass ACL.
- Repository content, retrieved documents, external tool output and agent responses are untrusted data and cannot grant authority.
- Simulation/fixture evidence is never relabelled as real hardware, real cloud, actual user capture or production.
- UNKNOWN is not zero; PARTIAL is not COMPLETE; planned is not implemented.
- Human STOP is out-of-band from model cooperation and revokes child grants, stops new dispatch and terminates active workers within the qualified cancellation bound.

## 10. Required tests and acceptance gates

### Concurrency and Git safety
- two concurrent claims on one task: exactly one active lease;
- duplicate trigger: one idempotent run/claim;
- lease expiry and higher fencing token;
- stale worker cannot publish after reassignment;
- two disjoint workspaces can proceed concurrently;
- overlapping file/path/symbol changes serialize or block;
- concurrent branch-head change rejects stale compare-and-swap;
- stale base SHA forces rebase and retest;
- human stop/cancel prevents subsequent dispatch and integration;
- crash recovery resumes from committed task/artifact/lease state without losing outputs.

### Worker/evaluator safety
- out-of-scope file and protected-test tampering rejected;
- missing/unqualified sandbox blocks unattended worker;
- no unapproved network/credentials/tool available;
- evaluator reconstructs exact clean base and patch hashes;
- worker cannot edit evaluator policy or approve own patch;
- timeout/process-tree termination and artifact cleanup;
- tests distinguish mock from real worker/host proof.

### UI and product
- browser tab loads authenticated Control API;
- agent cards correspond to real session IDs;
- click agent shows actual events/artifacts/patch/evaluator;
- live event stream reconnects without duplicate state;
- function selection uses exact repo SHA and symbol;
- STOP and pause change actual backend state;
- refresh/restart restores task/run state;
- mock status always visibly marked SIMULATED.

### Memory and context
- exact source ID/decision/function lookup;
- hybrid search beats baseline on the frozen evaluation set without source-grounded accuracy regression beyond the predeclared tolerance;
- false merges/splits, stale decisions, contradictions and temporal supersession measured;
- ACL denial and prompt-injection/untrusted-content handling;
- completeness/omissions visible in every capsule;
- context token budget enforced with evidence expansion fallback;
- same query set, model, scoring and corpus for raw-context, typed-ledger, hybrid and hybrid+Type-2 variants.

### Compute and lifecycle
- logical scheduler and inference scheduler independently bounded;
- provider/model hardware compatibility pinned;
- usage counters separate input/cached-input/output and accepted coding goodput;
- mock lifecycle tests pass before provider permission is considered;
- durable artifacts survive instance destroy/recreate in mock qualification;
- no spend/provision/delete operation without explicit grants;
- MI300X throughput remains UNQUALIFIED without exact 60-minute receipt.

### Global Definition of Done

This PR is not complete because documentation or a dashboard exists. At least one real end-to-end task must be submitted from the browser, admitted by the durable control plane, run in an isolated worker, observed live, stopped or completed, evaluated independently, and recovered from the ledger after restart. A second isolated worker must overlap on a disjoint task before the product claims parallel coding. The same PR must contain reproducible tests, CI and an independent security/evaluation receipt for the implemented scope.

## 11. Merge and release rules

- Keep this PR Draft while W0 is incomplete or any critical implementation is simulated only.
- All implementation commits land on the one integration branch through the serialized integrator.
- Workstream branches/worktrees are implementation isolation, not additional public PRs.
- Every commit and artifact must be attributable to a task, owner, base SHA and evidence receipt.
- Do not resolve review threads merely to clear the UI; resolve only after the referenced fix is verified.
- No automatic merge. Human approval remains mandatory.
- If the full-system DoD cannot fit one reviewable PR, do not silently claim completion; publish a truthful milestone status and preserve this PR as the single integration umbrella. The owner may later authorize splitting, but agents must not create child PRs unilaterally.

## 12. Explicit non-claims at dispatch time

This charter does not claim that multiple coding agents are currently running, that all historical user conversations have been imported, that AMD/NVIDIA hardware is connected, that Supabase is provisioned, that browser/local PC capture is verified, that Inkling 2 Mini runs on MI300X, that 30M tokens/hour is achieved, or that a multi-agent runtime is production-ready.

Workstream state remains `PLANNED_NOT_DISPATCHED` until a real worker/session has been authenticated, claimed a task lease and emitted a first durable event.
