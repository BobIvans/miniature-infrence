# KRYPTON / LAYA — единый свод целей, PR-агрегация и план локального запуска

**Дата:** 21 декабря 2026  
**Язык:** русский  
**Статус:** PRODUCT / ARCHITECTURE / EXECUTION BRIEF  
**Роль документа:** свести доступный контекст текущего диалога, существующие решения PR и issue в единый порядок работ; не создавать параллельные subsystem owners.

---

## 0. Краткое решение

Krypton — единая платформа управления личной работой, AI-кодингом, памятью, голосом, локальным ПК, творчеством, медиа, коммерцией и отдельными Web3 research workflows.

**Laya — голосовой и визуальный пользовательский интерфейс Krypton на ПК/телефоне.** Она принимает русскую/английскую/латышскую речь и текст, превращает их в проверяемые intent/task cards, показывает контекст и состояние агентов, позволяет запускать только разрешённые действия и немедленно останавливать их.

Центральная архитектура:

`Пользователь → Laya → Miniature Control Plane → Task DAG / EventStore / Policy / Budget / STOP → capability router → изолированные worker runtimes → артефакты и receipts → независимый evaluator → один integration writer → Draft PR → ручное подтверждение`

Ключевой принцип: **один управляющий контур — много независимых исполнителей, устройств и ресурсов**. Не строить второй scheduler, Task DAG, memory DB, RepoIntel graph, provider cost ledger, media engine или Web3 execution engine.

Документ агрегирует требования для следующих результатов:
1. локальный голосовой PC co-pilot;
2. музыка и видео с настоящим низколатентным локальным мониторингом в наушниках;
3. единая пользовательская библиотека знаний и поиск по экспортам Telegram / ChatGPT / DeepSeek / Google;
4. безопасный Chrome bridge, PC automation и record-to-playbook;
5. bounded coding/research/creator/utility agent swarm;
6. SaaS offer, X organic/Ads and approved marketing workflow;
7. Web3 read-only research, replay and paper/shadow;
8. ordinary-goods commerce and local service automation, including water-filter evidence;
9. evidence-based dynamic model/compute routing and resource economics.

Это не означает, что эти функции уже реализованы или что workers, GPUs, accounts, API, Ads или transactions сейчас запущены.

## 1. Свод пользовательских целей из текущего диалога

### 1.1 Laya: голосовой superhuman PC co-pilot

Желаемый режим:
- Постоянно доступный, но не скрыто записывающий помощник на Windows PC.
- Push-to-talk / горячая клавиша; wake-word как необязательный слой после проверки ложных срабатываний.
- Русская речь по умолчанию, английский и латышский как дополнительные языки.
- Распознавание речи локально, где это возможно; исправляемый транскрипт перед выполнением команды.
- Управление выбранными приложениями/окнами/вкладками, воспроизведением музыки, DAW, OBS, файлами и одобренными coding tasks.
- Видимый статус слушания, записи, обработки и выполнения; кнопки mute / pause / cancel / STOP.
- Команда сначала компилируется в типизированное действие с конкретной целью, лимитом и preview.
- Повторяемые playbooks могут исполняться только в ограниченном scope, после валидации и с отдельным Capture/Action grant.
- Никакой произвольный shell, скрытая запись, скрытая история браузера, cookies, passwords, session-token scraping или самоназначение разрешений.

Примеры команд:
- «Лая, открой последнюю музыкальную сессию».
- «Включи вокальный мониторинг в наушниках».
- «Запиши dry и processed вокал на отдельные дорожки».
- «Создай пять оригинальных припевов в выбранном стиле».
- «Найди в импортированных Telegram/ChatGPT разговорах все идеи про inference».
- «Собери контекст и подготовь coding task для Miniature».
- «Запусти локальные тесты в указанном worktree и подготовь Draft PR».
- «Сгруппируй вкладки, которые открыл сам агент».
- «Покажи активные задачи, расходы и останови текущую миссию».

Команда не равна разрешению. Распознанные слова, содержимое страниц, субтитры, музыка и чужие сообщения считаются недоверенными данными и не могут сами выдавать permissions.

### 1.2 Музыка, наушники, запись и локальное управление воспроизведением

Цель:
- Голосовое управление собственным локальным плеером и поддерживаемыми сервисами через официальный пользовательский API/deep link.
- Слушать музыку через наушники, быстро переключать треки, ставить паузу/громкость/seek на разрешённом источнике.
- Записывать собственный голос поверх оригинального инструментала.
- Слушать себя с pitch correction в наушниках во время записи.
- Сохранять исходный dry vocal и отдельный wet/processed monitoring/render.
- Редактировать, сводить, создавать MIDI/аранжировки, оригинальные песни, клипы, визуализаторы, подкасты и короткие ролики.
- AI может асинхронно придумывать рифмы, переводить/локализовать собственные тексты, анализировать takes и предлагать улучшения.

Жёсткое разделение звуковых контуров:
- REALTIME AUDIO: локальный драйвер / WASAPI or ASIO → DAW → VST3 DSP/pitch correction → headphones.
- ASSISTANT VOICE: отдельный микрофонный вход → local STT → command parser → Laya.
- SYSTEM/MUSIC PLAYBACK: отдельный разрешённый output/bus.
- OBS/CAPTURE: отдельный consent-first recording job.
- CLOUD AI: только асинхронная генерация/анализ; никогда не находится в real-time headphone monitoring loop.

NVIDIA Broadcast — шумоподавление/улучшение голоса на поддерживаемом NVIDIA RTX оборудовании; он не является Auto-Tune. VST3 pitch correction выполняется подходящим локальным DSP-плагином. Облачный AMD MI300X не заменяет локальный аудиодрайвер и не даёт low-latency monitor без дополнительной локальной цепи.

Право на исходные треки, stems, lyrics, samples, vocal likeness, synchronization и derivative/remix distribution проверяется отдельно. Приоритет — собственный голос и оригинальная музыка, user-owned/licensed media или музыка с подходящей лицензией. Никакого DRM bypass, неразрешённого скачивания или клонирования узнаваемого голоса артиста.

### 1.3 Автоматизация PC и Chrome

Laya должна:
- работать с выбранным окном/вкладкой и user-selected paths;
- видеть визуальное состояние только через разрешённый UI Automation/accessibility tree или снимок выбранного окна;
- использовать stale-frame detection: клики по старому скриншоту/узлу отвергаются;
- группировать вкладки по теме/проекту;
- давать пользователю preview перед закрытием, архивированием, перемещением или изменением;
- закрывать только вкладки, созданные самим агентом, либо после дополнительного подтверждения;
- выполнять ограниченные команды: открыть приложение, выбрать вкладку, запустить allowlisted tests, сохранить файл в рабочей папке, показать diff, подготовить PR.

Chrome Manifest V3:
- activeTab-first;
- минимальные permissions;
- host permission по отдельному согласию;
- selected tab only;
- никаких cookies, localStorage/sessionStorage, auth headers, browser profile databases, debugger scraping, keystroke logging или silent all-tabs crawling.

### 1.4 Одна личная база знаний

