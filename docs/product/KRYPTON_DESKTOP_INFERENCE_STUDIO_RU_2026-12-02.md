# Krypton Desktop Inference Studio — единое приложение AI, PC, Web3 и creator workflows

**Дата среза:** 2026-12-02  
**Статус:** PRODUCT_SPEC / DRAFT / NOT_LIVE  
**Владелец исполнения:** Miniature Inference — desktop shell, task DAG, workers, provider routing, budgets, evaluation, usage/cost ledger.  
**Владелец Web3 evidence:** Studious Pancake — RepoIntel, canonical chain/token/payment evidence, Solana Pay/x402 invoice verification.  
**Правило:** одна система задач, один inference scheduler, один usage/cost ledger. Документ не включает внешние платежи, запись, выпуск карт, займы, wallet signing, GPU provisioning или инвестиционные полномочия.

## 1. Цель продукта

Создать одну desktop-first панель, которая соединяет:

1. **VS Code / Antigravity workspace** — русский voice/text запрос превращается в проверяемую задачу, получает контекст конкретного Git SHA, готовит patch в изолированной ветке/worktree, прогоняет проверки и показывает PR для человеческого review.
2. **Inference factory** — маршрутизация между собственным AMD accelerator endpoint, локальными моделями и внешними AI API; несколько coding agents используют общий scheduler и bounded worker slots, а не запускают отдельные серверы на одной GPU.
3. **Compute & billing** — фактические token/usage receipts, provider price snapshots, promotional credits, cash spend, invoice reconciliation, budget caps и отчёт cost per accepted task.
4. **Fiat spend card** — интеграция с лицензированным issuer/банком после отдельного onboarding. Приложение хранит только разрешённые issuer references, статусы и masked metadata; PAN/CVV не сохраняются.
5. **Solana/Phantom-style wallet connection** — non-custodial connect/Wallet Standard, показ точного unsigned payment intent, подпись только в пользовательском кошельке и подтверждение через отдельный verifier. Wallet connection не является банковской картой и не создаёт кредитную линию.
6. **Creator Studio** — импорт правомерно используемых видео/аудио, транскрипция, субтитры, перевод речи, voice workflows, remix/render queue и происхождение созданных материалов.
7. **Capital Desk** — runway, источники финансирования, заявки, grants/credits, loan comparison, valuation scenarios, cap table/data-room readiness и investor reporting. Это финансовый учёт и аналитика, не автономное управление чужим капиталом.
8. **PC Action Center** — allowlisted действия в разрешённом workspace/window, визуальный diff/preview, cancel/halt, журнал команд и подтверждение опасных операций.

## 2. Связь с уже существующими owners и PR

- Miniature Inference PR #10 владеет control plane / canonical task DAG.
- PR #16 владеет потреблением SHA-bound контекста Studious RepoIntel.
- PR #17/#18 владеют Hermes worker lifecycle, leases, worktrees, halt/heartbeat и evidence receipts.
- PR #19 владеет approval-gated single-MI300X live benchmark. Это квалификатор измерений, не обещание 30M tokens/hour.
- PR #21 является текущей интеграционной документацией и companion для этого product spec.
- Miniature issue #22 владеет provider billing/spend controls и cost reconciliation.
- Studious Pancake PR #724 владеет корпоративным capital/grant/lender roadmap.
- Studious issue #725 владеет test-only native-USDC invoice verifier и unsigned x402 intent.

Нельзя создавать второй scheduler, evaluator, RepoIntel graph, quote engine, canonical task ledger или финансовый usage ledger.

## 3. Архитектура одного приложения

### 3.1 Desktop shell

