# Platform Federation and Web Runtime — Audit-First Integration Mission

**Date:** 2026-12-04  
**Target:** Browser Command Center  
**Status:** agent execution handoff; current interfaces must be re-audited before implementation  
**Stack parent:** Miniature PR #91  
**Product branding:** undecided. The name Laya may remain an internal legacy code namespace, but must not be used as the new product brand unless the owner explicitly decides so.

## 1. Goal

Determine and implement the shortest real route to one browser tab that controls the existing agent execution shell, local computer runtime, repository intelligence and heterogeneous inference nodes.

The target architecture combines:

- Miniature as the single agent/control/inference scheduler and evaluator;
- existing local browser/desktop/Library capabilities from Scaling Chrome Extensions;
- Studious Pancake as the Web3/flashloan domain and RepoIntel evidence owner;
- AMD ROCm and NVIDIA CUDA compute adapters;
- an optional Supabase-backed account/sync/metadata layer;
- an internal Library/Context subsystem that preserves English normalized metadata and original-language source text.

Do not create a new product brand, duplicate scheduler, duplicate Library, duplicate RepoIntel graph or second canonical task ledger.

The first result must prove that a new coding agent can inspect the complete system using deterministic repository/context tools, identify actual reusable owners, and implement a browser-visible vertical slice without asking the user to repeat this mission.

## 2. Current audit anchors — re-check all before coding

### Miniature Inference Factory

Main baseline at time of initial audit: e8154a68b78229403dda95ef01f59974fa67220e. Re-fetch current main before any work.

Existing PRs:
- #87 Chrome Control Center / Krypton UI: https://github.com/BobIvans/miniature-infrence/pull/87
- #89 bounded autonomous coding loop: https://github.com/BobIvans/miniature-infrence/pull/89
- #91 mission, memory, wave scheduling and GPU lifecycle contracts: https://github.com/BobIvans/miniature-infrence/pull/91

PR #87 currently contains:
- docs/krypton/KRYPTON_CONTROL_CENTER_UI_01_2026-12-03.md
- src/inference_factory/laya/desk.py
- tools/laya_desk/index.html
- tools/laya_desk/krypton.html
- tools/laya_desk/krypton.js
- tools/laya_desk/krypton.css
- tests/test_krypton_control_ui.py

The existing Laya Desk server binds to loopback only. The Control Center prototype is served at http://127.0.0.1:8765/krypton.html. It reads GET /api/state, GET /api/functions and GET /api/tasks. It does not expose a task POST from the Control Center page. Its task links return to the existing planner. GPU metrics, HBM throughput, committed output rate and accepted-code goodput are not connected in the UI prototype. AMD ROCm and NVIDIA CUDA readiness rows exist but are currently Not connected.

Treat this as a useful existing prototype, not a completed hosted web application or remote PC-control plane.

Miniature also has:
- Task 001 / Task 002 agent shell and single-MI300X factory owner;
- INF-074/075/076 workload replay, profiler and accepted coding goodput;
- INF-081 long-horizon memory/context/evidence fidelity;
- INF-082 operator control surface and safe intervention;
- one canonical Goal/Task/Lease/EventStore/worker/evaluator design.

### Scaling Chrome Extensions

Current-main audit anchor initially inspected: 2bda32d0b3b51ceb98db09fb1591100a843fabff. Re-fetch before work.

Paths inspected:
- content-lab/repo_context.py
- content-lab/repo_inventory.py
- local-agent/site_adapter.py
- one-click-context/site-adapter.js
- one-click-context/
- desktop/

README and existing docs describe:
- a local SQLite/FTS library owner and immutable/hash-bound repository context;
- Chrome selection and best-effort capture;
- desktop/native host / Windows UI automation;
- local selected-folder/file import;
- site-specific adapter support and browser session identity binding.

The README marks some website/chat captures BEST_EFFORT or PARTIAL. The real installed Windows Chrome/native-host device receipt is NOT RUN. Do not declare universal browser history import or qualified Windows computer control from DOM fixtures and Linux unit tests.

