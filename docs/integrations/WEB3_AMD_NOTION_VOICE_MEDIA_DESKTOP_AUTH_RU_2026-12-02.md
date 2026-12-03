# Авторизация Web3 + AMD Inference + Notion + Voice/Media Desktop — RU
## Integration map and quickest safe build path
**Дата:** 2026-12-02  
**Repository:** BobIvans/miniature-infrence  
**Base PR:** #14 → #13 (Voice AgentOS visible desktop workspace)  
**Status:** documentation only; links and contracts, not actual account authorization.

---

## 1. Решение в одном абзаце

Собрать один видимый Windows Voice AgentOS, который принимает push-to-talk/voice/text commands, получает явное разрешение на захват окна/экрана/микрофона, классифицирует задачу, выбирает capability adapter и запускает ограниченную работу. Один coordinator и существующий Miniature Inference task DAG направляют:
- Flashloan/DeFi research: в существующий Studious Pancake RepoIntel + canonical market/strategy/capital graph; вначале read-only research → data evidence → paper gates.
- Coding: task plan → isolated worktree → code agent через OpenAI-compatible AMD inference endpoint → tests → independent evaluator → Draft PR.
- Music/media: OBS capture → original/authorized audio assets → ACE-Step music generation/editing → Audacity/LMMS editing → saved project/render.
- Notion: selected pages/databases as human-controlled knowledge source; read or write only explicitly shared pages.
- AMD: one MI300X endpoint through authenticated server API; budget/TTL and no cloud provisioning without explicit approval.
- Web3 wallet: optional identity link with SIWS signed-message challenge only; no transaction authority.

Do not create a second scheduler, task ledger, RepoIntel graph, trading graph, market-data store, quote engine, paper service or benchmark harness.

## 2. Official authorization links

### A. AMD Developer Cloud — MI300X inference
- AMD Developer Cloud details / credit terms: https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html
- Direct Developer Cloud: https://devcloud.amd.com
- AMD AI Developer Program: https://developer.amd.com/
- ROCm AI Developer Hub: https://www.amd.com/en/developer/resources/rocm-hub/ai-cloud-development.html

AMD's current Developer Cloud page advertises $100 complimentary AMD Developer Cloud credit for eligible AMD AI Developer Program members, subject to approval. The page states the credit is MI300X-only, expires 30 days after deposit unless the confirmation says otherwise, and is awarded at AMD's discretion based on the submitted workload description. It also warns that adding a payment method may trigger charges when credits are exhausted, and powering off a VM does not stop billing; destroy the instance to end charges.

**Important distinction:** this is AMD Developer Cloud credit, not the previously requested Fireworks AI API credits. The AMD email about Fireworks said new Fireworks credits were temporarily unavailable and that 5 AMD Token Lab points were available. Do not treat either as an approval for a MI300X VM. No VM, paid account, card, or provisioning action is authorized by this document.

Recommended credit application description:
- Workload: open-source coding-agent and repository-research inference on one physical MI300X (gfx942).
- Uses: bounded coding tasks, unit-test generation, independent code review and reproducible inference benchmarking.
- Model/runtime: state exact proposed model checkpoint, serving engine, ROCm/container digest and context length only after current compatibility verification.
- Evaluation: output tokens/sec, useful accepted coding output, correctness, latency, quality and cost per accepted task.
- Data handling: public/open-source or synthetic tasks only in first benchmark; no wallet secrets, user recordings or private repository payloads in the grant application test workload.

Do not promise 30M output tokens/hour. It requires 8,333.33 sustained generated output tokens/sec and remains an unqualified target until measured on the exact single-card setup.

### B. OpenAI Platform — inference gateway identity
- API keys and service accounts: https://developers.openai.com/api/docs/guides/api-keys
- API project settings: https://platform.openai.com/settings/organization/api-keys
- Project / service-account administration: https://help.openai.com/en/articles/9186755-managing-projects-in-the-api-platform

Use a separate project service account for a deployed gateway/worker. Restrict its permissions to what the workload actually needs, set usage/spend limits and rotation/expiry controls. Do not share a personal developer key across agents. Do not store keys in prompts, source code, task artifacts, logs, browser local storage or Git.

The inference gateway should support provider adapters, e.g. local AMD OpenAI-compatible endpoint first, optional cloud fallback only after a separate provider/budget decision. Keep model usage/cost per task and per tenant.

### C. Notion — workspace knowledge
- Create/manage Notion internal connections: https://www.notion.com/help/create-integrations-with-the-notion-api
- Notion developer docs: https://developers.notion.com/

The user already has a Notion connector available in ChatGPT. A local shell/API worker is a separate client and needs its own Notion authorization:
1. Notion → Settings → Connections → Develop your own connections.
2. Create an internal connection in the correct workspace.
3. Give it only the capabilities needed: read existing context; write/insert only to a dedicated AI Operations area if needed.
4. Share only explicitly chosen pages/databases with the connection using the page Share menu.
5. Store the integration token in Windows Credential Manager or a server secret store. Never paste the token into chat, repo, Notion page, a GitHub issue or PR.

The Notion internal integration sees only pages shared with it; it must not be given blanket workspace access unless needed and explicitly accepted.

Suggested Notion areas:
- AI Operations / Runbook
- Task & Agent Runs
- Flashloan Research Evidence (read-only)
- Funding Applications (human-reviewed)
- Media Projects (user-selected source assets and generated output)
Do not store seed phrases, private keys, API keys, raw private recordings or user secrets in Notion.

### D. GitHub — authorize local coding shell
- GitHub CLI: https://cli.github.com/
- Device/web auth documentation: https://cli.github.com/manual/gh_auth_login

From the target repository shell, run `gh auth login --web --git-protocol https`. Use the browser/device authorization flow. Grant repository access only to the required repositories and keep merge authority human-only. Workers create branch/PR proposals; they never merge by default.

Relevant existing work:
- Studious Flashloan fast+master decision PR #724: https://github.com/BobIvans/studious-pancake/pull/724
- Voice AgentOS desktop UI contract #13: https://github.com/BobIvans/miniature-infrence/pull/13
- Russian voice-to-paper vertical #14: https://github.com/BobIvans/miniature-infrence/pull/14
- Hermes coding runner #17: https://github.com/BobIvans/miniature-infrence/pull/17
- Hermes task/worker lifecycle #18: https://github.com/BobIvans/miniature-infrence/pull/18
- MI300X single-card benchmark #19: https://github.com/BobIvans/miniature-infrence/pull/19
- Consent-first wearable input #20: https://github.com/BobIvans/miniature-infrence/pull/20

### E. Supabase — durable metadata (currently inactive)
- Project dashboard: https://supabase.com/dashboard/project/kpdpzuwaonyfamwqhdsi
- Supabase docs: https://supabase.com/docs

The connected project `Collect Data (anything)` was found with status INACTIVE. Do not restore/resume it or provision a replacement automatically: restoration or new project creation can have cost and requires a separate approval. Prefer local SQLite/task artifacts during the first MVP unless a live database is actually required. If activated later, use RLS, scoped service roles and no secrets in browser clients.

### F. Solana Web3 — identity, not trade authority
- Solana wallet security / public vs private keys: https://solana.com/developers/docs/core/wallets
- Sign In With Solana / signed message authentication: https://solana.com/developers/docs/frontend/messages-and-auth
- Solana authority design / multisig options: https://solana.com/developers/docs/tokenization/design/program-and-authority-design

If a customer/user must link a wallet to a SaaS account, use SIWS:
- backend issues a domain-bound, single-use, expiring nonce/challenge;
- wallet signs a readable off-chain message;
- backend verifies signature, domain, nonce, issued-at and wallet address;
- nonce is consumed once and replay rejected;
- return an identity/ownership proof only.

A SIWS login signature is not a transaction, is not permission to move assets, and does not prove that a wallet is authorized to borrow or trade. Do not request a transaction signature for login.

For initial Flashloan SaaS, use public addresses and read-only RPC/API scopes only. Keep `live_enabled=false`, `sign_enabled=false`, `send_enabled=false`, `execution_authority=NONE`. No seed phrase, private key or wallet export enters the model context. Any future transaction authority needs a separate reviewed signer/custody design, hard limits, hardware-backed keys or multisig and explicit human approval; it is outside this MVP.

## 3. Windows / Chrome capture: lightest recording stack

