# Krypton Agent Factory — $100 Founding Pilot, личная память, coding и creator automation

> Дата проверки источников: 21 декабря 2026 года.
> Статус: PRODUCT SPEC / FUTURE PILOT. Не запущенный продукт и не оферта на оплату.
> Родитель: PR #140 — Aggregated Execution Blueprint.
> Связанные направления: PR #127–#139, Miniature Inference, RepoIntel, Universal Context Vault, Studious Pancake.
> Безопасность: только allowlisted data ingestion, BYO provider accounts, no secret capture, no live trading, no unapproved publishing or spend.

---

## 1. Product thesis

**Krypton Agent Factory** — русскоязычный personal AI command center, который связывает личную базу знаний, локальный компьютер, голос, coding agents, создание медиа и контролируемые бизнес-автоматизации.

Пользователь говорит или пишет одну задачу:
- найди мой старый разговор, идею или код;
- исследуй технологию и подготовь source-linked summary;
- создай план и реализуй задачу в отдельной ветке;
- запусти тесты и подготовь PR;
- преврати подкаст в главу/клипы/субтитры;
- подготовь оригинальный трек или разрешённый remix;
- создай TikTok/X/YouTube drafts;
- подготовь SaaS/Web3 UI и безопасный testnet/fork сценарий.

Krypton сохраняет provenance, планирует задачи, выбирает подходящий runtime/model, изолирует выполнение, проверяет результат и возвращает один понятный результат в личный dashboard/на телефон.

**Это не обещание «автономного AGI» и не продажа бесплатного GPU.** Ценность — сохранённый контекст + управляемая работа агентов + проверяемые артефакты + контроль человека.

## 2. Предлагаемая коммерческая упаковка

### $100 Founding Pilot — proposed price, not yet for checkout

Позиционирование: ограниченная ранняя лицензия для одного power user / indie developer, который хочет развернуть личный AI-agent cockpit и связать собственные провайдерские аккаунты.

Предлагаемая единоразовая цена: **$100 за founding pilot seat**. Это ценовая гипотеза, которую надо проверить на интервью и себестоимости; не объявлять продажу открытой, пока MVP не прошёл acceptance и не готовы Terms, Privacy Notice, refund handling и поддержка.

### Что покупатель получает после выхода MVP

- Русскоязычный web/PWA dashboard для личных задач.
- Один локальный Desktop Companion с allowlisted file watcher и ограниченным набором PC-команд.
- Личный Knowledge Vault с импортом выбранных документов, кода, экспортов разговоров и медиа-транскриптов.
- Поиск по истории и материалам с указанием источника.
- Task inbox, статусы, approvals, audit trail и STOP.
- Один поддерживаемый coding-agent path (первый — официальный Codex CLI через supported ChatGPT sign-in или BYO API/provider path после проверки аккаунта).
- Один альтернативный adapter через OpenCode/Cloudroom после проверки совместимости и прав аккаунта.
- Экспорт проверенного diff и один агрегированный Draft PR в GitHub.
- Creator workflow для подкаста: запись локально, транскрипция, markers, outline и clip drafts.
- Документация, примеры workflow и ограниченный ранний feedback channel.

### Что не входит в $100

- Unlimited/infinite tokens, unlimited agents or guaranteed free inference.
- Любые API tokens, paid model usage, Google/Gemini/DeepSeek/OpenAI credits, ChatGPT subscriptions or OpenCode Go subscription.
- AMD MI300X/GPU-hours, Cloudroom cloud credits beyond separately available provider grant, storage, bandwidth or video rendering at scale.
- X Ads/TikTok/media ad spend.
- Licensed music catalog, royalty payments, distributor fees or rights to third-party songs.
- Financial returns, flashloan profit, trading signals, wallet custody or managed liquidity.
- Unlimited human support, bespoke integrations or guaranteed delivery dates.
- Lifetime hosted inference or lifetime cloud infrastructure.

При покупке пользователь подключает собственные доступные аккаунты/ключи и оплачивает внешние расходы напрямую соответствующим провайдерам. Секреты хранятся через secret manager/OS credential store, не в GitHub и не в prompt.

