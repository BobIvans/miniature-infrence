# Krypton Operator Shell — one voice/action control plane for coding and MI300X

**Status:** implementation contract / Draft PR; no device action or GPU run performed  
**Date:** 2026-12-03  
**Parent UI:** Miniature PR #87 (Krypton Control Center)  
**Inference target:** Thinking Machines Inkling 2 Mini on one AMD Instinct MI300X (gfx942)  
**Hardware/performance status:** UNQUALIFIED until the exact model/runtime/hardware combination is reproduced

## 1. Product decision

Build one **Krypton Local Operator Shell**. It is the only user-facing control path for voice commands, typed instructions, explicit UI actions, coding/repository tasks, selected-window control and the user's own compute jobs.

Voice, text and buttons are different input modalities for the same typed OperatorIntent. They must not create parallel permission systems or independent executors.

This is an operator shell over the existing Miniature control plane, not a new OS kernel, remote-administration product, second scheduler or unrestricted agent with machine-wide authority.

**Primary user outcome:** say or click what needs to happen; see the interpreted intent, target, permissions, resource/cost limits and plan; approve the requested effect; watch progress; stop it; receive a verifiable result.

## 2. Canonical owners to reuse

| Concern | Canonical owner | Rule |
|---|---|---|
| Operator UI | Existing Krypton UI in PR #87 | Extend; do not make a second dashboard |
| Voice intake / Task Language | Laya #32, #73, #74 and #72 | Reuse push-to-talk/STT and typed task normalization |
| PC/selected-window control | Issue #24 | Add a registered local Windows host adapter; selected target only |
| Compute/GPU operations | Issue #79 | Reuse compute scheduler and bounded job contract |
| Goal/Task DAG, EventStore, leases/fencing | Miniature Task 001 / existing scheduler | Sole durable task authority |
| Budgets and spend approval | Existing BudgetGovernor and issue #31 | Hard enforcement outside prompts |
| Worker execution | Existing worker/worktree adapters | One owner per task, isolated workspace |
| Halt and revocation | Existing HaltSupervisor | Out-of-band; workers cannot clear halt |
| Model serving | TASK 002 / inference backends | Separate from agent scheduler |
| Web3 context | Studious Pancake read-only RepoIntel and Market Fabric contracts | No trading/signer/sender capability in Operator Shell |

The current Laya Desk queues validated tasks without starting a worker or provisioning a GPU. PR #87 is primarily the control-center UI. This contract defines the missing common operator and execution boundary; it must not claim that existing components already provide full PC or compute control.

## 3. User interaction pipeline

All inputs use one path:

Voice push-to-talk / Typed instruction / UI button  
→ OperatorIntent  
→ transcript correction, language and target resolution  
→ deterministic validation  
→ capability, permission, budget, target and expiry gates  
→ OperatorPlan preview  
→ fresh user confirmation where required  
→ canonical Task DAG, registered host tool or compute scheduler  
→ independent verification  
→ immutable OperatorReceipt  
→ result, pause or stop.

A model may propose an intent and plan. Deterministic code owns validation and admission. Spoken words are not authorization. Voice confidence, model confidence, a UI label or a prior approval does not grant additional permissions.

The UI must show and allow correction of recognized speech before consequential dispatch. RU and EN are initial supported command languages; LV may be enabled only after its recognition/intent tests pass.

## 4. Typed contracts

Implement versioned Pydantic contracts in the existing package style.

### OperatorIntent

Required fields:
- intent_id, schema_version, idempotency_key;
- actor_id, input_mode (voice, text, button);
- raw_transcript_ref or explicit UI action, normalized intent_text;
- locale, recognition_confidence (nullable for non-voice);
- target_kind, target_id (repo, task, selected window or compute node);
- requested_action and requested arguments;
- repo_sha and task/session IDs where applicable;
- created_at, expires_at and policy_version.

### OperatorPlan

