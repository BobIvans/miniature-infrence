# Krypton — приватная память, AI inference, музыка, Web3 и commerce automation (RU)

> Дата: 21 декабря 2026 года. Статус: product/architecture discovery, documentation-only.
> Parent chain: PR #131 → #140 → #141 → #142.
> Текущий режим: FROZEN / DISPATCH DISABLED. Документ не разрешает запуск GPU, workers, paid APIs, публикацию, рекламу, обработку частных источников, wallet signing, live flashloans или продажи регулируемых товаров.

## 1. Единая цель

Построить русскоязычную voice-first AI platform, которая связывает частную базу знаний, ПК/мобильное управление, AI inference, разработку приложений, музыку/видео, рекламу и отдельные Web3/commerce-продукты.

**Одна команда → найти контекст → спланировать → выбрать модель/инструмент → исполнить изолированную задачу → проверить → сохранить доказательства → запросить approval → выполнить разрешённое действие.**

Miniature Inference — единственный control plane. Внешние harnesses/providers, AMD node, website shell, Desktop Companion, Chrome bridge и Android PWA — adapters/interfaces, а не конкурирующие управляющие системы.

## 2. Сжатая карта продуктов

| Направление | Продукт/функции | Общие сервисы |
|---|---|---|
| Private AI Memory | Chat exports, Google AI Studio/Gemini history, selected PC Library, code, docs, voice transcripts, source-linked search | Context Vault, Data Harvester, RepoIntel |
| AI Inference & Agent Factory | AMD/ROCm inference, model router, Codex CLI, OpenCode, Cloudroom, Gemini, DeepSeek adapters, task delegation | Miniature Inference, capability registry, budgets, evaluator |
| Voice & PC Studio | Voice commands, headphones, podcast, OBS, local DAW, Auto-Tune/pitch correction, file operations | Desktop Companion, local audio DSP, permission broker |
| Music & Creator | Russian rap discovery, English/Spanish localization, playlists, original music, licensed remixes, TikTok/YouTube/X clips | Music Taste Graph, rights registry, Creator Studio |
| Ads & Growth | X Ads draft/campaign workflow, TikTok and YouTube publishing, content calendar, analytics | Platform connectors, approvals, spend caps |
| AI SaaS Factory | Research → spec → code → tests → preview → release | Isolated worktrees, recipes, CI, independent evaluator |
| Web3 & Finance | Studious Pancake, DEX UI, liquidity analytics, flashloan research, stablecoin integrations, blockchain security/privacy | Separate ledger, read-only/fork/testnet tools, contract auditor |
| Lawful Commerce | General dropshipping, hotel concierge/delivery of lawful goods, local services, lawful smart-shop-adjacent software | Supplier registry, inventory, order/returns, compliance rules |

Это продуктовые направления, а не утверждение, что сервисы уже реализованы, лицензированы или запущены.

## 3. Private memory и агрегация нескольких сообщений

### 3.1 Разрешённые источники

Импортировать можно только материалы, которыми владелец владеет или которые ему разрешено экспортировать:
- ChatGPT data exports и выбранные файлы разговоров.
- Google AI Studio / Gemini interactions через официальные API или пользовательский экспорт.
- Выбранные локальные PC-папки, документы, кодовые репозитории, аудиозаписи и медиа.
- Выбранные browser pages/bookmarks и явно сохранённые материалы.
- Собственные Telegram exports либо контент, на который есть разрешение.

Не скрейпить login sessions, cookies, hidden UI state, private third-party Telegram channels или чужие сообщения. Не обходить платформенные ограничения и не собирать скрытую историю рекомендаций.

### 3.2 Source-preserving pipeline

IMPORT → HASH → DEDUPLICATE → CLASSIFY → EXTRACT → LINK → INDEX → REVIEW → RETAIN

Каждый объект получает:
- тип и источник, время импорта и владельца;
- content hash, file/message identity, если доступно;
- связи с проектами, темами, задачами и решениями;
- класс чувствительности и разрешённые destinations;
- parser/model/version и confidence;
- ссылки из summary/decision/task обратно к исходным диапазонам;
- статусы retention, correction, export и deletion.

Хранить отдельно оригинал, нормализованную транскрипцию, summary, decision, reusable recipe и code artifact. Не заменять оригиналы краткими пересказами. Multi-message aggregation создаёт сжатую source-linked knowledge brief, но не выдаёт себя за verbatim archive.

### 3.3 Privacy boundary

