# Web3, RWA and on-chain capital rails for AI infrastructure
## Как финансировать AI-технологии через цифровые финансовые активы, DePIN и институциональные инструменты
**Miniature | Research and strategy extension | 9 December 2026**

**Статус:** стратегия и исследование. Документ не выпускает токены, не создаёт фонд/SPV, не организует финансирование, не приобретает активы, не закладывает обеспечение и не развёртывает кошельки или smart contracts.

**Parent:** Miniature PR #114 — AI Capital Acceleration Playbook and OpenAI multipath plan.  
**Institutional research:** Studious Pancake PR #733.  
**Related Miniature:** PR #112 ownership/capital plan; #113 institutional investor deck.

---

## 1. Executive conclusion

Web3 может добавить полезные инструменты финансирования и операционной работы в AI-стратегию, но простое представление актива в виде токена не создаёт новых денег.

Наиболее полезные направления:

1. **Токенизированные фонды денежного рынка и государственные бумаги** — управление ликвидностью и, если эмитент, кастодиан, кредитор и применимое право разрешают, использование в качестве обеспечения.
2. **Токенизированные облигации, private-credit и фондовые доли** — представление регулируемых инвестиционных требований, организация первичного выпуска, учёта, дистрибуции и обслуживания.
3. **Токенизированные receivables и потоки лизинговых платежей** — соединение контрактов AI-клиентов и GPU-инфраструктуры с asset-backed/private-credit финансированием.
4. **Проектные SPV для дата-центров, GPU и энергетики** — капитал под конкретные активы и договоры реального спроса.
5. **Stablecoins и tokenized deposits** — расчёты по допустимым платежам, а не источник инвестиционного капитала.
6. **DePIN/compute marketplaces** — поиск независимой GPU-мощности и измерение загрузки. Это предложение вычислительных ресурсов, а не автоматически источник капитала.
7. **Протокольные гранты и ecosystem treasuries** — финансирование исследований, открытого ПО, интеграций и образования на условиях конкретных программ.
8. **Tokenized collateral и permissioned on-chain lending** — обеспеченное финансирование при письменном согласии держателя актива, кредитора, кастодиана и соблюдении правил.

Роль Miniature — **слой AI-workload, compute sourcing, asset evidence и outcome orchestration**, а не криптобиржа, эмитент токенов, управляющий фондом, брокер, кастодиан, эмитент stablecoin или нелицензированный DeFi-кредитор.

**Главное сообщение:** Miniature связывает реальный спрос на AI, предложение вычислений и доказательства для финансирования. Регулируемые институты могут самостоятельно выпускать, хранить, финансировать и переводить допустимые активы через собственные регулируемые инфраструктуры. Мы предоставляем данные о нагрузке, загрузке, стоимости и контрактных результатах.

---

## 2. Почему токенизация важна, но не является триллионным shortcut

### 2.1 Рыночные данные

IOSCO в отчёте *Tokenization of Financial Assets: 2026 Monitoring Report* за ноябрь 2026 года сообщает, что отслеживаемый рынок токенизированных RWA вырос примерно с **$16 млрд на 1 июля 2025 года до $37 млрд на 30 июня 2026 года**. Отмечается коммерческий прогресс в fixed-income и money-market fund продуктах, токенизированных облигациях, asset-backed instruments и долях фондов. При этом IOSCO подчёркивает, что рынок остаётся переходным, фрагментированным, а большая часть деятельности — ранняя или исследовательская.

Источник: https://www.iosco.org/library/pubdocs/pdf/IOSCOPD832.pdf (November 2026, Executive Summary and sections 3–4).

По данным собственного курируемого RWA-реестра Dune, на 7 декабря 2026 года UTC:
- $32,6 млрд отслеживаемого AUM;
- 429 продуктов;
- 76 эмитентов;
- 3,8 млн держателей.

В этот реестр не входят payment stablecoins. Методология Dune использует circulating supply и справочную/рыночную цену продуктов, включённых в собственную curated registry. Это снимок конкретного набора продуктов, а не аудированная оценка всего мирового рынка. Его нельзя объединять с данными IOSCO/RWA.xyz как будто это одна и та же методология.

Источник: https://dune.com/markets/rwa

### 2.2 Где уже есть институциональное применение

IOSCO описывает:
- токенизированные казначейские бумаги и money-market funds;
- токенизированные облигации и краткосрочный долг;
- asset-backed и private-credit инструменты;
- токенизированные доли фондов;
- применение токенов для collateral mobility, margin, repo и settlement.

В отчёте приводятся примеры: Franklin OnChain U.S. Government Money Fund вырос с $790 млн до $2,4 млрд с 1 июля 2025 по 30 июня 2026; BlackRock USD Institutional Digital Liquidity Fund завершил период с $2,2 млрд; Spiko EU T-Bills MMF вырос примерно с €260 млн до €900 млн. Это примеры существующих продуктов, а не доказательство, что Miniature может инвестировать в них, брать под них кредит или распространять их.

IOSCO также описывает конкретное применение токенизированных долей Spiko MMF в качестве обеспечения в DeFi lending arrangement с участием Société Générale Forge и Morpho. Это пример определённой структурированной интеграции, а не общее разрешение закладывать любой RWA-токен в любой протокол.