Must bind:
- exact intent ID and actor;
- ordered typed steps with registered tool IDs, not free-form shell text;
- repository/base SHA and non-overlapping owned paths for coding work;
- selected window/session and fresh observation-frame ID for GUI work;
- exact compute node, model/runtime profile and immutable image/model revision for compute work;
- requested permission scopes, confirmation requirement, budget ceiling and deadline;
- preconditions, expected results, stop/revoke path and acceptance checks.

### OperatorReceipt

Must record:
- intent, plan, actor, task and attempt IDs;
- exact target and resource IDs;
- policy and permission-grant versions;
- executed registered tool/action IDs and parameter digests;
- start/end timestamps and terminal state;
- actual token, runtime, GPU-hour and monetary usage when supplied by an authoritative meter;
- output artifact IDs/hashes, test/evaluation results, blockers and cancellation status.

Receipts are append-only evidence, not authorization tokens.

## 5. Registered capability surface

### Read-only capabilities

SHOW_HOST_STATUS, SHOW_GPU_STATUS, LIST_COMPUTE_NODES, SHOW_MODEL_STATUS, LIST_TASKS, SHOW_AGENT_SESSIONS, SHOW_REPO_STATUS, INSPECT_SELECTED_WINDOW and SHOW_RUN_RECEIPT.

Missing telemetry returns NOT_CONNECTED, UNSUPPORTED or UNKNOWN, never invented zeros.

### Bounded local actions

OPEN_APPROVED_APP, OPEN_APPROVED_URL, SELECT_WINDOW, CLICK_FRESH_TARGET, TYPE_IN_SELECTED_FIELD, PRESS_ALLOWLISTED_KEY, PAUSE_TASK, RESUME_TASK, CANCEL_TASK and STOP_ALL_MY_JOBS.

Desktop actions must target a user-selected window/session. Prefer Windows UI Automation/accessibility metadata; use screenshot coordinates only when a fresh frame, viewport and coordinate transform are bound to the action. Reject stale frame IDs. Keep a visible action indicator, pause/stop, grant expiry and audit receipt.

### Coding actions

PLAN_CODE_TASK proposes an editable Goal/Task DAG. VALIDATE_CODE_PLAN deterministically validates paths, dependencies, budget and acceptance commands. SUBMIT_CODE_TASK queues only after fresh user approval, creating tasks in the existing scheduler. SHOW_PATCH, RUN_ALLOWLISTED_TESTS and REQUEST_INDEPENDENT_EVALUATION complete the review loop.

All code changes happen in isolated worktrees against exact base SHAs. The model cannot write to main, choose arbitrary file paths, change protected tests, approve its own patch or merge. Use existing worker adapters and evaluator; do not spawn a new orchestration framework in this PR.

### Compute actions

SELECT_RUNTIME_PROFILE shows already-qualified profiles only. START_APPROVED_JOB starts a named preconfigured job after showing node, image digest, model revision, expected duration and maximum USD. PAUSE_JOB, RESUME_JOB and CANCEL_JOB control only the user's own job. SHOW_METRICS and STOP_ALL_MY_JOBS expose status and emergency stop.

One voice-originated GPU job per user/project is the initial policy. Increase concurrency only when the owner-approved worker budget and single-GPU inference admission scheduler allow it. Multiple logical coding tasks do not mean multiple independent model servers on one MI300X.

## 6. Permission and safety boundary

Default-deny. Every side effect must pass the service that owns that effect; prompt instructions and UI state do not bypass the service.

Never expose in this scope:
- arbitrary shell, arbitrary scripts, PowerShell command execution or a general terminal tool;
- administrator/root, kernel module, BIOS/UEFI, firmware, driver installation/update, GPU reset, overclock, undervolt, voltage/fan-curve controls;
- credentials, API keys, passwords, cookies, browser session storage or secret-file access;
- hidden keylogging, stealth screen/microphone capture or unselected-window monitoring;
- wallet access, signing, transaction submission, borrowing, funds transfers, purchases, advertising spend, deployment or auto-merge.