- VS Code/Antigravity extension или companion desktop shell говорит с локальным Miniature service через loopback-only authenticated API.
- Pairing выполняется короткоживущим одноразовым кодом; credentials не передаются в repo, prompts, screen captures или logs.
- Рабочая область привязана к выбранному repo, root path, branch и точному HEAD SHA.
- Default mode — READ_ONLY / PREVIEW. Изменения разрешаются только в declared task paths и отдельном worktree.
- Git commit/push/PR — отдельные разрешения. Сам факт, что VS Code открыт, не даёт агенту право изменять весь диск.
- Команда «обнови репозиторий» сначала показывает branch/base/head, diff, tests и destination; локальная синхронизация checkout выполняется Git fetch/pull только после подтверждения выбранной ветки.

### 3.2 Inference endpoint and scheduler

- Accelerator подключается как удалённый или локальный OpenAI-compatible endpoint, например ROCm/vLLM backend; аппаратная идентичность, модель, quantization, tokenizer, context limit и serving engine фиксируются в benchmark receipt.
- Phantom/Solana wallet никогда не используется для управления GPU. Wallet — отдельный модуль расчёта/платежа.
- Один physical GPU имеет bounded queue, concurrency limits, fairness, preemption policy, model residency policy и provider-side maximum runtime/TTL.
- Worker получает model profile только через scheduler. Нельзя запускать N дублирующих model servers или бесконечные параллельные агенты на одном GPU.
- Routing учитывает privacy class, model capability, context length, tool support, current price, quota, latency, quality evaluation и user policy.
- Unknown price, model terms, context capacity, provider quota или usage counter блокируют paid/private task; UNKNOWN не превращается в ноль.

### 3.3 Agent execution

1. Пользователь говорит/печатает запрос по-русски.
2. Intake normalizes intent и предлагает draft TaskSpec.
3. Policy проверяет workspace, selected files, data classification, spending envelope и разрешённые tools.
4. RepoIntel выдаёт hash-bound context capsule; просроченный SHA / stale graph блокирует execution.
5. Scheduler выделяет один worker lease; worker работает в отдельном worktree.
6. Независимый evaluator запускает allowlisted tests/quality gates и формирует evidence receipt.
7. UI показывает PATCH_READY / TESTED / BLOCKED / NEEDS_REVIEW — не только текст модели.
8. Человек утверждает apply/commit/push/PR отдельно. Нет автоматического merge.

## 4. Token accounting и цель 30M tokens/hour

### 4.1 Единицы, которые нельзя смешивать

| Метрика | Что считать |
|---|---|
| Input tokens | Точные входные токены из engine/provider usage |
| Cached input tokens | Отдельный counter, не складывать с uncached input без явного обозначения |
| Output tokens | Все фактически сгенерированные выходные токены |
| Reasoning tokens | Отдельно, если движок/провайдер выдаёт exact usage; не выводить догадкой |
| Tool calls | Количество фактических вызовов tools и результат/стоимость каждого |
| Code tokens | Только exact tokenizer + токены конкретного generated code diff; не приравнивать к output tokens |
| Accepted tasks/hour | Независимо проверенные задачи, прошедшие обязательные gates |
| Accepted code changes/hour | Только patch lines/AST changes, принятые evaluator и человеком; считать отдельно |
| Cost per accepted task | Все inference/tool/compute/rework/review costs / число independently accepted tasks |

Не восстанавливать отсутствующую usage статистику из длины текста. Если точного счётчика нет — UNAVAILABLE.

### 4.2 Арифметика stretch target

30,000,000 output tokens/hour = 8,333.33 output tokens/second на весь измеряемый кластер.

| Фактический output TPS на один accelerator | Теоретическое число одинаковых accelerators для 30M/h |
|---:|---:|
| 100 | 84 |
| 250 | 34 |
| 500 | 17 |
| 1,000 | 9 |
| 2,000 | 5 |
| 4,000 | 3 |
| 8,334 | 1 |

Это арифметическая оценка capacity, а не прогноз реальной масштабируемости: interconnect, batching, memory bandwidth, model size, context, quantization, concurrency, prefill/decode mix, thermal/power limits и SLA должны быть измерены. Одна GPU не подтверждает данную цель по паспортным FLOPs или размеру VRAM.

### 4.3 Что будет считаться доказательством