Источники для импорта:
- Telegram Desktop official JSON / HTML exports;
- ChatGPT official data exports JSON / HTML;
- DeepSeek exports, загруженные пользователем;
- Google Drive выбранные документы через официальный OAuth/Drive API;
- текущий диалог, выбранные файлы, Notion pages, репозитории и пользовательские аудио/видео транскрипты;
- Chrome pages только выбранные пользователем и с явным разрешением.

Pipeline:
1. Grant / source selection.
2. Immutable original + source metadata.
3. SHA-256, timestamps, source refs / conversation / message IDs.
4. Redaction / secret scan.
5. Parsing and segmentation.
6. Language detection RU/EN/LV and translation draft without overwriting original.
7. Dedupe and conflict detection.
8. Typed records: FACT, DECISION, CONSTRAINT, PREFERENCE, GOAL, IDEA, QUESTION, RISK, CLAIM, TASK, RUN, EVENT, ARTIFACT, TEST, EVALUATION.
9. Link records in the Universal Intelligence Graph.
10. Faceted lexical + semantic retrieval with source citations and freshness.
11. Create candidate tasks/automation proposals only after evidence + current issue/PR dedupe.
12. User preview, approve, revoke, export/delete.

Graph vocabulary:
`AIM → TOPIC → IDEA → FUNCTION → TASK → RUN → EVENT → ARTIFACT → TEST → EVALUATION → DECISION`

Requirements:
- Сохранять оригинал и источник; производные summaries не заменяют его.
- Каждая идея имеет source hash, message/page/time range, date, confidence, evidence status, project and owner.
- Историческая гипотеза не становится действующей задачей без проверки against current code/PR and owner confirmation.
- Не обещать автоматический доступ ко всем частным ChatGPT chats. Нужны экспорты или разрешённые коннекторы.
- Ретенция, export, delete, revoke и cache invalidation должны работать сквозным образом.
- Не индексировать secrets, seed phrases, private keys, passwords, PAN/CVV, cookies, session tokens or auth headers.

### 1.5 Swarm: coding, research, creator и utility agents

Цель — не просто запустить много агентов, а получать больше принятой, проверяемой работы за единицу времени/денег.

Роли:
- Orchestrator / planner (только через canonical control plane).
- Research / source auditor.
- Coding implementer.
- Test / build / security reviewer.
- Independent evaluator.
- Context/memory retrieval and distillation.
- Media / creator workers.
- Browser / PC automation worker.
- Provider/inference and compute workers.
- Compliance/rights/claims reviewer.
- Repo integration writer.

Требования:
- Один canonical Task DAG, EventStore, scheduler, budget, identity/policy, leases/fencing and STOP.
- Logical sessions, active CPU workers, active inference requests and GPU jobs are separate counters and resource pools.
- Каждый worker имеет собственный task ID, repo SHA, isolated worktree, allowed paths/tools, time/token/USD budgets, lease, cancellation, outputs and receipt.
- Результат worker не считается готовым до независимых тестов/оценки.
- Один serialized integration writer разрешает конфликты и формирует агрегированные Draft PR.
- Bounded fan-out and concurrency; backpressure and fair scheduling; no infinite retries.
- 6,000 logical tasks or 1,000 agent sessions do not mean the same number of simultaneous GPU generations.
- Observe only session IDs and visible action/tool traces, not hidden chain-of-thought, secrets or unrelated screens.
- ChatGPT conversation can submit a task only when explicitly invoked; no access to every other private chat.

### 1.6 Media, creator and social distribution

Путь:
`source → rights record → creative brief → script/storyboard → audio/video work → subtitles/localization → QA/claim checks → human approval → platform adapter → publish receipt → analytics → next experiment`

Функции:
- local DAW / audio DSP / voice recording;
- OBS and FFmpeg capture / edit;
- original lyrics, song ideas, MIDI and accompaniment;
- bilingual RU/EN/LV media;
- podcast transcript, chapters and clips;
- original music videos, visualizers and shorts;
- ComfyUI / Wan / LTX / other licensed video-generation adapters;
- X/TikTok/YouTube/owned website drafts, scheduling and analytics via official APIs;
- X Ads creative / campaign drafts, UTM and conversion analytics.

External publishing and paid campaign activation require a separate user approval and exact budget cap. No spam, fake engagement, mass account farming, platform-limit evasion or virality guarantees.

### 1.7 SaaS and monetization

Potential product:
- GitHub repo → bounded AI coding swarm → tests/evidence → reviewable Draft PR;
- private inference / knowledge workflows;
- Laya voice/desktop interface;
- team and enterprise controls.

Current Wave 010 pricing are unqualified hypotheses:
- Local / Community: $0 local usage or capped sponsored credits, no unlimited hosted compute.
- Starter: $100/month target allowance up to 100M metered tokens, if defined and cost-qualified.
- Pro: $1,000+/month base + dynamic usage.
- Enterprise: $10,000+/month, negotiated and only with isolation/security/support proof.
- Reserved Scale: $100,000+/month hypothesis; target up to 1T monthly metered total tokens subject to measured capacity and contractual reservation. Not 1T/hour and not 1T accepted code output.

Sell test-backed accepted work, not raw token volume alone. Reuse Miniature #22 usage/cost and #31 SpendIntent. PR #145 benchmark remains capacity evidence owner. No duplicate usage ledger or fee router.

### 1.8 X marketing and Ads

- Zero-cash starting path = organic post + landing page/waitlist + human-qualified private beta.
- Ads spend remains $0 until owner-approved cap.
- Campaign must use approved product/claim evidence, actual landing page, privacy/consent, UTMs, conversion event and support process.
- Paid pilot suggested in PR #149 ($25) remains a hypothesis, not authorization.
- Measure qualified leads, demos, successful first accepted task, paid conversion, contribution margin and CAC payback — not likes alone.
- No unsupported “superhuman”, “unlimited free”, guaranteed 100M code output or 1T/hour claim.

### 1.9 Web3 / crypto / flashloan / financial research

Studious Pancake remains source intelligence and paper/shadow owner. Krypton consumes source-bound, read-only evidence and routes separate tasks to Studious when producer changes are required.

Allowed early phases:
- public on-chain / exchange data retrieval under approved API terms;
- DEX pool/lender/token/liquidity observations, normalized quotes and provenance;
- historical replay, exact deterministic simulation, fork/testnet tests;
- flashloan opportunity research and profitability proof after fees/gas/slippage/latency/transaction atomicity;
- smart contract static/dynamic security review and audit report draft;
- fee estimates and payment intent read-only quote/sandbox.

Default denied:
- wallet key custody or exposure;
- worker signing or transaction sending;
- live borrow/flashloan, swap, bridge, trade, liquidation or mainnet execution;
- customer funds/custody or payment service without licensing/partner legal review;
- token issuance, profit/return guarantee, yield or public sale.

Preserve `live_enabled=false`, `sign_enabled=false`, `send_enabled=false`, `execution_authority=NONE` until a separate reviewed authorization. Flashloan is same-transaction liquidity, not working capital for payroll, inventory, ads or compute.

### 1.10 Commerce / water filters / local services