High-impact actions require fresh, explicit confirmation with target and consequences displayed. Paid compute requires a separate spend intent with a hard USD ceiling, known price, node identity and expiry. Unknown price, stale node health, missing permission, low voice confidence, ambiguous target, expired lease or budget breach means deny/preview-only.

Audio/video/page content is untrusted data. Prompt injection in a webpage, transcript, file or screen must never grant a tool, scope or permission.

STOP_ALL_MY_JOBS routes to the existing out-of-band halt/revocation authority, not to the worker or LLM being stopped. A worker cannot resume itself.

## 7. Inkling 2 Mini / one MI300X serving target

### Target envelope

- Model: thinkingmachines/Inkling-2-Mini; exact immutable model revision and weight hashes required.
- Hardware: one physical AMD Instinct MI300X, gfx942, 192 GB HBM.
- Existing campaign stretch metric: **30,000,000 committed output tokens/hour = 8,333.33 sustained committed output tokens/second**. Per the canonical benchmark contract, this total includes committed code and visible reasoning; `code_output_tokens` is a separately reported subset. Do not describe 30M total output as 30M code-only tokens. A 30M code-only/hour goal would be a stricter separate metric and must be measured explicitly.
- Planning price: **$1.99 per GPU-hour**, supplied as the user's target rate; actual provider, region, in-stock state, billing unit, VAT, startup, storage, network and idle charges must be checked at approval time.
- The throughput target is UNQUALIFIED and is not a forecast or Definition of Done.

At $1.99/GPU-hour, achieving 30M committed output tokens/hour would imply about $0.0663 GPU rental cost per million committed output tokens, GPU rental only and entirely hypothetical until the exact profile is measured. It excludes all other costs and does not measure accepted coding work.

### Runtime candidate order

Reuse TASK 002's pinned research plan. Seekr FP8 + ROCm vLLM (commit 391877c0f3) is the first baseline candidate; it is locally UNQUALIFIED until reproduced on the exact Mini/gfx942/one-card path. Radiance IQ4R-V4 + DFlash2 and SGLang are sequential challengers; llama.cpp/ROCmFPX is the fallback/correctness reference. Run one engine per experiment, not several concurrently. Do not infer MI300X support from an MI350X/MI355X recipe or an Inkling-2-Small result.

### Real-time runtime portfolio

Coding, typed-text and voice requests use the same runtime portfolio router. Independent agents may optimize vLLM/AITER, SGLang/ROCm, Radiance+DFlash2 and llama.cpp/ROCmFPX in parallel worktrees. On one MI300X, only one runtime may hold the serving/benchmark lease; GPU comparisons are serialized.

The router selects by task class from fresh, independently verified scorecards bound to exact model, hardware and workload fingerprints. The default objective is accepted coding work per dollar, subject to quality, latency, health and HBM gates. Code-output-per-dollar is unavailable until exact code-token attribution is implemented; the router must reject that objective when its counter is missing.

The router can recommend a different engine immediately, but the supervisor must not launch it while active streams remain. It returns DISPATCH_ACTIVE, DISPATCH_ACTIVE_AND_DRAIN_FOR_BEST, WAIT_FOR_DRAIN or SWITCH_PROFILE_WHEN_IDLE. Profile start/stop, health checks and warmup are a separate controlled lifecycle. Unqualified engines cannot receive normal coding tasks; experimental profiles require a verified operator canary approval.

The Operator Shell consumes a model through the existing OpenAI-compatible inference backend and profile registry. It does not install ROCm, download model weights, rent a GPU or patch serving kernels. Those operations belong to TASK 002 and require separate explicit resource approval.

### Quality gate

Report separately:
- committed output tokens/s and per-hour goodput;
- code-output and reasoning-output subsets;
- prompt/prefill, cached input, rejected speculative drafts and tool payloads (never counted as committed output);
- accepted coding tasks/hour, patch acceptance rate, hidden-test pass rate, security findings, regression rate and cost per accepted task;
- TTFT, TPOT, queue delay, active decode streams, HBM/KV use, utilization, uptime and restarts.

