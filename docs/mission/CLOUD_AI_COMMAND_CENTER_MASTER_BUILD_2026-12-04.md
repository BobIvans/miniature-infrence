# Cloud AI Command Center — Master Build and Integration Contract

**Date:** 2026-12-04  
**Status:** Draft architecture and agent-wave contract; not a runtime qualification  
**Canonical execution owner:** `BobIvans/miniature-infrence`  
**Canonical Web3 / RepoIntel owner:** `BobIvans/studious-pancake`  
**Main baseline:** `e8154a68b78229403dda95ef01f59974fa67220e`  
**Related source-memory PR:** `BobIvans/studious-pancake` — `feat/project-memory-archive-index-2026-12-04`

## 1. Product outcome

Build one hosted AI operating shell, opened in an ordinary browser tab, that lets the operator observe and govern:

- AI agent missions, sessions, task graphs, worker pools and handoffs;
- cloud coding workspaces and a browser-based VS Code-compatible editor;
- remote shell sessions, repository intelligence, functions, patches and tests;
- model providers, inference endpoints, budgets, GPU nodes and runtime qualification;
- selected browser tabs, user-approved media capture, voice commands and transcription;
- persistent project history, technical knowledge, source provenance and retrieval;
- registered integrations, MCP tools and deterministic workflows;
- Web3 / flashloan research and simulation capabilities owned by Studious.

The application must be useful before GPU availability: API-based model workers, research tasks, repo analysis, context transfer and CPU-backed test tasks can operate without claiming that the MI300X is connected.

This is a cloud-hosted application, not another local desktop product. The operator's machine is a browser client. No local database, local Docker daemon, local model server, local checkout, native host or extension is a required product dependency.

### Important PC-control distinction

The default controllable computer is a remote cloud workspace / remote browser / remote desktop session. A normal browser tab cannot silently take over the operator's entire personal operating system. Personal-PC control, when requested later, must be an optional, explicitly installed and permissioned connector; it must not be required for the cloud product to function. Browser screen/tab capture remains subject to user selection and browser permissions.

## 2. Canonical component ownership

| Component | Canonical owner | Responsibility |
|---|---|---|
| Web Control Center and mission API | Miniature | Hosted UI, auth boundary, mission/task/agent orchestration |
| Agent scheduler and worker supervision | Miniature | Task DAG, leases, budgets, cancellation, isolation and worker lifecycle |
| Remote workspaces / VS Code surface | Miniature | Cloud workspace provisioning, terminal and browser IDE integration |
| Inference Factory | Miniature | Provider routing, model profiles, queue admission, GPU leases, benchmarks and usage receipts |
| Shared project execution ledger | Miniature | Task, tool, session, artifact and evaluation events |
| RepoIntel graph and Web3 research | Studious | Repository graph, market/strategy evidence, read-only Web3 tools |
| Context capsule producer | Studious | Export evidence-backed, exact-SHA task context from a fresh graph |
| Context capsule consumer | Miniature | Verify source SHA, capsule digest, file allowlist and task binding |
| User history / media ingestion | Private cloud Library boundary | Import pipeline, transcript and metadata ingestion; originals live in private object storage |
| Function and integration registry | Miniature | Typed tool schemas, permissions, versions, workflow execution and audit |
| Flashloan research and financial evidence | Studious | Research, exact-state evidence, unsigned construction and simulation contracts; no implicit live authority |

Do not create a second scheduler, event ledger, function catalogue, graph or memory database in another repository. Cross-repository integrations use versioned contracts and immutable references.

## 3. Browser Control Center requirements

One responsive web application with a dark/black default theme and configurable accent palette. Store theme preferences per authenticated user. All visual status must be sourced from real service state, never decorative or simulated activity.

Required views:

1. Mission Control — goals, health, blockers, resource usage and recent accepted work.
2. Agent Graph — agents, roles, run IDs, dependencies, task state and worker capacity.
3. Agent Inspector — selected agent's task, context capsule, model, tools, terminal output, browser preview, files, diffs, events, tests, budget and permissions.
4. Repository Explorer — repository, branch, exact SHA, modules, symbols, functions, callers, tests and PR links.
5. Cloud IDE — hosted VS Code-compatible workspace, file tree, terminal, diff and test panel.
6. Inference Factory — provider routes, model availability, queue, GPU identity, HBM, utilisation, throughput, latency, health, price and benchmark receipts.
7. Browser / Voice / Media — user-selected tab or window, explicit microphone permission, available audio tracks, recording state, pause/stop and transcript.
8. Intelligence Library — original source references, transcripts, English concept cards, search, attachments and import receipts.
9. Integrations / Skills — registered tools, schemas, versions, permissions, workflows and test status.
10. Web3 Research — Studious strategy cards, source traces, exact state, quote/capital evidence, replay and paper status.
11. History / Replay — chronological work events, media timestamps, patches, evaluations and exportable reports.
12. Settings — dark/light theme, custom accent colors, user permissions, retention, provider configuration, budgets and data export/delete.