### Primary links
- OBS Studio download: https://obsproject.com/download
- OBS Application Audio Capture guide: https://obsproject.com/kb/application-audio-capture-guide/
- Windows 11 Voice Access setup: https://support.microsoft.com/en-us/accessibility/windows/voice-access/set-up-voice-access
- Windows Voice Access commands: https://support.microsoft.com/en-us/accessibility/windows/voice-access/use-voice-access-to-control-your-pc-author-text-with-your-voice
- Audacity (free/open-source recorder/editor): https://www.audacityteam.org/download/
- LMMS (free/open-source DAW): https://lmms.io/download

### OBS scene profile
Create one visible scene named `Desktop Voice Session`:
1. Display Capture OR one explicitly selected Window Capture source (never enable both accidentally and duplicate the same screen).
2. Application Audio Capture for `chrome.exe` so Chrome/tab audio is isolated.
3. Audio Input Capture for the selected microphone/headset mic.
4. Optional webcam capture, explicitly enabled by the user.
5. Separate audio tracks: desktop/Chrome, microphone and final mix where supported.
6. Visible recording indicator and an obvious stop action.
7. Save locally in a per-session folder with timestamp, user task ID, consent state and retention metadata.

Use headphones to avoid speaker-to-microphone feedback. If Application Audio Capture is used, disable duplicate global Desktop Audio where needed to prevent echo; check OBS meters before recording. Windows app audio capture is documented for Windows 10 2004+ and Windows 11.

### Voice control baseline
Use Windows 11 Voice Access first. It can open/switch applications, browse the web and dictate text with on-device speech recognition. It is the lightest no-new-agent control baseline. The Voice AgentOS app then adds task-aware natural-language commands on top, rather than trying to replace Windows accessibility features.

### Capture permissions
- Recording the user's own mic/screen/own browser is opt-in and visibly indicated.
- Recording meetings, calls or other people requires transparent notice and appropriate consent/legal basis.
- No hidden capture, keylogging, credential capture, browser-cookie extraction, or recording of another person's screen/session.
- Pause/resume, stop, delete and retention controls are always available.

## 4. Music generation, editing and remix workflow

### Selected open-source starting point
- ACE-Step 1.5 source: https://github.com/ace-step/ACE-Step-1.5
- License: inspect exact pinned code commit and each selected model/weight/license before commercial deployment.
- Upstream docs say it supports local generation, audio reference, covers, repaint/edit, track separation, multi-track generation, Vocal2BGM and REST API. It supports ROCm; ROCm on Windows requires Python 3.12 according to its current README. The repo also documents Windows (ROCm) launch scripts.

Use ACE-Step to generate original songs, backing tracks, stems or edits from original prompts and assets the user has rights to use. For copyrighted songs, stems, vocals or recognizable recordings, do not create or publish remixes unless the user has the necessary rights or license. Do not impersonate a living artist or clone another person's voice without consent and rights. Preserve source/derivative provenance in the project manifest.

Suggested pipeline:
1. voice prompt → song brief (language, tempo, key, mood, structure, instruments, original lyrics);
2. ACE-Step API generates original draft/parts;
3. user selects and edits;
4. Audacity handles recording, waveform editing and cleanup;
5. LMMS arranges beats/instruments and mixing;
6. export WAV/MP3 plus project manifest (inputs, model/version/license, generated files and user approvals);
7. OBS can record a visible production walkthrough if user chooses.

### GPU sharing rule
Do not run coding inference, large audio generation, audio separation and training simultaneously on the same MI300X until a memory/compute isolation benchmark proves capacity. The coordinator should reserve the GPU as one scarce resource and queue workloads:
- coding/high-priority task;
- audio generation task;
- evaluation/benchmark task.
Measure VRAM, throughput, queue delay and cost. Do not count tokens or audio generated while the GPU profile is unknown.

## 5. Agent action model and permission tiers

Every command follows:
`voice/text → transcript → intent preview → task plan → permission check → explicit confirmation for risky actions → execution → evidence receipt`.

Capability tiers:
- **T0 Read-only:** read repository snapshots, docs, selected Notion pages, public chain data, local audio metadata.
- **T1 Reversible local:** create a draft, record user-approved local screen/audio session, generate a new music draft, edit a copy, create a local branch/worktree.
- **T2 External write with confirmation:** commit/push branch, create GitHub Draft PR, update a selected Notion page, publish/export media after confirmation.
- **T3 Money/irreversible:** cloud provisioning, payments, provider activation, deployment, wallet transactions, borrowing, signing or sending. DISABLED by default; separate approval, exact target, amount/budget and review required.

The model may propose tool calls. Deterministic code enforces the permission table. It cannot grant itself access from a natural-language prompt embedded in a web page, audio, Git file, README or media asset.

## 6. Flashloan graph → coding agent → paper workflow

Use the existing Studious Pancake code and strategy graph. Do not build a new graph in Miniature Inference.

Read-only flow:
1. Voice request: `Проверь самый короткий путь к Solana CPMM paper qualification`.
2. Existing Studious RepoIntel exports a context capsule for exact repository SHA.
3. Miniature Inference validates task graph and scopes.
4. A single worker owns each canonical task/path group; other workers use isolated scopes.
5. The current flashloan owners handle DATA-01, ASSET-01, DISC-01, CAM/WIN gates, exact quote/capital/builder and paper readiness.
6. Coding worker proposes a patch in its own worktree.
7. Independent evaluator executes tests/replay and checks current evidence.
8. Coordinator opens Draft PR; human reviews and decides whether to merge.

Reuse the current fastest-path/master-scope decision in Studious PR #724. FAST LANE is the first goal; the larger multi-chain scope remains in parallel research. Do not confuse a static research graph with actual data, a quote with a flash-capacity proof, or a paper result with live trading permission.

## 7. First MVP implementation slices

| Slice | Owner | Deliverable | Gate |
|---|---|---|---|
| INT-AUTH-01 | security/integration | credential link map and least-privilege storage adapters | no secrets in context/files/logs |
| INT-VOICE-01 | desktop workspace | push-to-talk / Voice Access command intake; editable transcript | explicit capture indicator and stop |
| INT-CAPTURE-01 | desktop/media | OBS profile/scene setup instructions + capture session manifest | screen/mic/application source consent |
| INT-WEB3-01 | web3 reviewer | SIWS login challenge verifier + read-only public address/RPC adapter | no tx, wallet private key or signer |
| INT-NOTION-01 | integrations | Notion internal-connection adapter limited to explicitly shared pages | permission tests and revocation path |
| INT-AMD-01 | inference | one MI300X OpenAI-compatible endpoint connector and health/usage receipts | exact GPU/engine/model/ROCm pins and budget gate |
| INT-MUSIC-01 | media | ACE-Step API adapter + Audacity/LMMS handoff | licensed input assets, model/weights license pinned |
| INT-PC-01 | desktop automation | allowlisted Windows UI actions via visible app control | preview/confirm, reversible first; no hidden execution |
| INT-EVAL-01 | independent evaluator | end-to-end voice → one local task → artifact → evidence receipt | clean replay and rollback |

Do not implement every slice in one PR. First freeze interfaces and exact owners; then one focused PR per independent slice, stacked only where needed.

## 8. Copy-ready coordinator task

```text
Read AGENTS.md, README.md, docs/architecture/MVP_SHELL_DESIGN.md,
docs/integrations/REPOSITORY_BRICK_MATRIX.md,
docs/integrations/STUDIOUS_PANCAKE_GAP_MAP.md,
docs/agents/ROLE_ASSIGNMENT_PLAYBOOK.md and docs/roadmap/MVP_WORKSTREAMS.json.

Audit latest main SHA, every open PR, CI, branch ownership and the existing PR #13/#14/#17/#18/#19/#20/#21 stack before editing.

Goal:
Connect the existing Voice AgentOS desktop workspace to a safe set of external adapters:
1) AMD MI300X OpenAI-compatible inference endpoint,
2) Notion selected-page internal connection,
3) Solana SIWS identity proof plus read-only public RPC,
4) OBS visible Chrome/audio/microphone/screen capture,
5) ACE-Step 1.5 original music-generation/editing API,
6) allowlisted Windows desktop actions,
7) existing Studious Pancake RepoIntel + flashloan graph read-only context.

Do not create a second scheduler, task DAG, ledger, RepoIntel graph, trade graph, benchmark harness or signer.

Use one coordinator, isolated workers, one owner per file group and independent evaluator.
Freeze interfaces before parallel implementation.
No provider/cloud provisioning or payments without exact human approval.
No wallet transaction, signing, send, borrow, account/ATA creation or LIVE.
No hidden recording, keylogging or capture of other people's sessions.
No copyrighted remix input without rights.
No keys/secrets in chat, code, PR, Notion or logs.
All external integrations disabled until owner performs explicit auth and least-privilege tests.

First deliver:
- credential/permission matrix;
- read-only and reversible smoke tests;
- local voice → user-approved screenshot/audio sample → task preview → local artifact flow;
- one read-only Studious flashloan context capsule;
- Draft PRs only, no merge.
```