### Studious Pancake

Existing main owner includes:
- src/mega_context_wave3.py for deterministic context/evidence records, hashes, sensitive-source handling and redaction;
- src/intelligence/ canonical repository snapshot/manifest/symbol/import/context-pack owners;
- existing Web3/flashloan domain adapters and qualification evidence.

Related PRs:
- #723 SHA-bound RepoIntel context capsule producer;
- #731 current-chat intent ledger and memory consumer contract.

Re-use these owners. Do not copy the Web3 graph or create another repository graph in Miniature.

## 3. Mandatory first deliverable: current system owner map

Before code changes, inspect:
- root AGENTS.md and CODEX_START_HERE.md in each repository;
- current main SHA and all dependent open PR head/base SHAs;
- actual directory tree, entry points and composition roots;
- existing browser page, API routes, local runtime, Library DB, event store, worker, scheduler and inference adapters;
- tests and verifiers covering each capability;
- current UI surfaces and exact API payloads;
- permissions, secrets boundaries and deployment assumptions.

Create:
- docs/integration/PLATFORM_OWNER_AUDIT_2026-12-04.md
- docs/integration/PLATFORM_OWNER_MAP.json

For every capability report:
- exact owning repository, file, symbol and commit;
- public interface and caller/composition root;
- test commands and observed results;
- status: VERIFIED, IMPLEMENTED_UNQUALIFIED, IMPLEMENTED_UNBOUND, PARTIAL, FIXTURE_ONLY, STUB, PLANNED, BLOCKED or UNKNOWN;
- data owner and write authority;
- dependency and integration gaps;
- whether the UI can actually invoke/observe it.

Do not infer a capability from a README, UI label or roadmap entry alone. Prove the path through code, tests and runtime receipt where feasible.

The owner map must answer:
1. Which process currently serves the browser page?
2. Which APIs can it actually call?
3. Which APIs mutate the canonical task ledger?
4. Which process owns worker lifecycle and cancellation?
5. Which database/file is the canonical personal Library?
6. Which process owns local PC/browser permissions?
7. How do agents retrieve Studious RepoIntel data?
8. Which GPU node APIs are real, simulated or absent?
9. Can the web UI reach the local runtime safely from a hosted origin?
10. What is the smallest safe end-to-end web slice?

## 4. Web application and local computer runtime

Separate these components explicitly:

1. Browser frontend — visual command center, session UI, user actions and theme.
2. Control API — Miniature's existing canonical task/worker/scheduler facade.
3. Local Runtime — selected PC/browser/filesystem operations, paired to the user's machine.
4. Agent worker environments — isolated worktrees, browser sandboxes and terminal sessions.
5. Observability — event stream, artifact frames, diffs, logs and evaluation receipts.

For the first local MVP, reuse the existing loopback-only web server and current UI. Add only the missing APIs and live event stream.

For a remotely hosted web frontend, do not expose an unauthenticated localhost port or arbitrary inbound PC-control endpoint. The Local Runtime should establish an authenticated outbound connection to the control service or a supported secure pairing relay. Each device has an identity, revocable session, scoped capability grants and explicit operator visibility.

Browser UI actions are not themselves execution authority. The server-side policy and local tool adapter must revalidate every action, target identity, permission, expiry and STOP state.

One mutable browser composer, file or UI surface has one foreground writer. A human takes precedence and the agent yields/reconciles safely.

## 5. Heterogeneous compute architecture

Add a provider-neutral capability contract, not one forced runtime for all GPUs.

A compute node registers:
- provider and hardware vendor;
- device SKU, architecture, physical GPU count and memory;
- host CPU/RAM, PCIe/NUMA/interconnect where measurable;
- OS, driver, runtime, engine and container digests;
- supported model/checkpoint revisions and precision;
- maximum admitted concurrency and context limits;
- health, utilization, HBM, queue, throughput and latency evidence;
- cost/credit/billing state and lifecycle owner.