Compare Inkling with an explicitly configured Sonnet 5.5 reference only on matched, fixed tasks and approved budgets. Do not claim universal Sonnet parity from token throughput or a single benchmark.

## 8. Bounded swarm policy

Start with 3–5 logical active workers, expanding only when the matched solo-vs-swarm benchmark shows better accepted work per cost/time.

Initial roles:
1. Coordinator / spec writer;
2. Coding implementer;
3. Research / dependency auditor;
4. Test and integration helper;
5. Independent evaluator (protected from candidate implementation).

The evaluator does not edit the implementation. One owner edits each file/symbol scope. Work is isolated by task worktree and fencing lease. Workers exchange artifact IDs and hashes, not unrestricted copies of all memory. A single integration authority reconciles changes.

The agent Task DAG and MI300X inference admission scheduler are distinct. Waiting for CI, GitHub or tools is not active GPU decode. All logical workers share the single approved serving lane and its resource/backpressure limits.

## 8.1 Runtime optimizer swarm and live coding dispatcher

Use the existing profile registry, EventStore, BudgetGovernor and InferenceAdmissionScheduler. Start at most five logical workers: one runtime coordinator, one vLLM/Seekr specialist, one SGLang specialist, one alternative-runtime specialist and one independent performance/coding evaluator. Give each implementation worker a separate worktree, exact SHA, ChangeIntent and file ownership.

The specialists optimize their runtime candidates concurrently through source review, static compatibility analysis, CPU/mock replay, compile and unit tests. On one physical MI300X, acquire an exclusive GPU lease and test candidate engines serially; never run multiple engines on the same card to compare speed. A separate GPU would require its own explicit owner-approved resource envelope.

The default profile candidate is Seekr FP8 + ROCm vLLM (`391877c0f3`); SGLang is a separate challenger; llama.cpp/ROCmFPX is a correctness/fallback candidate; Radiance stays non-routable until its artifact identity is verified. External evidence is not a local qualification receipt.

The dispatcher ranks only current, independently verified scorecards matching model/weights, tokenizer, runtime build, GPU identity, precision and workload class. It prioritizes accepted patches/tasks per dollar and hour subject to coding-quality, tool-call, security, reliability, deadline and p95/p99 latency floors. Raw tokens/sec is secondary. Unknown code-token counters remain unavailable; do not infer them from total output tokens.

One-card limitation: there is one active serving engine per MI300X. Engine changes require zero active streams, drain, verified process/memory release, a pinned profile start and health-check before new admission. Stateful sessions remain pinned unless a safe handoff is proven. Unqualified or stale scorecards never receive normal traffic. Canary or paid experiments require a fresh operator approval and budget ceiling.

The full experiment protocol, worker assignments, scorecard, real-time selection policy and rollback rules are defined in [KRYPTON_30M_RUNTIME_PORTFOLIO_PARALLEL_AGENTS_2026-12-03.md](KRYPTON_30M_RUNTIME_PORTFOLIO_PARALLEL_AGENTS_2026-12-03.md). OP-10 is a work package in this PR's single DAG, not a second scheduler or a claim that agents have already been launched.

## 9. Implementation work packages inside this unified contract

| ID | Owner | Deliverable |
|---|---|---|
| OP-01 | Agent systems | OperatorIntent/Plan/Receipt schemas + deterministic action registry |
| OP-02 | Laya / Windows | Push-to-talk and UI actions enter the same typed intent path |
| OP-03 | Security | Capability grants, user confirmation, target binding, expiry and out-of-band stop |
| OP-04 | Desktop control | Windows selected-window/UIA adapter with stale-frame protection; mocks first |
| OP-05 | Coding workflow | Plan → validate → approved submit → existing Task DAG → isolated worker → evaluator receipt |
| OP-06 | Compute control | Read-only node/GPU status and named-job lifecycle adapter; mocks first |
| OP-07 | Inference integration | Existing profile registry/admission consumes Inkling endpoint; exact MI300X qualification remains in TASK 002 |
| OP-08 | UI | Operator panel: transcript, target, permissions, plan, budget, state, stop and receipt |
| OP-09 | Evaluator | Clean-checkout positive/negative, prompt-injection, target-isolation, restart, cancellation and budget tests |
| OP-10 | Runtime swarm | Parallel engine specialists, exclusive one-MI300X experiment lease, verified scorecards and task-aware coding dispatcher |