### 2.3 Масштабная реальность

$32,6 млрд в отслеживаемом реестре Dune — подтверждение функционирующего, но пока небольшого сегмента финансовой системы. Это не замена прогнозу J.P. Morgan в $5,5 трлн AI/data-centre funding. Токенизация — возможный слой эффективности и дистрибуции существующих рынков капитала, а не механизм мгновенного увеличения институциональных денег в 100 раз.

---

## 3. Полный каталог финансовых активов, которыми можно финансировать технологии

| Актив / инструмент | Экономическая основа | Как может финансировать AI/tech | Возможная роль Miniature | Главное ограничение |
|---|---|---|---|---|
| Tokenized Treasury bills / government MMF units | Государственный долг или доли фонда | Управление денежными резервами; допустимое обеспечение для кредитной/repo линии | Read-only asset evidence и treasury workflow | Токенизация сама не создаёт новый капитал; требуется согласие эмитента/кастодиана/кредитора |
| Tokenized bank deposits | Обязательство коммерческого банка по депозиту | Расчёты и программируемые платежи в институциональных системах | Интеграция счетов и расчётов через банк | Требования банковского и платёжного регулирования |
| Payment stablecoins | Требование к эмитенту в рамках правил резерва/погашения | Расчёты с поставщиками и трансграничные платежи там, где разрешено | Billing/settlement adapter через регулируемого провайдера | Это платёжный инструмент, не инвестиционный капитал; redemption, reserve и depeg risk |
| Tokenized corporate bonds / project notes | Долговое требование к эмитенту/SPV | Первичная эмиссия финансирует оборудование, площадку, энергию и мощность | Проектные данные, отчётность и операционные метрики | Securities rules, раскрытие информации, ограничения перевода и обслуживание долга |
| Tokenized private-credit interests | Доля участия в кредитном фонде/портфеле | Капитал инвесторов направляется в фонд, который кредитует AI-проекты | Данные о заёмщике, активах, загрузке и ковенантах | Управляющий фондом, кастодиан, дистрибуция и допустимые инвесторы |
| Tokenized private-equity / venture-fund units | Экономическая доля в фонде/компании | Первичный капитал фонда может инвестировать в технологические компании | Portfolio KPI и operating evidence | Неликвидность, ограничения переводов и правила фонда |
| Tokenized preferred equity in SPV/company | Доля с определёнными правами | Первичная эмиссия финансирует компанию или актив | Software/evidence layer, не торговая площадка токенов | Права акционера, dilution, valuation и transfer restrictions сохраняются |
| Tokenized receivables / invoices | Договорное право получить платёж | Factoring, purchase of receivables, warehouse facility | Проверка использования, происхождения invoice и приёмки клиентом | Кредитный риск дебитора, споры, dilution, уступка и recourse |
| GPU/equipment lease receivables | Поток лизинговых платежей и/или залог оборудования | Финансирование оборудования и обеспеченное кредитование | Отчёты по использованию и загрузке оборудования | Амортизация, технологическое устаревание, остаточная стоимость |
| Data-centre rent / colocation receivables | Договорная аренда и сервисные платежи | Недвижимость/инфраструктурный долг и проектное финансирование | Подтверждение спроса и загрузки | Концентрация арендаторов, разрешения, электроэнергия и refinancing risk |
| SPV project bonds/equity | Доля или долг отдельного проекта | Дата-центр, AI factory, power, cooling или GPU fleet | Подтверждение нагрузки и operating contracts | Капитал SPV не является денежными средствами Miniature OpCo |
| Power project debt/equity and PPA cash flows | Генерация энергии, сетевые и power contracts | Электроэнергия, storage, grid-connected capacity | Forecast compute demand and energy use | Разрешения, подключение, цена энергии, контрагент и стройка |
| Tokenized commodities / gold | Право на товар/кастодируемый металл | Диверсификация портфеля/обеспечение, если кредитор принимает | Read-only asset registry | Не финансирует AI напрямую; custody и redemption risk |
| BTC/ETH and liquid digital assets | Волатильный криптоактив | Потенциальное обеспечение кредита с overcollateralisation | Risk monitor only | Haircuts, liquidation, bridge/custody risk; не использовать как базовый runway |
| DePIN compute-network credits/tokens | Доступ/стимул/расчёт в compute network | Оплата реальных GPU workloads или стимулы провайдерам | Поиск GPU и benchmark результатов | Рыночная капитализация токена не равна доступной мощности или деньгам |
| Protocol/ecosystem grants | Бюджет DAO/фонда/экосистемы | Open-source adapters, research, evaluation, education | Реестр грантов и milestone reporting | Конкурсность, ограничения использования и отсутствие ликвидности инвестора |
| IP licence royalties / software revenue rights | Договорные платежи по лицензии | Royalty finance или кредит под подтверждённую выручку | Проверка использования лицензии и поступлений | Права на IP, уступка договора, оценка и bankruptcy remoteness |

### Приоритеты для Miniature

**Первая очередь:** customer receivables, contracted compute offtake, software subscription revenue, GPU/equipment lease cash flows и project-level debt/equity. Они напрямую связаны с реальным технологическим спросом.