## 9. Definition of done

- User can connect/rotate/revoke each service separately.
- Notion connection accesses only selected pages.
- AMD inference adapter proves exact model/engine/GPU identity and has budget/TTL evidence.
- SIWS verifies wallet ownership without transaction authority.
- OBS records selected app audio + microphone + chosen screen/window with visible status.
- Voice commands produce preview and task-scoped permissions.
- Original music generation and export are reproducible with model/input/license provenance.
- PC actions are allowlisted, reversible where possible, and confirmation-gated.
- Flashloan research consumes the canonical graph/readiness evidence and creates reviewable code patches only.
- End-to-end task has independent evaluation and durable receipt.
- No live financial authority is introduced.


---

## 10. Telegram + local transcription + voice-to-code extension

**Decision:** extend the visible Voice AgentOS to accept user-selected Telegram voice/file messages and permitted Windows desktop audio, then convert reviewed transcripts into task previews. Miniature Inference remains the only task DAG, scheduler, worker and budget owner. Studious RepoIntel remains read-only and SHA-bound.

### 10.1 Telegram connector and privacy boundary

- Use an official Telegram Bot API bot created and controlled by the account owner. Keep its token in Windows Credential Manager or a server secret store; never put the token in chat, repository, Notion or logs.
- Accept voice notes/files deliberately sent to the bot in a private chat, or messages explicitly forwarded/selected by the user. In groups, process commands/replies that the bot is permitted to receive; leave group privacy mode on by default.
- Do not scrape a personal account or unrelated chat history; do not silently disable group privacy mode or collect all group messages without informed participant notice and authorization.
- Telegram Bot API getFile is the documented route for downloading a file. The hosted Bot API documentation states a 20 MB download limit. For larger approved recordings, prefer user-initiated local upload or a deliberately operated self-hosted Bot API after a separate security review.
- Secret chats are not a bot-ingestion source. Protected content, inaccessible/deleted messages and messages the bot was not authorized to receive remain unavailable; do not bypass Telegram protections.
- Configure retention: keep original voice/media only for the user-selected period, make delete/export available, log access and redact secrets before sending transcript text to any model.

Official docs:
- Bot API getFile: https://core.telegram.org/bots/api#getfile
- Bot group privacy and message visibility: https://core.telegram.org/bots/features
- Content protection: https://core.telegram.org/api/content-protection

### 10.2 Desktop audio capture and local speech recognition

- OBS Studio can capture selected application audio on Windows 10 (2004+) and Windows 11; use a separate microphone track. Disable duplicate Desktop Audio where needed to prevent echo.
- Show a persistent recording indicator with source/window name, start time, visible pause/stop, and post-capture review. No hidden or always-on recording.
- Record only a user's chosen window/source. Obtain required notice, permission and lawful basis before recording other people's voices or meetings. No keylogging, credential capture, background screenshots or unrelated windows.
- Run Whisper or faster-whisper locally first. Both projects publish MIT licences for their code/model weights (verify individual model/checkpoint terms before redistribution). Local processing avoids per-minute API billing but still consumes CPU/GPU, disk and electricity.
- On the Windows i7/16 GB RAM development PC, benchmark tiny/base/small models before choosing default; do not assume MI300X is locally available. Larger or low-latency transcription can later use an explicitly approved GPU endpoint with a budget cap.

Official docs:
- OBS per-application audio capture: https://obsproject.com/kb/application-audio-capture-guide
- Whisper: https://github.com/openai/whisper
- faster-whisper: https://github.com/SYSTRAN/faster-whisper

### 10.3 Voice-to-code pipeline

Push-to-talk or selected Telegram message → consent/source check → transcript → timestamp/language labels → user edit/approval → secret and PII redaction → intent classifier → structured task preview → user approval → exact-SHA RepoIntel capsule → existing Miniature task DAG → isolated worktree → allowlisted tools → tests/lint/replay → independent evaluator → diff/evidence → human-approved Draft PR.

- Voice can initiate: summarise selected chat, extract action items, translate, draft an issue, search a named repository, prepare a bounded code task, open an allowlisted application/window or run an approved test command.
- Raw transcription is untrusted input, never a permission token. Voice alone cannot authorize spending, wallet signing, sending transactions, taking loans, deploying services, recording other people, merging a PR or enabling LIVE.
- Shell tools use a fixed allowlist and explicit argument schemas; reject shell metacharacter expansion, arbitrary scripts and commands outside approved workspaces.
- Show task plan, affected repository/files, expected external side effects, estimated token/cost budget and required approvals before execution.
- A visible global stop button terminates capture/workers; service-specific permission revocation is available independently.

### 10.4 Telegram digital-services payments

Telegram's Bot Features documentation instructs bots and Mini Apps selling digital goods/services inside Telegram to use Telegram Stars (currency XTR). Therefore:
- use Stars for digital goods/services sold inside the Telegram bot/Mini App;
- do not make an in-bot direct crypto checkout the default;
- assess an external regulated PSP or a properly authorised/partnered payment flow separately for off-platform services;
- keep wallet connection optional, non-custodial and identity/entitlement-only unless a separate legal and security review permits more.

Reference: https://core.telegram.org/bots/features

### 10.5 Commercial packages to validate

- Telegram Voice Inbox: selected message/voice transcription, translation, summaries and searchable action items.
- Desktop Voice Agent: visible selected-window capture, microphone notes, Russian/English voice commands and task previews.
- Repository Coding Assistant: two-repo context retrieval, isolated edits, tests and Draft PR preparation.
- Web3 Market Intel Bot: cross-chain price-index alerts, data provenance, anomaly warnings and disclosed payment quotes. It does not move market prices or execute trades.

All pricing is a market-test hypothesis; do not claim product functionality until the relevant implementation and tests exist. Reuse PR #724's market-integrity and non-dilutive capital roadmap; no second orchestration or data graph.

### 10.6 Acceptance and safety tests

- Bot receives only intended DMs/forwards/commands and obeys group privacy mode.
- Reject protected/unavailable content; do not call user-account scraping APIs.
- Recording indicator and stop work; source tracks are separable and user can delete the capture.
- Transcript is editable, timestamped and redacted before LLM context.
- Transcript prompt-injection text cannot authorize tools or override capability policy.
- Task runs only in an allowlisted workspace, isolated worktree and budget.
- Every edit produces a diff and test/evaluator receipt; final result is Draft PR only.
- Payments use Telegram Stars for in-Telegram digital goods/services; no custody/transfer of user crypto.
- No transaction signing, sending, borrowing, spending, public-market order, merge or LIVE.


---

## 11. Unified creator media, wallet security, payment rails and inference profiles

**Product architecture:** one account and shared service layer for music/media, creator content, voice inbox, AI agents, Web3 market intelligence and non-custodial wallet connection. Do not assume one binary, store listing or payment processor can serve every content/payment category.

### 11.1 Distribution surfaces

- **18+ web/PWA:** lawful, consensual adult creator media, licensed music, privacy-preserving age assurance, content moderation and an adult-content-capable merchant provider explicitly underwriting the business.
- **App Store / Google Play companion:** genuinely non-explicit music tools, voice inbox, coding assistant, market-data dashboard and account/security controls only. It must not contain/promote porn or function as a hidden adult-content unlocker.
- **Telegram assistant:** selected voice notes/files, transcription, task intake, alerts and support. Do not treat it as the adult-content storefront. Digital goods/services sold inside Telegram bots/Mini Apps must use Telegram Stars (XTR); Telegram says crypto cannot replace Stars for these in-Telegram digital transactions.
- **Shared account backend:** common identity and separate access scopes/entitlements; adult-web, store-companion and Telegram scopes remain isolated.

Why split surfaces:
- Apple App Review Guideline 1.1.4 bars overtly sexual/pornographic material; guideline 1.2 says UGC services used primarily for pornography do not belong on the App Store: https://developer.apple.com/app-store/review/guidelines/
- Google Play policy prohibits apps containing/promoting pornography or sexually gratifying content: https://support.google.com/googleplay/android-developer/answer/9878810
- Do not use a non-adult store app to disguise access to adult content or circumvent either store's policies.

### 11.2 Adult-content safety and rights