- Личная история хранится в пользовательском зашифрованном Context Vault, а не в публичном GitHub.
- Медицинские/лекарственные истории и другие чувствительные данные остаются приватными; их нельзя использовать для рекламы, публичного профилирования или примеров.
- Пароли, session cookies, API keys, wallet seeds/private keys и access tokens исключаются из индексации и модельных prompts.
- Внешняя отправка контекста проверяется по классу данных, провайдеру, региону и согласию.
- Публичные PR содержат обобщённые требования и код, но не raw chat dumps.

## 4. E2EE и Web3 privacy

### 4.1 Базовая архитектура

- End-to-end encryption для личных сообщений и файлов через поддерживаемые, проверенные протоколы и библиотеки; не изобретать собственную криптографию.
- Client-side encryption до загрузки private Vault objects; иерархия ключей, отзыв устройств, ротация ключей, восстановление и тестируемые backup/restore.
- Раздельные ключи пользователей/тенантов и строгие границы доступа.
- Минимизировать plaintext на сервере; поиску могут потребоваться client-side indexes или ограниченный доверенный search service.
- Контент, идентификаторы, private metadata и recovery data не размещать в публичной цепи.
- Не превращать публичный blockchain в базу личной памяти.

### 4.2 On-chain proofs

Допускать только минимальный cryptographic commitment, keyed hash или proof-of-existence pointer при наличии чёткой цели и юридической оценки. Исходные данные и ключи остаются off-chain. Обычный публичный hash всё ещё может раскрывать совпадение/метаданные или давать возможность корреляции; salt/commitment не делают данные автоматически анонимными.

Транзакция может раскрывать wallet address, timestamps, counterparties и поведенческие паттерны, даже если payload зашифрован. E2EE не скрывает metadata публичного блокчейна.

Перед anchoring персональных данных — оценка GDPR data flows/ролей и DPIA, когда требуется. Шифрование не снимает GDPR-обязательств, а неизменяемость цепи осложняет исправление и удаление. Предпочитать off-chain storage и on-chain proof только при реальной необходимости.

## 5. AMD / inference website shell / super-router

### 5.1 Website и private services

- Публичный krypton landing site и product catalogue.
- Отдельная приватная аутентифицированная app console.
- Inference API gateway доступен только через service identity и task policy.
- Studio для Creator/music/voice/media jobs.
- Developers для docs/SDK/recipes.
- Status page без раскрытия внутренней топологии и секретов.

Публичный сайт не должен подключаться напрямую к AMD admin endpoints, OBS, local shell, Chrome debugging ports, wallet signing services или provider secrets.

### 5.2 Model/runtime adapters

Версионированный capability registry и model router:
- Codex CLI — только поддерживаемый вход и реальные лимиты ChatGPT-плана; нельзя извлекать подписочные токены или перепродавать allowance.
- OpenCode — собственная поддерживаемая provider/account authentication.
- Cloudroom — заменяемый execution/session runtime, не scheduler и не source of truth.
- Gemini — официальный Interactions/API workflow и сохранение interaction IDs, где разрешено; без скрытого UI scraping.
- DeepSeek — direct API adapter.
- vLLM/ROCm — self-hosted AMD adapter после hardware manifest и воспроизводимого benchmark.
- Малые/local models для classification, extraction и routing, если качество достаточно.

Ни одна модель не предполагается бесплатной, безлимитной или пригодной для перепродажи. Free tiers и credits должны использоваться в рамках provider terms, quotas и eligibility. Цена продукта $100 должна иметь ограниченный usage, явные credits/fair-use или customer BYOK, понятные overage terms и ограниченную область поддержки.

### 5.3 Four-MI300X lane

- Четыре физических MI300X — кандидат на single-node TP4 для подходящей большой модели; HBM распределена между картами, это не одна плоская общая память.
- Upstream vLLM DeepSeek V4.1 Flash recipe — reference configuration, а не локальный benchmark Krypton или гарантия throughput приложения.
- Зафиксировать точную GPU topology, host RAM/pinned memory, firmware, ROCm, vLLM source commit, container digest, model revision, tokenizer, flags, dataset и evaluator.
- Измерять TTFT, ITL, output throughput, queue time, HBM/KV use, host RAM, utilization, failure recovery, quality и cost per accepted task.
- Раздельные очереди CODING / RESEARCH / CREATOR / UTILITY. Real-time music monitoring идёт через локальный DAW/DSP, не через LLM queue.
- Запуск только после нового owner-approved manifest с точным spend cap, duration, worker/inference limits и teardown.

## 6. Voice, headphones и audio

Локальный тракт: MIC → AUDIO INTERFACE → DAW / REAL-TIME DSP → HEADPHONES.