Separate adapters:
- AMD: ROCm + selected serving engine (current campaign uses vLLM + AITER on one MI300X);
- NVIDIA: CUDA adapter with a qualified engine such as vLLM, NVIDIA Triton or NIM, chosen per exact model and host;
- remote/provider API: OpenAI-compatible or explicitly typed provider adapter.

Do not launch Kubernetes, GPU Operator, NIM Operator or distributed serving merely to support the initial local browser UI. First qualify one node end-to-end. Use NVIDIA GPU Operator/NIM as optional deployment paths when the audit proves a real Kubernetes or NIM use case and credentials/license access are available.

Do not assume an AMD model profile runs on NVIDIA or vice versa. A common model gateway may route requests, but each node must publish exact compatibility evidence.

The current active compute scope remains one physical MI300X and the existing owner-approved credit campaign. NVIDIA is a future adapter/qualification lane, not authorization to provision a new paid node.

## 6. Supabase and Library data ownership

Supabase is an optional cloud sync/metadata layer, not a new inference engine and not automatically the canonical Library.

Recommended responsibilities, subject to owner-map proof:
- Supabase Auth: application identities and user/tenant authentication.
- Postgres: structured source/message/topic/idea metadata, sync cursors, permissions and cross-device references.
- pgvector: derived embeddings for semantic retrieval only.
- Storage: user-opt-in encrypted originals/attachments and selected artifacts, with explicit ownership and retention controls.
- Realtime: UI notification/projection updates; not the authoritative agent event/task ledger.
- Miniature EventStore: remains canonical for tasks, leases, runs, control decisions and execution receipts.
- Existing local Library: remains the local raw-source/library owner until an explicit, tested migration decision says otherwise.

The project must decide whether the existing Library is owned by Scaling Chrome Extensions or Miniature Knowledge Studio based on actual code/DB ownership. Do not silently establish a second source of truth.

English metadata policy:
- canonical English title, normalized summary, tags, aliases and schema values;
- preserve exact original message/text/audio/video bytes and original language;
- keep translations as derived, versioned records linked to original source IDs;
- every derived topic/idea must point to source message IDs and content hashes;
- semantic duplicates are relations/aliases, never deletion of source occurrences or distinct code functions.

Supabase security requirements:
- inspect current Supabase changelog before implementation;
- new public-schema tables are not automatically Data API exposed after 2026-10-30; add explicit grants only when required;
- enable RLS on exposed tables and test cross-user/tenant isolation;
- use explicit ownership predicates, including USING and WITH CHECK for updates;
- never ship service_role/secret keys in browser code or NEXT_PUBLIC variables;
- do not authorize from user-editable user_metadata;
- separate Supabase Google sign-in from Google Drive/Gmail OAuth scopes;
- do not create migrations or remote project resources without explicit project selection and permission.

No Supabase project, schema, bucket, secrets, paid tier or cloud sync is assumed to exist. First produce a local schema and adapter boundary; use a local mock/SQLite test backend before connecting a real project.

Raw multi-terabyte media should use a content-addressed object-storage backend, not millions of rows containing large blobs in Postgres and not Git history. Supabase Storage may be one adapter, but storage pricing, limits, lifecycle, encryption and backup policy need comparison before promotion.

## 7. English-first agent data contract

The system's internal canonical vocabulary is English regardless of the user's language.

Required record types:
Source, Conversation, Message, Artifact, Topic, Idea, Decision, Repository, Function, TaskRef, RunRef, Skill, PermissionGrant and EvaluationReceipt.

Required provenance fields:
source_id, original_id, actor/role, timestamp precision, acquired_at, source_hash, content_hash, original_language, normalized_language, transformation/model version, access policy, completeness and omission list.

Never label an assistant-derived decision as a user instruction. Keep source messages immutable and maintain an append-only correction/supersession trail.

Every agent context packet is bounded and task scoped:
- exact repo/base SHA;
- selected message/topic/idea IDs;
- relevant function/source references;
- current decisions and contradictions;
- context byte/token budget;
- source hashes and completeness;
- allowed capabilities and expiry.

Do not broadcast the whole Library to all workers.

## 8. Required implementation sequence

