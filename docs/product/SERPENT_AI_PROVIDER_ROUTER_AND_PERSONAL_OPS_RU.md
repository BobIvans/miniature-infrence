# Serpent AI / Krypton — provider router, compute commerce и personal operations

**Статус:** проектное предложение + исполняемый policy-core prototype.  
**Дата проверки внешних справок:** 22 декабря 2026 года.  
**Не является:** production banking/PSP, broker, wallet, lender, tax opinion, live inference gateway или PC remote-control сервисом.

## 1. Продукт

Serpent AI — voice-first workspace и marketplace для AI-агентов, coding workflows, creator/media задач и бытовых планировщиков. Покупатель платит за оркестрацию, а фактические расходы на inference/compute учитываются отдельно.

### Коммерческий пакет

- **Starter — $5/месяц:** личное workspace, голосовой/текстовый intake, контекст, task DAG, локальная библиотека артефактов и BYOK. Включённый платный inference не обещается.
- **Compute — usage-based:** клиент видит провайдера/модель, фактическое потребление, стоимость, лимит и источник мощности до запуска.
- **Creator / Studio:** создание текста/лирики, музыка/видео, клипы, rights ledger, клиентские workspaces и approval workflow.
- **Home / Personal Ops:** food cart draft, laundry appointment draft, delivery tracking и календарь — только через официальные API/провайдеров и с подтверждением внешнего действия человеком.

Не продавать «бесконечные токены», не указывать фальшивую цену бесплатного API и не обещать квадриллионы токенов как доход. Сначала измеряется полезный принятый результат и фактическая себестоимость.

## 2. Провайдерная модель — официальные источники, не квотный арбитраж

Поддерживаемые классы:

1. **official_free_api** — официальный free tier, привязанный к provider project/account. Хранить фактический snapshot RPM/TPM/RPD/TPD из кабинета провайдера; quotas могут отличаться по проекту, модели и eligibility. При 429/403 поставить entitlement на паузу и показать статус.
2. **customer_byok** — клиент подключает собственный API key через secure provider flow; доступ только внутри его tenant. Никогда не объединять ключи разных клиентов в общий pool.
3. **platform_owned_commercial** и **contracted_commercial** — продаваемая compute capacity только при подтверждённых коммерческих правах и договоре.
4. **local_open_model** — GPU/PC модель, когда verified hardware telemetry, exact model revision и коммерческая лицензия подтверждены.
5. **personal_consumer_subscription** — ChatGPT Go/Codex или другие consumer UI/CLI планы. Только owner-local runtime для владельца; не проксировать, не делить и не перепродавать доступ.
6. **promotional_credit** и **research_grant** — только в пределах условий гранта/промо; не перепродавать по умолчанию.

### Google AI Studio / Gemini

- Использовать Gemini Developer API/официальный SDK, не HTML/DOM автоматизацию Google Search AI Mode или AI Studio UI.
- Rate limits задаются на уровне проекта, зависят от модели/аккаунта/tiers и проверяются в актуальном AI Studio dashboard.
- Считать RPM, TPM, RPD и (где применимо) TPD; не зашивать универсальные значения в код.
- Free tier не является unlimited: quotas меняются и могут быть недоступны определённому проекту. 429/403 не должны вести к созданию новых аккаунтов, ротации identity или обходу лимита.
- Синтетические fixtures маркировать synthetic=true; не выдавать их за реальные provider counters, source content или производительность.
- Source: https://ai.google.dev/gemini-api/docs/rate-limits

### OpenAI / Codex

- ChatGPT consumer plan, Codex CLI и OpenAI API — три разных entitlement/billing пути.
- Локальная CLI с официальным входом владельца — owner-local; собственный API key — BYOK/отдельный API billing; платформа — только собственный/договорной коммерческий capacity.
- Запрещены cookie/session extraction, общий proxy consumer plans, продажа чужого quota, обход limits и перепродажа аккаунта.
- OpenAI Services Agreement (API/Business services) запрещает share/resell/lease account access и обход limits; consumer terms применяются отдельно для consumer products.
- Sources: https://openai.com/policies/services-agreement/ ; https://chatgpt.com/codex/pricing/