- Exact GPU UUID / architecture / VRAM, host CPU/RAM, ROCm/runtime/container hashes.
- Exact model weights hash, tokenizer hash, quantization, context and serving config.
- Fixed coding task suite с одинаковыми задачами, tool policy и контекстом.
- Несколько concurrency levels, cold/warm runs, output TPS, TTFT, p50/p95 latency, error/timeout rate, GPU utilisation и power.
- Не менее 30 минут soak на выбранной конфигурации и replayable raw usage receipts.
- Independent coding eval: hidden tests, regression tests, patch review, security checks, task completion and rework.
- Reports разделяют RAW_OUTPUT_TOKENS_PER_HOUR и ACCEPTED_CODING_TASKS_PER_HOUR. Модель не объявляется Sonnet-class по throughput; качество требует отдельного blind evaluation на разрешённых задачах.
- $1.99/GPU-hour может быть только dated vendor quote/operator input. Считать также boot/minimum charges, CPU/RAM, storage, egress, taxes, support, idle capacity, API and review costs.

## 5. AMD support and funding claims

AMD AI Startup Program публично указывает base allocation $10,000 AMD Developer Cloud credits для eligible applicants. Коммерческая заявка требует incorporated entity, functional website и active ROCm development. Credits — restricted non-cash support; они не являются денежным грантом, оборотным капиталом, залогом или автоматически предоставленной GPU capacity.

Evidence pack для заявки:
- company registration and website;
- exact ROCm repo/commit, supported hardware and deployment path;
- reproducible benchmark workload and baseline;
- planned use of AMD Developer Cloud credits;
- expected users/customers, pilots and product milestones;
- security/privacy/model licensing policy;
- budget and why the requested compute is necessary;
- exact distinction between target and measured performance.

Нельзя размещать фразу «AMD одобрила/обещала $10k» до получения официального письменного award/approval с условиями. Внешний pitch должен говорить «подаём заявку / eligibility review pending», если это текущий статус.

## 6. Cards, bank rails and Web3

### 6.1 Разделить источники

- PROVIDER_CREDIT: ограниченные некассовые вычислительные credits, условия и expiry отдельно.
- PREPAID_SPEND_CARD: собственные заранее внесённые денежные средства/корпоративный лимит расходования.
- CREDIT_FACILITY: отдельная кредитная линия, только после underwriting, договора и disclosure полной цены.
- BANK_ACCOUNT: денежный остаток и банковские переводы, доступ только через issuer-approved OAuth/API.
- ONCHAIN_TREASURY: self-custody или регулируемый custodian; не путать с cash balance и не автоматически конвертировать.

Wallester Business / Adyen Issuing / Revolut Business рассматриваются как провайдеры для проверки. Страна, onboarding, fees, underwriting, issuing permissions и API scope должны быть повторно подтверждены письменно. Нельзя обещать, что карта будет кредитной или что конкретный issuer примет компанию.

### 6.2 Phantom-style connect

- Использовать Wallet Standard / официальные wallet adapters, не строить собственный vault для seed phrase/private keys.
- UI показывает network/cluster, token mint, decimals, exact raw amount, recipient, expiry, invoice reference и network fee.
- Agent may prepare an unsigned intent; пользователь подписывает её в выбранном кошельке.
- Studious Pancake verifier независимо подтверждает chain, mint, raw amount, recipient, reference/memo, transaction status, slot and finality.
- Wrong network/mint/recipient, partial payment, replay, stale invoice, RPC conflict or unknown finality => BLOCKED/REVIEW, никогда не PAID.
- No bridge, swap, wallet sweep, automatic top-up, card funding or autonomous transaction sending.

## 7. Voice, video, songs and real-time translation

### 7.1 Consent-first PC and media input