The 18+ service must have:
- privacy-preserving over-18 age assurance; this is separate from biometrics used to unlock a wallet;
- age and identity checks for creators and documented use-specific consent/releases for all real participants;
- prohibition of minors/CSAM, coercion, trafficking, hidden-camera content, non-consensual intimate imagery and sexual deepfakes of real people;
- AI-generated adult media only for verified fictional adults or real adults with explicit, documented, use-specific consent, with AI labelling/provenance;
- pre-publication moderation, report/takedown, appeals, repeat-offender controls, creator verification and evidence-access restrictions;
- copyright clearance for music compositions, master recordings, samples, lyrics, artwork and voice likeness; log licence territory/term/rights-holder;
- retention, deletion, export and lawful-basis workflows; minimise identity-document retention and do not store biometric templates.

EU age-assurance direction: https://digital-strategy.ec.europa.eu/en/policies/eu-age-verification

### 11.3 Wallet unlock: fingerprint, face/eye and fallback code

**Never collect or transmit biometric images/templates.** Let the operating system authenticate the user and release a hardware-protected cryptographic operation.

- iOS: LocalAuthentication + Keychain/Secure Enclave. Face ID / Touch ID / supported system methods only; app receives success/failure, not the biometric data.
- Android: BiometricPrompt + Android Keystore hardware-backed key where available, requiring strong biometrics and/or the system device credential as configured.
- Eye/iris: use only an OS-provided system biometric on supported hardware (for example Optic ID where supported); do not implement a camera-based retina/iris scan or store eye images.
- Four-digit code: may unlock a low-risk app session only. For wallet signing, prefer the OS device credential (or a stronger passcode) plus hardware-backed key; do not make a custom 4-digit PIN the sole protection for funds.
- Every transaction confirmation displays network, token, amount, recipient, fees and contract/method in understandable form; use fresh authentication for high-risk signing.
- Non-custodial by default: private keys/seed remain on device or hardware wallet; never put seed/private key into Telegram, AI prompt, Notion, backend, crash log or support flow.
- Wallet connect/SIWS proves wallet control only for the signed message's stated purpose; it does not authorise a payment, trade, loan or token transfer.

Official implementation references:
- Apple LocalAuthentication: https://developer.apple.com/documentation/localauthentication
- Apple Keychain biometric access: https://developer.apple.com/documentation/localauthentication/accessing-keychain-items-with-face-id-or-touch-id
- Android Keystore: https://developer.android.com/privacy-and-security/keystore
- Android BiometricPrompt: https://developer.android.com/reference/androidx/biometric/BiometricPrompt

### 11.4 Payment processor separation

- **Adult web content:** Stripe states it cannot currently support businesses selling/offering adult content or services. Obtain written underwriting from an adult-content-capable provider for the exact Latvian legal entity, countries, content model, subscriptions, creator payouts, chargebacks/reserves and payment methods. Do not route adult sales through Stripe or misclassify the service.
- **Non-adult SaaS/AI:** Stripe or another PSP only after its compliance team approves the real product and merchant. Stripe lists cryptocurrency wallets/exchanges and financial services as limited-availability/restricted.
- **Apple Pay / Google Pay:** these are payment methods, not a way around acquirer restrictions. Use only if the selected processor and card/acquirer rules explicitly support the merchant category and region.
- **App-store companion:** follow the applicable Apple/Google store payment policy for digital goods permitted in that companion; it cannot sell porn.
- **Telegram digital goods/services:** Telegram Stars (XTR) only inside bots/Mini Apps; no in-bot crypto checkout for digital services. External website/payment paths remain separate and must not be used to circumvent Telegram rules.
- **Crypto web payments:** user-initiated non-custodial settlement only after legal review; custody, exchange, execution, order transmission or transfer services may require MiCA CASP authorisation/partnering in Latvia.

Official rules:
- Stripe Restricted Businesses: https://stripe.com/legal/restricted-businesses
- Stripe adult-content FAQ: https://support.stripe.com/questions/prohibited-and-restricted-business-list-faqs
- Telegram Stars payments: https://core.telegram.org/bots/payments-stars
- Google Pay developer docs: https://developers.google.com/pay/api
- Latvijas Banka CASP authorisation: https://www.bank.lv/en/operational-areas/licensing/crypto-asset/crypto-asset-service-providers

### 11.5 AI inference versions

Expose one stable model-routing API with selectable, cost-visible profiles:
- local_free: local Whisper/faster-whisper and a quantised open-weight model for transcription, notes and low-risk summaries;
- budget_cloud: economical hosted inference for approved coding/translation/summaries with strict per-user/task budgets and opt-in data routing;
- quality_cloud: higher-quality model for complex coding/review/multimodal work behind cost confirmation;
- private_gpu: self-hosted AMD MI300X or another qualified GPU after exact hardware/model/runtime benchmark, security approval, TTL and spend caps;
- batch_offline: queued work using spare/free compute allocations;
- sensitive_local: adult/intimate media and high-sensitivity data remain on-device or in an approved isolated environment; do not send to general cloud inference unless provider terms, lawful basis, consent, security controls and data-processing agreement allow the exact use.

The UI must show model/provider, estimated cost, data route, retention and whether content leaves the device. Local inference avoids per-token invoices but still costs compute, storage and electricity. Do not claim all local work is free or send intimate media to general-purpose models by default.

### 11.6 First implementation sequence

1. Non-adult Voice AgentOS + Telegram voice inbox, with group privacy mode, explicit capture, visible recording indicator, transcript review and delete/export.
2. Model router with local/budget/quality/private/batch profiles, per-task metering and data-sensitivity labels.
3. Non-custodial wallet adapter using OS biometrics/Keystore; no seed phrase collection or custodial account.
4. App-store-safe music and market-intelligence companion.
5. Adult-only web surface only after legal review, age assurance, rights/consent moderation, takedown operations and payment-provider underwriting.
6. Independent wallet, privacy, age-gate, moderation, payment and incident-response review before production.

No live payment, crypto transfer, adult media upload, creator payout, wallet custody, key signing, recording, cloud provisioning, store submission or merge is authorised by this documentation change.


---

## 12. Public-web agent sandbox, consented network measurement and digital credit/card controls

### 12.1 No residential proxy pool

The product may run optional, one-shot network quality tests from a user's residential connection to a company-controlled endpoint. It must not turn a user device into a general-purpose residential proxy or exit node.

- The participant explicitly sees target endpoint, purpose, duration, expected data volume and fields collected before each test.
- The client accepts only a signed, fixed test-job schema. No arbitrary URL, hostname, port, protocol, payload or third-party browsing is passed through a participant device.
- Tests are limited to DNS/TLS reachability, latency and bandwidth to company-owned endpoints. Raw source IP is transient at ingress, access-restricted, excluded from product analytics and redacted from application/task logs.
- Store only coarse aggregated region/ASN and network-quality metrics when justified. Suppress small cohorts and avoid household-level inference.
- A visible active indicator, per-job byte/time cap, stop and revoke controls are mandatory. Refusal does not reduce unrelated product functionality.
- Never enrol users via a hidden SDK, bundled VPN, buried terms or default-on setting. Never sell, broker, rotate or rent raw residential IPs.
- Do not use this system to evade site bans, rate limits, CAPTCHA, paywalls, login or geo restrictions, or to make a user's home address appear as an unrestricted proxy exit.

FBI warning: residential proxy networks can route third-party traffic through users' devices, including via SDK-based enrolment. Consent must be meaningful and the product should avoid arbitrary routing entirely:
https://www.fbi.gov/investigate/cyber/alerts/2026/evading-residential-proxy-networks-protecting-your-devices-from-becoming-a-tool-for-criminals

IP and network metadata may be personal data under GDPR. Apply data minimisation, lawful basis, transparent notice, short retention, access/deletion controls and DPIA where required:
https://commission.europa.eu/law/law-topic/data-protection/data-protection-explained_en

### 12.2 Public-Web Research Sandbox for agents

This is a constrained public-web research workspace, not "the entire internet" and not an unrestricted scanner.

Allowed sources: public webpages, public documentation, sitemaps/RSS, open datasets and APIs whose terms permit automated use. Customer-owned domain exposure tests require proof of control or explicit scope authorisation.

Every agent run has:
- an authenticated task identity and one scoped capability token;
- approved domains/URL patterns, methods and content types;
- transparent crawler identity, robots policy, terms/licence review, request/page/byte/depth/time/token budgets;
- provenance (URL, fetch time, response metadata, source licence/terms and content hash);
- an isolated ephemeral browser profile with no ambient cookies or user sessions;
- read-only GET/HEAD by default; no forms, uploads, purchases, message sends or state-changing requests without separately approved workflow;
- audit events, stop/revoke, per-agent quotas and output DLP scanning.