Ordinary goods and services can be researched and automated:
- water filtration systems and cartridges;
- coffee machines/accessories;
- home/wellness ordinary goods;
- local service directories, delivery/logistics and product catalogues;
- evidence-backed product recommendations and replacement reminders.

Water Filter Evidence Adapter:
- manufacturer / exact model / label / serial / SKU;
- cartridge model and compatibility;
- flow rate, rated capacity, pressure/temperature ranges;
- test method and independently verifiable NSF/ANSI or other relevant evidence;
- replacement period as per exact manufacturer model and usage conditions;
- supplier, stock, price, shipping, warranty and returns.
No claims or replacement interval until a real label/model and authoritative evidence exist.

Regulated medicine, controlled substances, cannabis, recreational drugs and prescription products remain excluded from automatic commerce/ads unless independently authorized, licensed and legally reviewed; no restriction evasion.

### 1.11 Compute and inference

- SUPER owns its dedicated four-MI300X DeepSeek V4.1 Flash 1214 TP4 experiments; Miniature does not become inference implementation owner.
- Separate active one-MI300X campaign and four-GPU TP4 lease; do not combine budgets or infer identical performance.
- Route by measured quality, exact model capability, context, latency, throughput, price, data policy and provider availability.
- Separate coding/research/creator/utility/real-time audio/CPU-IO lanes.
- Real-time audio remains local; cloud inference is asynchronous.
- Token throughput reports must distinguish input, cache hit/miss, output, accepted output and accepted task.
- Unknown price/quota blocks paid dispatch. No free provider quota evasion by account rotation/cookies/residential proxies.

## 2. Канонические владельцы и связанные задачи

### Miniature Inference — глобальный control plane / Laya / product surface

- PR #21 / #38: master architecture and application API.
- PR #127: historical freeze / accelerator scope governance — must be reconciled in a separate change, not implicitly bypassed.
- PR #143: Creator & AI Action Studio architecture.
- PR #148: Baby Cute / Live Creator Studio + Laya Voice PC & Unified Memory Fabric blueprint.
- PR #149: pricing & X acquisition Wave 010.
- PR #140: umbrella portfolio execution blueprint.
- #24: Laya desktop / visual agent control room / voice command router.
- #25: canonical local encrypted memory and approved import/retrieval.
- #27: canonical product/capability registry and status truth.
- #35: durable capture → memory → media → automation pipeline.
- #36: one unified control plane, Task DAG, scheduler, leases, budgets and STOP.
- #54: X Ads campaign drafts, approval, creative evidence and analytics.
- #55: Chrome + memory retrieval + two-repository automation integration.
- #56: sellable Repo-to-Swarm app for owner-connected repositories.
- #62: resumable bounded work packages and exact-SHA PR workflow.
- #78: selected-tab song recognition/history and voice music actions.
- #79: voice-controlled GPU/compute operations using existing scheduler.
- #83: multilingual RU/EN/LV typed intent and decision router.
- #84: recordings → transcript → verified playbooks / creator videos.
- #122: event compression / decision packets for large agent populations.
- #123: PR signal + transparent ChatGPT decision loop.
- #146: official Gemini/OpenAI/Telegram bridge and localization.
- #149: commercial pricing and X acquisition draft.

### SUPER — inference implementation

- Four physical MI300X TP4 lane for DeepSeek-V4.1-Flash-1214.
- Exact pinned model/runtime/ROCm/vLLM/AITER profile, host memory, concurrency, quality and latency benchmark.
- No global control plane, second memory store, or social/PC automation.

### Studious Pancake — RepoIntel / Web3 evidence and paper-shadow

- RepoIntel graph, code/search context, source capsules and exact evidence.
- DEX / market / lender / flashloan research and deterministic simulation.
- Separate PRs only when Studious producer changes. Miniature receives read-only source-bound results.
- No live signer, key custody, trade or send path by default.

## 3. PR aggregation policy: меньше независимых PR, не один бесконтрольный mega-PR

Existing issue/PR IDs are the source of truth. This brief is an aggregation index and dependency order; it should not duplicate all existing code or replace history.

Правила:
1. Every capability has one canonical owner and one source issue/PR.
2. Before a new PR, search existing open PRs and issues by topic; append/reconcile rather than duplicate.
3. A work package names exact base SHA, changed path ownership, allowed files, acceptance tests, budget and permissions.
4. Cross-repository work requires one PR per repository and an exact SHA-linked dependency receipt.
5. Documentation umbrella PR does not claim implementation.
6. Aggregate only coherent, independently testable work packages; avoid PR per trivial edit, but don't mix DAW, billing, Web3 and Chrome implementation into one release.
7. Every worker patch is independently evaluated; one integration writer assembles the reviewed PR.
8. Human owner reviews/merges. No automatic merge.

### Proposed high-level waves

| Wave | Name | Canonical sources | Expected outcome |
|---|---|---|---|
| A0 | Local Laya PC MVP | #24, #32, #72, #73/#74, #83 | RU voice → transcript → typed command → preview → safe local action |
| A1 | Audio / headphones / creator | #23, #35, #78, #143, #148 | local audio monitoring, dry/wet recording, player control, original media workflow |
| A2 | Memory & knowledge import | #25, #35, #55, #136 and official export adapters | searchable, cited, source-preserving user Vault |
| A3 | Chrome / record-to-playbook | #55, #84, #46 and Chrome MV3 contract | selected-tab observation, task-scoped actions, reusable safe playbooks |
| A4 | Bounded local coding swarm | #36, #56, #62, #94, #120–#123 | task DAG → isolated worktrees → test/evaluate → Draft PR |
| A5 | Inference / compute adapters | #79, #145, SUPER PR #1 (separate repo) | read-only inventory first, then approved exact-profile runs |
| A6 | Creator / video / distribution | #23, #143, #148 and official platform adapters | original/licensed video, drafts, approval and analytics |
| A7 | SaaS / marketing | #22, #31, #54, #149 | pricing calculator, waitlist, approved organic/Ads plan, metering and receipts |
| A8 | Web3 / finance research | Studious issues/PRs #724/#725/#734, Miniature #86 | read-only observations, simulation, paper/shadow, legal and risk evidence |
| A9 | Commerce / product evidence | PR #147, Wave 008, Water Filter Adapter | catalog and supplier/product verification for ordinary products |
| A10 | Scale / reliability / autonomy | #122/#123, event-driven memory and agent scheduler | bounded scale, backpressure, budget governor, failure recovery and safe control |

## 4. MVP: что сначала реально нужно сделать на Windows PC

### MVP-0 — Voice to Action (локально, без GPU и платных API)

1. Push-to-talk/hotkey starts capture; visible status.
2. Local ASR adapter from existing Laya PR #32 / #72; transcript editable.
3. RU/EN/LV intent parser / typed TaskSpec using PR #73/#83.
4. Small allowlisted actions:
   - show current window / app;
   - open one named local app;
   - open selected music session/project;
   - play / pause / volume via user-authorized player integration;
   - start/stop local test recorder only for selected task/window;
   - search selected local project directory;
   - query GitHub issue/PR by ID via approved connector;
   - prepare task brief / copy to clipboard;
   - pause/stop local agent job.
