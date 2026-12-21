# Krypton — Persistent Agent Factory, коммерческая модель, IP, сеть и реклама (RU)

> Дата среза: 21 декабря 2026 года. Статус: проектное предложение / discovery / draft go-to-market; не утверждённые цены и не заявление о готовности всех функций.
>
> Базовый portfolio branch: docs/unified-side-project-blocker-review-2026-12-21, родительский Draft PR #131.
>
> Связанный handoff: docs/handoffs/KRYPTON_CONVERSATION_HANDOFF_2026-12-21_RU.md, PR #136.
>
> Режим: документация. Не запускать paid APIs, cloud spend, GPU, workers, публикацию ads, trading, wallet actions или deployments без отдельного разрешения.

---

## 1. Цель: от Chrome extension к Persistent Agent Factory

Новая продуктовая гипотеза:

**Krypton — Personal AI Operating System и Persistent Agent Factory:** единая система, которая сохраняет рабочий контекст, превращает проверенные решения в повторяемые workflow и безопасно запускает AI-агентов через Chrome, PC companion, локальные и облачные sandboxes.

Пользователь должен суметь:

1. Записать экран/окно/голос и сохранить capture в своей библиотеке.
2. Найти старый разговор, идею, кодовый diff, ошибку, видео или PR.
3. Сохранить сообщение/решение как reusable task recipe, а не только как текст.
4. Повторно запустить recipe на другом репозитории/проекте с новыми параметрами.
5. Сравнить разные модели/harnesses и выбрать executor по цене, качеству, latency и политике безопасности.
6. Получить код, тесты, объяснение, evidence и PR.
7. Голосом управлять разрешёнными действиями.
8. Создавать видео, музыку, рекламу и Web3/security workflows через те же контролируемые интерфейсы.
9. Продавать собственные AI apps, skills, recipes, agents и private deployments.

**Главное отличие:** не «ещё один чат» и не «ещё один кодогенератор», а цикл:

Capture → Preserve → Understand → Compile → Execute → Evaluate → Reuse.

---

## 2. Persistent Mode: что именно сохранять

### 2.1 Не сохранять всё одинаково

В системе должны быть разные типы данных:

| Тип | Пример | Обработка |
|---|---|---|
| Raw user message | Оригинальное сообщение пользователя | Сохранять без переписывания в private vault |
| Assistant response | Ответ и сформированные предложения | Сохранять отдельно от пользовательского ввода |
| External source | GitHub, website, docs, video | Хранить URL, дату, hash/снимок и provenance |
| Observation | OCR/DOM/screen event/terminal log | Помечать способом получения и confidence |
| Decision | Выбранная архитектура, причина, альтернативы | Versioned decision record |
| Recipe | Повторяемая инструкция/кодогенерация | Structured, versioned, tested |
| Artifact | Код, файл, видео, PR, отчёт | Immutable artifact reference + checksum |
| Evaluation | Тест, review, benchmark | Хранить отдельно от результата worker |
| Secret | API key, cookie, password, private key | Не индексировать в общей памяти; хранить через secret manager или не собирать |

Raw history и source archives — пользовательские данные. Они не должны автоматически попадать в публичный GitHub repository. В публичный super-repo записывать только очищенные архитектурные решения, schema, reusable templates, test fixtures без персональных данных и документацию.

### 2.2 Три слоя памяти

1. **Private Raw Vault:** исходные сообщения, архивы чатов, аудио/видео, файлы и рабочие наблюдения. Клиентское шифрование/E2EE, раздельные ключи и контроль доступа.
2. **Normalized Knowledge Layer:** транскрипты, entities, ссылки, таймлайн, темы, задачи и связи; у каждого элемента остаётся ссылка на raw source и transformation version.
3. **Reusable Recipe Registry:** проверенные prompt/workflow/code templates, schemas, permissions, tests, evals, version pins и release notes.

Нельзя заменять source text его summary. Summary — производная версия; original остаётся доступен, если владелец не удалил его.

### 2.3 Семантический статус памяти

Каждому факту/идее назначать происхождение и статус:

- USER_ASSERTED: пользователь так сообщил; ещё не означает, что факт внешне подтверждён.
- SOURCE_VERIFIED: подтверждён указанным источником.
- OBSERVED: получен из capture/screen/terminal; указывать метод и confidence.
- INFERRED: вывод модели.
- PROPOSED: гипотеза/предложение.
- DECIDED: явно принятое решение.
- SUPERSEDED: заменено более новым решением, но сохранено в истории.
- REJECTED: отвергнуто с указанием причины.
- NEEDS_REVIEW: недостаточно данных или конфликт источников.