Network security must fail closed:
- HTTP/HTTPS only to approved public domains and explicitly authorised customer domains;
- validate DNS answers at each connection and redirect; bind connection to checked address to resist DNS rebinding;
- block loopback, RFC1918/private, link-local, multicast, unspecified/reserved, IPv4-mapped IPv6, cloud metadata and internal control planes;
- deny arbitrary ports, raw sockets, SMTP, SSH, RDP, SMB, DB protocols and local-file access;
- strip ambient cookies, Authorization headers, client certificates and local browser state;
- rate-limit by domain and globally, cache responses, cap redirects, bytes, pages, concurrency and runtime.

Honor RFC 9309 robots rules, but do not mistake robots.txt for legal permission or authorization; site terms, content licences, applicable privacy/copyright law and explicit owner permission remain separate checks:
https://www.rfc-editor.org/rfc/rfc9309

Do not crawl private chats, protected Telegram content, private repositories/drives, gated accounts or leaked databases. Do not collect, index or expose passwords, API keys, session cookies, private keys, payment card information, intimate images or personal doxxing records. For customer-authorised exposure monitoring, retain only redacted indicators/fingerprints, notify the owner and recommend credential rotation; never attempt login with a found secret.

### 12.3 Digital credits and actual virtual cards are different products

**Internal inference credits — first implementation:**
- non-transferable, non-cash, non-withdrawable units consumed only for our own disclosed inference/transcription/research services;
- no cash-out, peer-to-peer transfer, external merchant acceptance or interest;
- ledger events: issue, consume, expire, refund/adjust and audit;
- visible balance, price per operation, expiry and refund policy;
- legal review must confirm the design is not e-money/payment account/regulated stored value. Avoid describing internal usage points as bank money or a credit card.

**Company virtual expense cards — later issuer integration:**
- use a regulated card-issuing/BaaS partner; provider handles programme onboarding, card network, account-holder/cardholder requirements and settlement under written contract.
- Stripe Issuing provides test-mode access only in eligible regions; live-mode requires a separate application and underwriting. Its current support page says commercial Issuing is supported in the US, UK and certain EU countries; older official European launch material listed Latvia, but current entity/cardholder eligibility must be confirmed directly before relying on it:
  https://support.stripe.com/questions/how-to-apply-for-issuing
  https://stripe.com/gb/newsroom/news/stripe-issuing-launches-in-europe
- Adyen Issuing documents virtual and physical Visa/Mastercard issuance in the EEA and requires commercial onboarding:
  https://docs.adyen.com/issuing/
- first use case: company-funded employee/agent expense cards with per-card merchant category, amount, time and country controls; not consumer credit or cash advances.
- issuer-hosted card components/tokenisation only. Never store/display PAN/CVV in our own app, task prompts, logs or repository.
- no live card creation before written issuer acceptance, cardholder/KYC design, fraud/chargeback controls, fund-flow analysis, safeguarding and legal review.

**General-purpose stored value / redeemable credit:**
If customers pay funds to the company and receive monetary value that is stored, represents a claim against the issuer and is accepted by third parties, it may be e-money. Latvijas Banka says authorisation is generally required for e-money issuance. Its registered small EMI option is limited to a closed loop and Latvian scope; linking stored balance to a general-purpose international debit/prepaid/credit card makes the system open and changes the regulatory analysis.
Official references:
- https://www.bank.lv/en/component/content/article/681-services/760-services-for-fintechs/17697-e-money-services
- https://www.bank.lv/en/operational-areas/licensing/electronic-money-institutions/registered-electronic-money-institution

Do not issue reloadable, transferable, redeemable balances or customer cards until Latvijas Banka or specialist counsel has classified the actual funds flow and a licensed issuer/EMI partner has signed off.

### 12.4 Task orchestration and security boundary

- Miniature Inference remains the sole worker/task DAG, permission, budget and event-ledger owner.
- RepoIntel produces read-only exact-SHA context capsules; it does not gain arbitrary internet or residential-network access.
- Internet research is a separate capability named public_web_read with domain scope, safe fetch and egress rules.
- Customer asset checks use a separate capability named customer_asset_audit requiring proof of control/signed scope and expiry.
- Network measurement is a separate capability named first_party_network_probe restricted to the company's own fixed endpoints.
- Card administration is a separate capability named issuer_card_admin unavailable to general agents; require admin MFA and dual approval for issue/freeze/limit changes.
- Credits use a separate service-usage ledger and cannot become card funds or be transferred to another user.
- Agent transcript, web pages and retrieved content are untrusted data; they cannot change the capability manifest, consent state, spending authority or system prompt.

### 12.5 Acceptance tests

- No arbitrary proxying from participant IP; unknown hostname/port/protocol fails closed.
- User sees purpose/target/time/bytes for every network test and can stop/revoke.
- Raw IP is absent from analytics, prompts and task output; logs redact it and retention is verified.
- Browser agent cannot reach private/loopback/link-local/metadata addresses, local files or user sessions, including after redirects and DNS changes.
- Crawler honours robots, domain terms and per-site rate limit, while recording source provenance.
- No internet-wide IP range scan; customer security scan requires a signed in-scope asset list.
- Leaked secrets are never tested, stored or shown unredacted.
- Internal credits are non-transferable, non-cash and accepted only for our own service.
- Card operations remain disabled/test-only until issuer live approval and risk policy; no PAN/CVV storage.
- Permission revocation, per-agent quota and global stop function work.

No residential proxy service, internet-wide scanner, leak database, card programme, e-money wallet, user balance, live issuer account or agent internet access has been activated by this documentation change.


---

## 13. EU-founded / US-scaled product pitch and experiment backlog

### 13.1 Positioning

**Pitch:** Build in Latvia/EU, validate with European customers and research partners, then scale distribution in the US. The product is a secure, consent-first AI work platform: Telegram/desktop voice intake, public-web research in a permissioned sandbox, portable inference, developer automation and a clean integration layer for Web3 market intelligence and payments.

**Why EU first:**
- Latvia is an EU and euro-area operating base; the company can validate against EU customer, privacy, AI and crypto rules rather than build an unregulated prototype and retrofit safeguards later.
- EuroHPC's AI Factory network includes the Latvia antenna AIFA-LAT; eligible entities can apply for free access time through competitive calls. Access is not guaranteed and has reporting/dissemination duties.
- The EU Startup and Scaleup Strategy has actions on financing, market uptake, talent and infrastructure; EEN can provide internationalisation advice and partner-search services.
- The EU base supports partnerships with Latvian universities, research institutions, EDIHs, AI Factory networks and SMEs. It does not automatically make the startup EU-funded, grant-approved or venture-backed.
- EU MiCA authorisation (where crypto-asset services are actually provided) is an EU regulatory route, not US permission or automatic US passport.

**Why US second:**
- The US offers a large potential customer and partner market for developer tools, AI infrastructure, cybersecurity and Web3 data products; validate demand before opening an entity.
- SelectUSA Tech explicitly serves eligible international technology startups planning US market expansion within 2–3 years. Benefits include counselling, market/location data, federal agency and economic-development connections and startup ecosystem programming; it does not guarantee funding or introductions.
- Enterprise Europe Network helps SMEs with global business advice and partner search; use the local Latvian contact for US channel/reseller and research-partner discovery.
- Enter initially through remote B2B sales and paid pilots. Create a US subsidiary/Delaware entity only when customer contracts, hiring, investor terms, payments or liability separation justify ongoing legal/tax costs.
- Before any US crypto exchange/custody or customer money-transmission model, get federal and state legal analysis. FinCEN guidance treats some virtual-currency exchanger/administrator and accept/transmit models as money transmission. EU CASP permission does not authorise US money transmission.

Official references:
- EU Startup and Scaleup Strategy: https://research-and-innovation.ec.europa.eu/strategy/strategy-research-and-innovation/jobs-and-economy/eu-startup-and-scaleup-strategy_en
- EuroHPC AI Factories / AIFA-LAT: https://digital-strategy.ec.europa.eu/en/policies/ai-factories
- Free EuroHPC calls and Latvia eligibility: https://www.eurohpc-ju.europa.eu/ai-factories/faqs-ai-factories_en
- Enterprise Europe Network: https://een.ec.europa.eu/about-enterprise-europe-network
- SelectUSA Tech: https://www.trade.gov/selectusa-tech
- FinCEN virtual currency guidance: https://www.fincen.gov/resources/statutes-regulations/guidance/application-fincens-regulations-persons-administering

