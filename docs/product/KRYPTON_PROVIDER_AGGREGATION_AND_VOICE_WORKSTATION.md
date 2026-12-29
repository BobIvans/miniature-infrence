# Krypton Provider Aggregation & Voice Workstation

**Snapshot:** 22 December 2026  
**Owner:** Miniature Inference control plane; SUPER workers; Studious Pancake read-only evidence  
**Status:** product and integration contract only. No account is connected, no quota is pooled, no recording or PC automation is running, and no funding application has been submitted.  
**Execution gate:** PR #127 remains OPEN/DRAFT/FROZEN. No GPU dispatch, cloud launch, paid API, merge or production rollout.

## 1. Product statement

Krypton gives one user-controlled workspace for selected voice/media/PC capture, offline transcription and knowledge, typed decisions, coding/app workflows, creator/music pipelines, provider routing, compute procurement and Web3 research.

The app aggregates authorized capabilities and connectors, not personal subscriptions, browser cookies, OAuth tokens or transferable free-plan quotas. A customer may connect their own eligible account for their own workload. SaaS revenue comes from Krypton's software workflow; hosted AI capacity is sold only when commercial supply rights exist.

## 2. Provider connector catalogue

Each connector is a typed capability manifest with provider ID, integration mode, owner user, workspace, granted scopes, server-side secret reference, supported actions, usage class, terms URL, data region, retention, cost source, rate limit, consent ID, verification time, expiry and revocation state.

States: DISCOVERED → AVAILABLE → CONNECT_PENDING → CONNECTED_USER_LOCAL / CONNECTED_BYOK / CONNECTED_COMMERCIAL → PAUSED / EXPIRED / REVOKED.

### OpenAI / ChatGPT / Codex
- Support official Sign in with ChatGPT where its scopes and terms allow the app to invoke ChatGPT plan usage for the same authenticated user.
- Support Codex CLI in the owner's own desktop session, with explicit approval, isolated worktrees and exact repository/path grants.
- Separately metered OpenAI API may be used under an appropriate customer/company billing arrangement.
- Do not pool, transfer, resell, gift or share Go/Plus/Pro plan usage or authentication tokens; do not use one person's plan for another customer's requests; do not rotate accounts or bypass usage limits; do not scrape ChatGPT UI, cookies, browser storage, hidden DOM/history or private session tokens.
- For ChatGPT plan scope, requests must originate from that user's local runtime or a remote runtime controlled by the same user, be attributable to their activity or expressly authorised automation, and require consent before background use.

Sources:
- https://openai.com/policies/sign-in-with-chatgpt-terms/
- https://help.openai.com/en/articles/20001542-using-your-chatgpt-plan-in-other-apps-and-sites
- https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan

### Lovable
- User-owned builder workspace: user launches Lovable/MCP manually and selects the project/action; resulting source is synced to GitHub under that workspace's ownership and project permissions.
- Business/Enterprise workspace API: public API manages/deploys existing projects. Keep keys server-side; never put API keys in browser code. AI project creation/editing uses Lovable MCP; do not treat the public REST API as an unrestricted build endpoint.
- Never scrape or share another user's account session or resell Lovable plan credits.

Sources:
- https://docs.lovable.dev/api-reference/introduction
- https://docs.lovable.dev/introduction/faq
- https://docs.lovable.dev/introduction/support-policy

### Picsart API / CLI / MCP
- Support server-side API key + REST/SDK, user-authorised CLI browser sign-in, and official MCP.
- Picsart provides image/video/audio/text model workflows with model-specific pricing and input/output contracts. Show estimated cost and require approval before billable generation.
- Store key references in server-side secret management; never put secrets in frontend code. The connected Picsart account/credits remain subject to its own terms, not a transferable shared pool.

