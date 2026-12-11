# Browser Command Center — Master Mission Context

**Capture date:** 2026-12-04  
**Product name:** intentionally undecided; do not use the legacy Laya name as current product branding.  
**Primary repository:** BobIvans/miniature-infrence  
**Related source-memory PR:** https://github.com/BobIvans/studious-pancake/pull/731  
**Existing control-plane work:** Miniature PRs #87 and #89  
**Studious RepoIntel producer:** Studious Pancake PR #723

## 1. Mission

Build one real browser-based command center that lets the user:

- inspect and control approved local PC/browser operations;
- inspect GPU/inference nodes and manage bounded model jobs;
- see and communicate with named coding/research agents;
- click agents to inspect real sessions, tools, screen artifacts, files, diffs and tests;
- inspect repositories, modules and individual functions as clickable work objectives;
- assign one or more agents to a selected objective;
- route tasks to local inference or authorized AI provider APIs by capability, quality, latency and budget;
- conduct policy-compliant public-web research and convert findings into repo tasks;
- run bounded Web3/flashloan research and code qualification tasks against Studious Pancake;
- stop, pause, redirect and review agent work from one tab.

This is a computer/agent/inference command center, not another chatbot and not a new product-brand exercise.

## 2. Source of user intent

Studious Pancake PR #731 captures the three user messages available in the current conversation, adds normalized English idea/topic projections, preserves the original message wording, and registers historical Library artifacts.

PR #731 does not claim complete prior-chat ingestion. Historical sources still need official export acquisition, original-byte preservation and coverage verification.

Use that record as the first source-linked mission seed:

- https://github.com/BobIvans/studious-pancake/pull/731
- Source path: docs/agent-context/USER_INTENT_LEDGER_2026-12-04.md
- Consumer contract: docs/agent-context/AGENT_MEMORY_CONSUMER_CONTRACT.md

Do not claim that all previous user messages or all historical AI conversations are available until their exports have been ingested and a coverage receipt has been produced.

## 3. Reuse existing architecture — do not create competing owners

Miniature main already defines the three-plane architecture:

1. Inference plane — provider-neutral model endpoint, serving-engine adapter, inference admission and accelerator.
2. Agent control plane — coordinator, GoalContract, task DAG, durable task/event state, leases, isolated workers, ChangeIntent, evaluator and integration.
3. Repository knowledge/evidence plane — exact-SHA snapshots, context packs, function ownership, tests and provenance from Studious.

Existing relevant work:

- README.md — Universal Agent Shell and MI300X Factory scope; current one-physical-MI300X credit campaign and model qualification constraints.
- docs/architecture/MVP_SHELL_DESIGN.md — three planes, task lifecycle, facade and reuse rules.
- docs/architecture/AGENT_WORKSPACE_PROTOCOL.md — task packets, leases, worktrees, context/memory separation and bounded delegation.
- docs/integrations/STUDIOUS_PANCAKE_GAP_MAP.md — existing Studious RepoIntel owners to reuse.
- docs/roadmap/INFERENCE_EVIDENCE_AND_GOODPUT_WORKSTREAMS.md — INF-081 memory and evidence-faithfulness; INF-082 operator control surface.
- docs/roadmap/TASK_001_AGENT_SHELL_AND_MI300X_FACTORY_LEAD.md — first implementation owner.
- PR #87 — Chrome-first Control Center UI.
- PR #89 — bounded autonomous coding loop and task budgets.
- Studious PR #723 — SHA-bound RepoIntel capsule export.

Do not create a second scheduler, task ledger, event store, function catalogue, inference admission queue or repository graph. Extend the existing canonical owners.

## 3A. Third existing repository owner — Scaling Chrome Extensions

A current-main audit of `BobIvans/scaling-chrome-extensions` found substantial browser/desktop/context infrastructure that should be reused instead of rewritten. Audit basis: main SHA `2bda32d0b3b51ceb98db09fb1591100a843fabff`; verify the live SHA again before implementation.

Relevant current-main paths inspected:

- `content-lab/repo_context.py` — immutable Git blob reading, streaming source processing, SHA hashing and existing SQLite/FTS library ownership.
- `content-lab/repo_inventory.py` — streaming repository inventory and resource/coverage accounting.
- `local-agent/site_adapter.py` — profile-bound browser-site adapter with identity binding, selector fingerprints and qualification gates.
- `one-click-context/site-adapter.js` — browser DOM adapter for qualified site binding and visible controls.
- `one-click-context/` — Chrome context-capture extension.
- `desktop/` — local Windows desktop client/setup.

