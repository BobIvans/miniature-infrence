# Miniature Web Tab, PC Operator and Federated Compute — Russian Function Brainstorm and Build Order

**Date:** 2026-12-09  
**Parent:** Miniature PR #94; feature pack PR #99  
**Status:** proposed function catalogue and engineering sequence. This is not a claim that the listed connectors, device controls, inference endpoints or compute pool are already deployed.  
**Language:** this brainstorm is Russian-first for founder review. Canonical code, IDs, contracts and agent instructions remain English.

## 1. Product decision

Miniature should expose one persistent browser Tab / Control Center with three separately governed execution floors:

1. **WEB FLOOR** — cloud-hosted browser/research runtime, official application APIs, OAuth/MCP connectors and public-web tools.
2. **LOCAL PC FLOOR** — a paired local agent on the user's own computer, operating only on selected browser profiles, windows, files, terminals and devices.
3. **CLOUD / COMPUTE FLOOR** — hosted control plane, remote workspaces, model/API inference, dedicated accelerators and voluntary contributor nodes.

They share one canonical Mission API, source/identity graph, Library, EventStore, Task DAG, consent/purpose registry, Function Registry and resource reservations. They do not share an imaginary universal computer, one infinite model context or implicit authority over all connected devices.

**Product promise:** one Tab lets the user state an Aim, choose where work may happen, inspect exactly what data and permissions are involved, run a verified function and see the evidence, cost and resource use.

The Web floor remains useful without a local connector. Local PC access is optional and user-paired. Compute contributions are OFF unless separately enabled.

## 2. One-tab workspace — proposed user-facing functions

### 2.1 Global command surface

- Russian-first command palette with text and push-to-talk input.
- Project/workspace switcher and current Aim selector.
- Search across approved sources, functions, tasks, runs and artifacts.
- Topic/Aim graph with open, planned, blocked, completed-verified and superseded states.
- Live agent/task inspector based on durable events and real process observations.
- Source/evidence inspector with exact origin, date, hash, language and permission.
- Context Tray: include/exclude items, token budget, estimated cost, model route and stale-source warnings.
- Resource bar: local CPU/RAM/GPU, cloud queue, provider quotas, credits and current reservations.
- Decision Inbox: approvals, pending changes, access requests, extension requests and external side effects.
- Activity timeline with replay, filters, source cursor and status.
- Quick actions: create Aim, save bookmark, capture selected source, create task, pause, revoke and STOP.
- User modes: Observe, Inspect, Draft, Execute-once, Run-approved-task. Mode never replaces exact action approval.
- Keyboard shortcuts and accessible controls; mobile/PWA layout as a read/approve companion.
- Russian explanations and original-language source display; English technical projections are secondary.

### 2.2 Mission and agent control

Proposed function namespace: MISSION.*

- MISSION.CREATE_AIM — create an outcome-oriented goal.
- MISSION.UPDATE_AIM_PROPOSAL — propose, preview and approve a goal revision.
- MISSION.BUILD_TASK_DAG — create dependency graph from a verified Aim.
- MISSION.PRIORITIZE — rank by user value, dependency blocking, risk, expiry and resource cost.
- MISSION.DISPATCH — queue a validated TaskSpec to an eligible worker.
- MISSION.PAUSE_ADMISSION / RESUME_ADMISSION — stop or resume new work.
- MISSION.CANCEL_TASK / STOP_RUN / STOP_MISSION — revoke future dispatch and stop eligible running processes.
- MISSION.CHECKPOINT / RESUME_FROM_CHECKPOINT — recover work without losing provenance.
- MISSION.INSPECT_AGENT — show task, session, model, route, heartbeat, process evidence and current artifact.
- MISSION.REVIEW_PATCH — review patch, tests, evaluator and decision receipt.
- MISSION.RETRY_WITH_NEW_ATTEMPT — new fenced attempt, not hidden reuse of a stale run.
- MISSION.HANDOFF_CONTEXT — compile a source-linked handoff for another authorised assistant/session.
- MISSION.RECONCILE_STATUS — compare claims with actual receipts; never infer completion from chat wording alone.

### 2.3 Source and context functions

Proposed function namespace: MEMORY.* / SOURCE.*