Sources:
- https://picsart.com/api-platform/docs
- https://picsart.com/api-platform/docs/authentication
- https://picsart.com/api-platform/docs/api-reference
- https://support.picsart.com/hc/en-us/articles/41185702112797-Picsart-CLI-MCP-and-Skills-what-they-are-and-how-to-start

### Provider-neutral routing

Route by capability (code, reasoning, transcription, image, video, audio, embeddings, repo analysis), privacy/retention, local vs user-account vs BYOK vs commercial endpoint, price estimate, budget, measured latency/quality, licence and resale rights, provider health and last-verified timestamp.

If a provider only has an interactive desktop app and no approved API, classify it as USER_LOCAL_INTERACTIVE, not a server worker. Never treat a provider name or app subscription as evidence of API availability or commercial resale rights.

## 3. Supply classes

1. LOCAL_USER_RUNTIME: user's computer and local tools; not customer compute inventory.
2. USER_PLAN_DELEGATED: user's authorised ChatGPT plan for that same user's work only; not resellable.
3. CUSTOMER_BYOK: customer provides and controls credentials; Krypton bills orchestration/software.
4. OWNED_COMMERCIAL: company-owned hardware or paid account with commercial hosting rights.
5. CONTRACTED_COMMERCIAL: supplier contract expressly allows hosted service/resale.
6. RESEARCH_GRANT: restricted research work package; not presumed resellable.
7. PROMOTIONAL_CREDIT: expiry/terms tracked; not presumed transferable or resellable.
8. PERSONAL_CONSUMER_PLAN: user-only subscription; never SaaS inventory.

Sell software features (capture/library, decisions, repo workflow, team collaboration, creator editing and app marketplace tools). Sell inference only from classes 4–5 after measured capacity, provider terms, tenant isolation, receipts, budgets and economics are documented. Do not market unlimited tokens.

## 4. One-hour voice + PC context workflow

### Capture
- User explicitly starts a recording session and selects microphone and/or a screen/window through the operating system/browser capture chooser.
- Persistent visible indicator shows mic/screen capture, elapsed duration, destination and pause/stop.
- No hidden capture of all apps, other people's conversations, cookies, passwords or private channels.
- Store audio/video chunks with sequence numbers, monotonic and wall-clock timestamps, codec metadata and SHA-256 manifest. Preserve originals; derivatives are child artifacts.
- A 60-minute target uses bounded 10–30 second segments, checkpointed manifests and resumable uploads. Warn on local storage quota.
- Web app can capture an explicitly selected mic/screen while open; full-PC command execution, persistent system audio routing and reliable disk chunking require a signed native Windows companion. Browser-only UI must not claim OS-wide control.

### Real-time processing
- Stream each completed chunk to a local ASR worker when available; optional cloud ASR is a separate approved job with provider/model/cost shown.
- Produce timestamped transcript, speaker hypotheses/confidence, labels, topic/entity candidates and search index.
- Distinguish raw transcript from summary and inferred intent.
- Background workers process transcript chunks in parallel; final transcript assembly and DecisionCard IDs remain deterministic.
- Network loss queues local pending sync and resumes from last acknowledged chunk without duplicate ingestion.

### Typed PC decision and action layer

VOICE/TEXT → TRANSCRIPT → DECISION CANDIDATE → USER CONFIRM → TASKSPEC → PREVIEW → SCOPED GRANT → WORKER → EVALUATOR → RECEIPT

- Commands may prepare GitHub PR inspection, code/test plans, app-builder project updates, music version drafts, captions and Web3 paper research.
- ActionPlan shows exact app, repo, file paths, action, account identity, data leaving device, provider, estimated cost, side effect and undo path.
- Shell/PC actions run only through an explicitly installed signed Windows companion with authenticated local IPC, nonce/replay protection and allowlisted actions.
- Codex CLI runs in a user-owned session and isolated worktree; a browser page cannot run arbitrary shell.
- ASR uncertainty, silence, accidental wake words, stutters and partial phrases never authorize purchases, publishing, file deletion, merge, money transfer or wallet signing.
- User can correct transcript, reject actions, revoke grants and invoke global STOP.