**Вторая очередь:** допустимые tokenized Treasury/MMF collateral и settlement инструменты через регулируемых третьих лиц. Они могут улучшить управление ликвидностью и обеспечением у зрелого предприятия/проекта.

**Третья очередь:** токенизированные private-credit/private-equity interests и проектные securities. Это перспективные каналы институциональной дистрибуции, но требуют юридической структуры, лицензированных посредников и проверки eligibility.

**Исследовательская:** кредит под криптообеспечение, DePIN incentives, permissioned on-chain lending и токенизированные IP royalties. Не финансировать ими фиксированную зарплату или долгосрочный capex без полноценной оценки рисков.

---

## 4. Двенадцать Web3/финансовых инструментов и их назначение

### 1 — Tokenized Treasury / money-market fund units

Допустимые институциональные держатели могут владеть токенизированными денежными инструментами. Если документация продукта и кредитор разрешают, доли могут использоваться для обеспечения, repo или secured liquidity.

**AI связь:** зрелый SPV/институциональный участник может управлять временно свободной ликвидностью или допустимым collateral. Это не способ pre-revenue Miniature получить кредит без активов и кредитного одобрения.

Нужны регулируемый эмитент, custody, eligibility, redemption/settlement terms, юридическое владение, письменное согласие кредитора, haircuts и margin procedures.

### 2 — Tokenized private-credit / infrastructure-fund units

Регулируемый фонд выпускает или ведёт цифровой реестр инвесторских долей и кредитует инфраструктурные проекты.

**AI связь:** private-credit средства могут финансировать GPU leases, дата-центры, энергию и обеспеченные контрактные потоки.

**Роль Miniature:** поставщик программного обеспечения/данных по спросу и использованию активов. Не управлять чужим фондом и не распространять его доли без требуемого разрешения.

### 3 — Tokenized project bonds / SPV notes

Отдельный проектный эмитент выпускает долг; первичные поступления используются для документированного проекта.

**AI связь:** GPU fleet, AI factory, data-centre construction, cooling/network и power infrastructure.

Нужны права на активы, разрешения, электроэнергия, EPC, спецификация оборудования, оффтейк, независимая техническая/финансовая проверка и законный путь размещения.

### 4 — Tokenized receivables and revenue-backed facilities

Invoices/контрактные receivables могут быть уступлены, проданы или заложены кредитору/warehouse/SPV.

**AI связь:** корпоративные SaaS invoices, платный API/compute resale, colocation payments, equipment leases и принятые клиентом AI implementation invoices.

Прогноз, LOI без обязательств и оценка рынка не являются receivables. Требуется существующий дебитор, подтверждённая работа, право уступки, платёжная история и анализ споров.

### 5 — GPU leasing, equipment finance и sale-and-leaseback

Лизингодатель или SPV покупает оборудование и предоставляет его compute operator/customer по договору.

**AI связь:** расширение мощности без необходимости Miniature покупать каждый GPU самостоятельно.

Токен может использоваться как цифровая запись актива или права, но юридический титул, залог и право изъятия оборудования определяются применимым имущественным правом.

### 6 — Tokenized collateral, repo и intraday liquidity

Высококачественные активы, например допустимые доли MMF или государственные бумаги, перемещаются и закладываются в кредитной/рыночной инфраструктуре.

**AI связь:** улучшение ликвидности зрелых SPV и институциональных держателей.

Это не multiplier: кредит создаёт обязательство, collateral становится обременённым и подверженным margin calls. Нельзя считать один актив свободным обеспечением для нескольких кредитов.

### 7 — Stablecoin / tokenized-deposit settlement

Расчёт по разрешённому коммерческому invoice, трансграничному платежу или транзакции с ценными бумагами.

**AI связь:** расчёты с поставщиками, подрядчиками и marketplace participants через допустимого платёжного провайдера.

**Не капитал:** stablecoin — платёжный инструмент/требование к эмитенту. Объём переводов не равен привлечённым инвестициям. Важны резервы, погашение, insolvency, AML/KYC и территориальные ограничения.

В США GENIUS Act подписан 18 июля 2025 года; OCC implementing final rule имеет дату вступления в силу 18 января 2027 года для организаций, входящих в его область применения. Это не универсальное разрешение каждому стартапу выпускать payment stablecoins.

### 8 — Tokenized venture/private-equity shares or fund units

Цифровое представление реальных акций/долей фонда с признанным эмитентом, реестром, кастодианом/transfer agent и допустимой дистрибуцией.

**AI связь:** допустимые инвесторы могут участвовать в первичной инвестиции в технологическую компанию или отдельный проект.

**Miniature:** не использовать как начальный shortcut. Сначала определить юрисдикцию компании, права на IP, cap table, права классов акций, оценку и shareholder agreement.

Primary issuance даёт деньги эмитенту; secondary sale — продавцу акций. Tokenization это не меняет.

### 9 — DePIN decentralized compute supply

Независимые центры обработки данных и GPU-поставщики публикуют мощность, цену и характеристики; заказчики публикуют запрос; провайдеры подают bids; клиент выбирает поставщика и оформляет lease.