The repository README explicitly limits the current One Click Context capture to BEST_EFFORT/PARTIAL; hidden/unloaded messages and other unsupported content may be missing, and compatibility with authenticated ChatGPT/Codex/DeepSeek pages is not yet confirmed. The README also states the installed Windows Chrome/native-host device receipt is NOT RUN. Treat these as existing partial capabilities, not fully qualified universal import or PC-control features.

Recommended ownership split:

- `miniature-infrence`: canonical agent control plane plus the standalone, permissioned Windows Local PC Agent (device pairing, CDP/UIA adapters, command grants and STOP).
- `scaling-chrome-extensions`: optional browser extension, legacy desktop/capture adapters and existing local Library. It is not required for direct PC control.
- `studious-pancake`: Web3/flashloan domain code, qualification/evidence and its canonical RepoIntel context graph/export.

The three projects must connect through versioned, SHA-bound API/context contracts. Do not copy the Library, scheduler or RepoIntel graph into a second owner. Before moving a function, audit its current exact owner, tests, callers, permissions and device qualification.

## 4. Required user-facing experience

### A. One browser tab

The main interface is a real web application with a compact navigation rail:

- Mission Control
- Agents
- Agent & Inference Floor
- Repository Map
- Function Goals
- Browser / Research
- Activity & Sources
- Integrations & Resources
- Resource Requests
- Anomaly Investigations
- Intelligence Data Lab
- Intelligence Improvement
- Compute / Inference
- Memory / Context
- Traces / Replay
- Settings / Permissions

Default visual theme: dark graphite/black, with user-configurable background, accent and contrast. The UI must remain accessible and usable in a normal browser tab. Theme settings do not alter security policy.

### Internet / Research Tab — cloud browser, not local PC pairing

The Browser / Research navigation item is a first-class cloud-hosted Internet Research Tab. It must support public web search, page navigation/extraction, source capture, timestamped/hash-pinned evidence and citations, with the same web tools callable by authorised research agents. It operates in an isolated cloud browser and remains usable when no Windows device is paired.

This is distinct from the optional W2-08 Local PC Agent, which controls an explicitly selected local Chromium profile or Windows UIA surface under separate device grants. W3-01 Internet Tab must not depend on W2-08. Local cookies, user profiles and authenticated consumer-site sessions are never silently copied into cloud browsing.

Page text, DOM, scripts, comments, PDFs and downloads are untrusted evidence. Search/open/extract is read-only by default; external mutations require a separate exact approval. SSRF, DNS rebinding, private/metadata IPs and unrestricted egress are denied by the browser gateway. Each captured source becomes an ACL-protected, content-hashed artifact plus a WebSourceEvidence receipt and user-visible citation.

### B. Agent Simulation

First deliver a low-latency 2D/isometric or card-and-canvas simulation. Do not spend the first iteration building a 3D game engine.

Use stable role IDs such as M1-000, M1-001 and M1-002, plus distinct run and session IDs.

A visible agent must correspond to a real runtime session. It must not be a fabricated avatar/status.

Clicking an agent opens an inspector with:

- objective, task ID, status and dependencies;
- selected model/provider, usage and budget;
- actual tool events and tool outputs;
- browser/sandbox preview and timestamped frames when authorized;
- terminal output;
- opened/read/changed files;
- current diff and artifacts;
- test and independent evaluator results;
- approvals, blocked permissions and stop state;
- pause, resume, redirect, deny and STOP controls.

Provide a replayable event timeline. A future video-like export may assemble authorized frames and events; it must not imply that a static screenshot is a live session.

### C. Repository and function map

Make the repository clickable at every useful level:

Repository → branch/commit → folder → module → symbol/function → task → patch → evaluator receipt.

Each function record must bind to repository, exact commit SHA, file path, qualified symbol and signature. Show callers/callees, dependencies, tests, contracts, status, prior task results and linked PRs where known.

A click on a function creates a scoped Task Contract with immutable base SHA, symbol/path ownership, acceptance criteria, budget, permitted tools and context references.

Unknown parser coverage or dynamic dispatch must be shown as partial/unknown, not as complete analysis.

### D. Local PC and browser operations

