# Laya Voice PC & Unified Memory Fabric — Windows / Chrome / Telegram / ChatGPT / Google

**Дата:** 21 декабря 2026  
**Статус:** PROPOSED / LOCAL-FIRST DESIGN  
**Parent:** Krypton Creator Studio PR #148 → PR #143; integration owner: Miniature issue #55  
**Execution:** DOCUMENTATION ONLY. No PC control, mic capture, browser session read, imports, worker dispatch, cloud/GPU launch or spend is enabled.

## 1. Product contract

Laya is a hands-free command surface for the owner's Windows PC and Krypton workspaces. It is not a hidden remote-control tool and not an always-recording surveillance agent.

The desired experience:

- Headphones are the default playback/monitoring output.
- A local wake-word / push-to-talk / keyboard-hotkey layer listens for commands.
- The user can speak in Russian, correct the recognized command, and see an editable TaskSpec before consequential actions.
- The agent can open/switch applications, inspect a user-selected browser tab, organize task tabs, search approved knowledge, prepare code changes and open Draft PRs.
- A separate DAW/DSP chain provides local low-latency vocal monitoring, pitch correction, recording and dry/wet tracks.
- ChatGPT, Telegram and Google become source adapters into one private, provenance-aware Library; Telegram may also be one of the command/notification surfaces.
- One Miniature control plane owns the Task DAG, grants, worker leases, evaluator, budget and STOP. No second scheduler or memory database is introduced.

**No "money glitch" or guaranteed income exists.** The measurable business goal is to reduce the time/cost from idea → validated app → accepted code → paying customer, while measuring real customer demand and net margin.

## 2. PC control stack — keep deterministic and low latency

### 2.1 Local voice shell

Start from Windows 11 Voice Access for baseline OS navigation and dictation. It can control apps/windows and author text, including offline. Keep its explicit microphone sleep/listening/off states; the AI companion must not silently turn the mic on.

Suggested command lifecycle:

\`WAKE / HOTKEY → CAPTURE SHORT UTTERANCE → TRANSCRIBE LOCALLY → USER CORRECTS → INTENT COMPILER → POLICY CHECK → ACTION PREVIEW → EXECUTE ALLOWLISTED ACTION → RECEIPT\`

Commands are typed, not free-form shell strings:

- \`pc.open_app(app_id)\`
- \`pc.focus_window(window_id)\`
- \`browser.attach_selected_tab(tab_id, grant_id)\`
- \`library.search(query, project_scope)\`
- \`library.import_user_export(file_id, grant_id)\`
- \`repo.inspect(repo_id, base_sha)\`
- \`repo.prepare_draft_pr(task_id)\`
- \`task.pause(task_id)\`, \`task.cancel(task_id)\`
- \`audio.open_session(project_id)\`
- \`audio.start_recording(source_id, grant_id)\`
- \`audio.stop_and_finalize(session_id)\`

Every action carries a command ID, task/session ID, target, grant ID, expiry, idempotency key and receipt. The transcript, page text or media content is untrusted data and cannot grant more permissions.

### 2.2 Voice commands that should work in the product

- "Лая, открой мою музыкальную сессию."
- "Лая, включи мониторинг в наушниках."
- "Лая, начни запись вокала" → show source/indicator and require confirmation.
- "Лая, останови запись и сохрани оригинал."
- "Лая, прочитай выбранную вкладку и добавь найденные решения в библиотеку."
- "Лая, найди все PR по memory compiler и покажи дубликаты."
- "Лая, сгруппируй вкладки этой задачи; сначала покажи, что можно закрыть."
- "Лая, подготовь план кода и Draft PR, но не запускай платные ресурсы."

Destructive filesystem actions, package installation, arbitrary CLI, uploads, publishing, ad activation, cloud provisioning, merge and financial actions need a fresh confirmation or stay blocked.

### 2.3 CLI execution

Do not route natural-language speech directly to PowerShell or unrestricted shell.

Use a typed command broker:
1. Map intent to a pre-registered command ID.
2. Resolve a fixed executable and argument schema.
3. Restrict working directory to an approved project/worktree.
4. Pass a minimal environment; secrets are never prompt text or child-process arguments.
5. Apply time, memory, output-byte and process-count caps.
6. Run in a disposable sandbox where possible.
7. Capture stdout/stderr, exit code, duration, input/output hashes and repo SHA.
8. Require review for writes; use a patch/diff, not direct writes to main.
9. Expose pause/cancel and a host-level emergency STOP outside the agent process.

Never permit arbitrary admin/root shell, credential export, browser-cookie access, wallet signing, or commands generated only from webpage text.

## 3. Headphones, live vocal monitoring and pitch correction

### 3.1 Separate sound path from AI path

\`MIC / AUDIO INTERFACE → LOCAL AUDIO ENGINE → DSP / VST3 PITCH CORRECTION → HEADPHONES\`

In parallel, and only with a grant:

\`SELECTED CAPTURE → LOCAL ASR / MARKERS → ASYNC AI COACH → RHYME / CADENCE / ARRANGEMENT SUGGESTIONS\`

The LLM must not sit inside the audio callback or block the monitoring buffer.

- Record a dry vocal as the immutable original.
- Route pitch correction, EQ, compressor, de-esser, reverb and delay to a separate wet monitor/render.
- Provide one-click dry bypass if DSP glitches.
- Use an audio interface and a supported low-latency driver (ASIO or platform equivalent); measure actual round-trip latency and buffer underruns.
- Keep the session local. A cloud MI300X job may analyse a saved take asynchronously, but cloud inference is not the realtime headphone monitor.
- "All day" means the app can remain ready with a local wake/hotkey. It does not mean continuous recording or retention of every private conversation.

### 3.2 NVIDIA / AMD hardware boundary

NVIDIA Broadcast provides AI microphone/speaker effects (noise reduction, room echo removal, Studio Voice and related processing) on supported NVIDIA RTX hardware. Its current app also exposes a local MCP endpoint for compatible agents to toggle supported effects and switch devices. It does **not** replace a pitch-correction / Auto-Tune DSP plugin.

AMD MI300X is a separate AMD accelerator family. It can serve asynchronous model inference, but it does not become an NVIDIA RTX device and should not be assumed to run the NVIDIA Broadcast desktop stack. Do not promise this feature until the local PC GPU and exact application compatibility are inspected.

If no supported RTX card exists, use a CPU-capable DAW/VST3 chain and measured local DSP. This is the practical route for a laptop without a discrete supported RTX GPU.

## 4. Chrome side panel and safe tab automation

Use a Manifest V3 extension as a visible bridge, not as the primary knowledge database.

Recommended permissions:
- \`activeTab\` after the user invokes the extension on one selected tab.
- \`scripting\` only for user-triggered extraction from that selected tab.
- Explicit optional host permissions for a named integration, requested only when enabled.
- \`tabs\` metadata only where required for a user-approved tab inventory.
- Small, non-secret preferences in extension storage.

Prohibited:
- No \`cookies\` permission, \`chrome.cookies\`, debugger protocol or DevTools scraping.
- No localStorage/sessionStorage, auth headers, browser profile databases, password stores or token caches.
- No hidden all-tabs/page capture, keystroke logging, browsing-history harvesting or broad \`<all_urls>\` permission.
- No CAPTCHA bypass, session replay, scraping behind login or provider quota/geo evasion.

Tab lifecycle:
1. User attaches a selected tab/session; show the tab title, origin, project/task and grant.
2. Agent classifies and suggests a task group; the user reviews.
3. Agent saves a restore manifest and task context.
4. Tabs created by the agent for that task may be auto-closed after the task is completed and only when tagged safe-to-close.
5. Pinned tabs, unsaved editors/forms, payments, account/security pages, active playback/streams, private chats and unknown tabs are never silently closed. Offer a review queue instead.
6. Revocation immediately cancels queued actions.

## 5. One Memory / Knowledge Library, multiple approved sources

### 5.1 Telegram

Use Telegram Desktop's owner-initiated export (JSON or HTML) as the initial full-history import. Preserve chat/message identifiers and timestamps, source file hash, export time and attachment references.

For ongoing automation, a bot can process messages that are explicitly sent to it or posted into chats where it has the appropriate membership and permissions. A bot must not be represented as having universal read access to the owner's personal Telegram history. Do not scrape Telegram Web DOM, cookies, local databases or session state.

Recommended interaction:
- Telegram bot = command inbox, task notifications and approvals.
- Telegram Desktop export = historical archive import.
- Selected Telegram Web tab = optional user-invoked display/context surface, not a hidden data connector.

### 5.2 ChatGPT

Use the official user-initiated ChatGPT data export. The archive includes conversation data in JSON and an HTML viewer; import the selected export locally and keep the original ZIP unchanged.

A personal ChatGPT browser session is not an API for reading all private conversations. Do not scrape the web app, IndexedDB, localStorage, cookies or internal endpoints. New ChatGPT conversation data enters the Library only through a fresh export or a separately authorized connector supported by the account.

### 5.3 Google

Use official Google APIs with OAuth consent and least-privilege scopes:
- Google Drive API \`files.list\` to enumerate only accessible files.
- \`drive.file\` where sufficient, or a more restrictive read-only scope for the exact workflow.
- Drive \`files.export\` for selected Google Docs/Sheets/Slides where allowed.
- Gmail and Calendar are distinct scopes/connectors; do not silently broaden a Drive grant into mail/calendar access.

The current ChatGPT plugin discovery did not expose a connectable Google Drive app in this environment (it was marked unavailable by admin). Gmail and Google Calendar connectors are available separately. A dedicated Drive OAuth integration requires its own setup and consent.

### 5.4 Import pipeline and provenance

\`USER GRANT → SOURCE ADAPTER → IMMUTABLE RAW ARTIFACT → SHA-256 → SECRET / PII REDACTION → PARSER → MESSAGE / DOCUMENT CHUNKS → DEDUPE → HYBRID SEARCH + REPOINTEL LINKS → CITED KNOWLEDGE → TASK CANDIDATE\`

Every record stores:
- \`source_id\`, source kind, export/API reference and exact source locator;
- original artifact hash and imported timestamp;
- account/workspace/project namespace, access grant and classification;
- message/document ID, author where available, timestamp and attachment hash;
- parser/model version, redaction report and confidence;
- retention/deletion status and permission to use in third-party inference.

Raw originals are immutable. Summaries, embeddings and graphs are rebuildable projections. Delete/revoke must propagate to indexes and derived data according to the user's retention policy. Search results must cite the original source locator; old chat hypotheses are not current instructions until reconciled.

## 6. Swarm architecture: 6,000 logical tasks is not 6,000 live decoders

- Miniature Inference remains the single control plane: GoalContract, Task DAG, scheduler, leases, ChangeIntent, evaluator, budgets and STOP.
- SUPER is only an inference backend; it gets bounded requests admitted by the control plane.
- Studious Pancake remains canonical RepoIntel / Web3 evidence producer.
- Workers have isolated worktrees, narrow file ownership and explicit budgets.
- One coordinator handles prioritization and one integration queue serializes shared-file changes.
- Event-driven state updates replace repeated polling where a durable event transport exists.
- Logical sessions/tasks can be persisted or queued at large scale. Physical CPU workers, active inference requests and GPU jobs are independently capped and measured.
- Do not claim 6,000 simultaneously executing coding agents or 500M accepted code-output tokens/hour without an exact workload benchmark and quality evaluation.

Each task emits a TaskReceipt with goal/task ID, repo and base SHA, changed paths, worker/tool/model, test results, evaluator result, input/output artifact hashes, budget consumed, blockers and next action.

## 7. Business value: build and sell validated outcomes

The useful "productivity multiplier" is not uncontrolled agent count. It is:
- recover an idea from the archive;
- ground it in source evidence;
- turn it into a small product hypothesis;
- generate an isolated patch and tests;
- verify independently;
- produce a working demo;
- acquire real users with approved ads/outreach;
- measure conversion, retention, support cost and gross margin;
- stop products without demand.

Possible sellable functions: private knowledge search, voice-operated developer desktop, secure browser task automation, AI coding workflow with verified PR receipts, creator recording/pitch workflow, or repository security analysis. A product is not $10k/$100k/$1M worth merely because the swarm generated code; price must be validated with customers.

## 8. Water filter product-data adapter

No exact filter model, label photo, invoice or cartridge identifier was found in the accessible Library search. Therefore do not invent brand, filtration performance, replacement interval or certifications.

Once the user provides a label/photo/model or selected supplier link, extract:
- brand, model, serial/batch and cartridge code;
- filter stages/media and nominal pore size where specified;
- rated capacity, flow rate, pressure and temperature range;
- contaminant claims plus their test method and exact standard;
- NSF/ANSI or other certification evidence, verifying the certification against the issuing body;
- replacement cartridge availability, warranty, installation and local supplier pricing.

Keep manufacturer claims separate from independently verified certifications. A marketing claim is not a test result.

## 9. Implementation sequence

| Step | Scope | Test gate |
|---|---|---|
| A | Windows Voice Access + local Laya command prototype | offline command recognition, explicit mic state, safe allowlist |
| B | Local DAW + headphone monitor + pitch-correction plugin | measured round-trip latency, dry/wet isolation, bypass, stable buffers |
| C | Chrome MV3 selected-tab bridge | activeTab grant, tab/task binding, prompt-injection rejection, protected-tab tests |
| D | Telegram JSON/HTML + ChatGPT JSON export import | dedupe, timestamps, citations, secret redaction, revoke/delete propagation |
| E | Google Drive OAuth/API adapter | exact scopes, selected-file import/export, consent and audit receipt |
| F | Unified Library retrieval + Miniature Task DAG | cross-source search with exact citations; duplicate tasks rejected |
| G | Swarm and Draft PR delivery | separate worker/inference caps, independent evaluator, no auto-merge |

## 10. Frozen state and explicit non-actions

This is a design document only. It does not activate voice monitoring, mic recording, Chrome control, Telegram import, Google OAuth, background agents, GPU launches, paid APIs, app deployments, ads or financial actions. Miniature PR #127 FROZEN remains authoritative until the owner creates an explicit new execution GoalContract and changes the execution profile. No automatic merge.

## Official technical references

- Windows Voice Access: https://support.microsoft.com/en-us/accessibility/windows/voice-access/get-started-with-voice-access
- NVIDIA Broadcast AI agent / MCP: https://www.nvidia.com/en-us/geforce/guides/broadcast-app-setup-guide/
- NVIDIA Broadcast effects and RTX requirements: https://www.nvidia.com/en-eu/geforce/broadcasting/broadcast-app/faq/
- Chrome tabs API: https://developer.chrome.com/docs/extensions/reference/api/tabs
- Chrome scripting API: https://developer.chrome.com/docs/extensions/reference/api/scripting
- Chrome activeTab least-privilege pattern: https://developer.chrome.com/docs/extensions/develop/concepts/activeTab
- Telegram export schema: https://core.telegram.org/import-export
- ChatGPT data export: https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data
- Google Drive file search: https://developers.google.com/workspace/drive/api/guides/search-files
- Google Drive export: https://developers.google.com/workspace/drive/api/reference/rest/v3/files/export
- Miniature unified integration owner: https://github.com/BobIvans/miniature-infrence/issues/55
- Current Chrome permission work item: https://github.com/BobIvans/miniature-infrence/issues/46