- Push-to-talk / explicit capture session by default; no always-on microphone or screen recording.
- UI displays recording state, selected source/window, start time, retention and stop/pause control.
- Separate permission for microphone, desktop audio, camera, selected window, file import and third-party upload.
- Store minimum transcript and derived artifact required for the task; raw media retention off by default and deletion testable.
- Recording other people requires lawful basis/notice and applicable consent; recording should never be silently enabled by a voice task.
- PC agent may observe only selected workspace/window or user-selected files; no hidden keylogger, browser-history capture or broad disk scan.

### 7.2 Live Russian → English speech mode

- Streaming STT → language detection → translation → captions/audio output, with source timestamps and confidence.
- For ordinary speech, show Russian transcript and English translation side by side; preserve names, numbers and uncertainty.
- For songs, allow full translation/remixing only for user-owned or appropriately licensed recordings/lyrics. For unlicensed copyrighted songs, do not output full transformed lyrics; show short captions where lawful, title/artist metadata supplied by user and high-level meaning/summary instead.
- Voice cloning or artist imitation requires explicit rights/consent. Do not infer identity or synthesize an artist voice from a recording.
- User-supplied licensed stems/track and proof-of-rights metadata accompany remix jobs. Preserve source/derivative attribution and C2PA provenance when supported.

### 7.3 Video remix pipeline

Import → rights/consent check → transcription → scene/timecode index → clip selection → licensed assets → edit plan → render queue → human preview → publish/export. No automatic public upload, monetized distribution or removal of watermark/provenance.

## 8. Capital Desk and private-equity boundary

V1 can:
- maintain a company cash/runway and invoice evidence dashboard;
- track grants/credits as PENDING / APPLIED / AWARDED / AVAILABLE / USED / EXPIRED;
- compare financing offers on all-in APR/IRR, fees, collateral, covenants, FX and repayment schedule;
- build cap-table and dilution scenarios, data room checklists, customer/revenue cohort evidence and valuation sensitivity models;
- support investor updates and lender exports with provenance and redaction.

V1 cannot:
- pool third-party investor funds, custody funds/securities/crypto, make discretionary portfolio decisions, execute securities orders or promise investment returns;
- advertise an unlicensed private-equity fund or present projected valuation as an appraisal;
- issue loans, credit cards or money/e-money on its own behalf;
- use user’s wallet signing authority to invest customer funds.

If the product later manages an AIF/private-equity vehicle or provides investment services, legal entity structure, AIFM / MiFID perimeter, capital, personnel, governance, depositary, AML, conduct, reporting and cross-border permissions must be assessed with Latvijas Banka and counsel before launch. The app can integrate an already authorised manager after due diligence; software does not confer a licence.

### 8.1 $1B valuation as a milestone, not a present fact

A $1B target is a founder aspiration, not a current valuation, funding commitment or collateral value. Build valuation evidence from:
- paying and renewing customers, signed backlog and actual cash collection;
- ARR/MRR quality, gross margin and customer concentration;
- accepted coding tasks per hour and cost per accepted task measured on pinned hardware/model;
- GPU utilisation, reliability, security/privacy controls and SLA;
- IP ownership, software/model/data licences and defensible distribution;
- audited financials, cap table, governance, team and financing history.

Show multiple scenarios and sensitivity; do not manufacture a valuation multiple or count token throughput, TVL, projected profit, pending grants or unpaid LOIs as revenue/assets.

## 9. Security and authority matrix

| Capability | Default | Required authority |
|---|---|---|
| Read selected repo context | ALLOW, scoped | Exact repo/path/SHA |
| Generate patch in detached worktree | PREVIEW | Task grant + declared paths |
| Run tests | ALLOWLIST only | Isolated runner and timeout |
| Apply patch to user checkout | DENY | Fresh diff approval |
| Commit/push/open PR | DENY | Separate Git authority |
| Merge PR | DENY | Explicit human approval |
| Screen/mic recording | OFF | Per-session opt-in + visible indicator |
| External browser write/upload | DENY | Exact destination/action approval |
| Card issue/top-up/bank transfer | DENY | Issuer and human approval |
| Wallet signing/transaction send | DENY | User signs in wallet; exact intent preview |
| Paid API/GPU job | DENY by default | Price, cap, provider TTL and spend approval |
| Loan/fund/investment order | DENY | Regulated provider + legal/authority review |