**AI связь:** Miniature может использовать подходящие сети как дополнительный источник вычислений, сравнивать price/performance/reliability/region и фиксировать результаты workloads.

Akash официально описывает провайдеров, предлагающих CPU/GPU, память, хранилище и сеть, конкурирующих по цене, производительности, надёжности, локации и функциям. Заказ публикуется, провайдеры делают bids, пользователь выбирает lease. Это рынок вычислительных услуг, а не инвестиция в Miniature.

Токен сети, используемый для стимулирования/расчётов, не является автоматически ценной бумагой, проектным equity или юридически признанным collateral. Нельзя оценивать доступное финансирование по token market cap.

### 10 — Protocol grants, ecosystem treasuries and public-goods funding

Конкурсные гранты, hackathons, open-source bounties, research awards и экосистемная поддержка.

**AI связь:** финансировать connectors, evaluation datasets, open-source model tooling, образование, interoperability, security work и research compute.

Нужен отдельный календарь грантов: заявитель, юрисдикция, milestone, matching requirement, IP terms и ограничения использования. В кассу можно засчитать только фактически полученный грант; он может быть ограничен только R&D/public benefit.

### 11 — On-chain collateralised credit

Заёмщик закладывает допустимые токенизированные активы и получает кредит/стейблкоин от подходящего кредитора или протокола.

**AI связь:** потенциально финансировать проектный cash gap или временную ликвидность институционального владельца обеспечения.

Необходимы: принятие актива кредитором, разрешение эмитента, custody, lender-approved valuation/oracle, liquidity and liquidation plan, overcollateralisation/haircut, юридический титул и проверка заёмщика.

При падении цены, отказе oracle/bridge/custody или исчезновении ликвидности ликвидация может произойти в самый неблагоприятный момент. Не финансировать такой структурой постоянную зарплату или долгосрочную инфраструктуру.

### 12 — Tokenized energy/compute/carbon certificates

Цифровая запись подтверждённых атрибутов возобновляемой энергии, энерго-сертификатов, carbon credits или compute-service entitlements там, где соответствующий реестр признаёт актив.

**AI связь:** отчётность об энергетике, требования корпоративной закупки, подтверждение green power или энергетический проект с отдельными денежными потоками.

Сертификат — не проектный кредит, carbon offset — не PPA, compute credit — не cash. Запретить двойной учёт экологических атрибутов.

---

## 5. Какие Web3-активы отслеживать в Miniature

Создать read-only evidence adapter поверх существующей canonical системы событий и финансовых доказательств Miniature. Не создавать второй asset database или treasury ledger.

Для каждого актива хранить:

- asset_id, issuer, instrument class и legal wrapper;
- token contract/address, chain, standard и network;
- underlying asset и юридический владелец актива;
- issuer, servicer, custodian, transfer agent и security trustee;
- права держателя: equity, debt, fund unit, beneficial claim, payment claim или access entitlement;
- юрисдикция, регистрация/исключение из prospectus, eligibility инвестора и правила transfer;
- issuance/redemption, maturity, lock-up, NAV и источник оценки;
- collateral eligibility, кредитор, haircut, margin и liquidation conditions;
- liens, previous pledges, recourse и bankruptcy remoteness;
- аудит, attestations/proof-of-reserves, отчётность и legal opinions;
- oracle dependency, bridge exposure, smart contract audit и admin-key governance;
- settlement asset, валюта погашения, комиссии и cut-off;
- ограничения/expiry, provenance и дата последней проверки;
- категория стоимости: cash, commitment, in-kind compute, collateral capacity, secondary liquidity или market price.

### Обязательные статусы

- DISCOVERED — продукт/токен найден.
- ISSUER_VERIFIED — проверены документы эмитента.
- LEGAL_RIGHTS_VERIFIED — проверены права и юридическое требование.
- CUSTODY_VERIFIED — проверены кастодиан и segregated assets.
- TRANSFER_ELIGIBLE — понятны условия перехода права.
- COLLATERAL_ACCEPTED — названный кредитор письменно принял актив как обеспечение.
- BORROWING_DRAWN — поступления по займу получены.
- PRIMARY_CAPITAL_CLOSED — первичный выпуск закрыт и cash proceeds поступили эмитенту.
- SECONDARY_TRANSFER_ONLY — существующий инструмент сменил держателя; эмитент не получил новых денег.
- SETTLEMENT_ONLY — платёжный инструмент, не финансирование.
- COMPUTE_CAPACITY_LEASED — договор/lease вычислений действует.
- GRANT_AWARDED / GRANT_RECEIVED — решение о гранте и поступление денег учитываются отдельно.
- UNKNOWN / EXPIRED / RESTRICTED / REJECTED — неизвестное, истёкшее, ограниченное или отклонённое состояние.

Нельзя переводить DISCOVERED в COLLATERAL_ACCEPTED, COMMITTED или FUNDED только по token price, TVL, market cap, анонсу или балансу публичного кошелька.

---

## 6. AI infrastructure capital stack — OpCo отдельно от инфраструктурных активов

### Miniature operating company (OpCo)