Minimum agent states: `PLANNED`, `QUEUED`, `RUNNING`, `WAITING`, `PAUSED`, `BLOCKED`, `FAILED`, `STOPPED`, `COMPLETED_UNVERIFIED`, `ACCEPTED`. Also distinguish `SIMULATED`, `UNQUALIFIED` and `UNKNOWN`.

Every displayed running state must map to a live run/session ID and recent worker heartbeat. A card cannot claim a worker is running just because a task record exists.

## 4. Cloud architecture and storage

Start with a modular application and explicit contracts; do not prematurely split the product into many independently operated microservices.

Required hosted boundaries:

- Authenticated tenant-aware API and web application.
- Managed relational metadata store for users, missions, tasks, tool registry, permissions, pointers and receipts.
- Private object storage for original archives, attachments, audio, video, screenshots, patches and large logs.
- Durable append-only event ledger for tool calls, worker lifecycle, capture, evaluation and resource accounting.
- Search/retrieval index with lexical, exact-ID, metadata, graph and semantic retrieval.
- Realtime event stream for the browser UI.
- Secret manager for provider credentials, GitHub App credentials and worker registration tokens.
- Isolated remote worker / browser / IDE workspaces with bounded CPU, RAM, disk, network and execution time.

Terabyte-scale future storage must not mean placing raw media or full archives in Git or pushing all bytes into the relational database. Use content-addressed object storage, immutable source manifests, deduplication, tenant isolation, encryption, quotas, lifecycle/retention policies, incremental indexing and bounded retrieval. Keep derived summaries and embeddings linked to immutable originals. A query should retrieve only task-relevant chunks and preserve a route back to source evidence.

For every imported source, preserve source identity, content hash, byte size, original language, timestamps, attachment references, parser version, import receipt and explicit omission reasons. Unknown completeness is not complete.

## 5. AI-to-AI context protocol

Implement a portable `ContextCapsule` contract with progressive disclosure:

- **C0 Mission:** canonical mission, goals, constraints and current priority.
- **C1 Working context:** task contract, relevant decisions, owners, dependencies and next action.
- **C2 Implementation evidence:** exact repository SHA, relevant files/functions, tests, diffs, logs and evaluation receipts.
- **C3 Provenance:** original documents, conversation/message references, media/timecodes, source hashes and import completeness receipts.

Required operations:

- `context.build`
- `context.compress`
- `context.retrieve`
- `context.handoff`
- `context.verify`
- `context.reconcile`

Compression must never destroy source references or silently convert inference into fact. The receiver can request deeper context. Each accepted agent result updates the shared project state and produces a continuation capsule for the next dependent task.

Canonical project facts and tool results are shared. Model hidden chain-of-thought is not collected or exposed; record visible actions, tool calls, outputs, decisions presented to the user, source references and evaluation evidence.

## 6. Integration Registry and workflows

Every function/integration must declare:

- stable ID, name, version and owner;
- purpose / problem addressed;
- JSON input and output schemas;
- required auth scopes, permissions and tenant boundary;
- risk level and approval class;
- timeout, budget, retry and idempotency behavior;
- audit events and evidence produced;
- implementation status and exact test receipt.

Initial tool families: repository read/search/diff; task and agent management; remote workspace and shell; browser control; audio/video capture; transcription; library ingestion/retrieval; RepoIntel capsule consumption; inference/GPU status; testing/evaluation; draft PR preparation; Web3 research.

Expose permitted operations through authenticated internal APIs and MCP-compatible tools. A coding agent may propose a new function, connector or workflow, generate tests and a change proposal, but it cannot grant itself permissions or activate an unreviewed integration. Promotion requires schema validation, independent tests, security review and an authorized release action.

## 7. Voice, tab, video and work-evidence capture

Support separately permissioned capture channels:

- selected browser tab / window / screen using browser-mediated source selection;
- microphone using an explicit permission request;
- audio tracks only when the selected browser source actually provides them;
- explicit user-selected video/audio/document uploads;
- cloud-agent browser/terminal evidence from the isolated remote workspace.