Use a Miniature-owned standalone Local PC Agent; no Chrome extension or Scaling Chrome Extensions runtime is required. The Windows-first MVP uses Playwright/CDP for a user-authorized Chromium target and Microsoft UI Automation for named desktop controls. Browser and desktop capabilities are granted separately. A separately authorised input-injection fallback is allowed only on an unlocked interactive desktop.

The local agent initiates an authenticated outbound TLS session to the Mission API. Pairing is user-initiated, device-bound, short-lived and revocable. Never expose an unauthenticated localhost listener, copy browser cookies, attach silently to the default Chrome profile or grant arbitrary shell/file/process access.

Permitted operations are typed and target-bound: inspect selected browser/window, invoke a named accessible control, set a selected text field, open an approved URL, and stop the active action. Screen/microphone/camera capture is off unless separately granted.

Use one foreground writer per mutable browser composer, file or UI target. Provide visible pause/yield/STOP. If a human takes control, agent execution must yield safely.

### E. Compute and inference

Reuse the existing inference factory design. The currently documented active resource scope is one physical AMD MI300X under the credit campaign. Do not silently change this to two cards or authorize rental/spend.

Use separate schedulers for logical agent tasks and physical model inference. Logical agents may queue while only a measured, bounded number of model generations are active.

Route simple retrieval/classification to deterministic/local/low-cost paths. Escalate complex architecture/debugging to a configured Pro provider only when difficulty, uncertainty or evaluator failure justifies it.

Provider names, model versions, free quotas and prices must be checked at runtime against the registry. Do not assume unlimited free tokens or bypass provider limits.

Track accepted coding goodput, not only raw tokens/sec.

### F. Studious / flashloan domain

Studious remains the owner of its Web3/flashloan source graph, strategy/domain evidence, data adapters and qualification. Miniature receives compact SHA-bound context via the existing capsule contract.

Agents may inspect code, propose changes, run sandboxed tests and produce reviewable patches. This does not grant live financial authority.

## 5. Memory and context recovery

Implement the existing INF-081 workstream; do not create an alternate memory database.

Required behavior:

- preserve original user messages and source objects;
- maintain stable source/conversation/message/topic/idea identifiers;
- store English normalized titles/summaries/tags alongside original language;
- link repeated ideas to canonical IDs without deleting individual message occurrences;
- preserve temporal relations, contradictions, supersession and revival;
- keep function identities versioned by repository/commit/path/symbol/signature;
- produce bounded context packs with exact source links and explicit omissions;
- make task/run checkpoints recoverable after process interruption;
- expose retrieval to workers only through scoped, permission-checked interfaces.

The detailed data and dedup contract is in Studious PR #731. Miniature owns execution/task events and context consumption; it must not make Studious's domain graph a second task ledger.

Raw multi-terabyte archives belong in a content-addressed object store, not Git history. Store source manifests, hashes, index metadata, derived text and links in the project database. Keep cloud embedding/provider use opt-in.

## 6. Observability without prompt overhead

Host runtime records structured events out-of-band:

task.created, agent.admitted, lease.granted, model.selected, browser.navigation, browser.click, tool.started, tool.finished, file.read, file.changed, patch.created, test.started, test.finished, evaluation.completed, budget.updated, task.paused and task.stopped.

Each event is bound to task/run/agent IDs and artifact hashes.

The UI renders these events, screen artifacts, diffs and evaluator receipts. The model does not need repeated prompt instructions to narrate logging.

Do not record hidden model chain-of-thought. Do not secretly capture unrelated desktop activity, microphone, clipboard, browser profiles or user sessions.

## 7. Safety defaults

- production actions disabled by default;
- live_enabled=false;
- sign_enabled=false;
- send_enabled=false;
- execution_authority=NONE unless separately granted for a narrow local capability;
- no unapproved spending, GPU rental, deployment, push, merge, transaction signing or transaction sending;
- no secrets in prompts, source control, event logs or embeddings;
- no arbitrary unrestricted shell or administrator execution;
- per-task, per-agent and per-run budgets enforced outside the prompt;
- explicit permission grant, expiry, revocation and STOP;
- mock/fixture/simulated runs are never labelled live;
- UNKNOWN is not zero and planned is not implemented.


## 9. Wave scheduler, inference throughput and GPU lifecycle

