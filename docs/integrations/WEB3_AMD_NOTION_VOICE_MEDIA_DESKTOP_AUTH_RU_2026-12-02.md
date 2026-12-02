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