Источники:
- клиентская subscription/implementation выручка;
- первичный VC/strategic equity;
- гранты на подходящие R&D;
- vendor/cloud credits (не деньги);
- venture debt только после доказуемой выручки и приемлемых ковенантов;
- secondary sale для личной ликвидности основателя, но не для кассы компании.

Использование:
- runtime, агенты, routing и evaluation;
- security, privacy, compliance и data infrastructure;
- продажи, внедрение и customer success;
- working capital и исследования.

### Compute/GPU SPV

Источники:
- sponsor equity / preferred equity;
- asset-backed senior debt;
- equipment leasing/vendor credit;
- customer capacity offtake/prepayments;
- tokenized project notes только через допустимую regulated issuance/distribution structure.

Использование:
- GPU, серверы, сеть, racks, cooling и deployment;
- maintenance and replacement reserves.

### Data-centre/power SPV

Источники:
- institutional infrastructure equity;
- senior project debt/project bonds;
- mezzanine/private credit;
- PPA и utility contracts;
- anchor tenant lease/offtake;
- guarantee/first-loss только при юридическом разрешении и бюджетной поддержке.

Использование:
- площадка, разрешения, подключение, производство/хранение энергии, здание и cooling.

### Asset/fund distribution wrapper

Регулируемая токенизация может представлять допустимые project bonds, fund units или receivables. Роли эмитента, управляющего, кастодиана, transfer agent/administrator, servicer и торговой площадки остаются у соответствующих регулируемых участников. Miniature поставляет software, demand и utilisation evidence по контракту.

### Цепочка финансирования

1. Клиент подписывает binding/minimum-commitment contract.
2. Compute operator предоставляет проверенную мощность и цену/SLA.
3. Квалифицированный спонсор формирует отдельный project SPV.
4. Проверяются permits, права на активы, электроэнергия, оборудование и offtake.
5. Допустимые инвесторы/кредиторы подписывают инвестицию или кредит.
6. Деньги поступают непосредственно эмитенту/SPV по условиям закрытия и use-of-proceeds.
7. SPV покупает оборудование/строит объект.
8. Miniature маршрутизирует workload и фиксирует загрузку, производительность и принятые результаты.
9. Платежи клиентов обеспечивают эксплуатацию и debt service.
10. После истории стабильной загрузки возможны refinancing или вторичный transfer для ликвидности и рециклинга капитала.

Токенизация может улучшить реестр, дистрибуцию, settlement, collateral mobility и автоматизацию обслуживания. Она не заменяет ни один из этих шагов.

---

## 7. DePIN и вычислительные рынки

### Akash как проверяемый пример

Официальные документы Akash описывают:
- независимых провайдеров/data-centre operators, предлагающих CPU/GPU, RAM, storage и network;
- конкуренцию по цене, performance, reliability, location и features;
- публикацию capacity, pricing и attributes;
- orders, provider bids, выбор пользователя и on-chain lease;
- залог AKT провайдером только на время активных bids/leases, а не как постоянное обеспечение.

Источники:
- https://akash.network/docs/learn/core-concepts/providers-leases/
- https://akash.network/docs/learn/core-concepts/deployments/
- https://stats.akash.network/
- https://akash.network/pricing/gpus/

Статистика dashboard изменяется и должна проверяться при каждом использовании. Она не является аудированной финансовой отчётностью и не доказывает платёжеспособность провайдера.

### Miniature workflow

- подключать разрешённый provider catalogue/API;
- нормализовать GPU, VRAM, price, region, availability и uptime;
- запускать воспроизводимый benchmark и workload compatibility test;
- проверять deployment/lease и фактическое выполнение;
- измерять cost per accepted result, failures, retries и refunds;
- ранжировать провайдеров по заранее раскрытым клиентским критериям;
- держать traditional-cloud fallback для критичных enterprise workloads;
- не передавать секреты и регулируемые данные неподтверждённым инфраструктурам;
- платить провайдеру по его условиям через допустимый платёжный маршрут.

Другие DePIN/compute сети можно исследовать по той же методике; интеграцию нельзя обещать до реализации и тестирования надёжности.

### Экономический эффект

DePIN может улучшить price discovery, раскрыть idle capacity, дать малым провайдерам доступ к заказам и помочь измерять использование разных площадок.

DePIN сам по себе:
- не инвестирует деньги в Miniature;
- не гарантирует постоянную GPU-мощность;
- не превращает AKT/другой токен в надёжное обеспечение;
- не финансирует дата-центр;
- не заменяет power contracts, permits, insurance, security и customer agreements.

---

## 8. OpenAI presentation: как встроить Web3, не делая его главным предложением

OpenAI лучше подходить сначала как к модельному, deployment, distribution и technical partner. Web3/RWA — optional finance and infrastructure layer за пределами OpenAI.

### Что предлагаем OpenAI

1. Model distribution: больше enterprise/developer workloads на моделях OpenAI, где они best-fit.
2. Enterprise runtime: AI coding/automation с budget limits, traces, human approval и independent evaluation.
3. Provider-neutral compute: OpenAI и другие APIs, clouds и допустимые decentralized providers по политике клиента.
4. Capital-readiness evidence: согласованные данные о demand и utilization для сторонних compute/infrastructure projects.
5. Regulated on-chain asset infrastructure: если независимое регулируемое учреждение выберет tokenized notes, MMF collateral или stablecoin settlement для проекта, Miniature может связать это с операционными и workload данными; OpenAI не просят выпускать токены или одобрять финансовый продукт.
6. Public AI access: отдельный спонсируемый и ограниченный доступ студентам, исследователям и стартапам по действующим квотам и grants.