### Accessibility

Support keyboard, switch control, screen readers, large targets, captioned feedback and supported eye-gaze input in addition to voice. Gaze/blink is input selection only, not identity proof or cryptographic consent. High-impact actions need deliberate accessible confirmation through an authenticated session.

## 4.1 Browser voice transport and durable task STOP

**Status:** acceptance contract only. No GPT-Live or Realtime session is connected by this document. The two transports below are separate adapters and must not share endpoint, token, or lifecycle assumptions.

### Choose one transport adapter

- **GPT-Live WebRTC:** the browser creates the peer connection and SDP offer; the authenticated Krypton backend exchanges it through `POST /v1/live/sessions` using a server-held project API key. Keep the opaque Live session ID on the server and bind it to the authenticated user, workspace, conversation and Miniature task context. The browser receives only the negotiated transport response.
- **GPT-Live sideband:** when backend transcript observation, private tools or server-side controls are needed, attach a backend sideband WebSocket to the existing session. It is a second connection to the same session, not a second session or scheduler. Persist the session ID and application binding before attaching. The sideband may replay a short recent event window; deduplicate replayed events by provider `event_id` where present and use application-generated correlation/idempotency IDs for tool actions.
- **Realtime API WebRTC:** use a separate adapter. The browser first calls an authenticated Krypton endpoint; the backend mints a short-lived Realtime client secret with its standard API key and returns only that ephemeral secret. The browser connects using the ephemeral secret. The standard API key and all tool/provider credentials remain server-side.
- Do not mix GPT-Live's `/v1/live/sessions` server-mediated SDP flow with the Realtime API client-secret flow. Store neither standard keys nor ephemeral secrets in URLs, source code, logs, exported ContextCards, localStorage or sessionStorage. Start microphone capture only from a visible user action and stop/release tracks when the session ends.

### Miniature owns tools, tasks and STOP

- A provider session is transport state, not task authority. Every delegated tool action must resolve to one authenticated user/workspace/session binding and one Miniature-owned Task DAG task.
- Assign exactly one execution owner to each tool/action (browser or backend). If both the WebRTC data channel and sideband observe the same call, execute it once; duplicate/replayed events must not create duplicate tasks or side effects.
- Before a tool starts and again before any result is committed, re-read Miniature task state, capability scope, budget, lease/revocation state and global STOP. A voice instruction, model tool call, transcript, provider event or successful transport handshake cannot grant or expand permissions.
- If session identity is mismatched, authorization is missing/expired/revoked, sideband state is uncertain, or the Miniature authority check is unavailable, fail closed: do not start a new tool, do not commit a patch, and emit a bounded blocked/cancelled receipt.
- A session reconnect must re-authenticate the caller, re-bind the same session to the same user/workspace, restore only known application state, and deduplicate replayed events. Never replay a non-idempotent tool call solely because a transport reconnected.
- Miniature's canonical ActionGrant/ApprovalReceipt ↔ SUPER TaskGrant signature, key-rotation, nonce/replay, revocation and STOP contract remains unresolved. Therefore this section does not authorize coding mutation, dispatch, payment, publishing, deployment or any other external write. PR #127's frozen zero-dispatch/zero-launch policy remains authoritative.

### Interruption is not durable task cancellation

- On an `audio_interrupted` or equivalent interruption event, stop Krypton-owned playback and discard queued audio for the interrupted response. This is a playback/UI action only.
- An interruption does **not** prove that a running function tool or application-owned worker stopped, and it does not undo an already-completed side effect. Route explicit task cancellation through Miniature, cancel the application-owned job where supported, re-check STOP before commit, and discard late results from cancelled or superseded tasks.
- Keep separate states for `AUDIO_INTERRUPTED`, `TASK_CANCEL_REQUESTED`, `TASK_CANCELLED`, `STOPPED`, and `RESULT_DISCARDED`. Do not collapse them into one “stopped” flag.
- On graceful provider-session close, wait for the provider's final close event before recording final session usage when available. Session close is not a substitute for cancelling Miniature tasks or worker jobs.
- Krypton can control only Krypton-owned audio. It cannot silence, inspect, intercept or control ChatGPT's built-in Voice Mode from an external app.