- Pitch correction/Auto-Tune, EQ, compressor, noise reduction и monitoring effects работают локально в DAW/plugin chain.
- Сохранять dry и processed audio отдельно, настройки проекта, sample rate, buffer size, markers и финальный render.
- OBS записывает выбранный экран/камеру/system audio только после явного старта и видимого индикатора.
- Voice AI — отдельный канал команд/ответов; не помещать remote LLM round trip в live vocal monitoring path.
- Раздельные mic, system sound, music и assistant TTS buses.
- Во время записи пользователя assistant TTS выключен; transcript — draft, только явная отправка создаёт задачу.

Примеры команд: начать/остановить подкаст; поставить marker; сохранить мысль; найти в Vault; создать outline; подготовить clip candidates; открыть проект; запустить тесты; подготовить рекламный draft.

## 7. Russian rap → English / Spanish music discovery и playlists

### 7.1 Источники

Использовать пользовательские плейлисты, официальные API/разрешённые экспорты, лицензированные metadata, artist/label feeds и явную обратную связь. Не скрейпить Spotify/YouTube content и не передавать защищённое аудио в AI вопреки платформенным условиям. Не обещать загрузку скрытой истории или алгоритма рекомендаций.

### 7.2 Music Taste Graph

Хранить только разрешённые track IDs и metadata:
- artist, title, album, release metadata;
- genre/subgenre, mood, energy, BPM/key, если получено законно;
- user likes/dislikes, saves, skips и playlist membership;
- language, region и предпочтения;
- source и permission/provenance.

Создавать динамические плейлисты для русского рэпа, mood, workout, focus, новых релизов и cross-language discovery. Рекомендации строятся на metadata и разрешённой обратной связи, а не на копировании защищённого аудио.

### 7.3 Localization и remixes

Для каждого трека отдельно проверять права на:
- master recording;
- composition/publishing;
- lyrics и translation/adaptation;
- performance/voice/likeness;
- stems, remix/derivative work;
- synchronization с видео и коммерческой рекламой;
- territories, term и distribution.

Переводы на английский/испанский, ремиксы, vocal transformations и синхронизированные TikTok clips создаются только при наличии соответствующего разрешения. Иначе создаётся оригинальный трек в выбранном жанровом направлении без копирования защищённых lyrics, melody, recording или имитации голоса реального артиста.

Результаты: локализованный artist profile, разрешённый lyric translation, subtitles, track story, playlist pitch, original instrumental, authorized remix, vertical visualizer, podcast intro и short-form campaign package. Сохранять credits и AI-use disclosures, где это требуется.

## 8. TikTok / X Ads / YouTube workflow

IDEA → RIGHTS CHECK → SCRIPT → EDIT → LOCALIZE → QA → PREVIEW → OWNER APPROVAL → PUBLISH → ANALYTICS

- TikTok: официальный Content Posting API, user authorization, privacy settings и audit. До прохождения audit Direct Posts остаются приватными; приложение должно реально обслуживать creators, а не быть только внутренним uploader.
- X: поддерживаемый API/Ads API access; различать доступный public-feed search и недоступный hidden For You ranking.
- X Ads: drafts, creative variants, targeting proposal, UTM и analytics. Human approval обязателен для запуска кампании и spend cap.
- YouTube: использовать разрешённые APIs/exports и контент с подтверждёнными правами.
- Не автоматизировать fake views, likes, comments, follows, multi-account spam, unauthorized copying или обход platform limits.
- Правила рекламных платформ применяются и к AI-креативам. Нельзя рекламировать продажу каннабиса/наркотиков или маскировать запрещённые товары под другие категории.

## 9. Web3, DEX, stablecoin и flashloan automation

### Этапы

1. **Read-only:** индексировать поддерживаемые chain data, token/pool metadata, events, verified source и risk alerts.
2. **Local/fork simulation:** воспроизводить swaps, flashloan routes, fees, slippage, MEV assumptions, liquidation и failure cases.
3. **Testnet:** тестовые контракты, property/fuzz/invariant tests.
4. **Audited limited release:** только после независимого contract audit, threat model, economic risk review, legal authorization, caps, circuit breakers и явного approval.
5. **Production:** human-authorized configuration; без автономного key custody и неограниченного treasury access.

Flashloan strategy должна учитывать atomic repayment, fees, slippage, liquidity depth, gas, MEV, oracle manipulation, reorg/finality, token behavior, protocol risk и revert testing. Прибыль в симуляции не равна гарантированной реализуемой прибыли.