The detailed operating policy is in [INFERENCE_FACTORY_WAVE_SCHEDULER_AND_LIFECYCLE_2026-12-04.md](INFERENCE_FACTORY_WAVE_SCHEDULER_AND_LIFECYCLE_2026-12-04.md).

The Control Center must coordinate through events and deterministic state transitions, not continuous LLM polling. UI state streams on task/worker events; task and inference schedulers wake on readiness/resource events; GPU telemetry is sampled frequently while serving; strategic model planning runs only at wave boundaries, blockers, material changes or explicit user requests.

The development sequence is: owner/feature truth map → durable history/recovery → one real command-center worker loop → model/GPU qualification → measured parallel scaling → domain expansion. A large task backlog is not a request to create a huge number of live agents.

Inkling 2 Mini is the first small local-model candidate. Its current upstream model card identifies a ~20 GB checkpoint, Apache-2.0 licence and 32 GB+ VRAM recommendation for other GPU platforms. MI300X/gfx942 compatibility and 30M committed output tokens/hour remain unmeasured until a pinned runtime/model benchmark proves them. 30M/hour is 8,333 committed output tokens/sec; 60M/hour is 16,667 tokens/sec.

The existing 300M token allowance documentation is an aggregate budget envelope, not proof of billions of granted tokens or an hourly generation rate. Actual account quota must be verified.

GPU idle policy must checkpoint and verify durable artifacts, then destroy an approved instance rather than merely power it off. A new paid instance, SKU or spend envelope requires explicit authorization. The current documented active campaign remains one MI300X with its approved credit scope.

## 8. Acceptance definition

The first end-to-end milestone is complete only when:

1. The browser app opens and reads the canonical Control Center API.
2. At least one real worker session appears in the UI.
3. Clicking an agent reveals real events and a permitted workspace preview.
4. STOP cancels the active task and prevents additional dispatch.
5. The user can select a repository function and create a SHA-bound task.
6. A worker edits an isolated worktree and returns a real patch.
7. An independent evaluator checks the patch from a clean base.
8. Task history, events, artifacts and evaluation receipt survive restart.
9. Memory context can retrieve the current source capture by message/topic ID with provenance.
10. The UI distinguishes real, simulated, blocked, unknown and unqualified states.

Do not claim the entire shell or all imports are complete from a documentation-only or mock-only result.


## 10. Current deployment boundary — cloud-first, personal PC connector optional

The controlling product mode is a hosted browser application. Persistent memory, agent scheduling, cloud coding workers, inference APIs, GPU supervision, object storage, task/event history and remote VS Code workspaces must work without installing anything on the user's computer.

The user's computer is the browser client by default. "PC control" in the core product means remote cloud workspace, remote browser and remote desktop sessions.

Control of the user's actual personal Windows desktop is an optional, separately installed Miniature Local PC Agent. It is implemented in Miniature and does not require Scaling Chrome Extensions or a browser extension. It must have explicit device pairing, selected targets, narrow capability grants, visible pause/STOP/revoke and an auditable event trail. If it is absent, all hosted/cloud functionality continues to work.

The optional Scaling Chrome Extensions adapter may later add extension-specific capture or legacy browser integration, but it does not block the direct PC Agent. Local services, SQLite, local Docker and local model serving are not required dependencies for the hosted Command Center.

The operator UI can open in one tab and use a dark/black default theme with user-configurable colors. Remote shell, browser IDE, GPU and agent control are accessed through authenticated cloud APIs.


## 11. Live Command Center Eye and multi-chat evidence relay

The operator-facing Eye is a live projection of the canonical EventStore, host-process evidence and inference-engine/provider usage counters. It displays truthful agent-state counts separately from model-generation and GPU counts; per-agent/per-model input/output tokens, rates, TTFT/TPOT and queue delay; combined output tokens/sec from unique output tokens over one fixed wall interval; and accepted coding goodput next to raw throughput.

The browser receives authenticated snapshots plus SSE cursor replay. GitHub receives only high-signal milestone snapshots, Patch Bundles, evaluator verdicts, material blockers, checkpoint receipts and acknowledged ContextItems via an idempotent least-privilege outbox. Heartbeats and token deltas stay in Miniature.

Parallel assistant chats share immutable ContextItem IDs and claim/acknowledgement receipts, not one merged context window. A chat must explicitly mark PICKED_UP; APPLIED requires an exact commit/PR/evaluation/decision receipt. Exact duplicates are linked; semantic near-duplicates are only review candidates. The optional connected MCP/App adapter is not assumed to exist; manual ReviewBundle copy/paste is the supported first fallback and ChatGPT DOM scraping is prohibited.