### Почему эта упаковка реалистична

$100 продаёт software access / setup package, а не аппаратные ресурсы. Compute is metered separately. Локальные операции могут быть бесплатными в плане инфраструктуры, но используют CPU/RAM/storage и электричество; модельные запросы всё равно подчиняются лимитам/ценам провайдера.

До подтверждения готовности продукт продаётся как **waitlist / design-partner invitation**, не как доступный рабочий SaaS.

---

## 3. Provider and runtime truth table

| Provider / runtime | Реальная роль | Что не обещать |
|---|---|---|
| Codex CLI | Основной supervised coding path, привязанный к поддерживаемому sign-in или отдельному API billing | Не превращать ChatGPT Go allowance в общий API-пул для клиентов; usage limits vary |
| OpenCode | Локальный coding harness с provider login/OAuth/API key | Не обещать, что любой OpenAI/Go login совместим: проверять актуальные documented auth method для конкретной версии/плана |
| Cloudroom | Оркестрация cloud/local threads, изолированные cloud machines и runtime | Cloud Credits оплачивают cloud machines/GPU/некоторые функции, не являются универсальными LLM tokens |
| Google AI Studio / Gemini | Research/planning/multimodal adapter через официальный Gemini API / Interactions API | Не собирать скрытое содержимое UI и не считать quotas unlimited |
| DeepSeek API | Cost-aware coding/research route через официальный API | Платный token usage; alias may move to another checkpoint; pin/record model version at execution |
| vLLM + AMD ROCm | Self-hosted large-model inference | Не запускать до hardware manifest и benchmark; не обещать производительность только по upstream recipe |
| Local CPU/small models | Routing, parsing, classification, local utilities | Не приписывать качество больших моделей без evaluations |

### Current provider facts checked 2026-12-21

- OpenAI documentation states Codex is available through supported Codex clients (including CLI) across ChatGPT plans including Go, but usage limits vary by plan; the user checks Settings → Usage and \`/status\`. API key use is billed separately. https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan
- OpenCode provider docs describe ChatGPT Plus/Pro sign-in and legacy Codex methods; support must be verified for the exact account, plan and installed version. Do not equate OpenCode's auth matrix with direct Codex CLI sign-in. https://opencode.ai/docs/providers/ and https://opencode.ai/docs/cli/providers/
- Cloudroom current Free tier advertises 1,000 one-time Cloud Credits and 5 concurrent cloud agents; Pro/Super/Ultra are paid. Credits pay for cloud computers and selected optional features; own Codex/Claude subscriptions remain separate and local threads are free subject to provider usage. https://www.cloudroom.dev/pricing and https://www.cloudroom.dev/docs/cloud-credits
- Gemini Interactions API supports stateful multi-turn via \`previous_interaction_id\`; use official API/SDK rather than fragile AI Studio UI scraping. https://aistudio.google.com/docs/get-started
- DeepSeek pricing documentation currently reports the served model version behind \`deepseek-flash\` and per-token prices; this is a mutable alias. The source page observed during this review labels the served version V4.1-Flash-1017, while earlier project handoff referred to 1214. Do not pin a moving alias as a checkpoint: record the actual model/version reported at each run and use a pinned checkpoint for self-hosting. https://api-docs.deepseek.com/quick_start/pricing/
- Current vLLM recipe marks MI300X TP4 with Engram pinned-host offload and MI300X-specific ROCm/gfx942 settings; this is upstream recipe evidence, not Krypton's own accepted benchmark. https://github.com/vllm-project/vllm/blob/main/recipes/models/deepseek-ai/DeepSeek-V4.1-Flash.yaml

---

## 4. Core user experience

### 4.1 Russian voice-first command center

Entry points:
- Android Chrome/PWA.
- Windows PC Desktop Companion.
- Optional browser extension/side panel.
- Keyboard and text chat.
- Headphones with separately controlled assistant TTS.

Example:
«Найди все наши прошлые решения по DeepSeek и собери краткое резюме с ссылками. Потом создай задачу в репозитории и подготовь тестируемый PR».

Workflow:
1. Speech-to-text creates editable transcript draft.
2. User confirms Send (or uses explicitly configured safe command).
3. Intent parser identifies project, objective, allowed sources and action risk.
4. Context Compiler retrieves source-linked materials from Vault/RepoIntel.
5. Miniature Inference builds bounded GoalContract/Task DAG.
6. Model/harness router selects eligible execution path.
7. Workers run in isolated worktrees with scoped tools.
8. Evaluator checks tests, policy and artifact evidence.
9. Integrator prepares one aggregate Draft PR.
10. User reviews and approves.

Voice states:
```text
IDLE → RECORDING → TRANSCRIBING → READY_TO_SEND
     → PROCESSING → RESULT_READY → PLAYBACK
