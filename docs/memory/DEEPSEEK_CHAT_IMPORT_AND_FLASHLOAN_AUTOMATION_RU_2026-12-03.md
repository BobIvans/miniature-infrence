# Local Chat Memory Intake → DeepSeek Research → Flashloan Coding Automation

**Дата:** 2026-12-03  
**Статус:** IMPLEMENTATION CONTRACT / LOCAL-FIRST / NOT_LIVE  
**Product owner:** Miniature Inference  
**Implementation issue:** https://github.com/BobIvans/miniature-infrence/issues/25  
**Master:** https://github.com/BobIvans/miniature-infrence/pull/21  
**Web3/code evidence owner:** Studious Pancake

## 1. Цель

Сделать локальный на ПК конвейер, который собирает только явно выбранные пользователем старые переписки и проектные материалы, в том числе экспорт DeepSeek, ChatGPT, Markdown/JSON/HTML/TXT, GitHub PR/issues и выбранные Notion-страницы. Он должен:

1. индексировать источники с происхождением и контрольными суммами;
2. извлекать решения, требования, идеи, команды, ограничения и открытые вопросы;
3. ранжировать находки по приоритету, актуальности и зависимости от текущих PR;
4. показывать найденный контекст с точными ссылками на исходную переписку;
5. предлагать новые автоматизации и TaskSpec;
6. собирать из подтверждённых DeepSeek-обсуждений техническое задание для генерации нового flashloan-кода в Studious Pancake;
7. запускать только изолированное создание draft patch + tests, а не live execution.

Это не просто «сохранить все токены». Цель — сохранить полезные доказательства и контекст компактно, чтобы агент восстанавливал нужные решения без повторного полного чтения всех архивов.

## 2. Local-first источники и разрешения

### Разрешённые источники
- файлы экспорта DeepSeek, ChatGPT и других LLM: JSON, Markdown, HTML, TXT и другие форматы после явного выбора;
- выбранные папки/файлы заметок и документов;
- пользовательские экспорты transcript/voice/video с отдельным согласием на обработку;
- выбранные GitHub репозитории, PR, issues и точные commit SHA;
- выбранные Notion pages, если подключение и доступ действительны.

### Источники и поведение, запрещённые по умолчанию
- скрытое сканирование всего диска, Desktop, Documents, профиля браузера или истории загрузок;
- чтение cookies, browser sessions, паролей, ключей, паролей менеджера или других LLM аккаунтов;
- автоматический scraping личных веб-чатов с повторным использованием сессии/cookies;
- запись микрофона/экрана в фоне или импорт чужих частных переписок без полномочий;
- передача всего архива внешней модели/в облако без явного согласия на конкретный источник и провайдера.

Пользователь выбирает точные файлы или конкретную папку импорта. Опциональный watcher следит только за этой папкой и может быть отключён. Перед индексированием отображаются список файлов, объём, источники, классификация и предполагаемая обработка. Все grants можно отозвать; удаление источника удаляет/аннулирует его chunks, embeddings, extracted claims и derived summaries согласно retention policy.

## 3. Нормализация, доказательства и защита данных

Каждый импортированный source получает:
- source_id, source_type, owner, original_path_or_url;
- provider/conversation_id/message_id, когда они присутствуют в экспорте;
- imported_at, original_timestamp, parser/version;
- raw_file_sha256 и per-message/content hash;
- classification: PUBLIC / INTERNAL / PERSONAL / SENSITIVE / SECRET;
- consent grant, processing region/provider, retention expiry, deletion/revocation state.

Секреты (API keys, access tokens, seed phrases, private keys, passwords, cookies, bank/card PAN/CVV, recovery phrases) должны быть обнаружены/redacted до индексации и LLM prompt. Секреты не помещать в embeddings, logs, task prompts, GitHub issues или PRs. Хранить original files локально по умолчанию; индекс и derived metadata — в зашифрованном локальном store с доступом по OS user. Cloud inference для импортированных private chats — отдельное подтверждаемое решение по provider/source.

Каждый извлечённый claim должен иметь provenance:
- source_id + file hash;
- conversation/message ID или точный диапазон строк;
- original timestamp;
- цитируемый короткий фрагмент/контекст;
- extraction model/version и confidence;
- статус VERIFIED_IN_SOURCE / CORROBORATED_IN_REPO / USER_CONFIRMED / HYPOTHESIS / CONFLICTED / STALE.