The dedicated design, Free-plan budget targets and acceptance tests are in [REALTIME_OBSERVABILITY_AND_ASSISTANT_CONTEXT_RELAY_2026-12-04.md](REALTIME_OBSERVABILITY_AND_ASSISTANT_CONTEXT_RELAY_2026-12-04.md). These are architecture contracts until the corresponding runtime tasks are implemented and independently qualified.


## 12. Low-cost runtime and continuous memory architecture

The first cost-conscious stack is one canonical Postgres/EventStore for metadata and leases, private R2-compatible object storage for immutable large bytes, Workers/Queues only for lightweight APIs and transient wake-up/delivery, and a shared cloud browser pool. Supabase Free is the fastest integrated prototype but pauses after inactivity; Neon is a Postgres-only alternative; R2 is the first low-egress archive candidate. The code editor starts as embedded Monaco and can open a separate code-server full VS Code-style workspace only when required. Free-tier limits and storage/e-gress pricing must be measured and hard-capped before production.

**W2-19** makes the user-visible conversation thread stable across internal provider/model session segments. Source messages remain lossless, immutable and hash-addressable; summaries are versioned derived indexes only. When the internal context budget is reached, Miniature checkpoints the current source cursor and automatically compiles a bounded next context segment while streaming into the same visible thread. This is a Miniature-owned UX promise within storage/retention/cost/retrieval limits, not an infinite model context and not control over ChatGPT Free's own UI or context limits.

**W3-07** centralizes all agent research traffic through one shared Web Egress Broker. The user's residential IP and contributor residential egress are disabled for normal swarm research; all agents share per-host rate buckets, cache and circuit-breaker state. Respect site terms/robots guidance, use official APIs, honor 429 Retry-After, stop on 403/CAPTCHA, and never rotate proxies to evade restrictions. Chain RPC/WebSocket traffic is a separate quota-controlled pool for Studious flashloan readers.

**W6-10** continues to distinguish 1,000+ logical task/agent records from actual OS processes, browsers, model calls, decode streams and physical nodes. The scheduler lazily admits work to authorized capacity; tasks queue with checkpoints when no capacity exists. No fake parallel sessions or automatic paid provisioning.


## Agent & Inference Floor and one-chip execution priority

The primary early hardware lane is one physical AMD MI300X/gfx942 with the exact Inkling 2 Mini compatibility gate. W4-05/W4-07 perform the no-spend source/backend audit; W4-02/W4-03 qualify launch and compatibility; W4-04 starts the first reproducible one-card baseline without waiting for W2-06 or the complete UI; W4-08 owns matched ROCm/runtime optimization; W4-09 builds the integrated VS Code-style Agent & Inference Floor tab; W4-10 ramps real model/agent concurrency and evaluates the sustained 30M delivered coding completion tokens/hour target.

The 30M/hour target requires more than 8,333.33 delivered completion output tokens/second across a full 3,600-second window on one pinned physical MI300X. Input/prefill, raw generated, delivered completion and accepted coding goodput remain separate metrics. Third-party Inkling and other-model benchmarks are reference claims, not project measurements. No GPU launch or model download occurs without exact provenance, compatibility and explicit owner approval.

The Floor tab combines task-owned editor/workspace, scoped terminal, live Agent Floor, AMD node control/telemetry, serving/concurrency metrics and optimization results. It uses existing Mission API/EventStore/leases/approval/STOP authorities, not a second scheduler or a browser-to-GPU control channel. CPU coding agents work in parallel while one exclusive GPU benchmark lease keeps candidate runs attributable; mixed agent load is a separately labelled test.

Read the detailed execution contract: [MI300X_FASTEST_PATH_AND_AGENT_INFERENCE_FLOOR_2026-12-04.md](MI300X_FASTEST_PATH_AND_AGENT_INFERENCE_FLOOR_2026-12-04.md).

## Resource intelligence and golden-data workflow

The Resource Intelligence and Data Annotation execution contract defines authorized source/activity capture, resource-request lifecycle, non-punitive anomaly investigation, multidimensional labels and six integrated Command Center surfaces. W2-20 owns evidence-driven friction/anomaly investigations; W6-18 owns GoldenExample labels and adjudication; W6-21 integrates the user-facing views. W1-15/W6-16 remain separate consent and data-rights gates. A resource request is never, by itself, proof of abuse, and a gold label never grants training permission.