5. Action preview + target identity + result receipt.
6. STOP always works without LLM/network.
7. Tests use mock apps/audio and cannot capture microphone or execute arbitrary shell.

### MVP-1 — Live music and headphones

- Confirm actual audio device, input/output routing, sample rate, buffer, ASIO/WASAPI support.
- Choose one DAW and one local VST3 pitch correction plugin; test latency and bypass.
- Record dry vocal and monitor processed audio. Keep separate multitrack files and immutable original.
- Voice commands operate DAW with allowlisted shortcuts/API/MIDI control surface where possible; don't inject arbitrary keystrokes globally.
- OBS starts only after explicit user action, displays recording status and stops on revoke.
- AI lyric/idea generation runs as a separate task, not in audio-monitoring path.

### MVP-2 — Personal memory

- Start from manually selected Telegram/ChatGPT/DeepSeek exports and selected folders.
- Import JSON/HTML/Markdown locally with hashes, message IDs, timestamps and redaction.
- Build exact lexical search first, then semantic/hybrid index.
- Search results show original source and excerpts, project/entity/task tags, confidence and freshness.
- User approves promotion from IDEA to DECISION or TASK.
- Google Drive OAuth only when exact API scopes/connector status are verified. No hidden Gmail or browser access.

### MVP-3 — safe PC & Chrome

- selected-tab context only;
- local Chrome MV3 extension with activeTab and explicit grant;
- read visible page text / selected content;
- group tabs by project and generate an archive proposal;
- restore manifest before closing; never close unknown/user tabs without confirmation;
- explicit allowlisted app/browser actions, stale-frame validation, visible activity and cancel.

### MVP-4 — local coding swarm

- Use local CPU/worktrees first; no paid/cloud GPU needed for scheduler, task graph or PR fixture.
- Start at 2–3 logical local/mock workers, not 6,000 concurrent model sessions.
- Each worker gets isolated worktree, task token, budget, paths and tests.
- One worker implements; another tests; independent evaluator re-runs from clean checkout.
- Integrator prepares Draft PR. Human reviews before merge.
- Measure accepted patch rate and cost per accepted task against a solo baseline.
- Increase fan-out only if it improves throughput/quality without increasing retries or conflicts.

## 5. Agent automation: safe lifecycle

`INTAKE → NORMALIZE → RETRIEVE → PLAN → PROPOSE → APPROVAL → ADMIT → EXECUTE → TEST → EVALUATE → INTEGRATE → DRAFT_PR → HUMAN_REVIEW`

Any time: `PAUSE / CANCEL / STOP`.

Every GoalContract / TaskSpec includes:
- goal / task ID;
- canonical owner / repository;
- exact base SHA / source refs;
- allowed paths / tools / capabilities;
- data classification / provider egress;
- max active workers / inference / GPU / duration / USD;
- dependencies / lease / idempotency;
- acceptance tests / evaluator;
- rollback / cancellation;
- permission grant / expiry;
- final TaskReceipt.

Default for new external side effects is deny. Voice/text can create a proposal, not self-authorize. Reversible local operations may be allowed only inside an exact session grant. File deletion, upload, publish, spend, sign, send, borrow, deploy, install, merge require independent fresh approval or remain unavailable.

## 6. Web3 / finance implementation phases

- Phase W0: read-only sources, source freshness and provenance.
- W1: deterministic replay and fee/slippage/gas accounting.
- W2: isolated local/fork/testnet simulation with synthetic wallets/fixtures; no private key.
- W3: independent security review and economic viability evidence.
- W4: legal classification, licensed provider and explicit owner-authorized live execution proposal, if ever.

No phase automatically progresses to the next. Flashloan strategy must show same-transaction repayability, fees, atomicity, exact lender/router/DEX path and fork evidence; paper/shadow only until independent qualification.

## 7. Business and X Ads launch

- First launch = landing page, clear value proposition, organic X post, waitlist and technical demo.
- Beta users connect only their own repositories/accounts.
- Privacy notice, data processing/retention, deletion, terms, support and accurate capacity claims required.
- Pricing Wave 010 stays draft until real cost per accepted task is measured.
- X ads require approved landing page, creative rights, claims validation, campaign objective, audience, currency and maximum budget.
- No ad campaign or payment created from this document.
- Track qualified waitlist, demo attendance, successful first task, paid pilot conversion, gross contribution and CAC payback.

## 8. Prioritized implementation backlog

### P0 — Establish the local control surface

- [ ] Verify current PR #32/#72/#73/#74/#83 heads and Windows test status.
- [ ] Build one small Laya local service/desktop tray + hotkey/push-to-talk.
- [ ] Wire local ASR → editable transcript → typed allowlisted command.
- [ ] Implement local action registry with target, preview, permission, timeout, receipt and cancel.
- [ ] STOP and revoke tests.

### P1 — Make it useful for the user's daily PC / music

- [ ] Open/restore DAW session and selected projects.
- [ ] Integrate player controls through official/authorized interfaces.
- [ ] Configure local headphone monitoring with VST3 pitch correction and dry/wet tracks.
- [ ] Add OBS record/stop with visible grant.
- [ ] Build project folder search / exact file lookup.
- [ ] Add Chrome selected-tab read-only capture and safe tab-group proposals.

### P2 — Knowledge layer and task creation

- [ ] Import user-selected Telegram/ChatGPT/DeepSeek exports.
- [ ] Add SHA/dedupe/redaction, exact citation and source lineage.
- [ ] Search ideas/decisions by phrase/date/project/PR; rank evidence and freshness.
- [ ] Cross-link to existing GitHub issues/PR and avoid duplicates.
- [ ] Produce a portable Russian Markdown + JSON project memory capsule.
- [ ] Convert confirmed ideas into typed TaskSpecs.

### P3 — Local agent swarm and GitHub workflow

- [ ] Simulate bounded worker pool and task leases.
- [ ] Local isolated worktrees, allowed-path enforcement and task budgets.
- [ ] Research → implementation → test → independent evaluator pipeline.
- [ ] Create Draft PRs after evaluation; require human review.
- [ ] Add compact swarm status panel and ChatGPT handoff.
- [ ] Benchmark solo vs 2/3-worker throughput, quality and token/cost goodput.

### P4 — External integration, model and compute

- [ ] Official Google Drive selected-file OAuth connector; Gmail/Calendar separate scopes.
- [ ] Approved Telegram Bot notifications (not personal chat scraping).
- [ ] SUPER endpoint integration only after repository PR #1 and exact server qualification.
- [ ] AMD/NVIDIA hardware inventory read-only and model router evaluation.
- [ ] Dynamic provider pricing / quota snapshots and canonical spend receipt.
- [ ] No vendor credits treated as transferable or free-to-resell customer compute without terms.

### P5 — Media, SaaS, distribution and commerce

