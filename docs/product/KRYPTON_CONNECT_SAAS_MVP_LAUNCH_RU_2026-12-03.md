# Krypton Connect — SaaS MVP и коммерческий запуск

Дата: 3 декабря 2026 года  
Аудитория: русскоязычные жители ЕС, первая валидация — Латвия  
Статус: исполняемый локальный прототип, не production, NOT FOR SALE

## 1. Продукт

Krypton Connect объединяет в одном интерфейсе три самостоятельных слоя:

1. eSIM/connectivity от договорного мобильного оператора, MVNE/MVNO или eSIM-поставщика.
2. AI-инструменты: голос, перевод, задачи, конспекты выбранных чатов/файлов с источниками через существующую инфраструктуру Miniature Inference.
3. Web3: мониторинг публичных данных и статусов только для чтения. Нет кошелька, хранения ключей, подписи, обмена, отправки транзакций или flashloan execution.

Обещание бренда: «Связь, AI и Web3-инструменты — в одном понятном интерфейсе. Видимые лимиты и прозрачная цена».

Не обещаем бесплатный безлимит, «самый дешёвый интернет», гарантированное покрытие или гарантированную прибыль. Не создаём residential-proxy pool и не продаём клиентские IP для обхода геоблоков, антифрода или лимитов.

## 2. Что делает этот PR

- Веб-интерфейс на латышском, русском и английском (латышский по умолчанию).
- Запускаемый локальный Python-сервер на стандартной библиотеке, только loopback 127.0.0.1.
- Три концепции тарифа с sellable=false и статусом отсутствия договора оператора.
- Unit-economics calculator: gross/net, VAT scenario, data cost, AI, PSP, support, CAC, refunds, regulatory allocation, contribution.
- Одноразовое extractive-суммирование текста, который пользователь сам выбрал и вставил: SHA-256, ссылки на строки, решения, задачи, риски, вопросы, redaction распространённых секретов.
- Локальный AI task-draft bridge: Krypton `POST /api/ai/draft` передаёт вручную введённый текст в существующий Laya Desk `POST /api/laya/draft`; только loopback, без proxy/redirect.
- Fixture-first API для остальных функций; нет внешних API-запросов, eSIM-выдачи, оплаты, постоянной базы памяти или chain execution.

Это не полнофункциональная production SaaS-платформа. Нет production Auth/OIDC, billing/PSP, операторского API, SIM profile lifecycle, CRM/support, cloud deployment, SLA, tenant isolation и legal onboarding. Через прототип нельзя принимать оплату или реальные предзаказы.

## 3. Органический запуск на 14 дней

Дни 1–3 — проверка проблемы:
- 15–20 добровольных интервью с русскоязычными жителями ЕС.
- Собрать фактические расходы на связь, GB, роуминг, устройства/eSIM, AI-сценарии.
- Не запрашивать паспорта, IMSI/ICCID, платёжные данные, историю локаций и полный экспорт чатов.

Дни 4–6 — публичная демо-страница:
- Показать выбор языка, тарифные концепции, калькулятор себестоимости и конспект выбранного текста.
- Опубликовать RU/LV/EN короткое видео с демонстрацией.
- В каждом ролике ясно отметить: preview, оператор ещё не подключён, тарифы не продаются.

Дни 7–10 — поставщики:
- Отправить единый RFQ минимум трём eSIM/MVNE/MNO поставщикам.
- Запросить wholesale €/GB, activation fee, coverage/roaming matrix, fair-use, speed cap, срок действия, минимальный объём, API sandbox, SLA, возвраты, support RACI, DPA и регион обработки данных.
- Для AI запросить цену по фактическим профилям ввода/вывода и установить per-user/per-day ceiling. Не запускать платные вызовы автоматически.

Дни 11–14 — закрытый тест спроса:
- Сформировать 20–30 добровольных контактов только по явному согласию.
- До юридического допуска — без оплаты, активации eSIM и обещания подключения.
- Gate: минимум 10 подтверждённых проблем из интервью, три сравнимые eSIM-оферты, измеренная AI-себестоимость, стрессовая маржа не ниже 25%, юридический review и тестовый договор оператора.