Раздельный учёт:
- compute credits и GPU-hour rewards;
- user deposits/custodied assets;
- DEX liquidity и protocol treasury;
- ad spend и SaaS subscription revenue.

Worker не получает private keys, seed phrases, unrestricted wallet signing или полномочия на средства клиентов. Начинать с read-only, fork и testnet. Не обещать гарантированный доход.

## 10. Netherlands smart-shop / coffeeshop-adjacent software

Это compliance boundary, а не способ обхода drug regulation.

Официальные источники Нидерландов указывают, что продажа каннабиса остаётся незаконной, но в coffeeshops при строгом соблюдении условий действует toleration policy. Официальное руководство для бизнеса запрещает coffeeshop онлайн-продажи каннабиса и доставку наркотиков, требует не продавать несовершеннолетним, а местные муниципалитеты определяют условия работы. Правительство также указывает на resident-only policy, 18+ checks, лимит 5 г на транзакцию и локальные различия.

Следовательно:
- Не строить online cannabis storefront, order/checkout/delivery flow, cross-border cannabis sales или рекламу каннабиса.
- Не использовать VPN, blockchain, tokenization, privacy mode или offshore hosting для сокрытия/обхода этих правил.
- Не считать, что общее название smart shop делает любой psychoactive product законным.
- Нужна классификация каждого продукта. Food supplements и herbal products имеют требования к ингредиентам, маркировке и health claims. Controlled substances и medicinal products регулируются отдельно.
- Возможный законный software opportunity: общие inventory/accounting, supplier compliance, age-check workflow там, где он разрешён, staff training, security, non-controlled merchandise, ordinary wellness retail или нейтральное B2B software; перед onboarding — Dutch legal review и подтверждение муниципальных требований.
- Рекламные платформы могут запрещать drug-related promotion независимо от местного закона; не планировать X/TikTok campaigns для cannabis products.

Этот раздел — discovery, не юридическое заключение.

## 11. Medicines, health history, smart-shop и movie research

- Личная история лекарств относится к чувствительным данным о здоровье и остаётся внутри private encrypted Vault. Не превращать её в маркетинговый профиль или автоматические назначения.
- Товары и услуги, связанные с лекарствами, диагностикой, добавками или health claims, требуют отдельной классификации и квалифицированных/авторизованных партнёров.
- Research может суммировать общедоступные законные источники об истории, политике, доказательствах и правилах рынка; не создавать workflow незаконной покупки, импорта или распространения.
- Movie/media research использует публичные лицензированные каталоги, официальные metadata, обзоры и пользовательские/разрешённые файлы. Не загружать пиратские копии и не скрейпить private Telegram channels. Telegram import разрешён только из собственного экспорта или при разрешении владельца канала/контента.

## 12. $100 SaaS offer и monetization

Продукт-гипотеза: **Krypton Agent Factory — $100 Founding Pilot**.

Ограниченный pilot может включать:
- private workspace и разрешённый импорт знаний;
- voice/PC task capture и search;
- ограниченные coding/research tasks через подключённые поддерживаемые providers;
- один isolated code-task/PR workflow;
- небольшое число creator/media drafts;
- чёткие quotas, provider costs и manual approvals.

Нельзя продавать:
- unlimited model tokens;
- unlimited four-GPU inference;
- pooled ChatGPT Go/Codex subscription usage;
- guaranteed flashloan profit;
- права на не принадлежащую клиенту/не лицензированную музыку;
- доступ к регулируемым товарам/услугам без законного разрешения.

Тариф обязан раскрывать quotas, storage limits, data retention, model BYOK, overages, support, uptime и refund terms.

## 13. Multi-message memory и PR aggregation

### Knowledge aggregation

Для каждой новой партии сообщений:
1. Выделить durable aims, decisions, hypotheses, tasks и новые source links.
2. Дедуплицировать с существующей базой знаний.
3. Сохранять расхождения и изменения статуса, не перезаписывать молча.
4. Raw private source хранить только в encrypted Vault с user-controlled export/delete.
5. Публичные архитектурные решения публиковать в repository только в sanitized form.
6. Генерировать сжатое source-linked summary и обновлять roadmap index.
7. Помечать каждый пункт CONFIRMED / PROPOSED / RESEARCH / PARKED / REJECTED / REPLACED.

### PR aggregation