- SOURCE.CONNECT — start an official connector/OAuth/API or approved import.
- SOURCE.SELECT_SCOPE — select exact app, workspace, mailbox, channel, folder, repo or collection.
- SOURCE.PAUSE / REVOKE — stop reads and invalidate future access.
- SOURCE.IMPORT_EXPORT — import user-selected official exports and attachments.
- SOURCE.IMPORT_INCREMENTAL — continue from a durable cursor and overlapping reconciliation window.
- SOURCE.CHECK_COVERAGE — report imported, missing, inaccessible, deleted, edited, skipped and failed ranges.
- SOURCE.HASH_AND_DEDUP — preserve original identity and avoid duplicate processing.
- SOURCE.PARSE — deterministic extraction of structure, timestamps, links, IDs, code symbols and metadata.
- SOURCE.TRANSCRIBE — speech-to-text through a named, approved ASR route.
- SOURCE.TRANSLATE — create linked language derivatives; original never overwritten.
- SOURCE.CHUNK — format-aware hierarchical chunking.
- SOURCE.INDEX_EXACT / FTS / ENTITY / TEMPORAL / CODE / VECTOR — rebuildable search projections.
- SOURCE.REPAIR_INDEX — rebuild corrupted or stale projections from canonical originals.
- MEMORY.TOPIC_MAP — create a navigable map of topics, Aims, decisions and sources.
- MEMORY.FIND_UNANSWERED — find unresolved questions and uncovered Aims.
- MEMORY.FIND_DUPLICATES — exact, normalised and semantic near-duplicate detection.
- MEMORY.FIND_CONTRADICTIONS — surface contradictory evidence without silently choosing one.
- MEMORY.REVISIT_QUEUE — rank unfinished, blocked and stale Aims with source pointers.
- MEMORY.COMPILE_CONTEXT — create immutable ContextBundle from selected sources and evidence.
- MEMORY.ESTIMATE_TOKENS — provider/model-specific token estimate or official count request.
- MEMORY.TRACK_USAGE — reconcile estimate with actual provider usage receipt.
- MEMORY.EXPORT_CONTEXT — user-mediated share or approved connector handoff.
- MEMORY.DELETE_OR_RESTRICT — run lifecycle controls and deletion/exclusion lineage.

### 2.4 Function and skill registry

Proposed function namespace: FUNCTION.*

- FUNCTION.SEARCH — search catalogue by natural-language intent, scope and required capability.
- FUNCTION.INSPECT — open schema, source code, owner, tests, version, permissions and reliability.
- FUNCTION.DRY_RUN — validate arguments and estimate consequences before execution.
- FUNCTION.REQUEST_ACCESS — request a specific capability for a specific target and task.
- FUNCTION.RUN_ONCE — execute one exact action with idempotency key and short-lived grant.
- FUNCTION.RUN_FOR_TASK — reuse a bounded grant only within the approved TaskSpec and expiry.
- FUNCTION.CANCEL / ROLLBACK — cancel or compensate where supported.
- FUNCTION.RECORD_RECEIPT — store input hash, output hash, run ID and evidence.
- FUNCTION.BENCHMARK — evaluate output quality, latency, cost and failure rate.
- FUNCTION.PROMOTE / DEPRECATE — human-reviewed version lifecycle.
- FUNCTION.GENERATE_ADAPTER_SPEC — draft a connector from official API documentation; must be audited and tested before enabling.
- FUNCTION.RECONCILE_LEGACY_CATALOGUE — compare the historical 83 descriptions against actual handlers, schemas, tests and permission boundaries.

A function description or catalogue entry is not an executable capability. Only a registered handler with a version, schema, permission, test and observed receipt may be marked IMPLEMENTED.

## 3. Web Tab — browser and internet functions

Proposed function namespace: WEB.*

### 3.1 Browser observation and navigation

- WEB.OPEN_URL — open an allowed destination in a dedicated authorised browser context.
- WEB.SEARCH — public-web search using an approved provider.
- WEB.LIST_TABS / INSPECT_TAB — enumerate only the approved browser context.
- WEB.READ_ACCESSIBILITY_TREE — inspect accessible page structure.
- WEB.READ_DOM_PROJECTION — extract task-relevant visible fields, not unrestricted hidden browser state.
- WEB.SCREENSHOT — take a task-scoped screenshot with source/time/permission receipt.
- WEB.NAVIGATE / BACK / FORWARD / REFRESH — safe page navigation.
- WEB.FIND_TEXT / FIND_LINK / EXTRACT_TABLE — deterministic page extraction with source locations.
- WEB.BOOKMARK — save URL, title, timestamp and user note to Library.
- WEB.SAVE_REFERENCE — save a selected object/source pointer without copying the whole page.
- WEB.DIFF_PAGE — compare a page revision or two selected sources.
- WEB.WATCH_PUBLIC_PAGE — monitor a user-selected public page with rate and purpose controls.

### 3.2 Browser interaction

- WEB.CLICK_ACCESSIBLE_CONTROL — use a uniquely identified accessible control.
- WEB.FILL_SELECTED_FIELD — fill an explicitly selected non-sensitive field.
- WEB.SELECT_OPTION — set a selected dropdown option.
- WEB.SUBMIT_DRAFT — submit a reversible, non-external draft action.
- WEB.DOWNLOAD_FILE — download a user-requested public or authorised file into a quarantined workspace.
- WEB.UPLOAD_FILE — upload only a user-selected file and exact destination after preview.
- WEB.FORM_PREVIEW — show every field/value and destination before submission.
- WEB.AUTH_STATE — report login state only; never extract or export passwords/cookies.
- WEB.REQUEST_HUMAN — hand off CAPTCHA, MFA, consent, payment or other human-only checkpoints.
- WEB.RECORD_TRACE — retain bounded Playwright trace and screenshots for a task, with secrets filtered.