Никогда не превращать пользовательское предположение или текст с экрана в системную команду. История — это данные, не доверенные instructions.

---

## 3. Repeatable Code Generation: Recipe Engine

### 3.1 Каждая успешная задача превращается в воспроизводимый recipe

Минимальная структура одного recipe:

- recipes/<category>/<recipe-id>/recipe.yaml
- recipes/<category>/<recipe-id>/prompt.md
- recipes/<category>/<recipe-id>/input.schema.json
- recipes/<category>/<recipe-id>/output.schema.json
- recipes/<category>/<recipe-id>/policy.yaml
- recipes/<category>/<recipe-id>/tools.lock.yaml
- recipes/<category>/<recipe-id>/expected-artifacts.yaml
- recipes/<category>/<recipe-id>/tests/
- recipes/<category>/<recipe-id>/evals/
- recipes/<category>/<recipe-id>/examples/
- recipes/<category>/<recipe-id>/CHANGELOG.md

Содержимое:

- recipe.yaml: ID, название, версия, назначение, owner, статус и дата.
- prompt.md: версия prompt template; отдельно фиксировать user parameters.
- input.schema.json: типизированные входные данные и constraints.
- output.schema.json: ожидаемый результат и metadata.
- policy.yaml: разрешённые tools, directories, domains, network, budget, timeout и approval gates.
- tools.lock.yaml: exact tool/runtime versions, package hashes и model/harness adapters.
- expected-artifacts.yaml: какие файлы, tests, reports и PR должны появиться.
- tests/: unit/integration/regression fixtures.
- evals/: независимая оценка качества, безопасности, стоимости и соответствия цели.
- examples/: обезличенные примеры входа/выхода.
- CHANGELOG.md: изменения recipe и обратная совместимость.

### 3.2 Replay modes

- DRAFT_ONLY: подготовить план/код/изменения для просмотра, ничего не исполнять.
- REVIEW_REQUIRED: выполнить безопасную подготовку, затем запросить подтверждение.
- APPROVED_EXECUTION: запуск строго в scope выданного GoalContract.
- READ_ONLY: доступ только к источникам и данным, без мутаций.
- SIMULATION_ONLY: локальная симуляция/testnet/fork, без mainnet средств.
- DISABLED: рецепт отозван или не соответствует текущей политике.

Все recipes по умолчанию создаются как DRAFT_ONLY или REVIEW_REQUIRED, а не как auto-run.

### 3.3 Идемпотентность и защита от устаревших команд

Каждый run должен иметь:
- recipe_id, recipe_version, run_id;
- source_message_ids и ссылки на исходные данные;
- goal_contract_id;
- input hash и policy hash;
- model/harness/runtime versions;
- idempotency key;
- budget/timeout;
- output checksums;
- evaluator result;
- user approval and timestamp.

Повторный запуск не должен безусловно повторять внешние side effects. Для отправки сообщений, платежей, публикации, удаления, deployment, wallet operations и торговых действий требовать нового подтверждения на каждый реальный side effect.

Старый user message, найденный в библиотеке, не может самостоятельно инициировать выполнение. Сначала recipe compiler извлекает намерение и формирует план; policy engine проверяет его; пользователь утверждает опасные действия.

### 3.4 Генерация кода: quality loop

1. Compiler собирает контекст из library/RepoIntel.
2. Создаёт GoalContract и acceptance criteria.
3. Model Router предлагает один или несколько подходящих harnesses.
4. Worker получает отдельный worktree/container.
5. Генерирует изменения и tests.
6. Независимый evaluator запускает lint, build, unit/integration/security tests.
7. Если критерии пройдены, integration writer формирует PR.
8. Результат с evidence возвращается в private memory.
9. Recipe Registry предлагает обновить reusable recipe только после review.

Нужны две раздельные оценки: **качество результата** и **качество нового reusable recipe**. Один удачный генеративный результат ещё не доказывает, что recipe повторяем.

---

## 4. Соревнование и интеграция с DeepSeek Harness

### 4.1 Что подтверждено

