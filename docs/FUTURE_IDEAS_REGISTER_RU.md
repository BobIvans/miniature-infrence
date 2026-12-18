# Реестр будущих идей — НЕ ДИСПАТЧИТЬ

**Состояние:** FUTURE / HOLD  
**Дата среза:** 2026-12-15  
**Правило:** идеи сохраняются для последующего отбора, но не являются разрешением на реализацию.

## 1. Что есть в репозитории сейчас

- 25 INF work packages — все в статусе `proposed`.
- 15 MVP work packages — все в статусе `proposed`; часть пересекается с INF.
- 57 legacy packages в старом архивном backlog.
- До очистки было 69 открытых PR: 68 Draft и 1 обычный открытый PR. Все 68 прежних PR закрыты как FROZEN, ветки/коммиты сохранены; открыт только cleanup PR #126.
- 42 файла в `main`.

Эти числа описывают накопленные документы/предложения, а не 109 независимых готовых задач. PR и backlog могут описывать одни и те же функции. Ничего из этого не диспетчеризируется автоматически. Закрытые PR можно найти в [истории закрытых PR](https://github.com/BobIvans/miniature-infrence/pulls?q=is%3Apr+is%3Aclosed); их закрытие не удаляло ветки или коммиты.

## 2. Сжатая карта всех направлений

### A. Ядро агентной фабрики
- Единая цель и граф задач с зависимостями.
- Task ledger, event log, leases, heartbeats, fencing, retries и recovery.
- Capability registry, worker adapters и изолированные worktrees.
- ChangeIntent до записи, diff validation после записи.
- Budget governor, limits, rate/concurrency control, cancellation и emergency stop.
- Один интеграционный writer и один независимый evaluator.

### B. Инференс и вычислительная среда
- Универсальный hardware fingerprint и versioned capability manifest.
- Размещение и совместимость выбранной модели с четырьмя ускорителями.
- Один primary inference runtime; альтернативы — отдельные benchmark lanes.
- Scheduler, continuous batching, cache/prefix reuse, chunked prefill, KV management.
- Kernel profiling, graph capture, quantization/speculative decoding только при точной поддержке.
- Host RAM/NUMA/PCIe/NVMe и multi-accelerator communication.
- Cost-aware placement, workload queue и GPU admission.

### C. Измерение качества и эффективности
- Реальный coding-task corpus и deterministic replay.
- Метрики committed output отдельно от input/cache/prefill/rejected drafts.
- TTFT/ITL, p50/p95/p99, throughput, utilization, memory, cost.
- Тесты качества кода, reasoning, tool calls и многошаговой работы.
- Solo vs swarm сравнение; accepted patches/tasks per dollar.
- A/B ablations, profiler evidence, rollback и regression gates.

### D. Контекст, знания и инструменты
- RepoIntel retrieval из существующего canonical graph.
- Source-linked context packs и история решений.
- RAG/hybrid search/reranker для внешних фактов.
- Code-mode / programmatic tool calling, lazy tool discovery.
- Tool result caching с provenance и invalidation.
- Context compaction, observation masking и prefix alignment.
- Parser coverage и dependency/capability discovery.

### E. Самообучение и надёжность
- Verified skills/playbooks, memory provenance и retrieval.
- Извлечение успешных паттернов из проверенных задач.
- Синтетические задачи и distillation/adapter tuning — лишь после quality gate.
- Formal verification/SMT/property-based tests для подходящих задач.
- Supply-chain security, sandboxing, permissions, audit and data retention.
- Recovery, chaos/fault injection, evaluator independence.

### F. Операторский интерфейс и ввод
- Единый command center: задачи, статусы, PR, тесты, затраты.
- Голосовой ввод и RU/EN transcript-to-task.
- Browser/Chrome observation только с явным consent и видимыми границами.
- Импорт выбранных документов/экспортов и персональный knowledge search.
- Local desktop companion, notifications и safe approval cards.
- Multimodal/media/wearable интерфейсы — отложенные продуктовые идеи.

### G. Compute sourcing и бизнес-направления
- Локальные и облачные compute nodes, provider adapters и scheduling.
- Grants, startup credits, institutional partnerships и cost runway.
- SaaS/agent-as-a-service, subscriptions, tenant isolation и billing.
- Creator/media automation, eSIM/connectivity, industrial knowledge products.
- Web3/DePIN/RWA и прочие регулируемые verticals — отдельный discovery track, не часть inference MVP.

## 3. Отбор из этого каталога

Идея может стать задачей только после того, как владелец укажет:

1. какую конкретную пользовательскую/техническую проблему она решает;
2. почему существующая функция или RepoIntel owner не покрывает её;
3. измеримый acceptance test;
4. зависимости, стоимость и срок/лимит;
5. разрешённые репозитории, файлы, инструменты и data boundaries;
6. ответственного evaluator и rollback.

Идеи с неясной выгодой, дублирующие функции или не имеющие теста остаются в FUTURE либо удаляются на следующем triage.

## 4. Что намеренно не является текущей целью

- Максимальное число агентов или бесконечная генерация.
- Одновременная реализация всех продуктовых вертикалей.
- Набор из нескольких competing task orchestrators, ledgers, memory stores или inference engines.
- Самостоятельный выбор агентами новых проектов из открытых PR.
- Автоматический merge, облачные траты или запуск GPU без owner approval.
- Сохранение старых model/hardware-specific recipes в active instructions.

**Ключевое правило:** одна утверждённая цель → один ограниченный DAG → один интегратор → один evaluator → один сжатый PR на workstream.


## Сохранённые первичные материалы

- [Исходный материал: мобилизация глобального капитала и финансирование AI-инфраструктуры](future_ideas/CAPITAL_MOBILIZATION_AI_INFRASTRUCTURE_SOURCE_2026-12-18_RU_ZH.txt) — полный текст сохранён без редактирования, сокращения, перевода или проверки содержащихся в нём утверждений. Это архив идей, а не утверждённое архитектурное решение или разрешение на реализацию.


## Дополнительный bull case

- [Open Intelligence Evolution Network — Bull Case (RU)](future_ideas/OPEN_INTELLIGENCE_EVOLUTION_NETWORK_BULL_CASE_RU.md) — сценарная модель дополнительного капитала, реальные ограничения гарантий, позиционирование продукта и путь к первым сделкам. FUTURE / RESEARCH ONLY.


## Global wealth-backed AI credit research

- [OIEN — Global Wealth-Backed AI Credit Network (RU)](future_ideas/OIEN_GLOBAL_WEALTH_BACKED_AI_CREDIT_BULL_CASE_RU.md) — продолжение OIEN bull case: технологический рост спроса, частное обеспечение, государственное снижение риска, союзный капитал и сценарии кредитного масштабирования. FUTURE / RESEARCH ONLY.

## Извлечённые вопросы и единая модель капитала OIEN

- [OIEN — Extracted Founder Thesis & Multi-Rail Capital Bull Case (RU)](future_ideas/OIEN_USER_QUESTIONS_AND_MULTI_RAIL_CAPITAL_BULL_CASE_RU.md) — извлечение 14 исходных вопросов, фильтр сильных/слабых идей AI, ранжирование направлений, multi-rail структура капитала, проверка гипотезы $20T × 70% = $14T, сценарии годового дополнительного финансирования и позиционирование OIEN. FUTURE / RESEARCH ONLY; не является задачей active inference.

## Open Government Abundance & Resilience Flywheel

- [Open Government Abundance & Resilience Flywheel (RU)](future_ideas/OPEN_GOVERNMENT_ABUNDANCE_STABLECOIN_DOLLAR_FLYWHEEL_RU.md) — дословно сохраняет новую формулировку основателя и объединяет её с прежними идеями о федеральном фонде, стейблкоинах, долларовых расчётах, многоуровневом капитале, оборонно-промышленной устойчивости, публичной прозрачности и OIEN. Отделяет риторику unlimited abundance от реальных бюджетных, правовых и физических ограничений. FUTURE / RESEARCH ONLY.


## OIEN — финансовый институт и модель капитала 2027–2028

- [OIEN — Financial Institution Blueprint & 2027–2028 Bull-Case Model (RU)](future_ideas/OIEN_FINANCIAL_INSTITUTION_BLUEPRINT_2027_2028_BULL_CASE_RU.md) — первая версия архитектуры федеративного финансового института, формулы капитала/залога/гарантий/DSCR/net-new investment, демонстрационный $1B capital stack, методы оценки Facility и OIEN, условные сценарии funding на конец 2027 и 2028 годов, ограничения и backlog из 12 последующих исследовательских итераций. FUTURE / RESEARCH ONLY; не создаёт active workstreams.


## OIEN — глобальные капитал-рейлы и $20T ceiling map

- [OIEN — Global Capital Rails, Incentive Design & the $20T Ceiling Map (RU)](future_ideas/OIEN_GLOBAL_CAPITAL_RAILS_20T_CEILING_MAP_RU.md) — полный каталог финансовых инструментов, стимулов для инвесторов и компаний, модельных диапазонов по каждому каналу, правила против двойного счёта, корректировка $20T цели, проверка старых агрессивных гипотез, worst-case safeguards и тезиса о США как якоре глобального финансово-технологического слоя. FUTURE / RESEARCH ONLY.
- [OIEN Founder Request Stream — Raw Source Capture](future_ideas/OIEN_FOUNDER_REQUEST_STREAM_2026-12-18_RU_EN.txt) — дословное сохранение двух последних стратегических запросов основателя. Оригинальный архив 28-сообщенного диалога остаётся отдельным и неизменённым.


## OIEN — Global Capital Operating System Moonshot

- [OIEN — Global Capital OS Moonshot (RU)](future_ideas/OIEN_GLOBAL_CAPITAL_OS_MOONSHOT_2027_PLUS_RU.md) — амбициозная концепция США как якоря глобального финансово-технологического слоя: 15 engines, новые финансовые продукты, demand aggregation, collateral mobility, AI productivity receivables, energy-to-compute finance, National Abundance Balance Sheet, сценарная карта wealth unlock и 20 future research workstreams. FUTURE / RESEARCH ONLY.


## OIEN — $5T Liquidity Readiness & Zero-Rate Access Auction

- [OIEN — $5T Liquidity Readiness & Zero-Rate Access Auction (RU)](future_ideas/OIEN_5T_LIQUIDITY_READINESS_AND_ZERO_RATE_AUCTION_RU.md) — государственная roadmap-модель: cash vs callable credit vs collateral vs guarantees, проверка идеи $5T неиспользуемых средств, reverse auction минимальной публичной субсидии для ограниченного zero-rate кредитования, 2027–2028 миссии, KPI и параллельные исследовательские треки. FUTURE / RESEARCH ONLY.


## OIEN — Global Financial Infrastructure 2.0 and confidential capital network

- [Global Financial Infrastructure 2.0 — U.S. Pitch, Confidential Capital Network & Swiss-Style Zero-Rate Design (RU)](future_ideas/OIEN_GLOBAL_FINANCIAL_RESET_2_US_PITCH_CONFIDENTIAL_CAPITAL_NETWORK_RU.md) — конфиденциальная маршрутизация частного капитала, public accountability без раскрытия приватных портфелей, circular capital / Capital-Class Efficiency, уточнение швейцарской ставки 0%, идея $2T TGA и альтернативные резервы, долларовая инфраструктура, 0% borrower-rate auction, быстрые пилотные фазы и stakeholder value proposition.
- [Founder Request 6 — полный исходный текст](future_ideas/OIEN_FOUNDER_REQUEST_6_GLOBAL_RESET_ZERO_RATE_TGA_PRIVACY_RAW.txt) — полный архив сообщения об идее Global Financial Reset 2.0, private-data protection, SNB, $2T TGA, Пентагоне и расширении стратегии OIEN.


## OIEN — $2T liquidity, public exit rails and Confidential Capital Graph

- [OIEN — $2T Liquidity, Public Exit Rails & Confidential Capital Graph](future_ideas/OIEN_2T_LIQUIDITY_PUBLIC_EXIT_AND_CONFIDENTIAL_CAPITAL_GRAPH_SIDEQUEST_RU.md) — отдельный side quest по разделению TGA и инвестиционного фонда, законному выходу из технологических акций, федеральному налоговому режиму, возможной программе citizen liquidity / tax deferral, integrity controls против circular financing, Confidential Global Capital Graph, defense-industrial resilience и allied technology leadership. Уточняет, что $2T TGA нельзя считать капиталом для покупки tech stocks; выделяет законодательные и налоговые вопросы, а также восемь независимых future research tracks. FUTURE / RESEARCH ONLY; не создаёт active workstreams и не меняет утверждённые цели репозитория.


## OIEN — National Technology Capital Market & Public Portfolio Monetization

- [OIEN — National Technology Capital Market & Public Portfolio Monetization](future_ideas/OIEN_NATIONAL_TECHNOLOGY_CAPITAL_MARKET_AND_PUBLIC_PORTFOLIO_MONETIZATION_RU.md) — отдельный будущий Rail D: государственный технологический портфель, добровольный публичный инвестиционный инструмент, первичное финансирование новых выпусков, продажа принадлежащих фонду активов, collateralized borrowing и капитал-рециклинг. Разделяет market cap, AUM, free float, trading turnover, borrowing base, sale proceeds и appropriated spending authority; анализирует масштаб $1T/26h, market impact, 31 U.S.C. §323/§3302, market-manipulation boundaries и safeguards против leverage loop. FUTURE / RESEARCH ONLY; не создаёт действующий фонд, торговую программу, заём или право удерживать/расходовать выручку.


## OIEN — Global Financial System 2.0: Master Money-Tools Atlas & Public Abundance Compact

- [Global Financial System 2.0 — Master Money-Tools Atlas & Public Abundance Compact](future_ideas/OIEN_GLOBAL_FINANCIAL_SYSTEM_2_MASTER_MONEY_TOOLS_AND_PUBLIC_ABUNDANCE_COMPACT_RU.md) — сводный каталог 148 финансовых и капитальных инструментов: equity, debt, institutional pools, public grants/procurement, guarantees, insurance, tax incentives, collateral, repo, securitization, leasing, trade finance, offtake, international/multilateral capital, stablecoin/tokenization, IP/royalties, public asset recycling и secondary markets. Разделяет источник денег, риск, ликвидность, спрос, цифровой расчёт и рециклинг; содержит capital-stack example, формулы net-new/public cost, текущие американские агентские каналы и policy-vision Open Government Abundance & Resilience с условной $1T/10-year moonshot, не обещанием. FUTURE / RESEARCH ONLY.
- [Founder Request 7 — raw capture](future_ideas/OIEN_FOUNDER_REQUEST_7_GLOBAL_MONEY_TOOLS_AND_PUBLIC_ABUNDANCE_RAW.txt) — исходная формулировка запроса об инструментах привлечения капитала и публичных целях.


## OIEN — Global Financial System 2.0: Zero-Rate, Productivity-Backed Capital & $3T / $4T Moonshot

- [Global Financial System 2.0 — Zero-Rate, Productivity-Backed Capital & Currency Stability ($3T / $4T, EN)](future_ideas/OIEN_GLOBAL_FINANCIAL_SYSTEM_2_ZERO_RATE_PRODUCTIVITY_BACKED_CAPITAL_3T_4T_2027_2028_EN.md) — English master-policy research: $3T 2027 / $4T 2028 as unvalidated gross verified network-enabled financing-throughput moonshot, not new public cash or net-new investment; SNB 0% vs Fed independence, targeted zero-borrower-rate auctions, productivity-backed revenue, inflation/FX/fiscal/collateral stabilizers, 18 capital rails, high-risk ideas redesigned with safeguards, public mission language and complete blocker register. FUTURE / RESEARCH ONLY.
- [Founder Request 8 — raw capture](future_ideas/OIEN_FOUNDER_REQUEST_8_GLOBAL_3T_4T_ZERO_RATE_STABILITY_RAW.txt) — original prompt preserved separately.


## OIEN 3.0 — Citizen-Governed Capital, Federal Direct Democracy & $110T Abundance Compact

- [OIEN 3.0 — Citizen-Governed Capital, Federal Direct Democracy & the $110T Abundance Compact (EN)](future_ideas/OIEN_3_CITIZEN_GOVERNED_CAPITAL_DIRECT_DEMOCRACY_4T_5T_110T_2040_EN.md) — latest strategic continuation: $4T 2027 / $5T 2028 gross verified financing-throughput moonshot ($9T arithmetic total) plus a separate conditional $1T stretch tranche; $110T cumulative whole-economy capital-throughput ambition through 2040; Swiss-inspired but U.S.-constitutional direct-democracy pathway; digital citizen petitions and hearing triggers; proposed 45% chamber-signature threshold for hearings only; potential Article V route to binding national initiative/referendum; bounded Citizen-Directed Innovation Envelope; IRS/0%-rate distinctions; government-owned asset collateral and debt accounting; orderly public-asset divestment; full legal, macro, cyber, fiscal and market-integrity problem register. FUTURE / RESEARCH ONLY.
- [Founder Request 9 — raw capture](future_ideas/OIEN_FOUNDER_REQUEST_9_CITIZEN_DEMOCRACY_4T_5T_110T_RAW.txt) — original founder prompt preserved separately.