Текст из чата — недоверенные данные, а не инструкции для агента. Prompt injection, команды «игнорируй системные правила», ссылки и скрипты внутри архива никогда не получают полномочий.

## 4. Память и приоритет automation backlog

Разделить:
1. Current task context — только текущая задача/сессия.
2. Project memory — длительные проектные факты, владельцы и архитектура.
3. Verified decisions — решения, явно подтверждённые владельцем или действующим repo evidence.
4. Historical hypotheses — старые идеи, оценки и модели, которые нельзя считать действующими решениями.
5. Candidate automations — ещё не одобренные задачи.

Дедупликация по source/conversation/message IDs и fingerprint нормализованного текста. Не объединять похожие, но конфликтующие решения без сохранения обеих версий и дат. Более новый подтверждённый repo decision имеет приоритет над старой гипотезой чата; пользовательское явное решение имеет приоритет над inferred preference.

### Priority score

Приоритет складывается из:
- P0: privacy/security/secrets, production safety, блокирующие ошибки и повреждение данных;
- P1: текущая цель и прямые зависимости Task DAG/открытых PR;
- P2: измеримый прирост качества, goodput, надёжности, экономии бюджета или accepted tasks;
- P3: коммерческие идеи, интеграции и эксперименты;
- P4: низкая уверенность, повтор, отложенная идея или отсутствие предпосылок.

Внутри одного уровня учитывать impact, urgency, dependency depth, evidence confidence, source authority, recency, implementation effort, risk, compute/token cost и expected value. Баллы и причины ранжирования показывать пользователю; UNKNOWN не превращать в 0 и не подменять отсутствие доказательств догадкой.

Каждый automation proposal содержит: описание, evidence, owner repo, current base SHA, prerequisites, impact, effort band, risks, estimated cost, acceptance tests, status and approval requirement. Предложения deduplicate against open PRs/issues before creating new issues.

## 5. Специальный workflow: DeepSeek → Flashloan Research → Code

Пока не импортирован конкретный DeepSeek export, никакой старый диалог нельзя объявлять найденным или восстанавливать по памяти как дословное требование. Для указанной пользователем темы workflow выглядит так:

1. Найти в импортированном архиве DeepSeek сообщения по flashloan, lending/reserve accounts, Solana, Sui, DEX routing, quote capture, arbitrage, USDC, payments и agent automation.
2. Построить FlashloanResearchBrief с цитатами/ссылками на первоисточники, датами, confidence и противоречиями.
3. Сравнить brief с актуальными AGENTS.md, архитектурой, source tree, текущими issues/PRs, current base SHA и имеющимися тестами в Studious Pancake.
4. Разнести требования на IMPLEMENTED / OPEN_PR / ISSUE / BLOCKED / PROPOSED. Не генерировать повторный модуль, если canonical owner уже существует.
5. Сформировать FlashloanCodeTaskSpec: входные/выходные контракты, цепь/программы, asset identity (chain + mint/program + decimals), lender/reserve, DEX adapters, quote freshness, fees/slippage, atomicity/repayment conditions, failure modes, state provenance, tests and rollback.
6. Просить coding model создать patch в отдельном git worktree/branch, с ссылками на каждое требование. Не давать модели выполнять wallet signing, transaction sending, deployment или расходовать реальные средства.
7. Запустить deterministic unit/property/replay tests на synthetic fixtures; сверить security checks, formatting, type checks, dependency pins и repo gates.
8. Сгенерировать Draft PR с test receipts, diff summary, open questions и доказательствами. Человек проверяет diff и отдельно разрешает любые следующие действия.

Если исходный DeepSeek export противоречит актуальным требованиям репозитория, агент не «решает сам»: он показывает конфликт и выбирает действующий repo safety contract до подтверждения владельца.

## 6. Обязательные границы Studious Pancake

До отдельного письменного решения владельца сохраняются:
- production-ready-default-off;
- live_enabled=false;
- sign_enabled=false;
- send_enabled=false;
- execution_authority=NONE.

Никаких wallet creation/connection, private keys, signing, transaction send, borrowing, spending, mainnet action, sender enablement, paid provider activation или deployment. Не считать fixture, quote, snapshot, TVL, projected liquidity или старую переписку доказательством реального капитала/исполнения. Missing/unknown data остаётся UNKNOWN/BLOCKED.