All events should record planned/attempted/confirmed separately, actor, task_id, scope, timestamp, approval reference, exact provider/chain, receipt hash and terminal result. Stop/halt must revoke outstanding worker leases and prevent queued external writes.

## 10. Phased release gates

- **P0 — Offline local shell:** Russian command intake, task preview, SHA-bound repo context, worktree patch, test results and halt. No cloud spend, no capture by default.
- **P1 — Inference measurement:** connect to already-running local/owned OpenAI-compatible endpoint; record exact usage/cost; run PR #19 benchmark only after explicit operator approval.
- **P2 — Billing and capital evidence:** issue #22 mock/read-only provider registry, invoice reconciliation, budget caps and grant/credit state.
- **P3 — Wallet and payments:** Studious issue #725 local fixtures/devnet invoice verification; no mainnet sender.
- **P4 — Creator workflows:** opt-in recording, ordinary speech translation, owned/licensed video and audio remix; human preview.
- **P5 — Issuer/bank and investment integrations:** only after entity eligibility, vendor underwriting, regulatory advice, contracts and explicit user approval.

## 11. Sources checked 2026-12-02

- AMD AI Startup Program: https://www.amd.com/en/developer/programs/ai-start-up-program.html
- AMD AI Developer Program: https://developer.amd.com/ai-developer-program/
- MI300X specifications: https://www.amd.com/en/products/accelerators/instinct/mi300/mi300x.html
- LIAA Innovation Voucher: https://liaa.business.gov.lv/en/atbalsta-iespejas/inovaciju-vauceru-atbalsts
- Latvijas Banka — Alternative investment fund managers: https://www.bank.lv/en/operational-areas/licensing/alternative-investment-fund-managers
- Latvijas Banka — Investment service providers: https://www.bank.lv/en/operational-areas/licensing/financial-instrument-market/investment-service-providers
- Solana payments / x402 / Solana Pay: https://solana.com/developers/docs/payments
- Wallester Business: https://wallester.com/business
- Adyen Issuing: https://docs.adyen.com/issuing/
- Revolut Business API Latvia: https://help.revolut.com/en-LV/business/help/integrating-with-external-apps/revolut-business-api/question-using-revolut-business-api/

**No app was deployed, desktop permission granted, local recorder activated, public content uploaded, wallet connected, payment signed, card issued, loan requested, investment executed, GPU provisioned or PR merged by this specification.**


## 12. Media engine handoff

The detailed engine contract is in docs/media/MULTI_SESSION_VIDEO_CAPTURE_AND_GENERATION_ENGINE_RU_2026-12-02.md and is tracked by Miniature issue #23.

- OBS Studio + authenticated OBS WebSocket provides explicit window/display/audio capture and scene automation; Playwright records owned browser-agent sessions; FFmpeg performs deterministic montage and subtitle rendering.
- ComfyUI is the generation workflow adapter; Wan 2.2 is the first permissive candidate; LTX-2.5 is a separate audio/video-capable candidate subject to its own model-weight licence.
- Capture of parallel sessions is per-session and opt-in, with a visible indicator, source allowlist, expiry, pause/stop and deletion. No hidden or system-wide recording.
- No residential proxy pool is part of this design. All model/API traffic uses named first-party endpoints and normal provider authentication.
- The current laptop is the UI/capture node, not an assumed diffusion-generation GPU. Any local/remote GPU path needs exact identity, model/runtime compatibility, price and explicit operator approval.

Implementation sequence is V0 offline FFmpeg/test fixtures → V1 OBS WebSocket and two isolated sessions → V2 ComfyUI adapter/Wan smoke test → V3 LTX-2.5 licence/runtime gate → V4 speech translation → V5 multi-session storyboard and export.


## 13. AMD media-inference deployment facts