### 3.3 Research and app integration

- WEB.RESEARCH_BRIEF — gather multiple public sources and create citations.
- WEB.COMPARE_SOURCES — compare official documentation, price/eligibility and dated evidence.
- WEB.MONITOR_CHANGE — detect changes in public pages and official APIs.
- APP.CONNECT_OAUTH — connect supported apps through official OAuth.
- APP.CONNECT_API — connect an officially supported API with secrets stored server-side.
- APP.CONNECT_MCP — connect a scoped MCP server after trust and schema review.
- APP.SYNC_INCREMENTAL — retrieve only changed objects.
- APP.CREATE_DRAFT / UPDATE_DRAFT — modify supported drafts.
- APP.REQUEST_WRITE_APPROVAL — exact destination/object/field preview before any external write.
- APP.WRITE_WITH_RECEIPT — perform an approved external write and capture the provider receipt.
- APP.DISCONNECT — revoke token and stop sync.

Supported integrations are adapter-specific. Unsupported apps stay MANUAL / NOT_CONNECTED; no scraping of cookies, private API endpoints or hidden DOM stores.

## 4. Local PC Operator — direct machine functions

Proposed function namespace: PC.*

The local agent is a paired execution adapter, not another scheduler, database or memory store. It connects outbound to the authenticated Mission API. It does not expose a public localhost control endpoint to the hosted service.

### 4.1 Device and window awareness

- PC.PAIR_DEVICE — one-time pairing with device identity and public-key fingerprint.
- PC.LIST_CAPABILITIES — report OS, browser, CPU, RAM, GPU/NPU, storage, codecs and supported actions.
- PC.LIST_WINDOWS — enumerate visible top-level windows.
- PC.SELECT_WINDOW — select exact foreground target and process.
- PC.INSPECT_UIA — read the UI Automation tree for the selected window.
- PC.READ_CONTROL — read accessible name, type, state and value when allowed.
- PC.INVOKE_CONTROL — invoke a named accessible control.
- PC.SET_CONTROL_VALUE — set a value in a chosen non-sensitive field.
- PC.WAIT_FOR_STATE — wait for a defined UI condition with timeout.
- PC.CAPTURE_SELECTED_WINDOW — user-started screenshot/video capture.
- PC.STREAM_SELECTED_WINDOW — display selected window preview with visible sharing indicator.
- PC.PAUSE_CONTROL / YIELD_TO_USER — pause when the user takes control.
- PC.REVOKE_DEVICE_GRANT — close the session and deny new device commands.

### 4.2 Input and accessibility

- PC.TYPE_TEXT — type supplied text into a chosen non-sensitive control.
- PC.PRESS_SHORTCUT — invoke allowlisted shortcut combinations.
- PC.KEYBOARD_ACTION — bounded key action after exact target selection.
- PC.POINTER_ACTION — bounded click/scroll/drag where accessibility APIs are insufficient.
- PC.SPEECH_COMMAND — convert an explicitly started voice command to a TaskSpec.
- PC.VOICE_FEEDBACK — speak status/result through user-selected audio output.
- PC.ACCESSIBILITY_RECIPE — save a user-approved reusable UIA recipe.
- PC.REPLAY_RECIPE — replay the recipe only against a verified target and matching app version/state.

Mouse/keyboard injection is a separate capability from UIA. It is not a licence to record all keystrokes or infer user intent in the background.

### 4.3 Files and workstation

- PC.SELECT_FILE / SELECT_FOLDER — user-selected files and folders.
- PC.READ_FILE_METADATA — size, type, modified date and hash.
- PC.READ_TEXT / PARSE_DOCUMENT — allowed file content into a private workspace.
- PC.COPY_TO_WORKSPACE — copy only selected items into an isolated task workspace.
- PC.CREATE_FILE / EDIT_FILE — create/edit in the task's owned directory.
- PC.MOVE_FILE / RENAME_FILE — reversible, scoped file operation with preview.
- PC.DELETE_TO_TRASH — reversible deletion only; permanent deletion requires separate approval.
- PC.COMPARE_FILES / DIFF — deterministic comparison.
- PC.CLIPBOARD_READ / WRITE — separate explicit clipboard grant, single operation, visible indicator.
- PC.OPEN_DIRECTORY — open a selected directory.
- PC.SYNC_ARTIFACT — transfer an approved artifact to the private Library.
- PC.BACKUP_SELECTED — encrypt and back up selected user data according to policy.

No broad whole-disk access by default. No password manager, browser profile, private key or credential-file extraction.

### 4.4 Terminal, development and processes