### Что просим OpenAI

- technical discovery и Partner Network eligibility;
- пилот 1–3 enterprise coding/automation workflows;
- feedback по model routing, evaluation и secure deployment;
- обсуждение co-sell только после квалификации и клиентских доказательств;
- API/credits/discounts только в рамках официально доступных программ;
- техническая дискуссия о compute-demand evidence и enterprise adoption.

### Чего не просим

- выпускать, гарантировать, рекламировать или обеспечивать токены Miniature;
- передавать долю IPO/private funding OpenAI;
- хранить активы инвесторов или stablecoins;
- поддерживать unregulated token sale или DeFi lending;
- гарантировать вычислительные мощности, безлимитные кредиты или поток клиентов;
- разрешить говорить OpenAI-backed до подписанного соглашения;
- эксклюзивность моделей.

### Три варианта сообщения

**A. Enterprise-first (рекомендуемый):**  
"Miniature turns AI into measured enterprise workflows. OpenAI gets more paid model deployments; customers get accepted outputs with cost and quality evidence. Our capital rails are independent and optional."

**B. Infrastructure-first:**  
"AI facilities need real workloads and reliable utilisation. Miniature turns customer demand into capacity specifications and independently measured usage. Regulated infrastructure partners may use those records when underwriting project finance."

**C. Open ecosystem:**  
"We want a competitive AI market in which models, clouds, DePIN compute, universities and startups interoperate. OpenAI can participate as a leading provider without requiring customers or providers to surrender independence."

---

## 9. Регулирование ЕС/Латвии и США

### 9.1 Токенизированные ценные бумаги остаются ценными бумагами

SEC 28 января 2026 года описала tokenized security как финансовый инструмент, представленный в виде crypto-asset, у которого запись владения полностью или частично ведётся через crypto network. Правовая классификация зависит от underlying instrument и структуры; токенизация не отменяет федеральные securities laws.

Источник: https://www.sec.gov/newsroom/speeches-statements/corp-fin-statement-tokenized-securities-012826-statement-tokenized-securities

SEC Innovation Exemption от 17 сентября 2026 года — временное, условное и ограниченное послабление для конкретных Tokenized Securities Venues и определённых tokenized NMS stocks. Это не универсальное разрешение любому эмитенту продавать акции или облигации на любой публичной DEX.

Источник: https://www.sec.gov/newsroom/press-releases/2026-90-sec-issues-innovation-exemption-facilitate-trading-tokenized-nms-stock-request-comment

### 9.2 EU MiCA не заменяет MiFID для финансовых инструментов

MiCA Article 2(4)(a) исключает crypto-assets, которые квалифицируются как financial instruments. Токен, предоставляющий права акции, облигации или доли фонда, нужно оценивать в рамках существующего законодательства о ценных бумагах/фондах/инвестиционных услугах (MiFID, Prospectus Regulation, AIFMD и другие применимые правила). Название utility token само по себе не определяет юридическую классификацию.

Источники:
- https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-2-scope
- https://www.esma.europa.eu/sites/default/files/2025-03/ESMA75453128700-1323_Guidelines_on_the_conditions_and_criteria_for_the_qualification_of_CAs_as_FIs.pdf

### 9.3 DLT Pilot Regime ограничен и предполагает разрешённую инфраструктуру

ESMA указывает, что авторизованные investment firms/market operators могут подать заявку на DLT MTF; авторизованные CSD — на DLT settlement system; комбинированная система также возможна для квалифицированных операторов. Новым участникам нужна соответствующая временная авторизация. Круг инструментов и порогов режима ограничен.

Источник: https://www.esma.europa.eu/esmas-activities/digital-finance-and-innovation/dlt-pilot-regime

Miniature должна интегрироваться через надлежащим образом авторизованных эмитента, оператора, кастодиана, transfer agent или payment provider, а не автоматически становиться торговой площадкой.

### 9.4 Stablecoins

В США GENIUS Act подписан 18 июля 2025 года; implementing final rule OCC имеет дату вступления в силу 18 января 2027 года для организаций, подпадающих под соответствующие правила. Это нормативная рамка, не blanket permission для выпуска stablecoins стартапом.

Источники:
- https://www.occ.ustreas.gov/topics/charters-and-licensing/genius-act/index-genius-act.html
- https://www.occ.ustreas.gov/news-issuances/bulletins/2026/bulletin-2026-50.html

В ЕС требования MiCA к reserve, redemption и авторизации asset-referenced/e-money token применяются в зависимости от вида продукта и эмитента. Платёжная схема требует проверки issuer, redemption, custody, transfers, AML/KYC, sanctions, tax, accounting и юрисдикции.

### 9.5 Что проверить юристам перед выпуском, продажей, переводом, залогом или кредитом