## 3. PC, GPU, RAM, code, music и memory

### Локальный PC bridge

Hosted web app не получает произвольный доступ к диску/Chrome. Отдельный local companion запускается владельцем на выбранном workspace. Начальные capability scopes:

- workspace.list_selected
- workspace.read_user_selected_files
- workspace.index_metadata
- git.status, git.diff_stat
- tests.run_allowlisted
- codex.cli.owner_local

Не предоставлять браузерные cookies, пароли, session storage, Chrome profiles, wallet files, API keys, .env, SSH keys, arbitrary home-directory read или hidden screen/mic capture.

Файловый артефакт передаётся как workspace_id + relative_path + hash + owner-selected flag, а не полный диск. Индекс сохраняет metadata/source refs, контент читает только task-scoped worker. Большие медиафайлы могут оставаться локально; в cloud передаются только выбранные chunks/derivatives.

### GPU и RAM

GPU-01…GPU-08 — capacity slots, не факт наличия устройств. Для каждого требуется реальное подтверждение: PCI/device ID, model, VRAM, host RAM, NUMA, ROCm/driver, container digest, model revision, license, health check, owner/contract class. Неверифицированные слоты не участвуют в billing или обещаниях клиенту.

Memory hierarchy: GPU HBM → host DRAM → local NVMe → optional remote/object storage. KV-cache и artifact memory разделить. Не объявлять RAM «дополнительной VRAM» без конкретного engine/offload path и performance/quality тестов. Результат оптимизации — cost per accepted task, не сырые cached tokens.

Текущая Miniature main scope остаётся один физический MI300X / $100 budget campaign; восемь GPU остаются отдельным будущим квалификационным сценарием из PR #154, а не активным dispatch.

## 4. Agent skills и personal ops

Единый Miniature DAG может включать:

| Capability | Что агент готовит | Где нужен человек |
|---|---|---|
| Coding | plan, branch/worktree, diff, tests, draft PR | merge, production deploy |
| Music/media | lyrics, storyboard, local asset manifest, licensed generation draft | voice/rights consent, publish, paid generation |
| Food | меню, корзина, delivery estimate, список аллергенов | final order + payment |
| Laundry | provider shortlist, available slot request, service checklist | booking confirmation + payment |
| Delivery | tracking summary, delivery window, exception report | address changes/refunds |
| Calendar | event draft, availability, reminder intent | send invitation/commit |
| Compute | route quote, quota snapshot, expected cost and budget | paid spend or quota increase |
| Web3 | payment intent, receipt watcher, invoice reconciliation | wallet signing/payment finality |
| Lending info | lender requirements checklist and scenario calculator | credit/underwriting/lending decision |

Бытовые задачи выполняются через пользовательски подключённые официальные сервисы, а не симуляцию «реального заказа». Заказ еды, laundry booking и внешнее приглашение — draft до подтверждения. Не хранить платёжные данные и не принимать решения по кредитоспособности.

### Telegram / memory

- User-initiated Bot API export/import — отдельный поток, ограниченный тем чатом, в который пользователь отправил сообщение боту.
- Telegram bot chats не являются end-to-end encrypted Secret Chats. Бот не может читать Secret Chats.
- Secret Chat/личные чаты сохранять только вручную через предусмотренный Telegram export или явный share пользователем; не извлекать данные из локальной базы приложения.
- Retention, export/delete, scope и consent обязательны. Сохранять user messages/selected artifacts и provenance, не «все контакты/всю переписку» по умолчанию.

## 5. Web3 compute payments — payment intent, не кастодиальный кошелёк