Органические каналы: YouTube Shorts, свой Telegram-канал с явной подпиской, TikTok/Instagram creator-partnerships, GitHub roadmap и публикации в локальных сообществах только с разрешения администраторов. Не использовать купленные списки, скрытый скрейпинг или массовые unsolicited DM. Реферальные/оплаченные публикации помечать.

## 4. Тарифные гипотезы

| Тариф | Модельная цена/мес. | Плановые данные | AI-бюджет на пользователя |
|---|---:|---:|---:|
| Connect | €4.99 | 1 GB | €0.35 |
| Creator | €9.99 | 5 GB | €0.90 |
| Power | €19.99 | 15 GB | €1.80 |

Это входные данные калькулятора, а не цена оператора. AI-токены не равны стоимости модели: она зависит от модели, input/output split, cache, контекста, retries и tool calls. До запуска раскрывать лимит/кредит и евро-себестоимость, а не обещать unlimited.

## 5. Unit economics

### Базовые допущения
- VAT 21% — только сценарий для внутренней модели в Латвии; нельзя считать универсальным VAT ЕС или подтверждённым налоговым режимом смешанного bundle.
- Wholesale data €0.40/GB — гипотеза, не поставщицкая оферта.
- AI budget: €0.35 / €0.90 / €1.80.
- eSIM operations €0.20 на пользователя/мес.
- PSP 1.5% от gross + €0.25.
- Support €0.30, hosting/platform €0.10, refunds/fraud €0.05.
- Organic CAC allowance €0.20: рекламный бюджет может быть нулевым, но время основателя и производство контента не бесплатны.
- Regulatory allocation €0.0333/мес — сценарная доля от минимума €200/год на 500 активных абонентов, только если Krypton сама обязана регистрироваться как телеком-коммерсант.

### Расчёт
| Тариф | Gross | Net revenue | Variable cost | Contribution | Margin |
|---|---:|---:|---:|---:|---:|
| Connect | €4.99 | €4.12 | €1.96 | €2.17 | 52.5% |
| Creator | €9.99 | €8.26 | €4.18 | €4.07 | 49.3% |
| Power | €19.99 | €16.52 | €9.23 | €7.29 | 44.1% |

Contribution после указанных сценарных переменных расходов, но до фиксированных расходов компании, зарплат основателей, бухгалтерии, юридических расходов, повышенных возвратов и налога на прибыль. Это не EBITDA и не чистая прибыль.

### Чувствительность contribution к wholesale data
| Wholesale €/GB | Connect | Creator | Power |
|---:|---:|---:|---:|
| €0.40 | €2.17 | €4.07 | €7.29 |
| €0.80 | €1.77 | €2.07 | €1.29 |
| €1.20 | €1.37 | €0.07 | -€4.71 |

Power быстро теряет маржу при росте себестоимости данных. Go/no-go: contribution margin >=25% в базовом и реалистичном стресс-сценарии, все цены и покрытие подтверждены письменным договором, неизвестная стоимость означает NOT_SELLABLE.

## 6. Рекламные тексты

### RU — короткий пост
**Связь. AI. Web3. В одном месте.**

Krypton Connect объединяет eSIM-план от оператора-партнёра, AI-инструменты для работы и перевода, а также аналитику публичных Web3-данных в режиме только для чтения.

Без сказок о бесплатном безлимите. С понятными лимитами и прозрачной ценой.

Сейчас мы проверяем спрос в Европе и выбираем оператора для пилота. Это ранний preview, не действующее предложение мобильной связи.

### EN — short post
**Connectivity. AI. Web3. One clear workspace.**

Krypton Connect brings together a partner-powered eSIM plan, practical AI tools for work and translation, and read-only analytics of public Web3 data.

No “free unlimited internet” claims. Clear allowances. Transparent pricing.