- Один Goal/Wave ID и один canonical base SHA.
- Малые задачи с непересекающимися ChangeIntent paths и TaskReceipts.
- Одна integration branch и один serialized integration writer.
- Независимый evaluator.
- Один aggregate Draft PR на coherent workstream.
- Отдельный PR только для самостоятельной security boundary, API/schema, legal release или отдельного owner/release cadence.
- Не объединять неродственные finance/health/Web3/commercial changes в inference PR только ради уменьшения числа PR.
- Никакого automatic merge.

## 14. Future implementation waves

| Wave | Deliverable | GPU requirement |
|---|---|---|
| W0 | Portfolio/decision inventory, owner-approved execution manifest | None |
| W1 | Core ledger, events, policy, budget, leases, ChangeIntent, STOP and evaluator | None |
| W2 | Private Vault, multi-message importer, allowlisted PC Harvester, provenance | None / optional small model |
| W3 | Model capability router and adapters; offline route simulator | None |
| W4 | Voice/PC/OBS/DAW and local audio workflow | No MI300X for DAW DSP |
| W5 | 4× MI300X TP4 reproducible acceptance benchmark | 4 GPUs, separately approved |
| W6 | Rights-aware Russian rap discovery, English/Spanish localization, Creator Remix MVP | Selected audio models only |
| W7 | TikTok/X/YouTube publishing adapters, X Ads draft/analytics | Usually no MI300X |
| W8 | One end-to-end SaaS build/test/preview path | Measured inference |
| W9 | Web3 read-only and fork/testnet flashloan laboratory | Optional inference |
| W10 | Non-controlled lawful retail/service B2B pilot | No MI300X required |
| W11 | Any licensed financial/regulated product release | Independent approval and audit |

## 15. Current freeze and release gates

The active profile remains FROZEN / dispatch disabled:
- worker limit = 0;
- active inference requests = 0;
- max cloud spend = $0;
- paid APIs = off;
- GPU launch = off;
- exact four-GPU topology/provider/model/runtime manifest = unapproved.

Before any execution:
1. Owner approves a versioned GoalContract and scope.
2. Exact hardware, topology, provider, model/runtime and license are approved.
3. Owner sets cost, duration, worker and inference caps and teardown.
4. Data policy, provider allowlist and security boundary are approved.
5. Tests/evaluator and rollback are ready.
6. Only the exact approved wave is enabled.
7. Ads, publishing, live financial actions and regulated product workflows each need separate approvals.

No payment, GPU provisioning, worker dispatch, ad launch, public posting, recording or live wallet operation is performed by this document.

## 16. External legal/platform references checked 21 December 2026

- Netherlands coffeeshop toleration criteria: https://www.government.nl/themes/family-health-and-care/drugs/toleration-policy-regarding-soft-drugs-and-coffee-shops
- Netherlands online/offline cannabis sale and delivery rules: https://business.gov.nl/regulations/cannabis-sale-coffeeshop/
- Netherlands controlled-drug framework: https://www.government.nl/themes/family-health-and-care/drugs/am-i-committing-a-criminal-offence-if-i-possess-produce-or-deal-in-drugs
- Netherlands food supplement obligations: https://business.gov.nl/regulations/making-selling-food-supplements/
- Latvia controlled substances law: https://likumi.lv/ta/en/en/id/40283-on-procedures-for-the-legal-trade-of-narcotic-and-psychotropic-substances-and-medicinal-products
- EDPB Guidelines 02/2025 on blockchain and personal data: https://www.edpb.europa.eu/documents/guideline/guidelines-022025-on-processing-of-personal-data-through-blockchain_en
- TikTok Content Posting API: https://developers.tiktok.com/docs/en/content-posting-api-overview
- TikTok Content Sharing Guidelines: https://developers.tiktok.com/docs/en/content-sharing-guidelines
- TikTok Ads policy for dangerous products/drugs: https://ads.tiktok.com/resources/help/article/tiktok-ads-policy-dangerous-products-or-services
- X Ads policy update log: https://business.x.com/en/help/ads-policies/ads-policy-update-log
- X deceptive/fraudulent content policy: https://business.x.com/en/help/ads-policies/ads-content-policies/unacceptable-business-practices
- X copyrighted materials ads policy: https://business.x.com/en/help/ads-policies/ads-content-policies/copyrighted-materials-and-twitter-ads
- Spotify Developer Terms: https://developer.spotify.com/business/documentation/terms
- Spotify Developer Policy: https://developer.spotify.com/business/documentation/policy

## Final principle

Krypton should automate legitimate work, not hide prohibited activity. Privacy is achieved through data minimization, encryption, consent and strict access boundaries—not by evading law or platform rules. AI inference accelerates research and creation; deterministic control, independent evaluation and human approval protect code, money, media rights and users.