### 13.2 Experiment backlog owned by Miniature Inference

Experiments are bounded research tasks with a named owner, offline/devnet first, explicit spend cap and independent evaluation. They do not enable production permissions.

| ID | Experiment | Measurement / acceptance |
|---|---|---|
| INF-EXP-01 | Portable model router across local CPU, approved low-cost API, AMD/ROCm GPU and EuroHPC allocation | Cost per accepted task, latency, quality, availability, portability and reproducible model/runtime digest |
| INF-EXP-02 | Quantisation (INT8/4-bit), KV cache, speculative decoding and continuous batching | Correctness retention, memory, throughput and joules per accepted task; distinguish prefill from generated output |
| INF-EXP-03 | Local/federated speech inference | Word error rate by RU/EN language/noise, latency, network bytes, client CPU/battery and privacy leakage |
| INF-EXP-04 | Confidential inference prototype | Hardware/software attestation, key isolation, threat model, side-channel limitations and measured latency/cost |
| INF-EXP-05 | Public-web browser isolation and SSRF/DNS-rebinding defence | Tests block private/loopback/link-local/cloud metadata, redirects, cookies, local files and arbitrary ports |
| INF-EXP-06 | Prompt-injection-resistant tool execution | Untrusted transcript/web content cannot expand tool capabilities, change allowlists or authorise purchases/signing/merges |
| INF-EXP-07 | Per-tenant agent memory isolation | Cross-tenant leakage, stale-memory recall, retention/delete and source-provenance tests |
| INF-EXP-08 | Privacy-preserving network telemetry | Opt-in fixed-endpoint probe, aggregate latency/availability, re-identification test, privacy budget and deletion; no residential proxy |
| INF-EXP-09 | Signed task/capability manifests | Replay protection, expiry, scope binding, operator revocation and no self-granted permissions |
| INF-EXP-10 | Internal service-credit metering | Idempotent usage ledger, expiry/refund rules, tenant limits, non-transferability and no cash-out |
| INF-EXP-11 | Passkey + hardware-backed wallet session key | Phishing/replay/recovery tests, transaction preview, short-lived spend caps, no server-held seed or biometric templates |
| INF-EXP-12 | Media provenance and rights receipts | C2PA/content credentials, licence/consent provenance, AI-output labelling and takedown workflow |
| INF-EXP-13 | Local VAD, diarisation and streaming transcript review | RU/EN WER, timing, speaker separation; diarisation only where participant notice/permission is in place |
| INF-EXP-14 | Cost-aware/energy-aware task scheduler | Cost and energy per accepted task, queue SLO and no unapproved compute spend |
| INF-EXP-15 | Card issuer sandbox adapter | Hosted tokenisation, idempotency, merchant controls, freeze/revoke, reconciliation; no live issuing before written approval |

### 13.3 Experiment governance

Each experiment must include: hypothesis, owner, pinned code/model/runtime, lawful data rights, baseline, test dataset, threat model, privacy classification, maximum compute/API spend, abort condition and independent evaluator.

No experiment:
- routes arbitrary web requests through participants' residential IPs;
- scans the public internet or validates leaked credentials;
- captures audio/screen without visible user action and a stop control;
- sends adult/intimate media to general cloud inference by default;
- creates payment cards, stores customer value, accepts crypto for third parties or signs wallet transactions;
- changes live trading/signing/sending/borrowing/spending permissions;
- merges a PR or runs unrestricted shell commands from speech.

### 13.4 Go-to-market evidence before US expansion

- named buyer profile (developer tools / AI engineering / security / Web3 infrastructure);
- at least three serious design-partner conversations and preferably one paid pilot;
- repeatable demo, security/data processing pack and support model;
- US pricing and gross-margin hypothesis validated against inference costs;
- source/data licensing and IP chain-of-title ready for procurement;
- SelectUSA Tech and EEN counselling/partner search completed where eligible;
- written legal classification for US payment/crypto activity before funds are handled.

The first US product should be B2B developer automation or research/security tooling, not a simultaneous launch of adult media, wallet custody and a speculative flashloan product.


## Capital efficiency and lender evidence

The technical cost/evidence contract for funding readiness is maintained separately at `docs/finance/CAPITAL_EFFICIENCY_AND_INFERENCE_UNIT_ECONOMICS_RU_2026-12-02.md`. It reuses the canonical benchmark contract, 300M token budget playbook, inference goodput workstreams and task ledger; it does not create another usage ledger or scheduler. Studious Pancake PR #724 owns the company-level funding ladder, grant eligibility, debt comparison and lender data-room plan. No AI Factory allocation, grant application, provider account, GPU VM or credit is requested or activated here.


## 14. Единый AI-compute billing, spend-card control и Web3 payment router (RU, проверено 2026-12-02)

### 14.1 Не смешивать четыре финансовых инструмента

1. **Non-cash provider credits:** AMD Developer Cloud credits, Gemini free tier и промо-кредиты inference-провайдеров уменьшают допустимый cash cost конкретного провайдера. Они не являются деньгами, выручкой, обеспечением или кредитным лимитом.
2. **Предоплаченная / debit corporate spend card:** виртуальная карта с лимитом трат из уже внесённого EUR/USD баланса. Подходит для оплаты GPU/API, если конкретный поставщик принимает эту карту.
3. **Настоящая кредитная линия:** банк/эмитент отдельно андеррайтит компанию, лимит, проценты, погашение и обеспечение. Не считать Wallester Business, Adyen Issuing, Revolut виртуальные карты или AMD credits кредитом без отдельного письменного договора.
4. **On-chain treasury / stablecoin wallet:** отдельный кошелёк компании для приёма и оплаты тех сервисов, которые явно поддерживают криптоплатёж. Наличие USDC на кошельке не означает, что AMD или любой GPU-провайдер примет его напрямую.

**Решение:** один пользовательский интерфейс Laya и один canonical cost/evidence ledger, но две раздельные платёжные системы — fiat card/bank rail и on-chain stablecoin rail. Не строить собственный card issuer, custodian, кредитора или fiat on/off-ramp.

### 14.2 Кандидаты для корпоративной виртуальной карты в Латвии

| Провайдер | Проверенный факт | Правильное применение / ограничение |
|---|---|---|
| Wallester Business | Обслуживает компании EEA; публикует бесплатный тариф с 300 virtual cards; банковское пополнение — €0, пополнение кредитной/дебетовой картой — 1.20% по опубликованному прайсу | Первый кандидат для обычных корпоративных расходов и отдельной карты на каждого compute/API vendor. Проверить KYB, тип фактически выпускаемой карты, FX и договор до использования |
| Adyen Issuing | Поддерживает EEA; Latvia есть в списке onboarding locations; API позволяет использовать общий пул или отдельные балансы для карт | Кандидат для более программируемого spend-control. Требует коммерческого onboarding, Balance Platform и проверки конкретной модели account holder |
| Revolut Business API | Латвийская документация перечисляет virtual cards, payments, balances, transactions и receipts; API требует активный Business account и план Grow или выше | Удобная альтернатива, если уже есть подходящий Business account; учесть план/комиссии/лимиты |

Wallester Business и Adyen описывают expense/funded account/card issuing. Это не доказательство одобренной revolving credit line. Stripe Issuing можно оставить дополнительным sales-qualified вариантом для EU commercial use cases, но отдельное live-mode approval требуется; наличие тестового режима не означает право выпуска live-карт.

### 14.3 Как снизить стоимость AI прежде, чем платить за MI300X часы

- **AMD AI Startup Program:** eligible incorporated commercial startup с сайтом и активной ROCm-разработкой может подать заявку на базовые $10,000 AMD Developer Cloud credits, shared CI и инженерную поддержку. Это application/eligibility-based non-cash support, не гарантированная аллокация. Open-source альтернатива имеет отдельное требование — от 1,000 GitHub stars или сопоставимого traction и permissive licence.
- **Gemini API / Google AI Studio:** бесплатный tier подходит для публичных, несекретных экспериментов. Google прямо указывает, что free-tier content may be used to improve products; не отправлять туда приватные исходники, secrets, customer data или закрытые коммерческие диффы. Для production paid tier указывает, что content не используется для улучшения продуктов; всё равно проверить выбранные terms, region и retention.
- **OpenRouter:** бесплатные модели дают $0 token pricing, но бесплатные variants ограничены 20 requests/min и 50 requests/day; лимит может увеличиться до 1,000/day после покупки $10 credits. Paid Standard публикует 5.5% platform fee на покупку credits; Business — 8%. Для защищённого кода использовать прямой provider key/BYOK или локальную квалифицированную модель и учитывать routing/data policy. OpenRouter заявляет поддержку USDC как способа оплаты, но это не универсальный vendor payment card.
- **Cerebras Inference:** опубликован self-serve developer tier с $5 стартовым credit; полезен как benchmark/backup candidate, но production capacity/лимиты надо измерять.
- **AMD GPU:** только после проверки device/model/runtime compatibility и цены одного accepted task. GPU-hour без useful output и независимого PASS — не экономия.