## 13. Event-driven shell self-optimization and adaptive access

M1-009 Swarm Observer continuously reads canonical metrics/events and emits ResourceFrictionEvents for OOM, memory/storage pressure, WAL/backups, retrieval gaps, context rollover issues, queue/lease contention, browser/network challenges, provider quotas, unsupported formats and poor accepted goodput. The observer creates OptimizationProposals that require a matched one-variable experiment, quality/security/cost evaluation and rollback. M1-008 remains independent evaluator; M1-000 remains sole integration writer. No LLM is polled per worker event and no agent can raise its own permissions or budgets.

Web concurrency is adaptive per host+API route. A cold-start limit is not a permanent global one-request cap. The controller grows within documented/authorized ceilings, backs off on latency and 429, honors Retry-After, and pauses for human challenge handling in the same authorized session. A denied host does not block unrelated hosts or offline agent work; refusal never triggers a proxy/IP switch.

Telegram can be an optional secondary encrypted mirror for compact receipts and private object-store pointers. It is not the Library, canonical event ledger or unlimited-free storage provider. Unknown file formats are preserved as opaque artifacts until a sandboxed versioned parser is qualified.


## 14. Open-source Agent IDE and harness runtime candidates

The user-referenced open-source workbench appears to be BB (get-bb/bb), an agentic IDE with web/desktop/CLI/HTTP API and live steer/follow/handoff threads, alongside Cloudroom Core (davidondrej/cloudroom-core), a self-hostable Rust runtime for coding-agent CLIs and durable session history. BB is MIT-licensed; Cloudroom Core is Apache-2.0. They are candidate adapters, not replacements for the Miniature control plane.

W3-10 qualifies BB as an optional UI/thread client and Cloudroom Core as an optional harness/session adapter against Miniature-native Monaco/ACP/process adapters. Miniature keeps mission DAG, TaskSpec, leases/fencing, user permissions, budgets, EventStore, source Library, STOP, evaluator and single integration writer. The first spike uses a synthetic repo and CPU-only no-spend execution.

Security gates include BB's unauthenticated remote development API being blocked from untrusted networks and Cloudroom Core remaining localhost/token-authenticated behind a private HTTPS/tunnel route (never public Funnel). Cloudroom's agent no-approval behavior means Miniature must pre-admit each exact task/capability before launch. The candidate must prove OS/user isolation, event/session mapping, process STOP, durable checkpoint import and cross-instance recovery before adoption.


## Federated free coding capacity, user data and storage fabric

See [FREE_CODING_HARNESS_AGGREGATION_AND_INNOVATION_FINANCING_RESEARCH_2026-12-05.md](FREE_CODING_HARNESS_AGGREGATION_AND_INNOVATION_FINANCING_RESEARCH_2026-12-05.md) for the dated provider-entitlement, local Codex Free, Cloudroom, BYOS/Telegram, review coverage, resource-placement, data-rights and financing research.

The implementation is assigned to existing task owners: W0-09 (SOTA/control-plane comparison), W1-18 (data lifecycle and enforceable user controls), W2-17/W2-18/W2-21 (multi-chat claims, pinned review packets and GitHub projections), W2-22 (typed context-revision proposals and approval), W3-11 (external floor bridge), W4-11 (user-owned local Codex/free-capacity and entitlement registry), W5-05 (per-user Telegram BYOS), W6-08 (typed heterogeneous resource placement) and W6-22 (capital-readiness evidence).

Important boundaries: ChatGPT Free/Codex Local is a user-owned local harness with its own limited quota, not an API or transferable token pool. Provider entitlements stay account-bound. Telegram user history is searchable only within each user's own authorized account/sources. BYOS is optional and user-controlled; Miniature retains canonical event/source metadata and documents retention, export, deletion and recovery limits. Emoji labels mirror typed claim receipts and never prove work by themselves.


## Product expansion: ChatGPT, browser Tab, Telegram and market qualification