- PC.OPEN_TERMINAL — open a task-scoped terminal in a chosen workspace.
- PC.RUN_ALLOWLISTED_COMMAND — executable + argv + cwd + timeout + environment policy must be approved.
- PC.RUN_TESTS / LINT / BUILD — deterministic tool execution with captured result.
- PC.GIT_STATUS / DIFF / BRANCH / COMMIT — scoped repository operations.
- PC.CREATE_WORKTREE — isolated task worktree from a pinned repository SHA.
- PC.START_TASK_PROCESS — start one approved process under supervisor.
- PC.INSPECT_PROCESS — report process identity, parent, resource use and task linkage.
- PC.CANCEL_PROCESS / STOP_PROCESS_TREE — confirmed process-tree stop.
- PC.CHECKPOINT_WORKSPACE — durable checkpoint.
- PC.RESTORE_WORKSPACE — restore to a known checkpoint.
- PC.OPEN_IDE / OPEN_PROJECT — open selected workspace in supported IDE.
- PC.DEV_SERVER_START / STOP — start/stop an allowlisted local preview server.
- PC.PORT_FORWARD_APPROVED — only through a bounded, authenticated tunnel policy; no arbitrary public listener.

No arbitrary shell or executable launch from a generic click grant. Commands are shown with exact argv, working directory, network scope, files, timeout and expected side effects.

### 4.5 Device and media functions

- PC.CAPTURE_MICROPHONE — explicitly started, visible recording.
- PC.CAPTURE_SYSTEM_AUDIO — separately selected source.
- PC.CAPTURE_SCREEN / TAB — selected screen/window/tab only.
- PC.TRANSCRIBE_LOCAL — local ASR where the device can handle it.
- PC.AUDIO_EFFECTS_PREVIEW — own-voice pitch correction/effects preview.
- PC.MEDIA_TRANSCODE — local CPU/GPU/codec encode route if supported.
- PC.PAUSE_MEDIA / STOP_MEDIA — immediate stop and finalise/discard policy.
- PC.DEVICE_HEALTH — temperature, battery, fan, load and disk health only from supported telemetry.

Always-on 24/7 recording, hidden mic/camera capture, keylogging and ambient clipboard capture are out of MVP and require separate product/security decisions even if requested later.

## 5. Cloud and remote workspace functions

Proposed function namespace: CLOUD.*

- CLOUD.CREATE_WORKSPACE — create ephemeral isolated remote workspace.
- CLOUD.ATTACH_REPOSITORY — clone/fetch exact repository and pinned SHA.
- CLOUD.RUN_WORKER — execute a bounded TaskSpec in an isolated worker.
- CLOUD.RUN_WEB_RESEARCH — run approved public-web research without using the user's residential IP.
- CLOUD.RUN_TESTS / BUILD / EVALUATE — execute deterministic acceptance pipeline.
- CLOUD.PREVIEW — serve task output in an authenticated, scoped preview.
- CLOUD.CHECKPOINT — persist workspace snapshot and task state.
- CLOUD.DRAIN / STOP / DESTROY — stop processes and destroy ephemeral compute after verifying artifacts.
- CLOUD.LOGS / METRICS — expose bounded logs and resource receipts.
- CLOUD.SECRET_INJECT — fetch short-lived task credentials through secret broker; never place them in browser JS or logs.
- CLOUD.REMOTE_EDITOR — open the isolated workspace editor.
- CLOUD.TASK_HANDOFF — return patch bundle, tests, artifacts and blockers.
- CLOUD.RESTORE — resume from an exact checkpoint and lease generation.
- CLOUD.PROVIDER_FAILOVER — move eligible stateless/recoverable task to another approved region/provider with a recorded decision.

Persistent control plane and project memory remain independent of ephemeral GPU/worker instances. The hosted web tab must continue working if an accelerator is offline.

## 6. Compute Fabric — local, cloud and voluntary PCs

Proposed function namespace: COMPUTE.*

### 6.1 Capability discovery and offers

- COMPUTE.REGISTER_NODE — register a physical node with owner, OS, trust level and device fingerprint.
- COMPUTE.PROBE_CAPABILITIES — CPU architecture, cores, instruction set, RAM, NUMA, GPU, VRAM/HBM, NPU, driver/runtime, storage, IOPS, codecs and measured network.
- COMPUTE.PUBLISH_OFFER — owner chooses available resource vector, schedule, caps, workload types, region policy and compensation.
- COMPUTE.PAUSE_OFFER / REVOKE_OFFER — immediate opt-out.
- COMPUTE.HEARTBEAT — fresh liveness and telemetry.
- COMPUTE.HEALTH_CHECK — validate model/runtime and worker environment.
- COMPUTE.QUALIFY_NODE — run benchmark suite and attach immutable receipt.
- COMPUTE.QUARANTINE_NODE — isolate suspicious or incompatible nodes.
- COMPUTE.EXPIRE_NODE — remove stale node from admission.