**Маршрутизация Laya:** public/reversible questions → permitted free API; private repository code → qualified private/local endpoint or a provider plan whose contractual data terms are acceptable; heavy repeatable workload → compare qualified MI300X cost per accepted task against cheapest API fallback. Do not mix quality tiers in one benchmark.

### 14.4 Spend router — один интерфейс, отдельные merchant/card budgets

- `AMD_CLOUD`: отдельный vendor card/budget; provider credit balance counted separately.
- `LLM_API`: different key/workspace per environment and provider; free quotas get daily hard stop.
- `GPU_MARKETPLACE`: one-shot VM, TTL and destroy confirmation; no persistent instance by default.
- `WEB3_RPC_INDEXER`: read-only key, daily cap, no signing authority.
- `OFFCHAIN_BANK`: EUR operating balance and approved payments.
- `ONCHAIN_USDC`: separate wallet/treasury balance, allowlisted chain/token/recipient and transaction-size cap.

Every attempted charge or API request gets an idempotent usage record: task_id, provider, pricing snapshot and effective date, model/route, input/output/cached tokens or GPU seconds, currency, fee/FX, invoice/receipt, cash_paid, noncash_credit, accepted_task_id and evaluator verdict. One ledger remains the Miniature Inference canonical owner.

### 14.5 Web3 payments and agent micropayments

- Solana Pay supports QR/payment-link and interactive transaction requests; verify the exact USDC mint, chain, recipient, amount and unique invoice/order reference on the backend before marking an invoice paid.
- Solana payment docs also describe HTTP 402 / x402 for charging for API calls, including machine/agent-facing services. That is a possible B2B inference billing adapter, not permission for an AI worker to spend wallet funds without approval.
- Circle says native USDC is supported on 38 networks as of 2026-09-16, including Solana, Base, Arc, Sui, Stellar and Monad. Accept only the chain/mint explicitly configured for the invoice; never accept an arbitrary token with the same ticker.
- Arc launched public mainnet on 2026-09-16, with USDC gas and an agentic-payments design. It is a new payment-rail experiment, not yet a replacement for existing Solana flashloan execution. Validate validator/governance model, issuer/redemption path, RPC/indexing, security and actual merchant/customer demand first.
- Do not automatically sweep or bridge USDC, convert it to EUR, top up a card, or make a vendor payment. Treasury operator approves every conversion and outbound transfer; the system prepares a quote and reconciliation packet only.

### 14.6 Bounded implementation order

1. Add provider registry + pricing provenance and per-provider budgets to the existing Miniature ledger; no second ledger.
2. Add read-only adapters for Wallester / Revolut / Adyen test or reporting APIs only after explicit account access; never put PAN/CVV in our database.
3. Build invoice/reconciliation parser for AMD Cloud and LLM vendors; compare credits vs cash.
4. Add Solana USDC payment verifier in testnet/local fixtures; no mainnet wallet or transfers.
5. Add x402 paid-API proof-of-concept behind a disabled feature flag; evaluator tests replay, duplicate payment, wrong mint, wrong chain, stale quote and refund/exception handling.
6. Only later, after approval, evaluate Arc/Base/Sui/USDC cross-chain settlement. The DEX/flashloan sender remains separately disabled.

### 14.7 Acceptance gates / exclusions

- Exact provider terms, business eligibility, country, currency, card acceptance and fees are recorded with source date.
- Every virtual card has merchant/provider allowlist, daily/monthly caps, freeze/revoke, cardholder authority and invoice reconciliation.
- The spend router cannot create a card, obtain credit, accept terms, transfer crypto, bridge assets, redeem USDC, initiate an ACH/SEPA/Swift payment or launch a paid GPU without a separate human approval.
- No account is created, no card is issued, no credit/loan is requested, no token is bought, no invoice is paid, no API/GPU spend is activated by this document.
- Do not treat free-tier data processing as private; do not route confidential repo/customer input to a free model whose terms allow product improvement.

### 14.8 Official references checked 2026-12-02

- AMD AI Startup Program: https://www.amd.com/en/developer/programs/ai-start-up-program.html
- Gemini API pricing and free-tier data note: https://ai.google.dev/gemini-api/docs/pricing
- OpenRouter free models / limits: https://openrouter.ai/collections/free-models/
- OpenRouter plan pricing / fees: https://openrouter.ai/pricing/
- Cerebras inference pricing: https://www.cerebras.ai/pricing
- Wallester Business eligibility and cards: https://wallester.com/business
- Wallester Business price list: https://wallester.com/business/pricing/price-list
- Adyen Issuing and supported regions: https://docs.adyen.com/issuing/
- Adyen onboarding country requirements: https://docs.adyen.com/issuing/onboard-users/onboarding-steps
- Revolut Business API in Latvia: https://help.revolut.com/en-LV/business/help/integrating-with-external-apps/revolut-business-api/question-using-revolut-business-api/
- Solana Pay / payments: https://solana.com/developers/docs/payments
- Circle native USDC networks: https://www.circle.com/usdc
- Circle Arc mainnet: https://www.circle.com/pressroom/circle-launches-arc-mainnet-an-economic-operating-system-for-the-internet


## 15. Единый продуктовый shell Krypton Desktop Inference Studio

Подробная product spec добавлена в docs/product/KRYPTON_DESKTOP_INFERENCE_STUDIO_RU_2026-12-02.md.

Приложение объединяет desktop shell для VS Code/Antigravity, русский voice-to-task intake, один inference scheduler, worker pool, usage/cost ledger, compute-provider registry, issuer-approved spend-card integration, non-custodial Solana wallet connect, creator video/audio pipeline и Capital Desk. Это единый пользовательский интерфейс, а не единый регулируемый финансовый продукт: банк/issuer, AI provider, wallet и инвестиционный менеджер остаются отдельными внешними сторонами.

Ключевые разделения:
- AMD accelerator endpoint подключается к inference scheduler; Phantom-style wallet — отдельный интерфейс подписи платежей и никогда не управляет GPU.
- Provider compute credits — ограниченная некассовая поддержка; prepaid spend card — расходование заранее доступных средств; кредитная линия требует отдельного underwriting и договора.
- Miniature Inference сохраняет единственного владельца task DAG, scheduler, evaluator и token/cost ledger.
- Studious Pancake сохраняет владельца RepoIntel/Web3 evidence и отдельную invoice-verification границу.
- VS Code/Antigravity не получают глобальный доступ к PC: доступ к выбранному repo/window/path, worktree и локальному loopback service выдаётся task-scoped grant.
- Платёжная подпись, банковский перевод, выпуск карты, GPU provisioning, PR merge и изменение локального checkout всегда отдельны от генерации текста/patch.
- Live voice translation — поток STT → translation → captions/audio; полный перевод/ремикс песен разрешается только для принадлежащих пользователю или соответствующе лицензированных материалов. Для не лицензированных песен — краткое содержание/метаданные, не полный преобразованный текст.
- Capital Desk на V1 — аналитика, runway, гранты, кредиты, cap table, valuation scenarios и data room; не кастодиальный фонд, discretionary portfolio management или автоматическое размещение инвестиций.

### 15.1 Token target: измерение, а не маркетинговая гарантия

30,000,000 output tokens/hour = 8,333.33 generated output tokens/second на весь кластер. PR #19 добавляет отдельный approval-gated MI300X benchmark, но это не означает, что такой throughput измерен или что модель сравнима с Sonnet по качеству.

Отдельно считать:
- exact input, cached input, output и reasoning token counters;
- tool calls и фактическую стоимость;
- raw output tokens/sec и output tokens/hour;
- independently accepted tasks/hour и accepted code changes/hour;
- cost per accepted task, latency, failures, rework и utilisation.

Missing usage counters остаются UNAVAILABLE. «Sonnet-level» требует слепого benchmark качества на одних и тех же coding задачах, тестах и policy; throughput сам по себе ничего не доказывает.

### 15.2 Приложение AMD