- юридическая классификация актива и прав держателя;
- устав/полномочия issuer/SPV;
- реестр акционеров/кредиторов и beneficial ownership;
- custody и segregation;
- transfer restrictions и investor eligibility;
- prospectus или применимое exemption;
- лицензии fund manager, investment services, broker, exchange, custody;
- AML/KYC, sanctions screening и платёжные требования;
- налоги, бухгалтерский учёт, insolvency и perfection of security;
- smart-contract audit, upgrade/admin-key governance и oracle;
- valuation, haircuts, margin calls, liquidation и dispute process.

### 9.6 Риски IOSCO

IOSCO выделяет правовую определённость владения/передачи, связь on-chain и off-chain записей, хранение и safeguarding, права инвестора и раскрытие рисков, операционную/киберустойчивость, smart contracts, network bridges и oracles. Отдельно указывается, что держатель токена может иметь требование к эмитенту/SPV/посреднику, а не прямое владение underlying asset.

---

## 10. Исключения: не выдавать за решения по финансированию

1. Flash loans — атомарное краткосрочное заимствование с возвратом в той же транзакции; не создаёт долгосрочный working capital, payroll runway или GPU capex.
2. Perpetual futures/derivatives — рыночная экспозиция и плечо, не первичное финансирование технологий.
3. Unbacked token launches — цена и market cap токена не являются cash flow, обязательством инвестора или collateral.
4. Нерегулируемые tokenized shares — название токена не отменяет securities law и не создаёт права акционера.
5. Liquid staking/restaking loops как операционная касса — slashing, smart-contract, liquidity, rehypothecation и liquidation risks.
6. Algorithmic stablecoins/reflexive collateral loops — нельзя предполагать стабильность погашения или обеспечения при стрессе.
7. Bridged assets без юридической и custody карты — bridge representation не доказывает право на underlying.
8. Token market cap/TVL как funding — TVL, volume, market cap и perpetuals notional не являются денежными поступлениями эмитента.
9. Двойной залог активов/receivables — один актив нельзя учитывать/закладывать дважды.
10. Продажи розничным инвесторам до проверки eligibility и разрешений — не использовать как default route.

---

## 11. План реализации для Miniature

### Phase 0 — Research and risk policy (0–30 дней)
- вести taxonomy активов и official source registry;
- выбрать небольшое число примеров tokenized Treasury/MMF, receivables и DePIN;
- документировать issuer/custody/rights/redemption/jurisdiction;
- определить, какие данные доступны read-only и какие требуют лицензированной интеграции;
- никаких кошельков, токенов, кредитов, переводов или залогов.

### Phase 1 — Read-only evidence adapter (30–60 дней)
- подключить разрешённые public/provider metadata feeds;
- нормализовать instrument, issuer, chain, custodian, restrictions и status;
- сохранять provenance, on-chain/off-chain lineage и valuation timestamp;
- импортировать DePIN capacity/pricing как compute supply, а не финансирование;
- сохранять UNKNOWN для отсутствующих прав, collateral или provider facts;
- тестировать stale prices, wrong contracts, missing issuer и legal-wrapper mismatch.

### Phase 2 — Compute procurement pilot (60–90 дней)
- выбрать workload без чувствительных данных;
- сравнить традиционный cloud и подходящую decentralised provider marketplace;
- проверить регион, hardware, uptime, price, data handling и output quality;
- фиксировать lease, реальное использование, accepted task, payment и SLA;
- не направлять данные клиента на неподтверждённую инфраструктуру.

### Phase 3 — RWA/asset finance discovery (3–6 месяцев)
- выбрать независимого regulated intermediary и юриста;
- подготовить гипотетический compute-SPV data room: offtake, equipment, lease и project cashflow;
- обсудить receivable/equipment collateral с lender;
- изучить tokenized MMF collateral только для допустимых институциональных участников;
- не выпускать и не закладывать токены до проверки прав и письменного принятия актива кредитором.

### Phase 4 — Optional regulated integration (6–12 месяцев)
- интегрировать только лицензированного issuer/market infrastructure/payment provider;
- работать с KYC/KYB/eligibility/transfer restrictions только через допустимого поставщика;
- пилотировать отчётность tokenized note или receivable в отдельном SPV при выполнении условий;
- сохранить банковские рельсы как fallback;
- публичный case study только с разрешением и подтверждёнными результатами.

### Acceptance metrics

- 100% отслеживаемых активов имеют issuer/legal wrapper или статус UNKNOWN;
- ни один актив не становится collateral-eligible без письменного подтверждения кредитора;
- ноль двойных залогов/transaction IDs;
- contract address и chain проверены;
- NAV/price freshness и oracle source видны;
- compute providers подтверждают leases, а не только listed capacity;
- task success и cost per accepted outcome измеряются;
- платежи сверяются с invoices/leases;
- нет неразрешённых финансовых транзакций и cross-chain bridges;
- compliance review одобрен для конкретного workflow.

---

## 12. Капитал и accounting — не считать дважды