### Step A — system gather/audit
Complete owner map, verify code/PR dependencies, report exact capability status and identify canonical owners. No external spend.

### Step B — contract freeze
Freeze the web session API, agent event schema, Local Runtime pairing, ComputeNode registration, ModelRoute and Library context contracts. Security reviewer signs off.

### Step C — real local browser vertical slice
Extend existing Krypton Control Center and Laya Desk:
- live agent roster from real sessions;
- SSE or WebSocket event updates from the canonical event store;
- click agent → real event/timeline/log/authorized sandbox preview;
- pause, resume, cancel and STOP against actual worker/lease APIs;
- select one function from exact-SHA index;
- create a typed task through the existing planner/API;
- execute one isolated worker and render patch/evaluator receipt.
Do not create a new scheduler or mutate the canonical ledger directly from frontend code.

### Step D — local runtime integration
Connect only the selected browser context and selected local project through the existing Scaling Chrome Extensions native/local owner. Verify Windows/Chrome device behavior separately; if unavailable, report BLOCKED_DEVICE and keep mock fixtures labelled simulated.

### Step E — storage adapter prototype
Define a local interface and test backend for source/message/topic metadata. Add Supabase adapter only behind an explicit feature flag and separate local integration tests. Do not provision a real cloud project.

### Step F — compute adapters
Create adapter contracts and capability matrix for AMD and NVIDIA. Connect AMD's current one-card lane only when its approved environment is available. NVIDIA remains NOT_CONNECTED until an actual compatible node receipt exists.

### Step G — acceptance
Prove the browser tab controls one real task; survives reload/runtime restart; can stop it; retrieves current-chat message/topic IDs; displays actual events and metrics or UNKNOWN; and does not lose source/ledger data.

## 9. Required parallel agents

- P0-000 Integration Director: refresh SHAs/PR graph, owner map, interface freeze, dependencies and integration queue.
- P0-001 Browser UI: extend current Krypton page; real events and selected-agent inspector.
- P0-002 Local Runtime: audit/extend Scaling Chrome Extensions local/browser bridge; device tests.
- P0-003 Agent API: connect current task/worker/event/lease APIs; no duplicate scheduler.
- P0-004 Memory/Library: audit canonical Library owner, English projections, source-preserving IDs and context retrieval; no second DB.
- P0-005 Supabase Adapter: local-first metadata adapter and RLS/security design; no real project provisioning or cloud upload.
- P0-006 Compute Federation: AMD ROCm and NVIDIA CUDA provider contract, capability registry and truthful node telemetry.
- P0-007 Independent Evaluator/Security: integration tests, permissions, STOP, tenant/source isolation, real-vs-mock evidence.
- P0-008 Web Integration/Release: compose local browser build, pinned assets and reproducible launch/teardown runbook.

Launch all independent audits together. Implementation workers start only after shared contracts are frozen and file ownership is assigned.

## 10. Definition of done for the gather-and-web milestone

1. A machine-readable owner map exists for all three repositories.
2. Every capability claimed in the UI links to a real source symbol, exact SHA and test/evidence.
3. The web app opens in a normal browser tab from a reproducible local command.
4. The UI renders at least one real agent session and updates through actual events.
5. The selected agent inspector shows actual tool events and authorized workspace artifacts.
6. A user can select a repository function, create a scoped task and follow it to an independently evaluated patch.
7. Pause/STOP changes the actual worker/lease state and prevents new dispatch.
8. The local browser/desktop bridge is either verified on Windows/Chrome or explicitly BLOCKED_DEVICE.
9. Supabase remains optional, with no secrets exposed and RLS isolation tested in local/test project when authorized.
10. AMD and NVIDIA are separate hardware adapters; no unverified GPU metrics or cross-vendor compatibility claims.
11. The memory context retrieves exact source messages/topics with provenance and survives process restart.
12. All test/bench results distinguish simulated, local-tested, verified-device and production-qualified.

**Do not claim completion because a dashboard renders. The milestone is complete only when one real task can be selected, run, observed, stopped, evaluated and recovered from the browser tab.**