The current repository's active execution scope records one physical MI300X (gfx942) and a $100 AMD Developer Cloud credit, with owner approval required before cloud launch. The separate AMD AI Startup Program's $10,000 Developer Cloud credit is an application opportunity; it is not part of this current $100 campaign budget until a formal award exists.

AMD's ComfyUI ROCm installation documentation lists MI300X support for ComfyUI 0.18.2 on Linux with ROCm 7.1/7.2, Ubuntu 22.04/24.04 and Python 3.12. The intended placement is therefore laptop UI + Linux MI300X ComfyUI worker. Exact Wan 2.2/LTX-2.5 workflow compatibility remains a smoke-test and evaluation requirement.

Source: https://rocm.docs.amd.com/projects/comfyui/en/docs-26.04/install/comfyui-install.html


## 14. Japan-first company and capital operating model

The complete conversation/PR capability registry lives in docs/strategy/KRYPTON_MASTER_IDEA_AND_CAPABILITY_REGISTRY_RU_2026-12-03.md and is tracked by Miniature issue #27. The finance/collateral and regulated-fintech research lives in Studious Pancake docs/roadmap/JAPAN_FIRST_CAPITAL_COLLATERAL_AND_FINTECH_PLAN_RU_2026-12-03.md and issue #727.

Product boundaries:
- Capital Desk v1 = cap table, runway, grant/credit status, collateral register, lender terms, FX/DSCR and evidence data room.
- Fund management/custody/solicitation is a separate regulated business; integrate a licensed Japanese/EU manager rather than give the software discretionary access to investor assets.
- Each collateral class (listed shares, private/unlisted shares, gold, AI/IP, receivables, crypto) gets a separate owner/title, custodian, independent value, haircut, lien and lender acceptance record. No cross-class sum before written lender acceptance.
- Card layer consumes issuer-approved virtual card tokens and webhook data. LLMs never see PAN/CVV and cannot autonomously top up or transfer money.
- Agent network privacy uses private overlay networking and controlled static egress; no residential proxy pool, IP rotation, traffic relay or evasion.


## 15. Agent Arena and no-dilution funding operating model

The complete two-lane specification now lives in:
- docs/benchmark/AGENT_ARENA_MODEL_IDENTIFICATION_AND_HOURLY_INFERENCE_RU_2026-12-03.md — isolated agent grid, opt-in selected-window observation, blind model-guessing game, declared-model reveal, identical coding tasks, independent quality evaluation and per-hour cost/goodput measurements.
- docs/funding/EU_JAPAN_US_NON_DILUTIVE_FUNDING_2027_RU_2026-12-03.md — LIAA, EIC grant-only, EuroHPC, AMD credits, Japan NEDO/Tokyo opportunities, US SBIR/EDA constraints, public-equity mechanics and grant-agent workflow.

The game does not claim that a model can be forensically identified from prose. It records player guesses and compares them with declared provider/model metadata. Screens are selected and authorized per session; no hidden capture or chain-of-thought display. Studious flashloan panels consume read-only evidence and replay fixtures only.

Inference targets are separate:
- 10M generated output tokens/day = 115.74 output tokens/second average.
- 30M generated output tokens/hour = 8,333.33 output tokens/second sustained across the cluster.
Neither is measured until benchmark receipts exist.

Current MI300X published reference pricing is around $2.59 per GPU-hour from a named provider; a 24/7 720-hour month at that rate is $1,864.80 before disk, network, tax and idle leakage. This is a calculator example, not authorization or a guaranteed rate. AMD credits are non-cash and approval/expiry-specific.


## 16. Capital Desk — no-dilution loan and currency-risk assistant

The module is specified in docs/finance/PRIVATE_SHARE_COLLATERAL_AND_FX_TREASURY_RISK_RU_2026-12-03.md and tracked by Miniature issue #30.