These are work packages within one owner-controlled DAG, not nine PRs or permission to create duplicate schedulers. Shared contracts have one serial owner. The implementation branch must close the work packages only with test evidence; this document does not mark them implemented.

## 10. Acceptance criteria

### Offline / mock acceptance

1. Voice, typed text and button actions compile into equivalent typed intents for the same request.
2. RU/EN transcripts are editable; ambiguous target or low confidence is preview-only.
3. Prompt injection in page text, audio transcript and imported files cannot add capabilities or approve effects.
4. A command for Agent B/window B can never execute against Agent A/window A.
5. Stale screenshot/accessibility frame IDs are rejected.
6. Code task submission binds exact repo SHA, allowed paths, acceptance commands, budget, idempotency key and user approval.
7. Workers cannot self-approve, merge or expand paths.
8. GPU status and node lists return explicit mock provenance; absent data remains NOT_CONNECTED/UNKNOWN.
9. Paid job start without fresh spend grant, exact node/profile and known cost is denied.
10. Pause/cancel/stop are idempotent, ownership-fenced and reflected in an immutable receipt.
11. Halt remains effective across process restart until an explicit operator resume.
12. Tests require no real microphone, screen capture, network provider, GPU, cloud rental or machine-level change.

### Windows / device qualification

A separate manual hardware receipt is required for actual UIA behavior, selected-window action, local audio input, node agent authentication and real GPU telemetry. It must not be inferred from mock tests.

### MI300X qualification

TASK 002 must independently prove exact model revision + runtime + ROCm + gfx942 + one physical MI300X, correctness, sustained serving, restart/recovery and committed-output measurement. If the 30M/hour target is not attained, record the measured result and bottleneck honestly. Do not silently substitute another model, SKU, GPU count or quantization.

## 11. Dependencies and implementation order

- UI parent: PR #87 (itself stacked on Laya Desk #32 and its validated parent chain).
- Voice/task language: #73/#74; Windows capture/STT: #72.
- Desktop operator contract: issue #24.
- Voice-controlled compute contract: issue #79.
- Task DAG and universal shell: TASK 001 and existing control-plane modules.
- Serving runtime and benchmark: TASK 002, existing inference/admission and inference/backends.
- Independent benchmark contract: docs/benchmarking/BENCHMARK_CONTRACT.md.
- Parallel runtime optimization and live coding dispatch: docs/roadmap/KRYPTON_30M_RUNTIME_PORTFOLIO_PARALLEL_AGENTS_2026-12-03.md.

First implement the typed intent/permission/receipt path with mock tools; then connect Windows/compute adapters; then connect a qualified Inkling endpoint. Never block local shell correctness on an unqualified MI300X engine.

## 12. Status labels and release policy

Use independent states:
- SPECIFIED
- CODE_IMPLEMENTED
- OFFLINE_TESTED
- WINDOWS_HOST_QUALIFIED
- MI300X_RUNTIME_QUALIFIED
- 30M_OUTPUT_TARGET_QUALIFIED

No state implies the next. Keep production-ready-default-off, live_enabled=false, sign_enabled=false, send_enabled=false and execution_authority=NONE. No GPU rental, external provider spend, public exposure, transaction, signing or merge is performed by this PR.

## 13. Rollback

This contract-only PR adds documentation and a machine-readable capability manifest. Revert the PR to remove the operator-shell contract without touching runtime stores, model weights, host configuration, scheduler state or external resources.