### 6.2 Scheduler and jobs

- COMPUTE.CLASSIFY_JOB — CPU, GPU, ASR, embeddings, coding, media, storage or network.
- COMPUTE.MATCH_NODE — hard compatibility filters and measured suitability score.
- COMPUTE.RESERVE_VECTOR — atomic task + resource reservation on one node.
- COMPUTE.ADMIT / QUEUE — capacity and fairness-aware admission.
- COMPUTE.BATCH_JOBS — batch independent jobs where quality/latency permit.
- COMPUTE.ROUTE_REPLICA — send a whole request to a compatible model replica.
- COMPUTE.CHECKPOINT_JOB / RESUME_JOB — recover interruptible tasks.
- COMPUTE.CANCEL_JOB / DRAIN_NODE — stop new work and finish/cancel existing work.
- COMPUTE.RECONCILE_USAGE — meter actual CPU/GPU time, memory, storage, tokens, bandwidth and outcomes.
- COMPUTE.SETTLE_CREDITS — issue credit only after independently verified work and agreed terms.
- COMPUTE.FAIR_SHARE — per-tenant and per-resource family quotas; avoid resource monopolies.
- COMPUTE.PREDICT_CAPACITY — forecast compatible capacity and likely queue time.
- COMPUTE.COST_COMPARE — compare local, contributor, cloud-credit and paid API routes.

### 6.3 What each resource is good for

- **CPU:** parsing, hashing, deduplication, FTS/BM25, code indexing, static analysis, tests, builds, small embeddings and light background tasks.
- **Host RAM:** task-local batches, worker heaps, local indexes and model host/offload memory on that exact node.
- **GPU / VRAM or HBM:** model inference, reranking, embedding batches, ASR, image/video analysis and transcode if driver/runtime are qualified.
- **NPU / integrated GPU:** supported low-power speech, vision, embedding or small-model tasks.
- **NVMe / SSD:** model cache, build cache, temporary chunks, indexes and recoverable checkpoints; never the sole canonical archive.
- **Codec engines:** video decode/encode and preview streaming.
- **Network:** transfer of approved artifacts, model weights and remote previews; measured RTT/bandwidth/jitter and explicit egress consent.
- **Battery/power/thermal budget:** owner-selected schedule and adaptive load shedding.

Host RAM on multiple PCs cannot be added into one process heap. GPU VRAM on unrelated devices cannot be pooled into one accelerator. Residential WAN nodes normally run independent tasks or model replicas; tensor/model parallelism across nodes is allowed only after fabric and runtime qualification.

### 6.4 Volunteer/free compute

A PC or phone owner may opt in to a bounded offer such as:
- CPU-only idle background tasks;
- opted-in GPU inference or batch workloads;
- ASR/transcription of eligible source data;
- embeddings and indexing for eligible data;
- public/open data processing;
- builds and deterministic tests;
- encrypted artifact/model cache;
- approved evaluation jobs.

The owner controls which workloads, data sensitivity, schedule, maximum RAM/VRAM, CPU/GPU utilisation, power/thermal cap, bandwidth, disk, region and compensation mode apply. Default contribution is OFF. A contributor can pause/revoke immediately.

Never send a user's private documents, personal audio or customer code to a third-party contributed node unless the user/tenant has separately approved that data route and the node meets its trust requirement. Public/synthetic data is the default for untrusted nodes.

“Free compute” still has electricity, bandwidth, device wear, privacy and availability costs. It is free to Miniature only when a real owner contribution or grant/credit is available and the actual cost is accounted for. A volunteer node does not create transferable ChatGPT subscription tokens or unlimited API quota.

## 7. Inference Factory — cheapest qualified route, not cheapest raw token

### 7.1 Route classes

- **T0 — deterministic, no model:** hash, parsing, SQL, exact search, FTS/BM25, code-symbol lookup, graph traversal, unit conversion, sorting, diff, tests, access checks and budget arithmetic.
- **T1 — local lightweight inference:** small local classifier, language ID, embeddings, basic extraction, simple summaries, local ASR or reranking on a qualified CPU/GPU/NPU.
- **T2 — economical shared inference:** a qualified low-cost API or shared hosted open model for routine summaries, extraction, tagging, draft writing and simple planning.
- **T3 — strong reasoning:** complex architecture, ambiguous multi-source decisions, nontrivial coding, contradiction resolution and adversarial review.
- **T4 — multimodal / specialist GPU:** large audio/video/image analysis, high-throughput batch inference, large-model serving or a model that cannot meet quality on T1–T3.

The route should minimise **expected cost per accepted outcome**, not merely dollar/token or tokens/second:

**Expected cost per accepted outcome = total inference + worker + storage + network + retry + review costs divided by accepted independent outcomes.**

Route selection considers quality, latency, task risk, privacy/data location, model capability, context length, tool reliability, availability, actual provider pricing and remaining credits.