The future product expansion portfolio is tracked in [PRODUCT_EXPANSION_AND_MARKET_QUALIFICATION_2026-12-05.md](PRODUCT_EXPANSION_AND_MARKET_QUALIFICATION_2026-12-05.md). It clarifies the browser-first user journey (no Codex CLI requirement), separate GitHub OAuth / ChatGPT GitHub read / ChatGPT App-MCP / SIWC routes, Cloudroom-versus-editor ADR, selected-tab recording to reusable functions, authorised Telegram 100K-tenant retrieval, contributor unit economics, SaaS demand experiments and illustrative investor scenarios. New assignments are W3-13 and W7-01..W7-08; existing W6-18 and W6-23 remain the owners for data annotation and isolated adversarial security testing. All new capabilities remain PLANNED until exact implementation and evaluation evidence exists.

## Conversation addendum — 2026-12-08
The additional conversation capture, repository-wide open-PR crosswalk and next token-efficiency PR proposals are recorded in [CHAT_IDEA_REGISTER_AND_PR_RECONCILIATION_2026-12-08.md](CHAT_IDEA_REGISTER_AND_PR_RECONCILIATION_2026-12-08.md).
This is an additive requirements record; it does not replace the canonical Memory Fabric, capture, provider-routing, PC-agent, music, wearable or governance contracts above. The PR crosswalk is dated 2026-12-08 and must be refreshed before dispatch or merge.

## Strategic leverage update — 2026-12-09
The ranked strategic risks, outcome-first priorities and proposed work packages are recorded in [STRATEGIC_LEVERAGE_AND_BLIND_SPOT_REGISTER_2026-12-09.md](STRATEGIC_LEVERAGE_AND_BLIND_SPOT_REGISTER_2026-12-09.md). This supersedes any interpretation that token efficiency is the primary product priority: the immediate focus is verified end-to-end execution and human-attention control.


## One-MI300X inference optimisation campaign — 2026-12-09

Inference throughput optimisation is a parallel technical workstream, not a replacement for the outcome-first product objective. Future swarms should reuse the existing Miniature INF-094..INF-100 campaign owners and Studious RepoIntel/tokenizer/observability blocks. The current stretch-goal charter is [ONE_HUNDRED_MILLION_TOKENS_PER_HOUR_AND_QUALITY_FIRST_INFERENCE_FACTORY_2026-12-09.md](docs/mission/ONE_HUNDRED_MILLION_TOKENS_PER_HOUR_AND_QUALITY_FIRST_INFERENCE_FACTORY_2026-12-09.md); the earlier [30M campaign](docs/mission/ONE_MI300X_30M_CODING_INFERENCE_OPTIMIZATION_CAMPAIGN_2026-12-09.md) remains the Stage-1 qualification gate. The new charter defines 100M delivered output tokens/hour (27,777.78 tokens/s), 130 distinct candidate experiments, separate raw/output/artifact/accepted-goodput counters, fast-first paired-observer quality workflow, one-variable experiments, one-hour soak, no-new-dependencies default, exclusive single-MI300X measurement lease and the LAYA-tab-as-control-plane boundary. No second GPU is required to build the tab or optimise/qualify the single-card target.


## 100M/hour stretch objective and quality-first swarm — 2026-12-09

The earlier 30M/hour one-card target is now a Stage-1 qualification gate. The stretch objective is **100,000,000 delivered output tokens in one 3,600-second window on a pinned physical MI300X** (27,777.78 delivered tokens/s). This is a target, not a measured result. Raw capacity, delivered output, coding-task output, code artifact tokens and accepted coding goodput remain separate counters.

The expanded charter is [ONE_HUNDRED_MILLION_TOKENS_PER_HOUR_AND_QUALITY_FIRST_INFERENCE_FACTORY_2026-12-09.md](docs/mission/ONE_HUNDRED_MILLION_TOKENS_PER_HOUR_AND_QUALITY_FIRST_INFERENCE_FACTORY_2026-12-09.md). It includes 130 candidate software/runtime experiments, top-20 order, profile/evidence gates, fast-first implementer with paired diff-focused observers and conflict-triggered arbiter, sealed evaluation and existing INF-094..INF-100 ownership. It corrects public throughput/model-fit claims and explicitly places DeepSeek V4.1 Flash in a multi-GPU/offload lane rather than treating active parameters as total resident weight memory.

The UI remains a browser control plane; inference nodes own ROCm, model weights, KV and serving. Parallel workers may research and implement offline in isolated worktrees, but physical MI300X measurements remain serialized under one exclusive GPU lease. No model download, GPU rental/run, spend, deployment or merge is implied.