Flow:
1. Serpent создаёт invoice/payment intent с customer tenant, quote, currency/asset, chain, recipient-provider reference, idempotency key и expiry.
2. Лицензированный PSP или provider-hosted wallet flow принимает платёж непосредственно; клиент видит сеть, asset, сумму и комиссии.
3. Платёжный provider возвращает immutable receipt/transaction evidence.
4. Ledger сверяет amount, asset, chain, recipient, finality и invoice.
5. Usage ledger списывает фактические inference/GPU costs и показывает gross margin.
6. Serpent не хранит клиентские активы, не подписывает транзакции, не кредитует пользователя и не отправляет деньги автоматически.

Miniature/Serpent agent не получает wallet signer, private key, borrow, withdrawal или settlement authority. В Швейцарии FINMA предупреждает, что приём клиентских средств, платёжные сервисы, обмен валют/криптоактивов, wallet services и операции с активами могут подпадать под AMLA/разрешения. Перед запуском нужен разбор конкретного flow с юристом/провайдером.

Source: https://www.finma.ch/en/bewilligung/fintech/

## 6. Налоговая модель — Switzerland / UAE

Tax engine хранит country, company residence/effective management, legal entity, actual activity, customer country, service category, VAT place-of-supply, Free Zone status, qualifying income, substance and TP evidence. Ставка не выбирается по рекламному слогану страны.

### Reference rates — 22 December 2026

**Switzerland (CH)**
- Federal corporate profit-tax rate: 8.5% nominal on after-tax profit, plus cantonal/communal tax. Combined rate varies by canton/municipality; нет общего 1% режима для обычной SaaS компании.
- Standard VAT: 8.1%.
- Shareholder dividend/income taxation and capital taxes may also matter.
- Sources: https://www.kmu.admin.ch/en/taxation-of-share-capital-companies ; https://www.estv.admin.ch/en/vat-rates-switzerland

**United Arab Emirates (AE)**
- General regime: 0% on taxable income up to AED 375,000; 9% above the threshold.
- Qualifying Free Zone Person: 0% on qualifying income; 9% on taxable income that is not qualifying income. The entity must meet relevant conditions, including adequate substance, qualifying income and transfer-pricing compliance, and not elect out.
- Standard VAT: 5%. Corporate-tax zero rate does not mean zero VAT.
- Sources: https://tax.gov.ae/en/faq.aspx?keyword=Free+Zone+Person ; https://tax.gov.ae/en/faq.aspx?keyword=What+is+the+standard+rate+of+VAT+in+the+UAE%3F

TAX_REFERENCE is information only. Runtime returns appliedCorporateRate=null unless a tax adviser review, company residence and income classification are confirmed. UAE Free Zone zero rate additionally requires all qualifying conditions. This prototype is not a tax calculation or legal opinion.

## 7. P&L / unit economics

For every task, record:
- provider and model ID / exact runtime revision;
- input, cached input, uncached prefill, committed output and code output tokens separately;
- measured/estimated/unpriced API cost;
- GPU seconds, node rental/owned capacity amortisation, RAM/NVMe/network where measurable;
- task accepted/rejected, independent evaluation and artifact receipt;
- customer price, PSP fee, tax/VAT field (adviser-configured), gross margin;
- payment/invoice receipt evidence.

Cached input is never counted as generated output. Free API receipts may have zero provider invoice but are not an unlimited saleable asset; show source class and quota remaining. Do not claim realized revenue from forecasts or mock fixtures.

## 8. Implementation delivered in this slice

- packages/serpent-core/index.mjs: dependency-free provider entitlement, tenant isolation, quota failure handling, usage receipt normalization, local artifact path checks, task intents, payment drafts, tax-reference model.
- contracts/krypton/provider-entitlement.schema.json: provider entitlement contract; raw secrets excluded.
- tests/serpent-core.test.mjs: Node built-in policy tests.
- This is a local policy core / prototype, not a production scheduler, local PC daemon, GPU monitor, PSP integration, Telegram integration or live financial service.