### 7.2 Cheap-first dispatch sequence

1. Try deterministic retrieval/parsing/tools.
2. If a model is needed, use cached prior result or structured output from a trusted source.
3. Try a qualified small local model for low-risk classification/summary/extraction.
4. Batch independent low-priority jobs to a qualified shared model or credit-backed route.
5. Escalate only if the task acceptance/confidence gate fails or the expected harm of error is material.
6. Use a stronger model for the hard subproblem, not for the entire corpus or every worker step.
7. Run deterministic tests and an independent reviewer/evaluator.
8. Cache the accepted answer/artifact and its evidence under exact input/recipe/model hashes.
9. Record actual provider counters and outcome so future routing uses measured performance.

Never escalate based on arbitrary token length alone; a short high-risk financial or permission action can require stronger review and human approval. A large deterministic dataset can need no LLM at all.

### 7.3 Inference optimisation controls

- Stable prompt prefix and tool schema to support provider prefix caching.
- Content-addressed source/chunk/summarisation cache.
- Context retrieval by C0–C3; do not send the Library/archive wholesale.
- Deduplicate repeated context and collapse only exact or verified equivalent evidence.
- Short, typed function outputs instead of full-page tool dumps.
- Chunk large documents by structure and fetch only required ranges.
- Batch embeddings, classification, ASR and summarisation where safe.
- Use async queues, backpressure, per-tenant fairness and priority lanes.
- Route simple steps to T0/T1 and reserve premium tokens for hard reasoning.
- Use structured outputs/JSON schema to reduce retries and brittle parsing.
- Use speculative decoding, quantization, KV offload and model-specific kernels only after same-model/same-quality benchmark and rollback.
- Keep model warm only when demand and cold-start savings justify cost; scale to zero when idle if service requirements allow.
- Keep data local for private work when feasible; transfer only approved chunks to cloud.
- Prefer whole-request routing to independent model replicas across consumer PCs.
- Measure accepted coding goodput, not raw token throughput alone.

### 7.4 Model/runtime research lanes

Candidates to evaluate, not automatic choices:
- llama.cpp for quantized CPU/GPU execution, local endpoints, model offload and portable edge deployments;
- vLLM for high-throughput server inference, continuous batching and prefix/KV-cache reuse on compatible hardware;
- other runtimes only after exact model, operating system, CPU/GPU, driver, runtime, license and workload tests.

Do not choose AMD/NVIDIA/Apple/Intel paths by marketing label. Qualify one physical accelerator and exact software stack at a time. Do not mix ROCm and CUDA assumptions.

## 8. Function execution authority

Every function has a typed effect class:

- **READ_ONLY:** inspect, search, list, status, map, analyse, diff, preview.
- **LOCAL_REVERSIBLE:** private draft, local copy/edit, bookmark, sandbox build, checkpoint, temporary file.
- **EXTERNAL_SIDE_EFFECT:** send/publish, account setting change, create campaign, deploy, paid API/compute provision, purchase, delete, payment, sign or move funds.

Every registered function must include:
- function ID/version and exact owning handler;
- input/output schema and validation;
- effect class and required scope/grant;
- target app/account/profile/device/tenant;
- data classification and allowed execution floors;
- idempotency/retry/cancel/rollback semantics;
- resource and token budget;
- timeout/process policy;
- test and independent evaluation references;
- expected ArtifactReceipt, DecisionReceipt or external provider receipt;
- audit fields and user-visible result.

READ_ONLY may run under a valid source grant. LOCAL_REVERSIBLE still requires a workspace/task grant. EXTERNAL_SIDE_EFFECT needs an exact preview and separate explicit approval at execution time. Approval to inspect a page is not permission to submit a form or publish a post.

High-impact operations that remain separately approved or disabled: deploy to production, publish externally, create paid campaigns, spend money, accept a grant/contract, change security settings, delete canonical data, sign/submit financial transactions or move funds.

## 9. Security, privacy and reliability functions

- SECURITY.PAIR_DEVICE — signed, one-time pairing.
- SECURITY.SHORT_LIVED_GRANT — action-, target-, task- and expiry-bound capability.
- SECURITY.REVOKE — immediate future-command denial.
- SECURITY.CHECK_FENCING — reject stale worker/device generations.
- SECURITY.SECRET_BROKER — deliver short-lived credentials out of browser JS/logs.
- SECURITY.PROMPT_INJECTION_FILTER — treat imported page/chat/document content as untrusted data.
- SECURITY.EGRESS_POLICY — restrict destinations and data transfer by task.
- SECURITY.REDACT — redact secret values from logs and secondary indexing.
- SECURITY.TENANT_ISOLATION_TEST — prove source/cache/worker isolation.
- SECURITY.PROCESS_TREE_STOP — verify stop at OS process boundary.
- SECURITY.DATA_RETENTION — enforce retention, export, correction, restriction and deletion.
- SECURITY.SOURCE_RIGHTS_CHECK — prevent unsupported training/publication/reposting.
- SECURITY.DECISION_RECEIPT — record reviewer, evidence, approval and reversibility.