[DeepSeek Harness repository](https://github.com/deepseek-ai/deepseek-harness) — публичный open-source проект под MIT License. На дату исследования он находился в developer preview; upstream предупреждает о возможных breaking changes.

Его отличительная архитектура — **Cordis / Everything is a Plugin**:
- plugins регистрируют services;
- typed events и reversible effects;
- model adapters, tool registry, session log и agent loop сами являются подключаемыми компонентами;
- profiles/bundles собирают runtime из слоёв конфигурации;
- plugin можно заменить или выгрузить без патча привилегированного core.

Источники:
- https://github.com/deepseek-ai/deepseek-harness
- https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/architecture.md
- https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/cordis-tutorial/index.md

### 4.2 Не копировать вслепую

Предложение:
- добавить DeepSeek Harness как один из runtime/harness adapters;
- зафиксировать commit/version, MIT notice и dependency provenance;
- написать compatibility tests для нужных plugin APIs;
- не зависеть от unstable developer-preview API в центральном control plane;
- не переписывать Miniature Inference на Cordis только ради сходства;
- не создавать второй Task DAG, второй memory store или второй budget authority.

### 4.3 Дифференциация Krypton

| DeepSeek Harness — публичная сильная сторона | Krypton — предполагаемая уникальная связка |
|---|---|
| Plugin-first agent runtime | User-facing browser/PC capture + task compiler |
| Replaceable model/tool/session plugins | Private Universal Context Vault и knowledge provenance |
| Desktop/Web UI и developer plugin ecosystem | Chrome Side Panel + Desktop Companion + Voice |
| General coding/research/desktop tasks | PC recording → transcript → knowledge → reusable code recipe |
| Configurable harness profiles | Integrated Creator Studio, Music/Ads and Web3 research workflows |
| General harness | Product billing, marketplace, customer data isolation, role/approval and audit policies |

Цель не «победить DeepSeek на raw coding benchmark». Цель — предоставить людям end-to-end систему, которая превращает их собственный контекст в безопасно выполненные и проверяемые задачи.

---

## 5. Cloudroom: Rust runtime как replaceable adapter

### 5.1 Что Cloudroom реально даёт

Официальный репозиторий: https://github.com/davidondrej/cloudroom

По README:
- Cloudroom desktop app и core опубликованы под Apache 2.0.
- core/ — Rust service для запуска coding harnesses, sandbox, процесса, очереди, истории и recovery.
- gui/ — desktop app.
- поддерживаются локальный и облачный сценарии; сессия может переноситься между локальной машиной и облачной средой.
- в собственном hosting core можно собирать с Rust 1.89+; self-host install описан для Ubuntu 24.04.
- агент запускается как отдельный Linux user без admin rights.
- API требует secret token и слушает localhost, если не настроен HTTPS.
- документация предупреждает: agents run without approval prompts; давать доступ следует только доверенному пользователю на его собственном узле.

**Следствие:** Cloudroom core — перспективный Rust execution/runtime candidate, но нельзя считать его одним лишь фактом Apache 2.0 уже готовой безопасной мультиарендной платформой для недоверенных клиентов Krypton. Нужно отдельно проверять sandbox boundary, tenancy, secrets, network egress, storage, lifecycle и abuse controls.

### 5.2 Предлагаемая архитектура

Miniature Inference → Runtime Adapter → Cloudroom Core / Local Container / E2B-like sandbox / CI worker.

Miniature Inference остаётся владельцем:
- GoalContract и Task DAG;
- permissions/policy;
- event ledger;
- budget;
- model/harness selection;
- independent evaluator;
- user approvals;
- emergency STOP.

Cloudroom управляет process/sandbox/session lifecycle, но не становится владельцем бизнес-правил или пользовательской memory.

### 5.3 Ценовой снимок Cloudroom

Официальная pricing page на момент исследования:

| План | Цена | Cloud Credits | Одновременные cloud agents |
|---|---:|---:|---:|
| Free | $0 | 1 000, разово | до 5 |
| Pro | $50/мес. | 55 000/мес. | 5–50 |
| Super | $150/мес. | 180 000/мес. | 50–150 |
| Ultra | $500/мес. | 650 000/мес. | 150–500 |

По странице Cloudroom один обычный час cloud agent work ориентировочно расходует 100 credits; тяжёлые сборки/тесты могут расходовать больше. Эти credits относятся к cloud computers; model calls для собственного harness оплачиваются по своим модельным подпискам/провайдерам. Local agents обозначены как free.

Проверить при каждом бюджете:
- актуальную цену и бонус credits;
- storage retention;
- concurrent limits;
- GPU availability;
- limits и billing на конкретном регионе;
- условия коммерческого использования.

Источник: https://www.cloudroom.dev/pricing

### 5.4 Как совмещать DeepSeek Harness и Cloudroom

Они решают разные слои:
- DeepSeek Harness — agent harness / plugin composition.
- Cloudroom — среда выполнения и sandbox/process/session orchestration.
- Miniature Inference — Krypton task/control plane.
- Hermes — дополнительный agent harness adapter.
- Chrome Extension — пользовательский интерфейс и capture bridge.

Их надо интегрировать через интерфейсы/адаптеры, а не склеивать код в один монолит.

---

## 6. Chrome memory: не «бесконечная RAM», а persistent external memory

Браузерная RAM ограничена устройством, вкладкой, service worker lifecycle и ресурсами браузера. Cloudroom не даёт бесконечную память Chrome.

Правильная модель:

1. In-memory working set: текущая задача, небольшой context cache и tool state.
2. Extension IndexedDB: очередь офлайн capture и небольшие локальные индексы/metadata.
3. Desktop Companion local store: временные большие файлы, транскрипции и очереди до синхронизации.
4. Remote object storage: большие аудио/видео/артефакты.
5. PostgreSQL/metadata DB: пользователи, source metadata, tasks, event pointers, permissions.
6. Search/Knowledge Index: полнотекстовый и векторный поиск.
7. Context Compiler: выбор нужных фрагментов в prompt, а не загрузка всего архива.

Chrome documentation указывает, что IndexedDB/Cache Storage доступны расширениям; extension storage по умолчанию имеет обычные quota/eviction ограничения. unlimitedStorage разрешение и navigator.storage.persist() могут смягчить квоты/eviction, но это не превращает Chrome в бесконечную оперативную память и не заменяет серверный vault.

Источник: https://developer.chrome.com/docs/extensions/develop/concepts/storage-and-cookies

### Browser storage rules

- Не хранить большие видео внутри Extension Local Storage.
- Не загружать всю переписку и все проекты в память на каждой команде.
- Индексировать и подгружать фрагменты по запросу.
- Учитывать offline-first queue и conflict resolution.
- Шифровать private content до отправки, если это режим пользователя.
- Включать unlimitedStorage только после проверки UX/обоснования; не использовать как оправдание неограниченного роста.
- Сохранять raw source и derived summaries раздельно.

---

## 7. Hotel Wi-Fi, IP и Dubai exit node: легальный сетевой режим

В гостинице устройство получает IP через общую гостиничную сеть. Такой адрес:
- может быть общим для многих гостей;
- может меняться;
- не является стабильным собственным серверным IP;
- не должен превращаться в чужой proxy pool или продаваться как residential IP;
- может быть ограничен правилами сети.

### Безопасная схема из Риги, гостиницы или поездки

Laptop/Chrome → encrypted Tailscale/WireGuard tunnel → own authorised server/node → Krypton services.

- Для доступа к собственным компьютерам и сервисам использовать private overlay VPN.
- Если нужно направлять публичный трафик через собственный удалённый endpoint, можно использовать Tailscale exit node, который принадлежит пользователю/организации и администрируется с разрешением.
- Dubai node может быть собственным VPS/сервером для legitimate remote access/business infrastructure.
- Не использовать гостиничную сеть как бесплатный IP pool и не собирать/продавать адреса других пользователей.
- Не имитировать физическое присутствие, налоговое резидентство, KYC или фактический адрес бизнеса через смену exit IP.
- VPN/exit node не меняет tax residence, legal domicile, company substance или eligibility for a grant/service.
- Не использовать такую схему для обхода антибота, санкций, paywall, rate limit или географических ограничений сервисов.
- На публичном Wi-Fi отключить ненужный local LAN access и избегать подключения к неизвестным локальным устройствам.

Источники:
- https://tailscale.com/docs/features/exit-nodes
- https://tailscale.com/docs/features/exit-nodes/use

---

## 8. Rust + Chrome + Miniature Inference: рекомендуемый стек

Не писать всю систему на Rust.

| Слой | Предлагаемый стек | Почему |
|---|---|---|
| Chrome Extension | TypeScript + Manifest V3 | Chrome extension APIs, Side Panel, IndexedDB, tabCapture |
| Web UI | TypeScript/React или существующий frontend | Dashboard, Library, recipe management |
| Desktop Companion | Rust/Tauri кандидат; OBS control и Native Messaging | Локальные permissions, media files, bridge и cross-platform distribution |
| Local Agent Bridge | Rust service + strict JSON schema | Контроль команд, provenance и sandbox launch |
| Control Plane | Существующая Miniature Inference архитектура; Rust/Python по необходимости | Не дублировать Task DAG, policy, budget и events |
| Agent Harness | DeepSeek Harness / Hermes / Codex / Claude Code adapters | Разные harnesses, единый control contract |
| Runtime | Cloudroom Rust core / local containers / CI sandbox | Replaceable execution environment |
| Data | PostgreSQL + object storage + encrypted local vault | Metadata и большие файлы отдельно |
| Search | PostgreSQL full-text + vector index; возможно отдельный search service позже | Сначала простой управляемый search |
| Events | Append-only event log + outbox/idempotency | Надёжная обработка и replays |
| Media | OBS + transcription + ComfyUI/selected render backend | Разделить capture и rendering |

### Adapter interfaces

Каждый harness/runtime должен реализовывать общий контракт:

- capabilities()
- create_session(goal_contract, workspace)
- submit_task(task, input_refs)
- stream_events(session_id)
- interrupt(session_id)
- collect_artifacts(session_id)
- report_usage(session_id)
- destroy_session(session_id)

Нужны versioned schema и integration tests. Не допускать, чтобы harness по своему усмотрению обходил Miniature Inference policy/budget/STOP.

---

## 9. Коммерческая модель: $100 и $1,000

Цены — гипотезы для customer discovery и пилотных продаж, не подтверждённая willingness-to-pay и не обещание, что все функции доступны сегодня. Публичный pricing должен перечислять именно реализованные функции и реальные credits/лимиты.

### 9.1 Предлагаемые уровни

| Предложение | Цена-гипотеза | Кому | Что продавать |
|---|---:|---|---|
| Free / Preview | $0 | Создатели и ранние тестеры | Capture/search limits, local recipes, ограниченный agent trial |
| Personal Pro | $19–$29/мес. | Индивидуальный пользователь | Context Vault, browser capture, transcript search, basic automation |
| **AI Builder Pro** | **$99–$129/мес.** | Developer/power user | Recipe Factory, несколько harness adapters, лимиты cloud runs, code review/test artifacts, voice workflows |
| Creator Studio | $49–$99/мес. | Creator | Video credits, transcription, clips, subtitle/localization, music asset library |
| Team / Studio | $249–$499/мес. | Маленькая команда | Shared workspace, roles, private recipes, audit trail, budget allocation and approvals |
| **Private Agent Swarm / Business** | **от $999/мес.** | Компания / профессиональная команда | Dedicated isolated runtime, multiple projects, admin policies, audit/export, support, defined usage envelope |
| On-prem / IP license | Custom | Enterprise / OEM | Deployment license, integration, support, optional source escrow and negotiated rights |

### 9.2 Что может оправдать $99–$129

Не обещать «бесконечный swarm». Указать конкретные included limits:
- N concurrent sessions;
- M cloud runtime credits or execution minutes;
- included transcript hours;
- storage allowance;
- code-generation recipes;
- number of connected repositories/workspaces;
- monthly evaluation runs;
- model usage policy (BYO key/subscription or prepaid credits);
- data retention;
- overage price and rate limits.

Продукт продаёт экономию времени и надёжную цепочку выполнения, а не raw tokens.

### 9.3 Что может оправдать $999+

- Dedicated or logically isolated tenant.
- Custom worker pools and private runtime.
- Team roles and access controls.
- Audit trails and evidence export.
- Custom recipes/plugins.
- Private model/provider routing.
- Higher but explicit usage quotas.
- Support, onboarding and SLA only if реально обеспечиваются.
- Security review and deployment assistance.

Отдельно можно выставлять implementation fee / onboarding, например $1,000–$5,000, но только за определённый deliverable, срок, acceptance criteria и поддержку.

### 9.4 Себестоимость и usage

Для каждой операции вести:
- model provider cost;
- cloud sandbox cost;
- GPU runtime and storage;
- transcription/video rendering minutes;
- egress;
- support/refund/processor cost.

Планировать gross margin по фактическим когортам. Не включать unlimited video render, unlimited model calls или unlimited parallel agents в фиксированную подписку до измерения worst-case usage.

---

## 10. IP: что именно лицензировать/продавать

Под IP нужно различать три вещи:

1. **Product license:** клиент покупает право пользоваться Krypton SaaS.
2. **Commercial/on-prem license:** компания получает право развернуть продукт/модули на своей инфраструктуре по условиям договора.
3. **IP assignment / sale:** передача права собственности на конкретный актив. Это не обычная SaaS подписка; требует отдельной оценки, договора и цены.

### Рекомендуемое разделение

- Krypton proprietary code, trademark, UI, workflow recipes and integration code — собственный IP только после проверки авторства, договоров и third-party components.
- Open-source upstream components — использовать по их лицензии, сохранять notices/attribution и соблюдать условия. Нельзя объявлять upstream Cloudroom/DeepSeek код своей исключительной собственностью.
- DeepSeek Harness repo: upstream заявляет MIT License.
- Cloudroom repo: upstream заявляет Apache 2.0; проверить NOTICE и отдельные компоненты/зависимости.
- Customer content, source code and uploaded media — права клиентов; условия должны ясно указывать, как данные обрабатываются и используются.
- Customer-generated outputs — договором определить владение/лицензию, subject to model/provider terms and applicable law.
- Reusable platform improvements — можно сохранять в общей codebase, но не переносить private customer code/secret data в общие recipes без права и обезличивания.
- Marketplace creators — определить ownership, commercial license, revocation, royalties, attribution and takedown.

### Как продавать IP

Предлагать:
- monthly SaaS license;
- per-seat/team license;
- on-prem subscription;
- enterprise OEM/white-label license;
- custom integration services;
- separately negotiated source-code escrow or exclusive IP assignment.

Не продавать «весь IP» за $1,000. $1,000 может быть ценой ограниченного onboarding package или месячного business tier, но исключительная передача платформенного IP требует отдельной оценки и договора.

---

## 11. Product functions и reusable app marketplace

В App Registry у каждого app/recipe должны быть:

- app_id and version;
- provider/origin;
- license and attribution;
- model/runtime dependencies;
- permissions;
- data classification;
- network domains;
- price/billing model;
- setup steps;
- health status;
- tests/evaluation evidence;
- customer-facing description;
- uninstall/revoke path.

### Пример каталога

| Product pack | Содержимое | Монетизация |
|---|---|---|
| Context Pack | Browser capture, conversation import, search, topic graph | Subscription |
| Code Factory Pack | Bugfix, tests, refactor, documentation, PR | Credits / Pro |
| Browser Automation Pack | Playwright jobs, website QA, form workflows | Usage-based |
| PC Recording Pack | OBS control, upload, transcription, chapters | Subscription/usage |
| Creator Pack | Clips, subtitles, variants, music assets | Render credits |
| Web3 Security Pack | Contract tests, static analysis, fuzzing, evidence reports | Per audit / team |
| Flashloan Research Pack | Read-only monitoring, fork simulation, PnL model | Pro research / B2B |
| Compute Pack | BYOC nodes and permitted cloud compute | Transparent compute margin |
| Voice Pack | Voice commands, spoken status, voice notes | Pro/Team |
| Ads Pack | Creative variants, campaign drafts, analytics | Credits / team |
| Financial Democracy Research Pack | Transparent policy analysis and investment evidence | Research / grants; no implication of government authority |

---

## 12. Public ads: launch copy and feature framing

**Важно:** следующие материалы — рекламные черновики для будущего запуска/preview. Они не утверждают, что весь описанный roadmap уже реализован. Перед публикацией заменить planned/coming-soon на current только для функций, которые реально работают и прошли security review.

### Ad 1 — X launch post

> Your work is scattered across browser tabs, AI chats, code repos, screenshots and recordings.
>
> We’re building **Krypton**: one workspace to capture your context, search your history, turn ideas into reusable workflows and run AI agents with visible permissions and evidence.
>
> Chrome capture. Persistent knowledge. Voice workflows. Coding agents. Creator tools. Web3 research.
>
> One context layer. Many tools. Your control.
>
> Join the early-access list: [URL]

### Ad 2 — AI coding / agent swarm

> Stop treating every coding task like a blank prompt.
>
> Krypton is building a persistent code-generation factory: save a successful workflow once, version it, test it, and reuse it across repositories with a fresh task contract.
>
> Connect your preferred agent harness. Run isolated tasks. Review diffs, tests and evidence before merging.
>
> Built for developers who want repeatability, not just more tokens.
>
> Early access: [URL]

### Ad 3 — Chrome One Click Context

> One click to keep the context that matters.
>
> Save a page, conversation, code snippet or recording to your searchable work library. Find it later, link it to a project, and turn it into a task or reusable workflow.
>
> No more losing the reasoning behind your code.
>
> Krypton One Click Context — early preview: [URL]

### Ad 4 — Creator + Media

> Turn a PC recording, tutorial or long conversation into a media workflow.
>
> Krypton is building a pipeline for transcripts, chapters, highlights, subtitles, short-form versions, original music and campaign drafts.
>
> Capture once. Create multiple formats. Review before publishing.
>
> Creator Studio preview: [URL]

### Ad 5 — Web3 Security

> Build and test Web3 applications with evidence at every step.
>
> Krypton’s planned Web3 Security workflows connect contract analysis, tests, fuzzing, fork simulations and independent review — with human approval for deployments and transactions.
>
> Research first. Verify the result. Keep signing keys under your control.
>
> Developer preview: [URL]

### Ad 6 — Business / private swarm

> Your team does not need another chatbot. It needs a controlled execution layer.
>
> Krypton Business is planned for isolated agent workspaces, private recipes, model routing, audit trails, review gates and custom integrations.
>
> Bring your own models and connect the runtimes your team trusts.
>
> Private pilot enquiries: [URL]

### Short tagline options

- Capture context. Reuse intelligence. Ship verified work.
- One click to remember. One voice command to act.
- From conversation to code to verified result.
- Your browser is the interface. Your library is the memory. Your agents do the work.
- A persistent workspace for human-directed AI swarms.

### Claims to avoid until validated

- Infinite RAM / infinite memory.
- Trillion tokens or lines of code per hour.
- Fully autonomous, no human needed.
- Unhackable / 100% secure.
- Unlimited free compute.
- Guaranteed profitable flashloans.
- Automatically trades/deploys safely.
- All conversations captured while extension only reads current DOM/selected content.
- Supports all AMD GPUs without compatibility tests.
- DeepSeek beats all other harnesses or Krypton is better than DeepSeek without comparative benchmarks.

---

## 13. Network / hotel / Riga / Dubai

The user mentioned using hotel Wi-Fi/public IP and routing through Dubai while continuing to operate from Riga.

Allowed engineering goal:
- protect traffic on untrusted hotel/public Wi-Fi;
- securely access own Riga/Dubai servers;
- create stable, authenticated connections between personal devices and owned compute nodes;
- use a controlled exit node for legitimate remote access.

Not a product feature:
- collecting other hotel guests' IPs;
- turning public hotel egress into a proxy pool;
- rotating residential IPs to evade anti-abuse systems;
- misrepresenting physical residence, KYC, tax residence or business location;
- bypassing georestrictions, rate limits, CAPTCHA or platform terms.

A VPN exit node changes network routing/observed egress IP only. It does not change legal residence, tax residence, address, company substance or eligibility for a grant/service.

Recommended:
- Tailscale/WireGuard private overlay;
- own VPS or server, with explicit ownership/authorization;
- MFA, device approval and short-lived credentials;
- firewall allowlist; no public admin interfaces;
- audit and revoke lost devices;
- do not expose OBS websocket or local agent ports to public internet;
- keep hotel LAN access disabled unless genuinely needed.

---

## 14. Delivery sequence

### Phase A — Persistent memory foundation

- [ ] Private source archive with provenance and encryption.
- [ ] Conversation/file/recording schema.
- [ ] Knowledge graph with decision states.
- [ ] Recipe Registry with versioning and ownership.
- [ ] Search and context compiler.
- [ ] Export/retention/delete lifecycle.
- [ ] Secret scanner before any public repo commit.

### Phase B — One Click + Desktop + Voice

- [ ] Chrome capture state correctness.
- [ ] Desktop Companion and Native Messaging.
- [ ] OBS start/stop and upload.
- [ ] Transcription and timestamped Library.
- [ ] Voice intent/action registry.
- [ ] Explicit approval/STOP.

### Phase C — Harness adapters

- [ ] DeepSeek Harness version-pinned adapter.
- [ ] Hermes adapter.
- [ ] Cloudroom core/runtime adapter.
- [ ] Common GoalContract.
- [ ] Common event and artifact schema.
- [ ] Independent evaluation corpus.
- [ ] Permission and cost regression tests.

### Phase D — Repeatable code factory

- [ ] Recipes for codegen, bugfix, refactor, tests, docs and repo research.
- [ ] Isolated worktree/container per run.
- [ ] Code diff, tests and evidence output.
- [ ] PR Factory and human merge review.
- [ ] Promotion of successful runs into recipes after evaluation.

### Phase E — Commercial preview

- [ ] Actual feature readiness matrix.
- [ ] Billing and credit ledger.
- [ ] Privacy/retention terms.
- [ ] OSS third-party license inventory.
- [ ] $99 Pro/Builder pilot.
- [ ] $999 Business/Private pilot.
- [ ] Landing page and clearly scoped ads.
- [ ] Customer interviews and willingness-to-pay tests.

### Phase F — Media and Web3

- [ ] Video/creator pipeline with render credits.
- [ ] Original music/asset provenance.
- [ ] Web3 read-only research and simulation.
- [ ] Security audit workflows and evidence pack.
- [ ] Separate legal gates for custody, exchange, managed funds, publishing and transaction execution.

---

## 15. Acceptance criteria / KPI

Persistent memory:
- every saved source is traceable to its origin;
- raw source and derived summaries remain distinct;
- user can search, export, delete and correct;
- recipe replay is tied to version, inputs, policies and evidence;
- secrets never enter the reusable prompt/recipe corpus.

Code factory:
- build/test reproducibility;
- accepted PR rate;
- regression rate;
- cost per accepted change;
- recipe success rate on fresh examples;
- time to verified artifact.

Chrome/PC:
- capture completeness and trust state;
- recording reliability;
- time from recording end to searchable transcript;
- low CPU/RAM while idle;
- upload resume and checksum verification.

Voice/agents:
- intent accuracy;
- action success;
- permission violations;
- approval/STOP latency;
- task cost and evaluator acceptance.

Commercial:
- activation and D7/D30 retention;
- trial-to-paid conversion;
- revenue per active team;
- actual gross margin by workload class;
- refund/support rates;
- customer value measured in completed workflows rather than tokens generated.

---

## 16. Open decisions

1. Whether SaaS prices should be USD or EUR initially, and whether VAT display is inclusive.
2. Whether $99 tier includes model subscriptions (recommended: usually BYO model or capped credits, not unlimited).
3. Whether $999 tier is monthly software subscription, private deployment, or a bundle with setup; define exact deliverables.
4. Whether source archives live only in user-private storage and sanitized recipes in public repo (recommended).
5. Which exact DeepSeek Harness commit/version and supported plugin APIs should be pinned.
6. Whether Cloudroom core self-host is accepted after sandbox/tenancy/security review.
7. Exact Rust/desktop stack for companion.
8. Object storage provider and Supabase project.
9. Current source repository for One Click Context extension.
10. Commercial license review for every included tool/engine.
11. Exact Web3 product perimeter and legal review.
12. Whether Dubai is a real operational base, not simply VPN egress.

---

## 17. References

- DeepSeek Harness repository (MIT): https://github.com/deepseek-ai/deepseek-harness
- DeepSeek Harness architecture: https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/architecture.md
- Cordis tutorial: https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/cordis-tutorial/index.md
- Cloudroom repository (Apache 2.0): https://github.com/davidondrej/cloudroom
- Cloudroom pricing: https://www.cloudroom.dev/pricing
- Cloudroom self-hosting: https://www.cloudroom.dev/docs/faq
- Chrome Extension storage: https://developer.chrome.com/docs/extensions/develop/concepts/storage-and-cookies
- Tailscale exit nodes: https://tailscale.com/docs/features/exit-nodes
- Tailscale use exit node: https://tailscale.com/docs/features/exit-nodes/use
- Playwright MCP: https://github.com/microsoft/playwright-mcp
- Hermes Agent: https://github.com/NousResearch/hermes-agent

All prices, quotas, licenses and compatibility details must be rechecked before launch; upstream projects can change.

---

## 18. Final product thesis

**Krypton competes on persistent context and verified execution, not on raw token volume.**

DeepSeek Harness provides a plugin-first agent runtime. Cloudroom provides a Rust-based execution/session/sandbox layer. Hermes is another harness option. Miniature Inference supplies the policy-driven task/control plane. One Click Context and Desktop Companion capture the user's work and provide the interaction surface. The Recipe Registry turns successful outcomes into repeatable generation workflows. Creator Studio and Web3 Factory turn that foundation into paid vertical applications.

The commercial promise should be clear:

**Capture once. Remember persistently. Reuse proven workflows. Run agents safely. Deliver evidence.**