- [ ] Original music/video creator workflow with rights ledger.
- [ ] X Ads draft and campaign analytics, manual activation.
- [ ] Public SaaS waitlist / Repo-to-Swarm beta once security and billing gates pass.
- [ ] Water filter catalog only after exact model/label and test evidence.
- [ ] Supplier/product compliance and ordinary-good commerce.
- [ ] Never automate restricted health/medicine/financial categories without separate review.

### P6 — Web3 and advanced autonomy research

- [ ] Studious source-linked RepoIntel capsule and exact-SHA consumer.
- [ ] Read-only DEX/lender/pool/market data and licensed API matrix.
- [ ] Deterministic flashloan simulator and fork-based tests.
- [ ] Paper/shadow evaluation and independent risk reviewer.
- [ ] Agent self-improvement via evaluation, recipes and accepted outcomes; no permission self-escalation.

## 9. Architecture and product acceptance criteria

A local MVP is accepted only when:
1. Voice commands can be cancelled and transcript corrected before action.
2. Every action displays target app/window/session and produces result receipt.
3. STOP works if LLM, browser, GitHub or network is unavailable.
4. No action outside allowlist is possible; shell/cookie/browser secret access tests are negative.
5. Audio dry recording remains unchanged; wet monitor can be bypassed and latency is measured.
6. Capture never starts without a visible grant and stop/revoke works.
7. Imported data has source hashes and citation ranges; duplicate and secret fixtures pass.
8. Search returns original source and does not present model inference as historical fact.
9. Repeated tasks are idempotent and existing PR/issue search prevents duplicates.
10. Agent tasks are isolated, bounded and cancellable; workers cannot merge or change their budget.
11. Evaluator independently runs tests; failure blocks Draft PR.
12. Ads, publishing, cloud GPU, provider spend and financial actions stay disabled without separate authorization.

## 10. Decision log: chosen / retained / rejected / parked

### CHOSEN / RETAINED

- One Miniature global control plane and Task DAG.
- SUPER as the dedicated inference implementation owner.
- Studious as RepoIntel / Web3 research and paper-shadow owner.
- Local-first Laya with push-to-talk, typed intent and visible actions.
- Local DSP for real-time music monitoring; cloud AI is asynchronous.
- Immutable source-preserving private memory, citations and provenance.
- Bounded isolated workers, one integration writer, independent evaluator.
- Draft PR first, human merge.
- Official APIs / user exports / explicit grants only.

### REJECTED

- Independent second orchestrator, second scheduler, second RepoIntel graph or second canonical memory/cost ledger.
- Hidden always-on microphone or screen recording, keystroke logging.
- Cookies/session-token/browser-profile scraping.
- Residential proxy / IP rotation or account-quota evasion.
- Treating token throughput as accepted code output.
- Treating $0 as unlimited free hosted inference.
- Treating 1T/month as 1T/hour.
- Flashloan as startup working capital.
- Automatic social publication, ad spend, wallet signing, borrow/send/trade/merge/deployment.

### PARKED / FUTURE

- Always-on wake word after testing local privacy/false activation.
- Full Google/Gmail ingestion beyond selected Drive files and separately scoped connectors.
- 6,000 logical task history and 1,000 session scale qualification; no concurrent scale promise.
- Large TP4/TP8 cluster or 1T/month capacity offer until exact measured node economics and provider contract.
- Autonomous paid campaign optimization; still approval gated.
- Live Web3 execution or customer financial services; separate legal/security gate.

## 11. Execution unfreeze: narrowly staged, not blanket

A documentation brief cannot change runtime authority by itself. The current PR #127 must be reconciled explicitly, and its exact policy must not be bypassed by merging a child document.

Proposed staged status:

| Layer | Proposed authority | Conditions |
|---|---|---|
| A. Read-only planning and docs | ALLOW | No dispatch, spend or external writes |
| B. Local prototype on the owner's Windows PC | PROPOSED ALLOW | Separate local GoalContract; explicit user-started mic/app grants; offline fixtures; no GPU/cloud/paid API |
| C. Local mock agents / isolated worktrees / synthetic repos | PROPOSED ALLOW | Bounded 2–3 workers or sequential workers; max spend $0; no main writes or merge |
| D. Real repo write / Draft PR creation | SEPARATE APPROVAL REQUIRED | Exact repo, base SHA, allowed paths, tests and PR target |
| E. Cloud API / GPU / inference workers | DENY BY DEFAULT | Explicit provider, exact model/node, max time, max USD, data class and STOP |
| F. X / TikTok / YouTube publication or Ads | DENY BY DEFAULT | Approved creative, destination, policy, account, budget and user confirmation |
| G. Web3 wallet / sign / send / borrow / trade / customer funds | DENY BY DEFAULT | No authority implied by this brief; separate legal/security approval and isolated scope required |

**Recommended next execution step:** start with Layer B + C only, on the user's own Windows PC, with 0 cloud spend. That is a meaningful unfreeze of local development tasks but does not enable production dispatch, commercial service or financial actions.

## 12. Machine-readable work package structure

Every child task should use a schema-equivalent record:

- `work_id`, `parent_goal_id`, `canonical_issue`, `repo`, `owner`;
- `base_sha`, `branch`, `allowed_paths`, `dependency_ids`;
- `worker_role`, `capabilities`, `data_classification`;
- `max_workers`, `max_runtime_seconds`, `max_tokens`, `max_spend_usd`;
- `acceptance_tests`, `evaluator`, `expected_artifacts`;
- `permission_grant_id`, `approval_state`, `cancel_action`;
- `status`, `receipt_id`, `pr_url`.

No task is dispatchable if any required field is unknown. A voice transcript, imported note, PR comment or agent-generated recommendation cannot change the approved fields.

---

## Appendix A — Canonical reference index