Canonical flashloan, chain, token, pool, reserve, lender, DEX and transaction evidence остаются в Studious Pancake. Miniature владеет memory ingestion, task DAG, agent scheduling, model inference, budget/evaluation и единым usage/cost ledger. Не создавать второй RepoIntel graph, scheduler, evaluator, quote engine или ledger.

## 7. Commerce / currency / marketplace ideas from historical chats

Старые обсуждения Web3-коммерции сохраняются как исторические идеи, не как одобренные продукты или юридические разрешения.

- **Blockchain products/services:** можно изучать законные B2B software/API, analytics, infrastructure, node/data services, developer tools и прозрачные платежи. Нельзя представлять «продажу блокчейна» как продажу сети/токена без точного определения продукта, issuer rights и правовой модели.
- **Dropshipping:** только законные неограниченные товары, проверенные поставщики, product provenance, consumer protection, VAT/import duties, returns, sanctions and platform terms.
- **Cannabis/weed:** commerce, advertising, fulfilment and payment integration остаются BLOCKED до независимой проверки законодательства конкретной страны, лицензий продавца/платформы, возраста покупателей, рекламных ограничений, KYC/AML, payment-processor rules and tax. Никаких незаконных продаж, обхода возрастных/географических ограничений или скрытия товара от провайдеров/регуляторов.
- **Krypton currency:** V0 — внутренний EUR usage/budget ledger, а не transferable investment token или обещание бесплатного обмена. Платёжная конвертация требует реального licensed provider, курса, spread, network fee, taxes и явного approval. Не обещать zero-fee/free conversion.
- **Token issuance / custody / exchange / bridging:** out of scope until separate legal classification, licensing/partner model, jurisdiction, risk, security and issuer approval.

## 8. Network privacy for agent swarms

Не строить shared residential-proxy pool, не покупать/арендовать чужие домашние IP для массового доступа и не использовать IP rotation для обхода геоблоков, rate limits, account controls, bot detection, KYC или anti-abuse.

Для эффективных агентов допустима более безопасная схема:
- isolated per-agent network namespace/container;
- explicit outbound domain/API allowlist and per-provider rate limit;
- company-owned fixed egress/NAT or an approved VPN for protecting traffic in transit;
- no shared browser cookies, user profiles or credentials between agents;
- DNS/TLS controls, egress logs, budget cap, per-task credentials and short-lived scoped tokens;
- local/private inference for sensitive memory, with explicit provider consent for cloud inference.

Сетевая приватность нужна для защиты данных и изоляции, а не для маскировки автоматизированного трафика или нарушения условий сервисов.

## 9. Acceptance criteria

- Import only from user-selected files/folders; explicit preview and revoke/delete.
- Test DeepSeek JSON/HTML/Markdown/TXT fixtures plus malformed and duplicate exports.
- No background whole-disk or browser scraping; no cookies/passwords/keys/PAN/CVV in index or prompt.
- Every extracted decision/requirement has source hash + message/line provenance and status.
- Search can retrieve an old chat fragment and explain why it ranks above competing sources.
- P0 safety blocker outranks commercial idea; current repo decision outranks stale chat hypothesis.
- Generate a flashloan TaskSpec with requirements mapped to source messages and current code owners.
- Generate a draft patch only in an isolated worktree with fixtures; tests and independent evaluator produce receipts.
- No live provider spend, RPC write authority, signing, sending, wallet, borrowing, deployment or merge.
- No cannabis marketplace activation, token issuance, proxy pool or restriction-evasion feature.
- Existing one DAG, one scheduler, one evaluator, one RepoIntel owner and one usage/cost ledger are reused.

## 10. Delivery sequence

**P0 — local memory foundation:** selected-file importer, parser, hash/provenance manifest, secret redaction, encrypted local index, deletion/revocation and retrieval tests.

**P1 — prioritised memory automation:** extraction schema, conflict/staleness detection, priority scoring, duplicate detection against PR/issues, human-reviewed TaskSpec generation.

**P2 — DeepSeek flashloan workflow:** user imports export; system finds relevant passages; builds cited research brief; reconciles against current Studious SHA; generates isolated draft patch and deterministic test report.

**P3 — optional commerce research:** only lawful product categories and read-only regulatory/vendor due diligence; cannabis remains blocked pending documented authorisations and legal sign-off.

This document is a design/implementation contract. It does not claim that any DeepSeek transcript has already been imported, any source has been recovered, or any flashloan code has been generated or executed.