Show a persistent recording indicator and provide pause, stop, revoke, retention and deletion controls. Do not silently capture all tabs, background audio, the clipboard, account histories or private browser profiles.

Correlate media with agent/session event timestamps. Store original media privately and immutably, then derive timestamped transcripts, segments, frames, source URLs, technical notes and evidence reports. Never imply that generated B-roll is actual captured work. Never claim an audio track or recording exists if the browser did not provide it.

Transcription and extraction must record model/provider, version, language, confidence where available, timecodes and errors. Preserve original language text; create a normalized English representation and glossary as a separate derived record.

## 8. English canonical intelligence vocabulary

The system's canonical technical index, concept names, tags, function catalogue, task contracts, agent prompts, workflow descriptions and normalized knowledge cards must be in English.

For each source record:
- preserve the original source bytes/text and detected original language;
- preserve original wording and its provenance;
- generate a separate English normalized text / summary;
- link every normalized claim to source spans or timestamps;
- maintain canonical English concept IDs, aliases, abbreviations and relationships;
- never silently replace the original with a translation.

English is the common working vocabulary for all agents and repositories. Russian/LV/other source material remains searchable through translated and transliterated aliases without destroying its original form.

## 9. Inference Factory and chip control

The browser Control Center must expose the remote inference node, its health and its actual qualification state.

Use an authenticated node supervisor and exact hardware/runtime/model receipts. Do not treat a dashboard toggle as GPU control. The system needs identity, driver/runtime versions, model artifact hashes, health, HBM, queue, exclusive leases, utilisation, temperature/power where available, measured throughput, TTFT/TPOT, cost and teardown evidence.

Current planning context: one physical MI300X 192 GB with a previously recorded $100 AMD Developer Cloud credit target. Neither a currently rented/online node nor a model's compatibility is proven by that historical note. Confirm current SKU, credit, price, hardware identity and teardown before spending. Only one benchmark/profile should hold the physical MI300X lease at a time; independent CPU/API agent tasks may continue in parallel.

DeepSeek/API and other providers are routed by measured task quality, latency, availability and cost. Full DeepSeek V4 Pro weights must not be assumed to fit on one MI300X. Begin with provider API and model profiles that pass independent checks; qualify smaller self-hosted models separately.

## 10. PC and VS Code control

Default: remote cloud workspace and browser-based IDE. Evaluate Code-OSS / code-server as isolated workspace UI components; do not rewrite the editor.

Remote shell actions must go through task-scoped permissions, an allowlisted executor, disposable workspaces, resource limits and a durable event log. No unrestricted host shell.

Personal PC integration is optional and separate. If the user later explicitly opts in to control their personal Windows/Mac computer, use a small permissioned connector with visible session selection, device identity, limited capabilities, pause/stop/revoke and its own audit. The hosted product remains functional when this connector is absent.

## 11. Web3 / flashloan control boundary

Studious remains the canonical owner of Web3 strategy research, RepoIntel graph and evidence. Miniature only consumes versioned, read-only research/context and coordinates permitted agents.

First phase: read-only discovery, exact-state evidence, quote/capital trace, unsigned construction, simulation, replay and paper/shadow research. Advertised TVL/liquidity is not proof of available flash-borrow capacity. Live borrowing, wallet access, signing, transaction submission, funds spending and protocol deployment remain disabled unless separately authorized with an exact human-approved action.

## 12. Bounded agent launch plan

The first useful launch should fan out across independent workstreams, not start an arbitrary number of identical coding agents.

**Wave 0 — read-only baseline:** independent agents inventory current main, open PR ancestry, actual code, owners, blockers and exact tests. One coordinator freezes interfaces and file ownership before write agents start.

**Wave 1 — proposed eight workstreams (PLANNED, not yet dispatched):**

1. Cloud Foundation: auth, tenant boundary, metadata, object storage and secrets contracts.
2. Agent Supervisor: real worker registration, leases, heartbeats, budgets, stop/cancel and run state.
3. Remote Workspace: sandbox lifecycle, remote shell and hosted VS Code surface.
4. Context Bridge: C0–C3 capsule schema, progressive retrieval, verification and continuation handoff.
5. Integration Platform: function registry, MCP gateway, permission model and workflow runner.
6. Media Intelligence: selected tab/mic capture, chunk upload, transcript pipeline and provenance.
7. Control Center UI: dark theme, configurable colors, graph, inspector, chip panel, IDE panel and library.
8. Independent QA/Security: end-to-end harness, permission tests, evaluator, evidence receipts and threat review.