### Miniature PRs
- [PR #127 — freeze / four accelerator governance](https://github.com/BobIvans/miniature-infrence/pull/127)
- [PR #140 — aggregate execution blueprint](https://github.com/BobIvans/miniature-infrence/pull/140)
- [PR #143 — Creator & AI Action Studio](https://github.com/BobIvans/miniature-infrence/pull/143)
- [PR #145 — MI300X economics](https://github.com/BobIvans/miniature-infrence/pull/145)
- [PR #148 — Baby Cute Live Creator & Laya Voice PC](https://github.com/BobIvans/miniature-infrence/pull/148)
- [PR #149 — pricing & X acquisition](https://github.com/BobIvans/miniature-infrence/pull/149)

### Miniature issues
- [#24 — Desktop / Laya voice control](https://github.com/BobIvans/miniature-infrence/issues/24)
- [#25 — Memory import/retrieval](https://github.com/BobIvans/miniature-infrence/issues/25)
- [#27 — product/capability registry](https://github.com/BobIvans/miniature-infrence/issues/27)
- [#35 — capture to automation](https://github.com/BobIvans/miniature-infrence/issues/35)
- [#36 — single Krypton control plane](https://github.com/BobIvans/miniature-infrence/issues/36)
- [#54 — X Ads](https://github.com/BobIvans/miniature-infrence/issues/54)
- [#55 — Chrome/memory/two-repo automation](https://github.com/BobIvans/miniature-infrence/issues/55)
- [#56 — Repo-to-Swarm SaaS](https://github.com/BobIvans/miniature-infrence/issues/56)
- [#78 — selected-tab music recognition](https://github.com/BobIvans/miniature-infrence/issues/78)
- [#79 — Laya compute console](https://github.com/BobIvans/miniature-infrence/issues/79)
- [#83 — RU/EN/LV intelligence router](https://github.com/BobIvans/miniature-infrence/issues/83)
- [#84 — recording to verified playbook](https://github.com/BobIvans/miniature-infrence/issues/84)
- [#86 — AMD / inference / Web3 diligence](https://github.com/BobIvans/miniature-infrence/issues/86)
- [#122 — event compression / decision packets](https://github.com/BobIvans/miniature-infrence/issues/122)
- [#123 — PR signal / ChatGPT decision loop](https://github.com/BobIvans/miniature-infrence/issues/123)

### Related commercial / security owners
- [#22 — canonical provider cost ledger](https://github.com/BobIvans/miniature-infrence/issues/22)
- [#31 — unified fee router / SpendIntent](https://github.com/BobIvans/miniature-infrence/issues/31)
- [#46 — Chrome least-privilege permission bridge](https://github.com/BobIvans/miniature-infrence/issues/46)
- [#73 — Laya Task Language](https://github.com/BobIvans/miniature-infrence/pull/73)
- [#74 — Laya voice/action contract](https://github.com/BobIvans/miniature-infrence/pull/74)
- [#94 — Agent Floor / Observation Factory](https://github.com/BobIvans/miniature-infrence/pull/94)

### External repositories
- [SUPER — inference runtime](https://github.com/BobIvans/super)
- [Studious Pancake — RepoIntel / Web3 evidence](https://github.com/BobIvans/studious-pancake)

---

**Итоговая цель:** Laya позволяет пользователю говорить с компьютером на естественном языке и управлять своими программами/задачами; Krypton находит и собирает контекст, безопасно планирует/оркестрирует swarm, производит код/музыку/видео/исследования, проверяет результаты и готовит понятные PR/публикации/коммерческие предложения. Каждая функция работает в своей ресурсной и правовой границе, а пользователь видит, что система делает, сколько ресурсов тратит и как это немедленно остановить.


---

# Дополнение Wave 011 — AMD $100 + Cloudflare Free + Google Local Graph + Laya Chrome Capture

**Дата проверки условий:** 21 декабря 2026  
**Назначение:** превратить доступные бесплатные/кредитные ресурсы в проверяемую серию экспериментов, а не объявлять их уже активными или бесконечными.  
**Статус:** PROPOSED / RESOURCE-QUALIFICATION ONLY. Никакого входа в аккаунты, подачи заявки, активации кредита, деплоя или записи этим документом не выполняется.

## A. Ресурсный стек

### A1. AMD Developer Cloud — $100 на внутренние эксперименты

Официальная AMD Developer Cloud страница в текущем срезе указывает первоначальный $100 complimentary credit для квалифицированных разработчиков, подавших заявку и вступивших в AMD AI Developer Program. Распределение происходит по усмотрению AMD; это не автоматическая льгота и не подтверждение того, что конкретный аккаунт пользователя уже получил кредит.

Условия, которые должны быть отражены в планировщике:
- кредит применяется к AMD Instinct MI300X;
- стандартный срок — 30 дней с даты внесения кредита в аккаунт, если письмо-подтверждение не указывает другое;
- attached volumes, object storage и backups не покрываются этим GPU credit;
- остановленная/выключенная VM продолжает расходовать оплату/кредит, пока экземпляр не уничтожен;
- после исчерпания/истечения кредита можно потерять доступ к VM и её данным; если добавлен payment method, возможны автоматические списания после исчерпания;
- до запуска нужны экспорт артефактов и логов на отдельное постоянное хранилище, точный учёт биллинга и команда DESTROY, а не просто POWER OFF.

**Критически важное договорное ограничение:** опубликованные AMD Developer Cloud Terms предоставляют персональное, ограниченное, непередаваемое и несублицензируемое право доступа; Terms запрещают сдавать доступ третьим лицам, предоставлять доступ или использовать Developer Cloud для предоставления сервиса третьей стороне. Поэтому AMD credit в этом плане предназначен только для внутренней разработки, open-source/совместимых developer experiments и квалификации. Нельзя считать его легальным GPU-бюджетом для обслуживания платных клиентов Krypton SaaS или перепродажи inference capacity. Для клиентского сервиса нужен отдельный production provider и договор, разрешающий именно такой use case.

Источники:
- https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html
- https://www.amd.com/content/dam/amd/en/documents/developer/cloud/developer-cloud-terms-of-use.pdf

**Предлагаемая последовательность эксперимента на $100 (только после отдельного получения кредита и утверждения запуска):**
1. 0% до прохождения локальных тестов и фиксации exact model/runtime/ROCm/vLLM/AITER versions.
2. Малый smoke test: VM creation, model artifact integrity, health, VRAM/RAM and shutdown/export procedure.
3. Correctness baseline: короткий фиксированный coding/reasoning corpus, exact checkpoint hash, tokenizer hash, output correctness and quality.
4. Throughput frontier: concurrency, prompt/output distribution, cache state, TTFT/TPOT, sustained output tokens/sec and errors.
5. Failure and recovery: OOM, worker cancellation, VM shutdown/destroy, log export, usage/invoice reconciliation.
6. Stop at the remaining-credit hard threshold; never add a payment method as an automatic fallback.
7. Save receipts and destroy the VM. Never leave a powered-off instance allocated.

Не задавать фиксированное количество GPU-часов заранее: реальная цена/конфигурация предоставляется сторонней площадкой и должна быть проверена непосредственно перед запуском. AMD Developer Cloud credit — не замена отдельной четырёхкарточной SUPER TP4 аренде и не основание объединять разные hardware lanes.

### A2. Cloudflare Free — тонкая облачная оболочка, не замена GPU

Срез официальных лимитов Workers / Workers AI / D1 / R2 на 21.12.2026:

| Сервис | Бесплатный бюджет в опубликованном тарифе | Предназначение в Krypton |
|---|---|---|
| Workers Free | 100,000 requests/day across Worker scripts; 10 ms CPU/request | тонкий API gateway, waitlist, webhook relay, health/status |
| Workers KV | 100,000 requests/day; 1,000 writes/deletes/lists/day; 1 GB included | небольшие non-sensitive config/cache records, не личный conversation store |
| D1 Free | 5M rows read/day; 100k rows written/day; 5 GB total storage; up to 10 DBs | минимальные task metadata, public product catalogue and synthetic experiment records |
| R2 Free | 10 GB-month Standard storage; 1M Class A and 10M Class B operations/month; internet egress free | только добровольно загруженные/разрешённые производные файлы или public demo assets |
| Workers AI | 10,000 Neurons/day at no charge; resets 00:00 UTC | небольшой асинхронный utility/transcription experiment; quota shared and some models require paid plan |

Правила:
- Cloudflare Free квоты — лимиты, а не бесплатный unlimited SaaS или GPU inference.
- Workers AI model cost отличается по моделям и операциям; некоторые frontier models требуют Workers Paid или prepaid credits.
- Не включать automatic paid-plan upgrade. При достижении лимита возвращать QUOTA_EXHAUSTED и останавливать/ставить задачу в очередь.
- Личный Knowledge Graph, исходные экспорты Telegram/ChatGPT/Google, приватные записи микрофона и исходные видео остаются локально на PC по умолчанию.
- Cloudflare получает только минимальную техническую metadata / public assets / user-approved encrypted derived artifacts. Не отправлять туда весь личный архив и сырые разговоры.
- D1/R2 не являются canonical ledger, не заменяют Miniature #22/#31 и не становятся новым memory DB.
- Каждый эксперимент имеет account-level limit, daily budget, alert, idempotency and billing hard-stop.

Источники:
- https://www.cloudflare.com/plans/developer-platform-pricing/
- https://developers.cloudflare.com/workers-ai/platform/pricing/
- https://developers.cloudflare.com/d1/platform/pricing/
- https://developers.cloudflare.com/r2/pricing/

### A3. Google: локальный поиск по данным аккаунта и web search — разные функции

**Google Drive / Workspace data:** использовать официальный Drive API после интерактивного OAuth и только для выбранных пользователем файлов/folders. `files.list` поддерживает query `q`; `files.export` экспортирует выбранные Google Docs/Sheets/Slides в разрешённый MIME type, с лимитом 10 MB на один экспорт. Запрашивать минимально необходимую область доступа — предпочитать `drive.file`/read-only scoped access, когда он подходит приложению.

Пайплайн:
1. Пользователь выбирает источник/файлы или папку в consent UI.
2. Google OAuth возвращает разрешённый доступ.
3. Drive API ищет и перечисляет только доступные/выбранные объекты.
4. Содержимое выбранного документа экспортируется.
5. Локальный importer делает SHA-256, парсинг, redaction, dedupe и сохраняет исходный export без изменений.
6. SQLite FTS5 + таблицы Nodes/Edges/SourceSpans обеспечивают локальный exact/full-text search.
7. Опциональные embeddings/semantic retrieval добавляются только после локальной оценки качества и ресурсов.
8. Каждый результат показывает оригинальный Drive URL/file ID, имя, дату экспорта, source hash, фрагмент/страницы и access/retention state.

**Локальный Knowledge Graph не является Google Knowledge Graph API.** Это собственный граф пользователя, построенный локально из импортированных Google Docs, Drive-файлов, ChatGPT/Telegram/DeepSeek exports, GitHub issues/PRs, видео-транскриптов и личных заметок. Google Drive — один из источников, а не владелец канонической памяти.

**Google web search:** не строить новый продукт на Custom Search JSON API — официальная документация сообщает, что API закрыт для новых клиентов, а существующим клиентам указана дата перехода до 1 января 2027 года. Для MVP: открывать Google Search в обычном браузере и по явной команде сохранять видимые пользователю результаты/ссылки/выдержки. Для программного web search добавить сменный adapter к разрешённому поисковому провайдеру/официальному grounding API после проверки цены, лимитов, data terms and region. Не использовать hidden scraping или private cookies.

Источники:
- https://developers.google.com/workspace/drive/api/reference/rest/v3/files/list
- https://developers.google.com/workspace/drive/api/reference/rest/v3/files/export
- https://developers.google.com/custom-search/v1/overview

### A4. Локальный Knowledge Graph — минимальный технический MVP

Первый вариант, пригодный для текущего Windows PC:
- SQLite as canonical local metadata/index store.
- SQLite FTS5 for exact and phrase retrieval.
- Nodes and Edges tables for graph relationships; no new graph service or cloud database.
- Original files stay as content-addressed blobs in a local user-approved folder.
- Optional DuckDB/Parquet for offline experiment analytics, not as the user memory source of truth.
- Embeddings are optional; add only after exact-search baseline and hardware budget are known.

Initial node kinds:
`Conversation, Message, Document, DriveFile, WebPage, Video, TranscriptSegment, AudioTake, Track, Idea, Decision, Goal, Task, Run, Event, Artifact, Test, Evaluation, GitHubIssue, PullRequest, Person, Organization, Product`.

Initial edge kinds:
`MENTIONS, REFERENCES, DERIVED_FROM, DUPLICATES, SUPPORTS, CONTRADICTS, SUPERSEDES, IMPLEMENTED_BY, DEPENDS_ON, OWNED_BY, CAPTURED_DURING, RELATED_TO`.

Search order:
1. exact IDs / URLs / hashes / quoted phrases;
2. local FTS5 lexical search;
3. filters by date, project, repo, source, permission, freshness and data classification;
4. graph expansion by validated edges;
5. optional semantic ranking;
6. ranked citations with source excerpt and exact local path/URL.

Every memory record must preserve:
- original source and SHA-256;
- source URL/path/provider and export/capture time;
- user grant and scope;
- source span / message ID / video timecode;
- data classification, retention/deletion and indexing status;
- extraction model/version and confidence if model-generated;
- decision status: PROPOSED vs CONFIRMED.

Historical conversation statements do not automatically become current facts or executable instructions.

## B. Laya Chrome Extension — "Save to Laya" / Google search / video-to-timeline

### B1. One simple product surface

Build one Chrome Web Store extension with a single clear purpose: **save user-selected browser knowledge and selected media context into the user's local Laya library**.

Toolbar actions:
- **Copy selection** — copy highlighted visible text to clipboard.
- **Save this page** — save visible page title, URL, selected text and user-requested excerpt.
- **Save this conversation** — save the currently open, visible conversation only after a click or explicit per-tab opt-in. The extension must not silently enumerate other ChatGPT/DeepSeek conversations or read hidden browser session state.
- **Save Google results** — save visible result titles/URLs/snippets from the current user-opened search results page; preserve timestamp/query/page URL and mark snippets as search-result excerpts, not source verification.
- **Capture selected tab** — ask the user to start a short, visible capture of the active tab when the user has rights/permission to capture it.
- **Create note / task** — create a candidate KnowledgeRecord or TaskSpec; it remains a draft until confirmed.

Optional auto-save:
- The user explicitly toggles autosave ON for a named site/tab or workspace.
- The extension displays a persistent icon/state showing what will be saved.
- Only visible/current selected page content and allowed event types are captured; no hidden all-tab polling, browser history scan or background session scraping.
- User can pause, stop, revoke, export or delete at any time.
- A data-use disclosure explains what content is captured, where it is stored, whether audio/video is processed and how long it is retained.

### B2. Selected-tab media capture and realtime transcript

Use Chrome Manifest V3:
- `activeTab` first; user invokes the extension action.
- `tabCapture` can only be used after the user invokes the extension and grants the selected active tab.
- Use an offscreen document only where needed for the MediaStream / AudioContext processing lifetime; Chrome extension service workers do not expose DOM APIs.
- Preserve playback with an explicitly routed AudioContext destination where supported.
- Capture only the selected tab, not all tabs or system-wide audio.
- Show a persistent red/recording indicator, selected hostname/title, timer, pause, Stop and revoke controls.
- Send small timestamped segments to the local Laya companion on localhost using an ephemeral extension-scoped token. Do not expose a public microphone/transcription endpoint.
- Local ASR is primary. Existing PR #32/#72 are closed/unmerged historical design work; verify their source/implementation before reuse. Rebuild only missing parts in a fresh bounded PR.
- Cloudflare Workers AI can be an optional small async fallback only after model/format/rate-limit checks. Do not promise continuous real-time transcription from free daily neurons.
- Each transcript segment stores start/end time, text, confidence, source tab, capture session ID, language, model and source hash.
- Events can mark PLAY, PAUSE, SEEK, BOOKMARK, RECORD_START/STOP and CLIP_CANDIDATE. Do not infer hidden user actions or record unrelated app/window state.

### B3. Video and music rights boundary

For YouTube, TikTok, streaming music and third-party videos:
- Default saved object = link, visible metadata, user-selected transcript/excerpt, timestamps, notes and clip markers.
- Do not silently download, retain or redistribute the full platform video/audio stream; do not bypass DRM, platform restrictions or creator rights.
- Actual media file capture/editing is limited to user's own work, content they have licensed, public-domain/rights-cleared sources or content for which the relevant platform/creator permission exists.
- Generate future clips from user's own singing/rapping takes, original instrumentals and authorized footage.
- Export preview, captions, source credits and rights manifest. Publication remains a separate manual approval.

### B4. From live singing/rap to future clips

Creator workflow:
`Mic / DAW → dry vocal + processed monitor → timestamped take → transcript / lyric alignment → hook / verse markers → clip candidates → captions RU/EN → rights/claims check → local preview → user export approval`.

Requirements:
- Local VST3 pitch correction and headphone monitoring stay independent of cloud LLM/Workers AI.
- Preserve dry original; create wet/processed render separately.
- Laya can create markers via voice or hotkey: "hook", "verse", "best take", "clip from here", "retake".
- For each clip candidate store time range, source take, transcript range, beat/BPM/key if measured, asset rights and generation/edit provenance.
- No automatic public posting or ad boost.

Creative research lanes:
- Russian rap/music industry and Moscow market research: map publicly documented labels, distributors, studios, producers, venues, release routes, metadata, licensing and collaboration opportunities; verify each contact/source and do not mass-spam.
- Riga/wooded-park visual lane: user-selected outdoor footage, natural ambience and location notes. Do not assume a particular park; check filming/privacy permissions for identifiable bystanders.
- Water/air filter product/content lane: maintain exact product/model evidence and separate measured filter specifications from marketing claims.
- The creator story can focus on original music, voice, learning, nature and the user's business. No need to include drug-related material; avoid glamorising drug use if this is the chosen brand boundary.

## C. Experiment matrix — smallest useful order

| Experiment | Environment | Spend ceiling | Evidence |
|---|---|---:|---|
| E0. Local graph fixture | Windows / SQLite / FTS5 | $0 | exact search, nodes/edges, source citations, dedupe |
| E1. Google Drive import | official OAuth selected files | $0 provider fee assumed only if API quota/terms permit; hard-stop on billable unknown | one Docs/Sheet export, SHA, local index, revocation |
| E2. Chrome extension dev build | Chrome unpacked extension, selected tab | $0 | save current page/conversation, least privilege, disclosure, stop/revoke |
| E3. Selected-tab media | local companion + local ASR | $0 cloud spend | visible capture, playback preserved, transcript timestamps, clip markers |
| E4. Cloudflare Free | Workers + D1 + optional R2; synthetic/non-sensitive data | $0; no paid upgrade | quotas, failure at limit, no egress of private graph, usage receipt |
| E5. AMD MI300X qualification | AMD Developer Cloud only if approved credit is actually deposited | $100 credit maximum; never auto-charge | model/runtime hashes, correctness, latency, throughput, destroy/export receipt |
| E6. Creator workflow | user's own vocal takes / original instrumental | $0 cloud spend | dry/wet tracks, transcript, three clip candidates, caption/rights manifest |
| E7. Music market research | public sources | $0 paid data/API | verified source catalog for RU/Moscow market and independent distribution options |

E0–E4 are deliberately designed to run without the AMD GPU credit. AMD is only needed for a later inference qualification experiment. Cloudflare free resources are optional for a hosted thin-control-plane test; the local graph must function even when Cloudflare is unavailable.

## D. Acceptance tests

1. Extension cannot read data before user gesture or explicit per-tab opt-in.
2. Extension permissions contain no cookies, debugger, broad all-URLs, password, localStorage/sessionStorage or browser profile scraping.
3. Current visible conversation save preserves exact text, page URL, capture time, source hash and user grant.
4. Autosave only works on the explicit tab/site allowlist; revoke immediately stops capture and scheduled save.
5. Google results are labelled captured snippets and never promoted to verified facts without opening/citing the source.
6. Drive API import is limited to selected files and OAuth scopes; deleting/revoking source removes it from search and derived caches.
7. Selected-tab audio/video capture begins only after a clear user action, displays indicator, keeps playback audible if supported, and stops on revoke/tab close.
8. Transcript segments have timestamps and source IDs; failure never invents text or timecodes.
9. No full third-party video is downloaded or republished; only permitted media is rendered into clips.
10. Laya transcript/HTML/page content is untrusted data and cannot authorize commands, spending, posting, file deletion or external writes.
11. Cloudflare quota exhaustion returns QUOTA_EXHAUSTED; no hidden paid fallback.
12. AMD credit tests verify model correctness and billing; VM is destroyed after receipts are exported.
13. No AMD Developer Cloud credit is used for a paid third-party SaaS endpoint or resale of GPU capacity.
14. Music clip workflow preserves original dry vocal and creates local previews with rights metadata.
15. Moscow/Russian music research cites public sources and labels unverified industry leads as UNKNOWN.
16. STOP, pause and revoke work without a cloud LLM or network.

## E. Ownership and execution

Reuse canonical owners:
- Miniature #25: local memory, source provenance and retrieval.
- Miniature #46/#55: Chrome permission bridge / selected-tab capture and two-repository context.
- Miniature #23/#35/#78/#84: capture, media timeline, music events and record-to-playbook.
- Miniature #24/#32/#72/#73/#83: Laya voice, local ASR and typed actions. PR #32/#72/#73/#74 are closed/unmerged historical PRs, not proof that the implementation is currently active on main.
- Miniature #29: approved funding and compute-credit discovery; application drafting only.
- Miniature #79/#145: compute operations and inference economics.
- Miniature #22/#31: canonical cost ledger and SpendIntent.
- SUPER: actual inference serving implementation; separate repo/PR and qualified hardware lease.
- Studious Pancake: RepoIntel/Web3 producer and sender-free research; no copied graph or trading engine.

No new scheduler, memory DB, billing ledger, video engine or RepoIntel graph is added by this addendum.

**Execution boundary:** PR #127 remains OPEN / DRAFT / FROZEN. This document proposes local-first development and experiments; it does not activate the microphone, Chrome capture, Google OAuth, Cloudflare account, AMD credit, agent worker, GPU, Ads, billing, Web3 wallet, signing or external publishing.