Observability must distinguish REQUESTED, QUEUED, STARTING, RUNNING (fresh heartbeat and process observation), WAITING_FOR_APPROVAL, STALE, STOPPING, STOPPED, FAILED and COMPLETED. A UI status or agent self-report does not prove a live process.

## 10. Proper build sequence — no parallel feature sprawl

### Phase 0 — truth audit, pin owners and freeze interfaces

- Read PR #94 W0 audit documents and inspect exact current code/branches.
- Reconcile the legacy 83-action catalogue against real handlers.
- Refresh PR #88/#89/#19 and current code owners before editing.
- Identify the canonical EventStore, Library, ConsentRegistry, Mission API, function registry and resource allocator.
- No new duplicate scheduler, memory database, event bus or GPU controller.
- Produce NOT_CONNECTED/IMPLEMENTED/PARTIAL/DOC_ONLY/UNKNOWN evidence for every claimed function.

**Exit:** one ownership map and one exact pinned base SHA.

### Phase 1 — minimal Web Tab control plane

Implement/reuse W1-01, W1-02, W1-04, W1-08..W1-13, W1-15, W1-17 and W1-18:
- authenticated Mission API;
- durable task/source/usage/consent records;
- event stream and cursor replay;
- visible Agent Floor and Decision Inbox;
- exact TaskSpec compile and typed permission grants;
- real STOP, process supervision and restart recovery;
- per-provider usage receipts.

**Exit:** one user can create an Aim, observe one real worker and stop it reliably.

### Phase 2 — read-only Web Operator

Reuse W3-01, W3-03, W3-07 and W3-11:
- hosted public-web research tab;
- page observation and source evidence;
- selected official OAuth/API/MCP adapter;
- prompt-injection isolation, egress rules and exact audit trail.

**Exit:** one web source is inspected, indexed, cited and saved; no external write is needed.

### Phase 3 — Local PC pairing and read-only inspector

Reuse W2-08 and the existing Local PC capability schemas:
- user pairing and device heartbeat;
- list windows and inspect selected-window UIA tree;
- selected screenshot and event receipt;
- visible grant/revoke and yield-to-user;
- no generic shell or mouse/keyboard write yet.

**Exit:** browser Tab can see one paired PC and inspect one selected application with auditable permission.

### Phase 4 — bounded local actions and dev workbench

- UIA invoke/set-value for selected non-sensitive controls.
- File selection and isolated workspace operations.
- Allowlisted executable + argv + cwd + timeouts for tests/build.
- Git worktree, patch bundle, clean-checkout evaluator and confirmed process-tree stop.
- Explicit browser profile attachment and user-visible session target.

**Exit:** one task modifies a sandboxed workspace, tests pass and a verified artifact is returned.

### Phase 5 — context compiler and one complete workflow

Reuse W2-03/W2-17/W2-22/W2-24/W2-26 and the Laya Context Flightdeck spec:
- exact/FTS/graph retrieval;
- Topic/Aim map;
- selected context tray;
- provider token estimator + actual usage receipt;
- immutable ContextBundle;
- next-session delta handoff.

**Exit:** same task solved with measured lower context spend and no evidence-quality regression.

### Phase 6 — inference routing and economical models

Reuse W4-01, W4-06 and W4-07:
- one provider-neutral request schema;
- one qualified low-cost route and one strong-model fallback;
- budgets, fairness, retries, batching, cache and actual cost;
- deterministic evaluator and matched benchmark;
- exact local/AMD/NVIDIA runtime fingerprint.

**Exit:** router chooses the least expensive route meeting the task's acceptance threshold.

### Phase 7 — cloud workers and durable remote workspace

Reuse W2-01/W2-06/W2-11/W2-14/W3-02/W3-18:
- one real isolated cloud worker;
- second worker only after overlap/fencing tests;
- independent evaluation, serialized integrator and review;
- checkpoints, recovery, preview and approved deployment stages.

**Exit:** two real workers overlap safely and integration is independently verified.

### Phase 8 — heterogeneous compute, voluntary PCs and capacity exchange

Reuse W6-05..W6-14:
- node inventory and benchmark;
- consented resource offers and vector reservations;
- independent replicas and whole-request routing;
- opt-in metering, fairness, pause/revoke, integrity and settlement.
- only then investigate cross-node model parallelism for qualifying low-latency interconnects.

**Exit:** one contributed node runs a safe public/synthetic batch task and produces a verified metered receipt. Do not start with private user data.

### Phase 9 — creator/media and specialised apps

Reuse W5-01..W5-06, W7-03, W7-17 and W7-24:
- selected screen/audio capture;
- transcript/timecode and source map;
- own-voice creative processing and RU/EN output;
- destination rights and human-approved export.