It models, without executing:
- company valuation vs shareholder-owned share value vs lender-accepted pledged collateral;
- collateral needed for a €2.5m target at lender-specific LTV/haircuts;
- personal shareholder debt vs holding-company loan vs corporate ABL and documented on-lending;
- LIAA/EIC grant-only/EuroHPC/customer contracts/receivables as no-dilution financing routes;
- EUR/JPY/USD all-in funding costs with base-rate, lender spread, fees, FX forwards and hedge basis;
- yen appreciation, BOJ rate repricing, margin and cash-flow mismatch stress.

The company cannot simply pledge its own issued shares as its own asset. A shareholder may pledge their shares; that normally creates personal/holding-company exposure and does not automatically give the startup unrestricted cash.

Use JPY debt only when JPY revenue or a robust fully priced hedge supports it. A model that sells yen for carry is paper-only; the live product will not connect to a broker, open a short or convert treasury.


## 17. Krypton Unified Fee Router and Voice Spend

See the dedicated specification: docs/payments/KRYPTON_UNIFIED_FEE_ROUTER_AND_VOICE_SPEND_RU_2026-12-03.md and implementation issue #31.

Krypton consolidates compute, model/API, storage/network, chain gas, swap/bridge, card and FX costs in the existing canonical Miniature usage ledger. Voice commands compile to typed, capped SpendIntents and display recipient, amount, asset, chain, full fees, slippage and expiry for separate user authorization.

V0 does not issue a transferable KRYPTON token. It uses an EUR-denominated internal usage/budget ledger plus existing supported assets/provider rails. Internal units are non-transferable usage accounting, not an investment token, deposit, redemption promise or fixed-peg asset. Public token issuance remains deferred pending explicit product necessity and legal classification.

Technical adapters: Solana Kora fee payer, ERC-4337 Paymaster and x402 agent/API pay-per-call. Sponsoring gas makes the user's experience gasless but moves the cost to a capped sponsor pool; it does not eliminate the cost. Fiat/card rails are supplied by licensed issuer/PSP partners only.

Scope is P0 docs/mock/read-only; then local/devnet/sandbox tests. No custody, transfer, swap, bridge, fiat off-ramp, card issue, wallet signing, mainnet transaction or provider spend.


## 18. Production & Licensing Marketplace

See the dedicated contract: \`docs/marketplace/KRYPTON_PRODUCTION_AND_LICENSING_MARKETPLACE_RU_2026-12-03.md\`.

Krypton can generate original, independently branded alternatives to expensive business and developer products, verify their quality and provenance, and offer them as hosted rentals, subscriptions, usage-based APIs, commercial licences, white-label packages, self-host/source licences or custom production.

Core products:
- Creative production kits: ads, video, audio, subtitles and localisation.
- Ready-to-use AI workflow packs that run on the existing Miniature Task DAG.
- Mini-apps, micro-SaaS, APIs, UI kits, SDK adapters and tested developer components.
- Business packs and approved creator/media assets with clear licence terms.

Every listing requires:
1. immutable asset/version hash and provenance;
2. model, source asset, open-source and third-party licence evidence;
3. human contribution and rights/consent record;
4. independent quality/security evidence;
5. actual production and per-use cost manifest from the canonical Miniature usage/cost ledger;
6. an exact rental/commercial/white-label/self-host entitlement.

Pricing must include inference/GPU, external tools, licensed inputs, human production and QA, packaging, hosting, support, taxes, payment fees, creator share and refund reserve. Credits are non-cash and expire; they do not prove sustainable gross margin.

Reuse #22/#31 for cost and spend, #23 for media, #24/#32 for voice/Laya, #25 for approved memory, #28 for quality benchmarking and Studious for canonical Web3 payment evidence. The marketplace adds only a bounded catalogue, asset provenance and licence-entitlement domain; it does not add a scheduler, evaluator or financial ledger.

V0 is fixture/catalogue-only. Do not copy competitors' protected work, imply official affiliation, reuse customer content without explicit separate permission, promise copyright in unreviewed AI-only output or issue a transferable token. Paid marketplace checkout, seller payouts, global entities and X crypto advertising remain blocked on legal, tax, rights, security and provider approvals.