We are validating demand in Europe and selecting an eSIM partner for a pilot. This is an early preview, not an active mobile service offer.

### RU — 20-секундный ролик
«Сколько отдельных приложений у тебя для связи, AI и Web3? Krypton Connect собирает их в одном интерфейсе: eSIM от оператора-партнёра, AI-помощник и аналитика без доступа к твоему кошельку. Сейчас мы проверяем спрос в Европе и готовим пилот. Следи за запуском».

### EN — 20-second video
“How many apps do you use for connectivity, AI and Web3? Krypton Connect brings them into one workspace: partner-powered eSIM, an AI assistant and analytics without access to your wallet. We’re validating demand in Europe and preparing a pilot. Follow the launch.”

No «unlimited», «free», «cheapest», «guaranteed coverage» or «guaranteed earnings» absent evidence and legally correct disclosures. Comparisons must align country, allowance, speed, fair-use, roaming, validity and tax.

## 7. Legal launch gates — EU and Latvia

Checklist for counsel, not legal advice. Commercial service is blocked until telecom, tax and privacy reviews are completed.

### G1 — eSIM / telecom authorisation (BLOCKING)
- SPRK says only a registered electronic communications merchant has the right to provide electronic communications services in Latvia.
- A merchant intending to provide public internet access/data transmission must notify SPRK before commencing the relevant service; rights arise after the Regulator has received all required information.
- Obtain Latvian counsel's written classification of Krypton's role: marketing agent, distributor/reseller, contractual provider or MVNO. An upstream carrier contract does not automatically settle whether Krypton itself is acting as a provider.
- If Krypton is registered as a provider, SPRK annual regulatory fee is 0.2% of net ECS turnover, minimum €200/year.
- eSIM/MVNE agreement must specify coverage, roaming, fair-use, speed, profile lifecycle, activation/deactivation, complaint/refund responsibility, outage SLA, customer-support RACI, controller/processor roles and data region.
- Until G1 is closed: no QR/SM-DP+ issue, activation or payment for connectivity.

Official sources:
- https://www.sprk.gov.lv/en/electronic-communications
- https://www.sprk.gov.lv/en/registration
- https://www.sprk.gov.lv/en/obligations-merchant
- https://www.sprk.gov.lv/lv/registresana-1

### G2 — telecom contract summary and consumer rights
- EECC Article 102 requires pre-contract information and applicable contract summary for publicly available ECS, on a durable medium or in an easily downloadable document.
- Disclose legal provider, gross price, recurring charges, data, speed, coverage/roaming countries, fair-use, validity, top-up, term, auto-renewal, cancellation, complaints and refunds.
- Distance-service withdrawal is generally 14 days. The handling of immediate eSIM activation, service commencement and any loss/proportional fee must use compliant separate consent and confirmation. No blanket “no refunds after QR” term without review.
- Avoid pre-ticked boxes, hidden renewal, dark patterns or vague unlimited claims.

Official:
- https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02018L1972-20241018
- https://eur-lex.europa.eu/eli/dir/2011/83/oj/eng
- https://www.ptac.gov.lv/en/right-withdrawal

### G3 — Latvian language
- Latvia Consumer Rights Protection Law Section 4(3) provides consumer rights to service in the state language, with Latvian as the primary oral language and Latvian versions of service documents and digital interfaces.
- Default the Latvian market UI and required consumer information to Latvian. RU/EN are additional user-selected language options.
- Legal terms, checkout, contract summary, support and complaint routes require a complete Latvian version.

Official:
- https://m.likumi.lv/ta/en/en/id/23309-consumer-rights-protection-law