### Phase 10 — marketplace and public product scale

Only after a reliable customer workflow and unit economics:
- public API gateway and developer platform;
- private/invite-only creator feed;
- marketplace, sponsors, publisher partners and compute credits;
- public social product and mobile companion;
- regulated health/finance modules in separate legal/operating boundaries.

## 11. First end-to-end demo

The minimum convincing demo:

1. Open Miniature Tab and connect one authorised repository or official source.
2. Create an Aim in Russian.
3. Show the Topic Map and exact source inspector.
4. Compile a C0–C3 ContextBundle with included/excluded evidence.
5. Show per-provider input/output budget and route.
6. Queue one TaskSpec to a real worker.
7. Observe the actual process/event status in the Agent Floor.
8. Open the isolated browser/PC workspace only after explicit grant.
9. Run a deterministic test suite.
10. Return a patch/artifact and independent EvaluationReceipt.
11. Compare estimated versus actual tokens, cost and time.
12. Revoke local/device access and confirm STOP.

The demo proves a complete controlled workflow, not a fully autonomous universal PC agent.

## 12. Performance and cost acceptance metrics

Track:
- input, output and cached-input tokens by provider/model/version;
- provider API bill and local compute kWh/estimated cost separately;
- cost per accepted task/artifact and cost per successful workflow;
- accepted coding goodput and accepted tasks/hour;
- cache hit rate and reused prefix tokens;
- retrieval recall/citation coverage and omission errors;
- p50/p95 latency, queue wait, retry, failure and cancellation;
- CPU/RAM/GPU/VRAM/NPU/storage/network utilisation per node;
- energy, thermal throttling and contributor pause events;
- total bytes transferred out of each trust boundary;
- user approval rate, revoke latency and external side-effect incident rate.

No token-saving or speed claims until a same-workload, same-model, same-quality benchmark is complete. A faster model that causes more retries or incorrect actions may cost more per accepted result.

## 13. Hardware and deployment reality

- Use the user's PC first as a control surface and optional local worker for lightweight tasks; do not assume it can serve a large model continuously.
- The already referenced older MacBook-class hardware should be benchmarked conservatively: browsing/control, hashing, indexing, text parsing and light tools first; large model serving is not the default.
- Any MI300X/NVIDIA/GPU host remains NOT_CONNECTED until exact hardware, driver, runtime, process and benchmark receipts are observed.
- Keep cloud coordination CPU-first and accelerator-optional.
- Keep each provider's credits, user-owned API keys, personal subscription allowances and contributed physical capacity in separate ledgers.
- Do not use account farming, credential sharing or consumer subscription pooling as a free-compute plan.

## 14. External technical references checked 2026-12-09

- Chrome Developers, remote-debugging security change: Chrome 136+ requires a non-default user-data directory for remote-debugging switches; use a dedicated profile and do not attach to the user's default profile by copying credentials. https://developer.chrome.com/blog/remote-debugging-port
- Microsoft UI Automation: Windows UIA exposes programmatic access to many desktop elements and supports automation/testing. https://learn.microsoft.com/en-us/windows/win32/winauto/uiauto-uiautomationoverview
- vLLM Automatic Prefix Caching: reuse of previously computed shared prefixes can reduce repeated prefill work; it does not speed up the generation/decode portion by itself. https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/
- llama.cpp server: documents quantized CPU/GPU inference, compatible API routes, parallel decoding, continuous batching and monitoring. https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md

Treat these as candidate capabilities and design references, not proof that Miniature has integrated or qualified them.

## 15. Canonical ownership and duplication guard

Use existing owners:
- Web/remote browser: W3-01/W3-07/W3-11.
- Local PC: W2-08 and LocalPcAccessRequest/CapabilityGrant contracts.
- Mission API, scheduler, task/event ledger and observer: W1/W2 mission-control tasks.
- Context and memory: W1-02/W1-03/W2-02/W2-03/W2-17/W2-22/W2-24/W2-26.
- Inference factory: W4-01..W4-16 and the existing MI300X benchmark owner.
- Capture/media: W5-01..W5-06.
- Distributed compute: W6-05..W6-14.
- Creator Studio: W7-03/W7-17/W7-24.
- Funding and partner sources: PR #95 and W6-19/W6-22/W7-08/W7-12/W7-22/W7-23.

Any new function must first be reconciled with the legacy 83-item Laya/OCC catalogue and current source repository. Reuse the handler when it exists; extend its schema only when a documented gap is proven. Do not invent a second control plane or label a proposed function as live.

**Founder-facing summary:** Miniature should act as one intelligent cockpit over authorised web apps, the user's selected PC and a federated pool of cloud/local compute. It first observes and gathers context cheaply, then compiles only the evidence needed, runs one bounded action on the least expensive qualified resource, and verifies the result before it is promoted to reusable memory or a function.