### Required offline conformance fixtures

| Fixture | Expected result |
|---|---|
| Unauthenticated caller or wrong user/workspace/session binding | Reject session/tool request; no task created |
| Missing, expired or revoked Miniature grant | No worker/tool execution; BLOCKED receipt |
| Same tool event observed on browser and sideband | Exactly one owner executes; duplicate is ignored |
| Sideband reconnect replays an event with the same `event_id` | Deduplicate; no repeated action |
| Sideband disconnect or unknown task state | Fail closed; no new tool and no result commit |
| STOP before tool start | Tool is not invoked |
| STOP during an application-owned job | Cancellation requested; late result discarded; no commit |
| `audio_interrupted` while a tool is running | Playback queue cleared; task remains separately tracked until Miniature cancellation/verification |
| Provider session closes while a task is pending | Session usage finalization and task cancellation are tracked independently |
| Standard API key or tool credential canary in browser bundle, URL or logs | Test fails; secret must remain server-side |
| Saved-text/local TTS playback with no model request | Zero provider/model calls during ordinary playback |

These are **planned acceptance cases**, not tests currently implemented or passed. A future adapter must run them with fake transports and fake tools before any separately approved live integration. It must also prove that browser interruption, backend cancellation, STOP fencing, provider-session close and actual audio playback are distinct observable outcomes.