### G4 — GDPR / ePrivacy
- Define controller/processor, purposes, lawful basis, minimisation, retention, data-subject rights, recipients, processors, international transfers and appropriate security for account, eSIM, billing, AI and analytics separately.
- Telecom identifiers, usage and location-related/traffic data can be personal data; collect only what the contracted role requires. Never turn customer residential connection into a proxy exit.
- Memory import uses selected text only, secret redaction, source SHA and line citations. No whole-disk/browser scan or hidden mic/screen capture.
- Before third-party AI processing, disclose provider/region/subprocessors/retention/training rules and sign appropriate DPA/transfer terms.
- Non-essential cookies and electronic direct marketing must follow ePrivacy and national rules; use separate marketing opt-in and easy unsubscribe.

Official:
- https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/
- https://www.edpb.europa.eu/system/files/2024-10/edpb_guidelines_202401_legitimateinterest_en.pdf

### G5 — AI Act (state as of 3 Dec 2026)
- Article 50 transparency provisions apply from 2 August 2026.
- Tell users when they interact with AI; do not make an AI assistant appear to be a human agent.
- Assess applicable machine-readable marking and disclosure for generated/manipulated audio, image, video and deepfake content, and disclosure rules for certain public-interest text. The 2 December 2026 transition only covers specified obligations for qualifying systems/content already on the market before 2 August; it is not a general exemption for new systems.
- Pilot AI use is productivity, translation and summaries — not high-impact eligibility, credit, employment or sensitive-person profiling.

Official:
- https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act
- https://ai-act-service-desk.ec.europa.eu/en/ai-act/faq/when-does-enforcement-start

### G6 — Web3, MiCA and payments
- V0 only reads public chain/market data. The legal classification depends on actual functionality and user promises.
- No custody, transfer on behalf of clients, execution, exchange, brokerage, order transmission, portfolio management, wallet signing, token issuance, stablecoin, yield, price peg, redemption or profit-sharing token.
- MiCA Article 59 generally requires CASP authorisation or a qualifying regulated-entity route to provide crypto-asset services in the EU. ESMA said the EU transitional period ends 1 July 2026; do not rely on an expired transition.
- Fiat/card programmes stay with authorised PSP/issuer; store masked references only, never PAN/CVV, bank logins or customer private keys.
- Internal EUR usage allowance is non-transferable and non-redeemable; do not market it as a crypto-token/e-money substitute.

Official:
- https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-59-authorisation
- https://www.esma.europa.eu/sites/default/files/2026-04/ESMA75-113276571-1679_Statement_on_the_End_of_Transitional_Periods_under_MiCA.pdf

### G7 — VAT, sanctions and marketing
- eSIM and AI may have different VAT classifications; bundle treatment must be reviewed. For cross-border B2C, establish customer location, place of supply and correct VAT/OSS handling; don't hard-code Latvian 21% as an EU-wide rate.
- Screen counterparties and corporate customers under applicable sanctions. Do not infer a person's sanctions status from Russian language; Russian-speaking EU residents are not, by that fact alone, prohibited customers.
- Keep marketing claims truthful, comparable and substantiated.

Official:
- https://taxation-customs.ec.europa.eu/taxation/vat/vat-directive/place-taxation_en
- https://eur-lex.europa.eu/eli/reg/2022/833/oj/eng

## 8. Miniature Inference ownership — reuse, do not duplicate

| Capability | Canonical owner | This PR |
|---|---|---|
| Product shell / preview | New Krypton Connect vertical slice | UI, language, plan preview and calculator |
| eSIM provider | Not selected | no-op design; issuing disabled |
| Identity / Passkey | Existing #21 architecture | no local password DB |
| Voice/control room | Issue #24 and PR #33 contract | integrate later through existing route |
| Memory import/retrieval | Issue #25 | one-shot extractive summary only; no persistent store |
| Task DAG / scheduler / workers | Task 001 / canonical shell | no second DAG |
| Inference admission / routing | Inference factory + Laya Desk | local validated draft through #32; no second router or scheduler |
| Billing / usage ledger / SpendIntent | Issues #22/#31 | calculator only; no payment ledger |
| Web3 chain/token/evidence | Studious Pancake | public read-only data only |