Every write workstream must receive an exclusive module/path ownership list after the read-only inventory. Freeze API schemas before parallel implementation. One integrator merges accepted patches only after independent tests and conflict checks. The eight roles are an initial engineering wave target, not a claim that eight live cloud workers are currently connected.

**First coding-swarm qualification:** two real isolated cloud workers execute separate tasks concurrently, return source-SHA-bound patches and logs, and pass an independent evaluator. Only after this coding vertical slice is proven should coding-worker concurrency expand by measured accepted goodput (4/8/16/32+). This is not a precondition for the independent raw Inkling GPU baseline or inference-optimisation track. A thousand registered/task-level agents is not the same as a thousand simultaneous model/GPU sessions.

## 13. Required first end-to-end result

One browser tab must complete this sequence:

1. Operator creates a mission.
2. DeepSeek or another selected planner turns it into a typed task graph.
3. Master context is compressed into verified task capsules.
4. Two real cloud workers receive distinct tasks and isolated remote workspaces.
5. Workers use only registered, authorized functions.
6. Their terminal/tool/file events are captured.
7. They return patches, tests and evidence receipts.
8. Independent evaluator accepts or rejects each result.
9. Accepted work updates the canonical project memory.
10. The next agent receives a continuation capsule without the operator re-explaining the project.
11. The Control Center shows actual state, events, diffs, costs, recordings and blockers.

## 14. Current evidence and blockers

Main branch pins observed on 2026-12-04:
- Miniature main: `e8154a68b78229403dda95ef01f59974fa67220e`
- Studious main: `0a0c8ad9b58d866eab3e8dbac5e7b9d6c241fb54`

Relevant open, unmerged work at the time of this contract:
- Miniature #87: Control Center UI; it uses the local loopback Laya Desk and read-only state endpoints.
- Miniature #88: single-MI300X runtime portfolio; offline/mock qualification only, no proven rented/running MI300X.
- Miniature #89: bounded autonomous coding loop; sequential fan-out is one and its end-to-end test uses fake worker/Docker adapters.
- Miniature #82: local-first Knowledge Studio; it is not the cloud-only canonical library.
- Miniature #72/#74: local PC/voice/media capture specifications or prototypes, not a completed hosted browser capture product.
- Studious #703/#717/#719/#723: read-only MCP, Web3 strategy tools, function index and SHA-bound capsule work; still separate PRs and must be rechecked before consuming.

Do not merge these child/stacked branches by number alone. Refresh branch ancestry, changed-file overlap and exact CI on every head before implementation or promotion.

## 15. Non-goals and hard gates

- No claim that all historic user conversations have been imported.
- No raw personal conversations, credentials, private keys, session cookies or unredacted media committed to public GitHub.
- No local-only runtime as a required dependency.
- No hidden capture or unauthorized account scraping.
- No model chain-of-thought logging.
- No unrestricted shell, admin privileges or self-granted tool permissions.
- No fabricated GPU health, token throughput, running agent, transcript, test pass or accepted result.
- No automatic merge, deployment, wallet signing, borrowing, transaction sending, public posting or spending.
- All production, live, sign and send authority defaults remain disabled.

The first PR around this contract should add executable schemas and tests incrementally, not attempt to claim the entire platform in one merge. Keep the PR Draft until actual cloud-worker and end-to-end evidence exists.


## Continuous execution correction

The wave labels below are task groupings and dependency neighborhoods, not global stage barriers. Independent tasks run concurrently as soon as their own interfaces, ownership reservations, safety/capability grants and budget envelopes are ready.

The first raw Inkling 2 Mini GPU baseline and inference optimisation loop is a separate parallel track. It does not wait for two-cloud-worker coding qualification or full Command Center completion; it needs only exact candidate/backend pins, external durable run receipts, supervised process-tree STOP/destroy and explicit owner approval for the specific spend envelope. The one-agent → two-worker sequence measures accepted coding goodput in its own track. The one physical GPU remains exclusively leased during isolated benchmark windows while CPU-side infrastructure, tests, source audits and UI work continue.

See [CONTINUOUS_PARALLEL_INFERENCE_OPTIMIZATION_LOOP_2026-12-04.md](CONTINUOUS_PARALLEL_INFERENCE_OPTIMIZATION_LOOP_2026-12-04.md). This correction supersedes any reading of Wave 0/1/first-live qualification as a requirement to finish the whole control plane before beginning a bounded raw inference benchmark.