| Событие | Категория | Считать новым финансированием технологий? |
|---|---|---|
| Первичная продажа новой SPV bond/equity | Primary financing SPV | Да, когда сделка закрыта и cash proceeds получены |
| Первичная подписка на фондовые доли | Primary fund capital | Да для фонда, но не автоматически для Miniature |
| Secondary token trade | Передача владения | Нет нового issuer capital |
| Tokenized Treasury/MMF holding | Актив/инструмент cash management | Нет, само владение токеном не привлекает деньги в технологию |
| Заём под tokenized MMF | Secured borrowing | Кредитная ликвидность/обязательство, collateral обременён |
| Stablecoin payment supplier | Settlement/payment | Нет, это платёжный оборот |
| DePIN GPU lease paid in token/stablecoin | Compute expense/contract | Нет, это покупка мощности |
| Protocol grant cash receipt | Grant funding | Да, ограниченное non-dilutive финансирование после поступления |
| Provider capacity credit | In-kind compute | Неденежный ресурс |
| Token market cap / TVL / perp notional | Market indicator | Нет |
| Refinancing existing loan | Refinancing | Только net incremental proceeds считаются новыми деньгами |
| Founder share token secondary | Founder liquidity | Нет средств эмитенту |
| SPV loan proceeds | Project financing | Деньги проектной компании, не Miniature OpCo |
| Purchase of equipment with SPV proceeds | Use of proceeds | Не второе финансирование |

---

## 13. OpenAI-facing proposal

**Мы не просим OpenAI выпускать токены, поддерживать DeFi, хранить криптоактивы, финансировать Miniature SPV или передавать нам IPO proceeds.**

Мы предлагаем:
- OpenAI Partner Network review и technical discovery;
- один–три enterprise workflows на OpenAI models;
- multi-provider runtime и independent evaluator;
- измерение cost, quality, latency и accepted outputs;
- отдельное необязательное financial-infrastructure приложение для compute projects, где регулируемые институты могут использовать tokenized bonds/MMF collateral/receivables;
- case study только после согласия клиента и доказуемых результатов.

OpenAI Partner Network публично предлагает build, co-sell и delivery решений. Web3/RWA — дополнительная инфраструктурная возможность вокруг AI-проектов, а не главный аргумент для партнёрства.

Источник: https://openai.com/business/partners/

**Заключительная формулировка:**

"Miniature connects real AI workloads to measurable outcomes. We can route demand to traditional clouds, independent compute providers and, where legally available, tokenized financial infrastructure operated by regulated partners. OpenAI gains more enterprise deployments and paid usage; customers gain provider choice and cost transparency; institutional partners receive better operating evidence — without requiring a single closed provider or a crypto-native financial product."

---

## 14. Source register

1. IOSCO, *Tokenization of Financial Assets: 2026 Monitoring Report*, November 2026:
   https://www.iosco.org/library/pubdocs/pdf/IOSCOPD832.pdf
2. Dune, Tokenized RWA registry, snapshot 7 Dec 2026 UTC:
   https://dune.com/markets/rwa
3. SEC, Statement on Tokenized Securities, 28 Jan 2026:
   https://www.sec.gov/newsroom/speeches-statements/corp-fin-statement-tokenized-securities-012826-statement-tokenized-securities
4. SEC, Innovation Exemption for specified Tokenized Securities Venues, 17 Sep 2026:
   https://www.sec.gov/newsroom/press-releases/2026-90-sec-issues-innovation-exemption-facilitate-trading-tokenized-nms-stock-request-comment
5. MiCA Article 2 scope:
   https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-2-scope
6. ESMA guidelines on crypto-assets qualifying as financial instruments:
   https://www.esma.europa.eu/sites/default/files/2025-03/ESMA75453128700-1323_Guidelines_on_the_conditions_and_criteria_for_the_qualification_of_CAs_as_FIs.pdf
7. ESMA DLT Pilot Regime:
   https://www.esma.europa.eu/esmas-activities/digital-finance-and-innovation/dlt-pilot-regime
8. EU MiCA text:
   https://eur-lex.europa.eu/eli/reg/2023/1114/oj/eng
9. OCC GENIUS Act implementation information:
   https://www.occ.ustreas.gov/topics/charters-and-licensing/genius-act/index-genius-act.html
10. OCC Bulletin 2026-50:
   https://www.occ.ustreas.gov/news-issuances/bulletins/2026/bulletin-2026-50.html
11. Akash providers and leases:
   https://akash.network/docs/learn/core-concepts/providers-leases/
12. Akash deployment lifecycle:
   https://akash.network/docs/learn/core-concepts/deployments/
13. Akash network statistics:
   https://stats.akash.network/
14. OpenAI Partner Network:
   https://openai.com/business/partners/

---

## 15. Non-claims

- Tokenization does not create underlying capital or remove credit risk.
- No tokenized asset is collateral unless a named lender has accepted it in writing.
- Miniature is not claimed to be eligible to issue shares, bonds, fund units, payment stablecoins or securities tokens.
- Dune registry, TVL, volume, market cap and perp notional are not claimed as capital raised.
- Akash or any DePIN network is not claimed to guarantee uptime, institutional-grade SLA or financing.
- No OpenAI investment, endorsement, credit allocation, co-sell approval or tokenization partnership is claimed.
- No asset, token, wallet, SPV, fund, lending facility, payment provider, collateral pledge or on-chain transaction was created or activated.