Memory summary contract:
- user-selected text only;
- SHA-256 source binding and line-level citation refs;
- common API/Bearer/private-key patterns redacted;
- summary explicitly labels itself EXTRACTIVE_NOT_LLM;
- missing context, semantic conflicts and freshness remain UNKNOWN/NOT_ANALYSED;
- no permanent store. Issue #25 remains canonical for approved import, dedupe, retrieval, lifecycle, citations and deletion.

## 8.1. AI connectivity with the existing Laya Desk (#32)

The bridge deliberately reuses the already implemented Laya route instead of adding another inference router, prompt compiler, scheduler or memory database:

- Krypton UI sends only the task text the user enters to `POST /api/ai/draft`.
- Krypton forwards it to `POST /api/laya/draft` on an explicit loopback URL.
- Laya calls its configured OpenAI-compatible local inference endpoint, validates the candidate against the current Laya workspace SHA and returns `VALIDATED_PLAN_ONLY`.
- The browser displays the validated plan and source SHA. `requires_user_review=true`; Krypton never calls `/api/laya/submit`.
- Redirects and environment proxies are disabled. Non-loopback URLs, credentials, query strings and path overrides are rejected.
- No task is enqueued; no scheduler, worker, GPU, cloud instance, paid API, payment or transaction is started.

**Important branch boundary:** PR #32 and PR #34 are currently on diverged branches (48 commits ahead / 83 behind in the GitHub compare). This PR uses the stable local HTTP contract and does not copy Laya code or retarget either PR. Until the branch histories are reconciled, run #32's Laya Desk in a separate Git worktree/process on port 8765 and Krypton from this PR on port 8766.

Laya Desk must be configured with its own local model endpoint using `LAYA_INFERENCE_URL` (and `LAYA_INFERENCE_MODEL`, when required) before AI drafting works. The local model URL is configured in the Laya process, not in Krypton. A missing or stopped Laya process returns a visible 503 instead of silently falling back to an external provider.

## 9. Run locally on Windows

From this PR #34 worktree, run:

    py -3.13 -m krypton_connect --host 127.0.0.1 --port 8766 --laya-url http://127.0.0.1:8765

Or use the project environment:

    .\\.venv\\Scripts\\python.exe -m krypton_connect --host 127.0.0.1 --port 8766 --laya-url http://127.0.0.1:8765

Open http://127.0.0.1:8766 and press Ctrl+C to stop. Start the Laya Desk process from the #32 worktree separately on http://127.0.0.1:8765. If Laya is unavailable, the rest of the Krypton preview continues to work; the AI draft panel reports the connection error.

Run tests:

    .\\.venv\\Scripts\\python.exe -m unittest discover -s tests -p "test_krypton_connect.py" -v

If needed, set PYTHONPATH to the repository root. The server refuses to bind outside loopback.

## 10. Next gates

P0 before public beta:
1. Confirm legal entity, brand/trademark/domain availability.
2. Written Latvian telecom role classification / SPRK advice.
3. At least three eSIM provider RFQs and a chosen partner.
4. Contract summary, terms, withdrawal/refund, Latvian-language consumer materials.
5. GDPR roles, DPA, security and retention map.
6. VAT/OSS classification.
7. Supplier-backed unit economics and price guardrails.

P1 after provider/legal gates:
1. Provider adapter using typed contract and provider sandbox.
2. OIDC/Passkey through approved identity component.
3. Integrate with canonical #25 memory and #24 voice/control room.
4. Integrate #31 SpendIntent/usage ledger in sandbox only.
5. Add privacy-safe metrics, support workflows, incident and deletion flows.

P2 production:
1. Multi-tenant isolation, secret management, hardened hosting, observability and backups.
2. Independent security review and penetration test.
3. PSP/issuer onboarding, taxes, customer support SLA, refunds and fraud controls.
4. CASP/legal classification before any regulated Web3 function.

Release guardrails: sellable=false; eSIM issue off; payments off; external provider calls off; wallet/sign/send/borrow/deploy/merge off. No public SaaS claim until legal, supplier, security and operational gates pass.
