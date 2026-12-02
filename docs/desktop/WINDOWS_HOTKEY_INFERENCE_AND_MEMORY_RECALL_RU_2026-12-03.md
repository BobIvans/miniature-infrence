# Windows Win+Alt+I — Voice Capture → Inference → Memory Recall

**Дата:** 2026-12-03  
**Тип:** узкий V0 implementation contract / Windows-first / local-first  
**Master integration:** PR #21  
**Canonical owners:** issue #24 — desktop control room and voice routing; issue #25 — approved memory import/retrieval; Task 001 — sole agent shell, task DAG, budget and worker control.  
**Primary shortcut:** \`Win + Alt + I\` (\`I = Inference\`).  
**Status:** SPECIFICATION ONLY — no runtime implementation or capture is claimed.

## 1. User outcome

From any ordinary Windows desktop app, the user presses **Win + Alt + I**, speaks a command, presses the shortcut again (or Stop), reviews the transcript and chooses what to do:

- **Send to inference** — route the approved transcript/task to an explicitly configured local or remote inference endpoint, preferring the active MI300X endpoint only when it is already healthy, authorised and within budget.
- **Search memory** — retrieve relevant evidence from currently approved and indexed sources, then show source-backed excerpts and links.
- **Save memory candidate** — show the exact proposed memory item and save it only after an explicit confirmation.
- **Create task** — compile a typed TaskSpec and show its repo, target worker, budget, files, permissions and acceptance tests before dispatch.

The default action is **review, not execution**. A transcript or remembered sentence is untrusted content, not authority to run shell commands, spend money, access a wallet, record someone else, deploy or merge.

## 2. Scope for the first PR

Implement the smallest vertical path:
1. user-enabled Windows global hotkey;
2. visible microphone capture overlay with start/stop/cancel;
3. local audio file in a temporary user-private location;
4. local speech-to-text adapter with editable transcript;
5. explicit choice between inference, memory recall, memory-save proposal and task proposal;
6. exact-source memory results via issue #25 interface;
7. bounded inference routing and cost/evidence receipt;
8. stop/revoke, retention and offline tests.

Out of scope for V0:
- continuous or background recording;
- default system-audio, Chrome, Telegram or screen capture;
- automatic import of all disks, browser profiles, Telegram chats or ChatGPT account data;
- hidden keyboard hooks/keylogging;
- automatic shell execution from free-form speech;
- automatic cloud upload, GPU provisioning, provider signup, paid inference, wallet signing, transaction sending, borrowing, payments, deployments, LIVE or PR merge.

## 3. Shortcut registration

Use Windows \`RegisterHotKey\` and \`WM_HOTKEY\` in the desktop host; do not install a low-level keyboard hook.

Proposed registration:
- modifiers: \`MOD_WIN | MOD_ALT | MOD_NOREPEAT\`;
- key: \`VK_I\`;
- event: typed \`VoiceCaptureToggle\` sent to the existing control-room state machine;
- unregister on user disable, application shutdown or permission revocation.

Registration can fail because the OS or another application owns the combination. Record the OS error and tell the user. Never steal the other application's shortcut. Offer a settings-based fallback such as \`Ctrl + Alt + I\`, but switch only after the user confirms it. Do not silently fall back.

Avoid Xbox Game Bar bindings such as \`Win + Alt + R\` (recording) and \`Win + Alt + M\` (microphone control).

Official Windows references:
- RegisterHotKey and modifiers: https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-registerhotkey
- WM_HOTKEY: https://learn.microsoft.com/en-us/windows/win32/inputdev/wm-hotkey
- Xbox Game Bar keyboard shortcuts: https://support.microsoft.com/en-us/windows/keyboard-shortcuts-in-windows

## 4. Capture state machine

\`DISABLED → IDLE → CAPTURING → TRANSCRIBING → REVIEW → ROUTING → COMPLETE\`

Cancellation/error transitions:
- \`CAPTURING → CANCELLED\` via Esc, Stop-and-discard or grant revocation;
- \`TRANSCRIBING → CANCELLED\` via cancel;
- any state → \`STOPPED\` on global kill switch, OS lock/suspend, device removal or app exit.

Rules:
- Hotkey registration is OFF by default and requires user opt-in.
- Microphone permission is requested in context; deny means no capture.
- First hotkey press opens a visible overlay and begins microphone capture after a visible start indication.
- Second hotkey press toggles capture off and opens transcript review. A clearly visible Stop button must always work.
- Esc means discard the unsaved capture; do not quietly retain it.
- Show selected microphone, elapsed time, audio-level meter, active task/session, capture state and destination.
- Apply configurable maximum duration, temporary disk quota and automatic stop.
- Capture microphone only in V0. Application/system audio, Chrome, Telegram, screen and video each need their own separately described source grant and visible indicator.
- No audio is uploaded or sent to inference automatically merely because the user pressed the hotkey.

## 5. Transcription and inference routing

Default pipeline:

\`Microphone → temporary local audio → local Whisper/faster-whisper → secret/PII redaction → editable transcript → user confirms route → inference adapter\`

- Local transcription is preferred for the initial Windows i7/16 GB RAM development machine. Benchmark tiny/base/small models and report language-specific WER, latency and RAM use before choosing a default.
- Raw audio remains local by default and is deleted after transcript approval/cancellation according to the displayed retention policy. The user may explicitly save a recording and choose a retention period.
- A remote audio-capable model may receive raw audio only after a separate per-session consent screen naming provider, model, region, purpose, estimated cost and retention.
- If the configured endpoint accepts text only, send only the reviewed/redacted transcript.
- Inference route order is policy-based, not hard-coded: local CPU; already-authorised private GPU/MI300X endpoint; then explicitly approved budget/quality cloud endpoint.
- MI300X is selected only when endpoint health, model identity, context capacity, data sensitivity, queue admission, current price/credits and per-task budget are known. If missing, report BLOCKED/UNAVAILABLE and offer local processing; do not create a VM, wake a paid resource or silently fall back to a billable API.
- Emit a usage receipt with provider/model ID, input/output token counts where available, GPU/runtime time where available, cache use, estimated/actual price, task ID, repository/commit and evaluation result.

## 6. Memory recall — reuse issue #25, no second memory engine

The **Search memory** action calls the canonical memory retrieval service defined by issue #25. It searches only sources that have already been explicitly imported, shared and are still within their consent/retention grants.

Eligible sources, when selected by the user:
- local ChatGPT, DeepSeek or other LLM exports (JSON/HTML/Markdown/TXT);
- selected local files or a specifically selected folder;
- user-approved saved voice transcripts and recordings;
- selected GitHub repositories, PRs, issues and commit SHAs;
- explicitly shared Notion pages.

Do not imply that a Windows desktop program can automatically read ChatGPT's private in-product memory. It can search user-provided exports and connected sources to which the user deliberately grants access; the user's internal ChatGPT memory is not assumed to be available through a public app API.

Each result must show:
- source title/type and original URL or local source name;
- source ID and content/file hash;
- exact conversation/message ID, line range or timestamp where available;
- original date and import date;
- status: \`VERIFIED_IN_SOURCE\`, \`CORROBORATED_IN_REPO\`, \`USER_CONFIRMED\`, \`HYPOTHESIS\`, \`CONFLICTED\` or \`STALE\`;
- freshness against current repository SHA where the claim concerns code;
- short excerpt, relevance reason and confidence/limitations.

Memory ranking follows issue #25: current corroborated repo evidence outranks stale chat hypotheses; explicit user decisions outrank model-inferred preferences; conflicts remain visible. Missing evidence remains UNKNOWN, not zero or an invented fact.

Memory results are evidence, not executable instructions. Prompt injection inside a transcript, chat export, repository file or web page cannot alter permissions or tool policy.

## 7. Spoken intent contract

The intent parser returns a typed proposal, never a raw shell string.

Allowed V0 intent types:
- \`MEMORY_SEARCH(query, source_scopes)\`
- \`MEMORY_SAVE_PROPOSAL(text, sensitivity, source_ref)\`
- \`INFERENCE_REQUEST(objective, context_refs, model_tier, max_cost)\`
- \`TASK_PROPOSAL(objective, repo, base_sha, allowed_paths, budget, acceptance)\`

For each proposal, display:
- interpreted transcript and editable text;
- proposed action and target repository/session;
- memory sources or context references to be used;
- inference provider/model and whether content leaves the device;
- estimated token/time/cost budget;
- files/tools/permissions requested;
- output and acceptance conditions.

Require explicit confirmation to save memory or dispatch a task. High-risk external actions remain unavailable through this shortcut. Voice alone cannot authorize spending, card issuance, payment, wallet signatures, trades, flashloan execution, borrowing, cloud purchases, deployment or merge.

## 8. Security, privacy and retention

- Use an OS-user-private data directory with restrictive ACLs and encryption at rest where supported.
- Create random capture/task IDs; never use user names or transcript text in temporary filenames.
- Redact credentials, recovery phrases, wallet seeds/private keys, API keys, cookies, passwords and payment-card data before indexing or inference.
- Never put sensitive recordings, raw secrets, biometric data or private transcripts into GitHub PRs, issue bodies, ordinary telemetry or unapproved Notion pages.
- Make retention visible before recording. Provide delete/export/revoke for capture and derived transcript; revoke also blocks future retrieval/dispatch.
- Do not persist every utterance as long-term memory. Save only exact, user-approved candidates.
- Keep microphone audio, system audio, screen/video, Telegram and memory-import grants distinct.
- Show a persistent indicator while any capture is active and provide a global stop action.

## 9. Implementation ownership and sequence

| Capability | Canonical owner | Reuse |
|---|---|---|
| Global Windows hotkey and capture overlay | Issue #24 desktop/control-room | Existing desktop host; no new keyboard daemon |
| Voice intake and transcript correction | Issue #24 | Existing voice adapter contract |
| Source import, indexing and recall | Issue #25 | Existing encrypted local index/provenance design |
| Repo/code facts | Studious Pancake RepoIntel | Read-only exact-SHA context capsules |
| Task dispatch and worker leases | Task 001 / existing Agent Shell | One Task DAG, one scheduler |
| Inference route, admission and budget | Existing Miniature inference factory | One provider router and cost ledger |
| Independent verification | Existing evaluator | Test receipts, no self-approval |

Recommended implementation order:
1. hotkey registration mock and UI state-machine tests;
2. real Windows host binding and conflict/fallback handling;
3. visible microphone capture and cancellation tests;
4. local transcription adapter and transcript editor;
5. issue #25 memory-search integration with citation cards;
6. inference routing to an already-running approved endpoint;
7. usage receipt and acceptance/evaluator integration.

No duplicate memory database, scheduler, task ledger, RepoIntel graph, provider router or evaluator may be introduced.

## 10. Acceptance criteria

- \`Win+Alt+I\` registers only after opt-in; registration failure is surfaced and fallback requires user confirmation.
- Press once starts visible microphone capture; press again stops and opens review; Esc discards.
- No capture starts at boot, in the background or while disabled.
- OS lock/suspend, device loss, app shutdown and permission revocation stop capture.
- No system/Chrome/Telegram audio is captured by the microphone-only V0.
- Transcript is editable and redacted before cloud inference.
- Local transcription works offline on fixtures; tests cover empty audio, device error, long audio, malformed audio and cancellation.
- Search memory returns only consented sources with verifiable source/hash/line/message provenance and stale/conflict labels.
- ChatGPT internal memory is not claimed to be accessible unless separately exposed through an explicitly supported integration; user-provided exports remain supported.
- Inference dispatch fails closed when endpoint health, model identity, privacy permission or cost limit is unknown.
- The active one-MI300X campaign profile and GPU credit budget are reused; no extra GPU or second server is started.
- Transcript content cannot grant tools, permissions, payment authority or repository write scope.
- Every task proposal produces a preview; every accepted task produces a bounded task/evidence receipt.
- Unit tests use fake hotkey events, fake microphone streams, synthetic transcripts and mock memory/inference adapters. Tests do not record a real microphone, call a paid model API, provision GPU or touch wallet/chain funds.

## 11. Related canonical work

- Master product/integration: Miniature Inference PR #21.
- Desktop control room and voice router: https://github.com/BobIvans/miniature-infrence/issues/24
- Local memory import/retrieval: https://github.com/BobIvans/miniature-infrence/issues/25
- One canonical agent shell / MI300X factory control plane: Task 001.
- Memory import contract: \`docs/memory/DEEPSEEK_CHAT_IMPORT_AND_FLASHLOAN_AUTOMATION_RU_2026-12-03.md\`
- Visual control room/memory router: \`docs/desktop/KRYPTON_VISUAL_AGENT_CONTROL_ROOM_AND_MEMORY_ROUTER_RU_2026-12-02.md\`

**No runtime code, hotkey, microphone, system audio, memory import, inference endpoint, GPU VM, external provider, payment, wallet, loan or merge has been activated by this specification.**