```

During recording:
- Assistant TTS is muted or ducked.
- Music, system, microphone and assistant audio use separate buses.
- Transcript is not sent automatically from a long pause.
- Always visible mic mute and emergency STOP.
- Realtime performance monitoring remains local; no cloud round trip in the live audio monitoring chain.

### 4.2 Personal knowledge search and memory

Import only user-selected sources:
- ChatGPT data export supplied by owner.
- Google AI Studio/Gemini interactions through official API or explicit user-selected capture.
- Local PC folders and project repositories on an allowlist.
- Documents, source code, notes, PDFs, audio/video files, exported playlists and licensed media metadata.
- Selected browser page/selection with source URL, timestamp and consent.

Keep separate layers:
1. **Raw source archive** — immutable original files/exports.
2. **Normalized records** — messages, pages, transcripts, code symbols, entities and metadata.
3. **Knowledge graph** — AIM → TOPIC → IDEA → FUNCTION → TASK → RUN → EVENT → ARTIFACT → TEST → EVALUATION → DECISION.
4. **Procedural recipes** — versioned repeatable workflows with inputs, outputs, tests and provenance.
5. **Working context** — compact task-specific retrieval, not full history sent to every agent.

Each derived summary stores source IDs, ranges, timestamps, hashes, extraction method and confidence. Preserve discarded/replaced ideas with status and reason; never silently erase prior architecture decisions.

### 4.3 PC Data Harvester

- Explicit folder allowlist; no silent whole-disk crawling.
- Incremental file watcher and import queue.
- SHA-256 deduplication and immutable original.
- Type/size/MIME validation and safe parsers.
- OCR only when needed; prefer native text extraction and parsers.
- Audio transcription as a derived artifact.
- Source/rights metadata for media.
- Secret scanning/redaction before indexing or external provider routing.
- Classification: PUBLIC / INTERNAL / PRIVATE / CONFIDENTIAL / REGULATED / SECRET.
- Encryption at rest, backups, retention, restore test and delete controls.
- No browser cookies, session DB, password stores, SSH/API secrets, wallet seed/private keys or auth tokens.
- Never put private chat exports, personal medical history, private messages, closed-channel media or credentials in public repo PRs.

Telegram/media rule: import only owner-provided exports or files the user is authorized to process and where the relevant copyright/privacy rights permit. Do not scrape private channels, bypass access controls/DRM or create a pirate movie library.

Health/medicine and Netherlands smart-shop research rule: public historical, legal and safety research may be indexed as research notes. Do not automate controlled-drug procurement, unlicensed medicine sales, diagnosis/prescription or unsafe health advice. Any health data remains in a separate private, consent-based data zone and is not public marketing content.

---

## 5. Agent capabilities and tool routing

### 5.1 Logical roles

- Supervisor/Planner — decomposes goals and checks dependencies.
- Research Agent — web/library/RepoIntel search with citations and provenance.
- Context Agent — retrieves, deduplicates and compiles evidence.
- Coding Agent — edits only its own isolated worktree.
- Test Agent — adds/runs tests and captures deterministic receipts.
- Security Agent — secrets, dependency, permission and threat-model checks.
- Evaluator — independent quality and acceptance review.
- Creator Agent — audio/video script/edit plans and metadata.
- Rights/Policy Agent — verifies source licenses, platform rules and permitted usage.
- Publisher Agent — drafts/schedules only with authorized platform access and human approval.
- Financial/Web3 Research Agent — read-only sources, contract review and sandbox/fork simulation.
- Integrator — one serialized writer for accepted changes.

Logical roles do not require a separate model per role. One worker may cover several roles in a small wave; author and evaluator remain separate for material changes.

### 5.2 Tool capabilities

- Search web and selected local/library sources.
- Read source-linked documents and code.
- Create task graphs and isolated branches.
- Run allowlisted tests/builds in bounded sandboxes.
- Create code diffs and aggregate Draft PRs.
- Record PC/OBS/DAW workflows with explicit consent.
- Generate original/authorized music and media drafts.
- Build TikTok/X/YouTube publishing payloads through approved APIs.
- Prepare X Ads drafts and measurement plans.
- Build Web3 interfaces, contract tests and fork simulations.

No arbitrary shell from public page text. No code from an untrusted source is executed without sandbox, review and permission checks.

---

## 6. Creator, music, remixes and social publishing

### First Creator workflow

Podcast/music recording → local DAW/OBS → transcript/audio markers → source-linked idea extraction → script/outline → clip drafts → captions/localization → QA → human approval → platform adapter → analytics.

### Music catalogue separation

- LICENSED_REAL_MUSIC — licensed masters/compositions and territory/use grants.
- ORIGINAL_AI_ASSISTED_MUSIC — original human/AI-assisted material with contributor/provenance record.
- AUTHORIZED_REMIXES — remixes only where derivative/master/voice/synchronization/distribution rights are recorded.

Music Taste Graph uses opt-in user playlists, explicit likes/dislikes, artist/genre/tempo/mood metadata and platform-authorized exports/APIs. Do not scrape YouTube Music/Spotify hidden algorithms, bypass DRM, or convert streaming tracks to remix stems without rights.

TikTok Content Posting API requires registered app, product activation, publish/upload scope and user authorization; direct posts are private until the app passes audit. https://developers.tiktok.com/docs/en/content-posting-api-overview

X Ads API requires developer account/app, credentials and a separate Ads API access application. The app should prepare campaign drafts and previews; paid activation/spend requires explicit human approval and caps. https://docs.x.com/x-ads-api/getting-started/step-by-step-guide

X feed functions may use permitted public search/timeline APIs and available video fields, not private or hidden personalized ranking data. No fake engagement, mass spam or evasion of platform limits.

---

## 7. Studious Pancake / Web3 / flashloan module

Studious Pancake remains the canonical separate Web3 repo. Krypton provides discovery, coordination, secure UI generation, test runners, reporting and operator approvals; it does not silently become owner of live financial execution.

Stages:
1. Read-only market, protocol, contract and liquidity research.
2. Local fork/testnet environment with pinned blocks, chain IDs and RPC provider.
3. Flashloan strategy simulator with explicit fees, slippage, gas, MEV assumptions, liquidity constraints and failure states.
4. Unit/invariant/fuzz tests and independent review.
5. Paper/shadow runs with no signing key and no client funds.
6. Human-operated testnet execution with test tokens, if separately approved.
7. Live mainnet or third-party funds only after separate legal/security review, owner-signed risk limits, external audit, monitoring, emergency pause and explicit per-transaction confirmation.

No guaranteed earnings/profit. No agent-owned wallet seed/private key. No autonomous live swaps, borrowing, repayment, liquidity management or custody. A flashloan candidate must prove atomic repayment and positive net outcome after every cost and failure mode; simulation is not evidence of future profit.

### Security
- Non-custodial default.
- Wallet connect is read-only until explicit signing.
- Transaction preview with decoded call, chain, recipient, assets, max amounts and effects.
- Separate simulation and execution adapters.
- Allowlisted contracts, spend/borrow bounds, timeouts and pause.
- Threat modeling, static analysis, fuzzing, fork tests, audit and reproducible receipts.
- Studious Pancake credentials remain outside Krypton agents and public repository.

---

## 8. VPN, privacy and secure remote PC

- Personal WireGuard/Tailscale network to access own PC and AMD host.
- Device-level identities, MFA, revocation and key rotation.
- Public product API is separate from private admin API.
- No public OBS WebSocket or shell/admin ports.
- End-to-end encryption for personal messages/artifacts where feasible; separate encryption keys and access grants.
- No proxy rotation, account cycling, CAPTCHA/rate-limit evasion or location spoofing to bypass service terms.
- Log security events without storing unnecessary sensitive payloads.

---

## 9. $100 X launch messaging — truthful draft

### Positioning

**Krypton Agent Factory — your private AI workspace for memory, coding and creation.**

Turn your own knowledge, voice notes and PC projects into organized research, tested code changes, podcast assets and creator drafts — with AI agents you control.

### Proposed post copy (only after the MVP is genuinely available)

Krypton Agent Factory brings your AI work into one private workspace.

- Search your saved knowledge and project files.
- Talk to your PC and turn voice notes into tasks.
- Delegate coding to supported local/CLI agents.
- Review tests and one clean GitHub PR.
- Turn recordings into podcast notes and creator drafts.

Founding Pilot: $100 one-time for the stated early-access software scope. Bring your own model/provider accounts. AI usage, GPU/cloud, storage and ad spend are not included. No unlimited-token or profit claims.

### Do not publish these claims

- "Free unlimited AI inference" — false; subscriptions and quotas have limits, and API/GPU costs are separate.
- "Four MI300X running now" — not true until hardware is provisioned and benchmarked.
- "1214 checkpoint is always the current DeepSeek alias" — aliases can change; pin runtime checkpoint.
- "Automatic guaranteed flashloan income" — unsupported and misleading.
- "Unlimited agents / no limits / infinite memory" — memory is storage/search capacity with policy and resource limits.
- "Full TikTok/X auto-publishing already active" — platform API access/audits are required.
- "Spotify/YouTube recommendation algorithm copied" — not supported; build independent opt-in recommendation signals.

### Legal/commercial readiness before taking payment

- Define seller entity, tax/VAT and invoice flow.
- Terms, Privacy Notice, refund/cancellation and support policy.
- Data processing, data retention and subprocessors.
- Security posture and incident contact.
- Exact feature list, supported OS, resource requirements and model provider responsibility.
- Clear distinction between one-time license/setup and recurring hosting/usage.
- Do not use preorders as a substitute for working software and transparent delivery terms.

---

## 10. MVP gates and product acceptance

### Gate A — Private knowledge and basic task flow
- User can import one chosen export/folder.
- Source text and file hashes remain intact.
- Search results show exact source and date.
- Secret scan excludes credentials.
- Voice transcript is editable and never silently submitted.
- Task has Goal, constraints, source links, budget and acceptance criteria.

### Gate B — Coding workflow
- A supported CLI runtime authenticates by user interaction.
- No subscription credential extraction or credential sharing.
- Isolated worktree; file allowlist; bounded shell/network access.
- Tests and diff receipt captured.
- Independent evaluator.
- One aggregate Draft PR; no automatic merge.

### Gate C — PC/voice/podcast
- Desktop Companion shows active recording.
- OBS/DAW actions are allowlisted.
- Dry/wet audio, transcript and project assets are saved.
- Headphone monitoring remains local/low latency.
- Assistant does not interrupt recording.

### Gate D — Creator/social
- Rights record exists for every source audio/video.
- Remix/export preserves attribution/provenance.
- TikTok/X API app access is verified.
- Publishing starts in draft mode.
- Ads have a human-approved spend cap.

### Gate E — Web3 sandbox
- One Studious Pancake flashloan strategy can be reproduced on a local fork/testnet.
- Costs, revert cases, slippage and repayment are tested.
- No mainnet keys or customer assets are exposed.
- Independent security review signs off simulation.
- No financial-return claim.

### Gate F — $100 pilot readiness
- A non-technical user can complete the main workflow.
- Onboarding and uninstall/export/deletion are documented.
- Measured support burden and unit cost fit the proposed price.
- Privacy/security and commercial docs reviewed.
- Feature state and excluded costs clearly disclosed.
- At least a small pilot cohort validates willingness to pay.

---

## 11. Roadmap and future PR aggregation

Use PR #140's aggregation protocol:
- Each new task has task_id, aggregation_id, parent Goal, allowed paths and receipt.
- Small tasks do not each create a PR.
- Task branches may be isolated and parallel; shared interfaces have one owner.
- One integration branch per coherent wave.
- Independent evaluator validates the result.
- One aggregated Draft PR per completed wave.
- Separate PR only for independent security/API/release boundaries.
- Human owner approves merge.

Proposed waves:
- W0 — product spec, architecture decisions, legal/privacy requirements.
- W1 — Task ledger/event/policy/leases/ChangeIntent/evaluator offline tests.
- W2 — Local Harvester + Vault + RepoIntel integration.
- W3 — Model capability registry, Codex CLI/OpenCode/Cloudroom/Gemini/DeepSeek adapter compatibility tests, offline routing replay.
- W4 — voice/PC/OBS/DAW and transcript-to-task.
- W5 — signed hardware manifest and bounded 4× MI300X TP4 benchmark.
- W6 — Creator Remix Studio and Music Taste Graph.
- W7 — TikTok/X/X Ads connectors and own websites.
- W8 — SaaS product factory.
- W9 — Studious Pancake read-only research and fork/testnet automation.
- W10 — commerce and regulated vertical research as separate modules.

Every wave remains PROPOSED until owner approval and a versioned execution manifest.

---

## 12. Current freeze and non-negotiable gates

Current repository state from PR #127:
- lifecycle FROZEN;
- dispatch_enabled false;
- max active workers 0;
- max active inference requests 0;
- max cloud spend $0;
- paid API disabled;
- GPU launch disabled;
- exact four-card topology/host/provider/model/runtime remain to be approved.

This PR does not change the active execution profile and does not authorize:
- paid APIs or use of subscription accounts as a third-party shared pool;
- GPU provisioning, model download or cloud runtime;
- workers, shell commands or deployments;
- reading all files indiscriminately or scraping browser/Telegram sessions;
- private-channel media extraction or unauthorized copyrighted film downloads;
- live flashloan/mainnet trades or wallet signing;
- paid ad spend or public post publication.

Before real runs, owner must approve a new versioned manifest specifying hardware, model, runtime, exact access methods, data classes, provider allowlist, worker concurrency, inference limits, cost caps, duration, stop conditions and teardown. No merge itself turns on execution.

---

## 13. Source references checked 2026-12-21

- OpenAI — Using Codex with your ChatGPT plan: https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan
- OpenCode — Providers: https://opencode.ai/docs/providers/
- OpenCode — CLI providers: https://opencode.ai/docs/cli/providers/
- Cloudroom — Pricing: https://www.cloudroom.dev/pricing
- Cloudroom — Cloud Credits: https://www.cloudroom.dev/docs/cloud-credits
- Google AI Studio — Interactions API multi-turn: https://aistudio.google.com/docs/get-started
- DeepSeek — Pricing/model alias: https://api-docs.deepseek.com/quick_start/pricing/
- vLLM — DeepSeek V4.1 Flash recipe: https://github.com/vllm-project/vllm/blob/main/recipes/models/deepseek-ai/DeepSeek-V4.1-Flash.yaml
- TikTok — Content Posting API: https://developers.tiktok.com/docs/en/content-posting-api-overview
- X — Ads API access: https://docs.x.com/x-ads-api/getting-started/step-by-step-guide

---

## 14. Product promise

**Krypton does not promise infinite free tokens or risk-free automated income. It promises a controlled workflow for turning personal knowledge and ideas into researched, tested and reviewable outputs.**

One command → retrieve context → plan → delegate → execute in isolation → evaluate → aggregate → approve → publish or deploy → measure → improve.