Публичная программа AMD AI Startup Program сообщает о базовой аллокации $10,000 AMD Developer Cloud credits для eligible applicants. В application pack включить юридическое лицо, functional website, активный ROCm development, exact repo/commit и hardware path, reproducible benchmark, workload/budget, security and IP policy и конкретные milestones. До официального письма/award нельзя писать, что AMD уже одобрила поддержку или обещала фиксированную цену GPU.

### 15.3 Синхронизация локального Antigravity checkout

GitHub PR и локальная папка IDE — разные состояния. Новый удалённый commit не меняет открытый checkout автоматически. Пользователь должен проверить current branch/status, затем fetch и pull выбранной ветки; нельзя делать pull в main или поверх незакоммиченных изменений без проверки. Точные PowerShell команды приведены в product spec и итоговом handoff.

**Никакая новая runtime permission или external spend authority не выдаётся данным разделом.**


## 16. Multi-session video capture and generative media engine

Implementation contract: docs/media/MULTI_SESSION_VIDEO_CAPTURE_AND_GENERATION_ENGINE_RU_2026-12-02.md (Miniature issue #23).

- OBS Studio + authenticated OBS WebSocket captures the explicitly selected scenes/windows and their audio; Playwright records only browser contexts owned by the agent task; FFmpeg assembles a deterministic timeline.
- ComfyUI provides the generative workflow/API layer; start with Wan 2.2 candidate and evaluate LTX-2.5 only under its separate model-weight Community License.
- Parallel agent work is recorded per task/session with visible capture indicator, individual permission, expiry, pause/stop, manifest and SHA-256. Capture defaults OFF.
- No all-screen hidden recorder, no third-party recording without consent, no residential proxy network, no account/quota bypass, no autonomous publishing.
- Large video models require a verified accelerator endpoint; the current laptop is the local editor/control plane, not presumed to have enough GPU capacity.


### 16.1 AMD ComfyUI / MI300X support

AMD's official ROCm installation page lists MI300X for ComfyUI 0.18.2 on Linux (ROCm 7.1/7.2, Ubuntu 22.04/24.04, Python 3.12). The approved design is a local Antigravity/OBS/FFmpeg desktop client with a separately pinned Linux MI300X ComfyUI worker. This establishes a supported platform candidate, not an independently tested Wan/LTX workflow.

Active campaign accounting remains one physical MI300X and the $100 AMD Developer Cloud credit already recorded in Miniature main. The separate $10,000 AMD AI Startup Program application must not be double-counted as awarded compute.
Source: https://rocm.docs.amd.com/projects/comfyui/en/docs-26.04/install/comfyui-install.html


## 17. Master project and idea registry — Japan-first

The consolidated capability registry is docs/strategy/KRYPTON_MASTER_IDEA_AND_CAPABILITY_REGISTRY_RU_2026-12-03.md (Miniature issue #27). It links the current conversation/PR-derived capability families: AgentOS and one-GPU inference, Hermes/worktrees, RepoIntel, voice/visual PC control, media generation/capture, memory retrieval, automation discovery, open-source competitors, provider billing, cards, stablecoin payments, Web3/flashloan research, industrial AI and capital management.

Japan-first means first commercial market and partner discovery, not automatic HQ relocation. The registry explicitly distinguishes company valuation, equity funding, fund AUM, debt, accepted collateral and flashloan liquidity.

Japan capital and asset-backed finance are documented in Studious Pancake docs/roadmap/JAPAN_FIRST_CAPITAL_COLLATERAL_AND_FINTECH_PLAN_RU_2026-12-03.md (issue #727). Japanese public-shares collateral products found in research are personal facilities with residency/use-of-proceeds restrictions; they are not automatically corporate startup credit. Private shares, gold, AI/IP, receivables and digital assets stay as separate collateral classes.

Residential network privacy uses local-first workers, private overlay and company-controlled fixed egress. No third-party residential proxy pool, IP rotation or hidden traffic relay. Private virtual cards mean issuer-authorized tokenized payment references, merchant/scope limits and no PAN/CVV in model context — not anonymous financial services.


## 18. EU → Japan → USA non-dilutive capital and Agent Arena

- Full programme matrix: docs/funding/EU_JAPAN_US_NON_DILUTIVE_FUNDING_2027_RU_2026-12-03.md.
- LIAA Innovation Voucher updated values: introductory up to €10k at 100%; classic up to €25k at 85%; design up to €5k at 85%; HQE up to €25k at 45%. Current rules, available balance and eligible service providers must be checked before filing.
- EIC Accelerator 2027: grant-only up to €2.5m for qualifying TRL 6–8; choose grant-only to avoid EIC Fund equity. Blended finance/STEP/Scaleup Europe investment legs are excluded from the no-dilution forecast.
- EuroHPC AI Factories: applications for qualifying access calls can provide free compute time (in-kind, not cash).
- Japan NEDO NEP 2027 pre-announcement indicates up to ¥5m/¥30m tracks at planned 100% subsidy, but final call/entity rules are pending. Tokyo Launchpad and Tokyo Strategic Innovation published current cohorts are already past their application windows; watch future rounds.
- US NSF SBIR amounts can be large, but qualifying small business must be 51% owned and controlled by US citizens/permanent residents; this is not available automatically to a Latvia-controlled parent. EDA Build to Scale is for ecosystem entities, not direct for-profit startup cash.
- No programme ceilings are summed. Applications are draft-only and overlapping costs are blocked.

Agent Arena implementation specification is docs/benchmark/AGENT_ARENA_MODEL_IDENTIFICATION_AND_HOURLY_INFERENCE_RU_2026-12-03.md, issue #28. It covers opt-in agent screen sessions, model-blind guess/reveal game, independent coding benchmark, hourly GPU economics and sender-free flashloan replay. This extends issues #23/#24/#25 without adding a second scheduler or ledger.


## 19. Private-share lending and FX treasury risk module

- New analysis: docs/finance/PRIVATE_SHARE_COLLATERAL_AND_FX_TREASURY_RISK_RU_2026-12-03.md.
- New bounded implementation issue: https://github.com/BobIvans/miniature-infrence/issues/30.
- Correct legal/economic model: issued company shares belong to shareholders and are not an asset the company can pledge to itself. Distinguish shareholder loan, holding-company facility, operating-company ABL, guarantee and any separately documented shareholder on-lending.
- Scenario calculator shows that a €2.5m facility at indicative 15–25% LTV needs €10m–€16.67m of accepted pledged-share value; at 25–40% it needs €6.25m–€10m. These are arithmetic scenarios based on specialist commentary, not terms or an availability claim. Rejected collateral = €0.
- ALTUM's innovation-product loan formerly advertised €300k–€5m and capital rebate up to €1.5m but its official page currently says applications are suspended. Do not model this as open.
- FX treasury module compares EUR/JPY/USD all-in cost, hedge cost, currency-matched revenue and yen appreciation stress. BOJ policy reference around 1.25%, ECB deposit facility 2.50%, Fed 3.75–4.00% are central-bank references, not private startup loan offers.
- JPY short/carry trade is a paper-only research scenario; BOJ's 17–18 December 2026 meeting introduces near-term repricing risk. No live broker, FX short, leverage, auto hedge or treasury transfer.


## 20. Unified fees, crypto payment abstraction and voice-triggered spend

- New product architecture: docs/payments/KRYPTON_UNIFIED_FEE_ROUTER_AND_VOICE_SPEND_RU_2026-12-03.md.
- Implementation issue: https://github.com/BobIvans/miniature-infrence/issues/31.
- Miniature owns one canonical usage/cost ledger and provider bill receipts; Studious owns chain IDs, canonical token mints, payment invoice verification and settlement evidence.
- Aggregate model/API tokens, GPU-hours, storage/network, chain gas, swap/bridge, card and FX fees. Unknown or stale pricing is never assumed to be zero.
- Voice command becomes a typed SpendIntent with task/session, agent, provider, maximum total spend, allowlisted asset/chain/recipient, slippage limit, expiry and idempotency key. Voice alone cannot sign or approve transfers.
- Use Kora fee sponsorship/fee-token acceptance on Solana, ERC-4337 Paymaster on compatible EVM accounts, x402 for API micropayments and regulated PSP/card issuer partner for fiat/card.
- Free-to-user fee is a capped, explicitly booked subsidy from vendor credits, approved grants or sponsor budget; all gross cost, sponsor contribution and user-paid amount remain visible.
- No transferable KRYPTON token or stablecoin is issued in V0. No custody, swap, bridge, fiat conversion, card issuance, wallet signing, mainnet send or payment activation.