**Official references checked 2026-12-29:** [GPT-Live WebRTC](https://developers.openai.com/api/docs/guides/voice-webrtc), [GPT-Live server-side controls](https://developers.openai.com/api/docs/guides/voice-server-controls), [Realtime API](https://developers.openai.com/api/docs/guides/realtime), [Agents SDK interruption semantics](https://openai.github.io/openai-agents-js/guides/voice-agents/build/).

## 5. Music studio / songs / remix versions

- A Session can contain separate mic, reference track, instrument/stem, guest, dry vocal, live monitored vocal and final mix tracks.
- Native low-latency DSP/autotune runs locally; audio callback does not call LLM/network/storage.
- Store each take/version as immutable artifact with parent/version links, tempo, key, sample rate, plugin chain and rights/consent metadata.
- Generate alternate hooks, arrangements, stems, mixes, language variants and short-video drafts from user-owned/licensed material.
- Track A/B variants and live preview states without auto-publishing. Publish through official APIs after rights, account and campaign approval.
- Never rip/DRM-bypass streaming catalogues; offline player handles local user-owned or officially licensed cached files.

## 6. AI coding and app-building

- Miniature is the only Task DAG, approval service, provider/budget/usage ledger and canonical memory.
- SUPER runs local/contracted inference, media and code workers under scoped grants.
- Studious supplies exact-SHA RepoIntel and read-only public Web3 evidence.
- Reuse Codex CLI, local CLI tools, Lovable official API/MCP paths and Picsart API/CLI/MCP only through official interfaces.
- Each task has TaskSpec, repo/base SHA, paths/symbols, dependencies, budget, expiry, allowed commands, ArtifactReceipt, UsageReceipt and independent evaluator result.
- Providers may be compared by task quality/cost, but tokens/models/providers are not silently pooled across personal quotas.
- Parallel workers require separate task IDs/worktrees, one writer for conflicting files, one evaluator, bounded concurrency and a parent budget.

## 7. Funding and compute access

### Near-term routes
- LUMI AI Factory accelerator: Latvia is listed as an eligible registration country; 12-week programme, no equity, compute/services and mentoring. Issue #157 records the deadline as 11 January 2027 at 17:00 CET; recheck current form, startup age and prototype requirements before submission. It is not unrestricted cash.
- LUMI Playground / Fast Lane: eligible research/SME workloads may receive GPU hours; research terms and output restrictions apply. Do not list these hours as customer-resellable supply by default.
- AMD Developer Cloud: official programme documents an initial $100 credit for qualified developers; additional hours require separate discretionary approval. Request $10,000 only as a proposal backed by a measured model/workload plan, not an advertised entitlement.
- LIAA vouchers/start-up support and Baltic pre-seed funds remain separate application tracks; track eligibility, own contribution, cap table, IP and cash matching.

Sources:
- https://lumi-ai-factory.eu/accelerator-program/
- https://developer.amd.com/resources/
- https://liaa.business.gov.lv/en/support-opportunities/aid-innovation-vouchers
- https://www.firstpick.fund/
- https://www.outlastfund.com/
- https://www.changeventures.com/

### Keep funding instruments distinct
- VC equity = cash for shares and governance/dilution rights.
- Grant = restricted eligible expenses and reporting.
- Cloud/GPU credit = in-kind capacity under provider terms, not cash.
- Debt/equipment finance = repayable principal + interest/fees/security.
- Customer revenue = money received for actual delivered software/service.

## 8. Acceptance tests

1. ChatGPT plan connector is per-user, explicitly consented, isolated to that user's own tasks and never pools/resells quota.
2. OAuth/API keys are stored in server-side secret storage and redacted from logs/browser.
3. Lovable API and MCP are distinct connector modes with correct plan/role/scope; no claim that REST API edits AI prompts when it does not.
4. Picsart API/MCP cost and model inputs are displayed before any billable media request.
5. A 60-minute capture checkpoints, recovers and resumes after dropped connection without source duplication.
6. Mic/screen sources are explicitly selected, visible and revocable; no all-app surveillance.
7. Transcript chunks retain source hashes, time ranges, model version, confidence and correction history.
8. Every inferred action begins as a DecisionCard candidate and requires confirmation before a binding TaskSpec.
9. Browser UI cannot run shell; native companion requires local authentication and allowlisted commands.
10. Local DSP monitor has no network/LLM/storage in the audio callback.
11. Parallel code/media tasks use separate worktrees/resource leases and one global STOP.
12. Grant/promo/personal plan usage cannot enter commercial inventory without explicit contractual resale rights.
13. Every paid compute/media action has supplier, provider/model, quote, cap, usage, failure and receipt evidence.
14. No live Web3 flashloan or transaction signing is introduced by this provider/voice integration.

## 9. Implementation boundary

The current Control Center is a local demo, not a production service. This contract defines the next provider and capture integrations. PR #127 remains the authoritative dispatch freeze. No app plan credential, Lovable key, Picsart API key, account session, microphone recording or PC action has been connected by this document.

This is a product/technical plan, not a provider partnership, grant award or legal opinion.


## 10. Importing prior AI results and projects

Provider authentication and knowledge import are two different capabilities:
- Signing in with ChatGPT does not by itself grant access to the user's ChatGPT conversations or Memory. The user must explicitly select/copy/export/import the material they want Krypton to index.
- Lovable Git sync/export gives project source within the user's authorized workspace; link only repositories and projects the owner selects.
- Picsart results can be imported from the user's account or returned API/CLI/MCP job receipts according to its terms; preserve asset IDs, model ID, prompt/input references, credit cost, licence and output hash where available.
- Every imported result becomes a SourceAsset with provenance and rights metadata. Do not scrape hidden app DOM or private browser storage to reconstruct history.
- A unified workbench may display cross-provider results and compare versions, but it does not merge provider balances or make one subscription available to other users.

OpenAI reference on app integrations and plan use: https://help.openai.com/en/articles/20001542-using-your-chatgpt-plan-in-other-apps-and-sites
