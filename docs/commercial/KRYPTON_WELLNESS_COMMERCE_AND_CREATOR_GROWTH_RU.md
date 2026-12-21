# Krypton — план запуска Wellness Commerce и AI Growth (RU)

Дата: 21 декабря 2026  
Рынок первого этапа: Латвия, пилот в Риге.  
Расширение: Швейцария после отдельной проверки импорта, маркировки, VAT, продавца и fulfilment.  
Москва: отдельный локальный market-entry track; не включать в X Ads self-serve.  
Модель: dropshipping / supplier fulfilment; SPA — партнёрское бронирование.  
Статус: Draft-план. Не является разрешением на торговлю, оплату, рекламу или запуск внешних действий.

## 1. Стратегия и портфель

Рабочее позиционирование: **Krypton Everyday Wellness & Technology** — практичные товары и услуги для ухода за собой, воды, кофе и цифровой продуктивности плюс creator / sport / music community.

Четыре коммерческие вертикали:

1. SPA & Facial Massage — локальные услуги проверенных партнёров.
2. Water & Coffee — питьевая вода, фильтры, стекло, сталь, чёрный кофе и многоразовые кофейные аксессуары.
3. Oral Care — минималистичные повседневные товары для полости рта.
4. AI / Web3 / Creator — AI-приложения, автоматизация, кибербезопасность, музыка, спорт, авто и развлечения.

Каждая вертикаль получает собственный каталог, договорную модель, unit economics, разрешённые product claims, страновые ограничения и рекламную политику. Не делать одну общую кампанию со всеми продуктами.

Первый тест: одна SPA-процедура-партнёр и один подтверждённый water-filter SKU. Чёрный кофе и стальные кофейные аксессуары — второй тест. Oral Care — следующий слой. AI/Web3 продукт развивается отдельным software stream.

## 2. Канонические владельцы

Не создавать новые дублирующие control plane, scheduler, task graph, provider cost ledger, product registry, payment router, RepoIntel graph или ad spend ledger.

| Функция | Canonical owner |
|---|---|
| Общая платформа, Laya, Task DAG, permissions, STOP | Miniature issue #36 |
| Product registry / verified claims | Miniature issue #27 |
| Memory / source provenance | Miniature issue #25 |
| Provider usage / compute cost ledger | Miniature issue #22 |
| Payment quote / SpendIntent / approval | Miniature issue #31 |
| X Ads drafts / analytics | Miniature issue #54 |
| Chrome / voice / operator surface | Miniature #24, #55, #151 |
| RepoIntel | Studious Pancake |
| DeepSeek / MI300X inference | SUPER |

PR #150 остаётся общим Laya/Krypton агрегатором. PR #149 уже определяет тарифную гипотезу и X acquisition — не создавать второй SaaS pricing plan. PR #127 остаётся глобально FROZEN. Этот документ не размораживает backlog. Каждый implementation PR должен быть небольшим, Draft и иметь точный base SHA.

## 3. SPA / Facial Massage — Латвия → Швейцария

### MVP
- Немедицинский расслабляющий facial massage.
- 30/45/60 минут — только если такие процедуры реально оказываются партнёром.
- Подарочные сертификаты отложить до определения стороны договора, возвратов, срока действия и VAT.
- Бронирование сначала как request; не обещать подтверждённый слот без подтверждения поставщика.

### Onboarding партнёра
Собрать:
- юридическое имя, регистрационные и контактные данные;
- фактический адрес и место оказания услуги;
- точный scope процедуры, длительность, цена, расписание;
- квалификационные документы, если требуются для конкретной услуги;
- подтверждение гигиенических требований;
- подтверждение notification to Veselības inspekcija, когда применимо;
- договор, ответственность, отмены, жалобы и возвраты;
- правила фото, отзывов, privacy и consent.

Латвийская Veselības inspekcija сообщает, что providers of beauty services должны уведомить инспекцию о начале деятельности; указываются вид услуги, место и контакты. Проверять каждого партнёра отдельно.

### Booking flow
Выбор партнёра и услуги → запрос времени → подтверждение поставщиком → подтверждение пользователю → запись статуса визита/отмены/жалобы. MVP не принимает деньги от имени салона; оплату получает сам поставщик. Перед marketplace checkout отдельно проверить merchant-of-record, ответственность, VAT, refunds и chargebacks.

### Claims
Описывать услугу, длительность, место и исполнителя. Не заявлять лечение, детокс, устранение болезней, гарантированное омоложение или физиологические эффекты без правовой и доказательной основы.

## 4. Water Filters — glass + stainless, no plastic in water path

Жёсткое пользовательское требование: питьевая вода не должна контактировать с пластиком. Это техническая проверка каждого SKU, а не только рекламный слоган.

Для каждого компонента water path получить материалы и документы: корпус, крышка, соединители, прокладки, кран, трубки, housing, filter media и внутренние детали. Силиконовые детали также раскрывать и учитывать в составе. До полной проверки запрещены claims “zero plastic” и “100% plastic-free”. Более узкий claim “no plastic in the water-contact path” допустим только после документального подтверждения всех водоконтактных компонентов.

### Supplier / SKU evidence pack
- Производитель, бренд, точная модель, GTIN/EAN, партия.
- Юридическое лицо и контакты производителя; EU Responsible Person, если требуется.
- Страна происхождения, EU stock location, dispatch и returns location.
- Bill of materials и декларации материалов, контактирующих с водой.
- Применимые conformity assessment / national hygiene documents.
- Test reports для конкретных claims по удалению загрязнителей с указанными условиями.
- Ресурс и цена картриджей, доступность замен.
- Гарантия, дефекты, recall, product liability и batch traceability.
- Стоимость fulfilment, доставки, VAT, упаковки, боя и возвратов.
- Письменный supplier SLA и inventory feed.

### Регуляторная дата
С 31 декабря 2026 начинают применяться harmonised EU hygiene requirements для применимых материалов и изделий, контактирующих с питьевой водой. Возможен переходный режим до 31 декабря 2032 для изделий, у которых на дату применения ещё действует национальный сертификат соответствия гигиеническим требованиям. Не считать, что все фильтры и filter media регулируются одинаково: EU Commission разъясняет различие между Article 11 для применимых конечных материалов/изделий и Article 12 для water-treatment chemicals и filter media, где требования устанавливают государства-члены. Поставщик обязан классифицировать конкретный SKU и предоставить правильные доказательства.

SKU state machine: DRAFT → DOCUMENTS_PENDING → COMPLIANCE_REVIEW → APPROVED_FOR_LISTING → ORDER_ENABLED; дополнительно PAUSED / REJECTED.

ORDER_ENABLED невозможен без проверенной идентичности товара, документов на материалы, подтверждённых claims, актуального EU stock, возвратов, гарантии и consumer disclosure.

## 5. Black Coffee & Stainless Coffee Gear

### Начальный ассортимент
- обычный чёрный кофе: зерно или молотый кофе от EU supplier;
- стальная кружка / travel mug / держатель фильтра;
- стеклянный coffee server;
- многоразовый стальной фильтр при подтверждённой чистке и качестве;
- запасные части и аксессуары.

Пищевые продукты и supplements держать раздельно. Не запускать «smart coffee stack» с nootropic-добавками в MVP.

### Food compliance
Для упакованного кофе проверить правильное наименование, ингредиенты для смесей/ароматизированных вариантов, массу, срок годности, хранение, responsible operator, партию и обязательную маркировку. Онлайн-карточка должна содержать обязательную информацию до покупки. Health/nutrition claims — только при наличии точного разрешённого основания.

### Маркетинг
Продавать вкус, обжарку, происхождение, аромат, способ приготовления, удобство и качество аксессуаров. Не позиционировать кофе как лекарство, smart drug, лечение или гарантированный cognitive enhancer.

Для каждого steel/glass accessory проверить крышку, уплотнение, покрытие, фильтр, внутренний слой, клей и упаковку. “Stainless steel body” не означает, что весь товар сделан из стали.

## 6. Oral Care

Стартовый ассортимент:
- stainless-steel tongue scraper;
- стеклянный стакан;
- сменные насадки/щётки с прозрачным составом материалов;
- контейнеры для нити и travel accessories.

Не обещать профилактику/лечение заболеваний без доказательств и правовой проверки. CE не нужно заявлять автоматически: оно применяется только к категориям товаров, для которых его требуют гармонизированные правила ЕС. Проверять GPSR traceability и сведения о производителе / ответственном лице, если применимо.

## 7. AI / Web3 / Auto / Fun / Music / Sport

Отдельное software/community-направление, которое в будущем может финансироваться из реальной прибыли commerce.

### Продукты
1. AI personal assistant и voice-to-task.
2. Chrome / Windows PC automation с видимыми разрешениями.
3. Codex / CLI coding workflow, repository agents и независимый evaluator.
4. Creator toolkit: оригинальная музыка, рифмы, языковая адаптация, субтитры и video clipping.
5. Sports community / training content organizer — не медицинская диагностика.
6. Auto owner tools: maintenance reminders, service record, vehicle research — не safety-critical autonomous driving.
7. Web3 read-only monitoring, wallet/contract risk alerts и evidence receipts — без custody, signing или trading в MVP.

### Роли агентов
- Voice/Intent Agent: push-to-talk, editable transcript, typed intent, RU/EN/LV.
- Chrome Agent: только выбранная вкладка, видимый контекст, save/search/action preview.
- PC Agent: allowlisted Windows UI Automation, app switching, STOP, action receipt.
- Codex Worker: isolated worktree, bounded file scope, code/test/diff.
- Research Agent: источники, supplier/API/market research.
- Creator Agent: original music/video, rights metadata, captions, export drafts.
- Campaign Agent: approved claims → ad creative → campaign draft.
- Evaluator: independent tests, privacy, cost, acceptance.
- Finance Agent: contribution margin, refunds, cohort retention и AI funding allocation.

Все агенты управляются единственным Miniature Task DAG/scheduler/budget/permission/STOP. Никакого скрытого cross-chat чтения или unrestricted shell.

### Как commerce финансирует AI app
Создать внутренний earmarked development budget только из realized contribution margin, а не gross revenue.

На каждый заказ считать: net revenue без начисленного VAT − supplier cost − fulfilment/shipping subsidy − payment fees − returns/refunds/chargebacks − ad CAC − support/packaging = contribution margin.

Сначала покрываются VAT/налоги, refunds, операционный резерв и обязательства. Только после этого владелец может утвердить долю положительной реализованной contribution margin на разработку AI app. Начальное распределение = 0%, пока нет фактических продаж и проверенных затрат. Кредит AMD, оценка компании и прогнозная выручка не считаются коммерческим доходом.

## 8. Рынки и каналы

### Латвия — старт
- Пилот в Риге.
- Латышский для юридически значимой информации; русский и английский дополнительно.
- Латвия присутствует в текущем списке стран X self-serve Ads.
- Paid SPA campaign — только после policy classification; без medical/cosmetic treatment claims.
- Ordinary water/coffee/accessories retail campaigns — после SKU/legal review.
- Проверить local stock, доставку и возвраты.

### Швейцария — следующий рынок
- Швейцария присутствует в текущем списке стран X self-serve Ads.
- До продаж определить Swiss seller/importer, VAT, customs, food labelling, product standards и consumer disclosures.
- Swiss FSVO указывает, что supplements — продукты питания, а не терапевтические средства; их нельзя рекламировать как продукты для лечения/предотвращения болезней. Nutrition/health claims должны соответствовать швейцарскому праву.
- Язык и маркировка зависят от целевого кантона/региона.
- Проверить local fulfilment/returns либо реальную экономику доставки из ЕС.

### Москва / Россия — отдельный local-market track
- Россия отсутствует в текущем X self-serve advertiser-country list. Поэтому X Ads не включать в acquisition plan для Москвы.
- X ограничен в России, а российский закон запрещает рекламу на ресурсах с ограниченным доступом. Не использовать VPN, proxy rotation или account-location misrepresentation.
- X healthcare policy дополнительно говорит: реклама медицинских услуг в России запрещена, а применимые ads targeting Russia должны быть на русском. Это не означает, что российский рекламный аккаунт доступен для self-serve.
- Выбирать локальные каналы только после проверки текущего законодательства, площадки, рекламодателя, категории товара и платёжного/налогового маршрута.
- ФАС указывает, что переходный период по рекламе в Telegram/YouTube заканчивается 31 декабря 2026; меры ответственности возобновляются с 1 января 2027. Не строить январскую кампанию на этих платформах.
- Требуется отдельная проверка российского продавца/дистрибьютора, налогообложения, импорта и обработки данных.

## 9. X Ads Funnel — Latvia / Switzerland

Разделять кампании по продуктам, странам и целям. Не объединять SPA, water filters, coffee, oral care и AI app в одно объявление.

1. Evidence gate: SKU/partner approved, claims library, документы, наличие, продавец, доставка/бронирование, возвраты и privacy.
2. Creative factory: варианты 15/30/60 секунд, языковые версии LV/RU/EN для Латвии; DE/FR/IT/EN для Швейцарии по целевой аудитории.
3. Awareness: видео о материалах, качестве, вкусе и услуге; измерять qualified visits и video completion.
4. Consideration: точный состав, тесты, цена замены картриджа, условия услуги; измерять product view, availability check, add-to-cart или booking-start.
5. Conversion: checkout или confirmed booking; учитывать фактические покупки, refunds и contribution margin.
6. Retention: замена картриджа и повтор кофе только с consent; повторная SPA-запись по правилам приватности.
7. Optimization: A/B creative и landing pages, market/language split, остановка при stale stock, плохой fulfilment, убыточной марже или истёкших документах.

### Campaign groups
| Кампания | Аудитория | Conversion event |
|---|---|---|
| SPA Riga | Взрослая локальная аудитория, интерес к услугам города | Booking confirmed |
| Glass/steel water filter | Обычная retail аудитория | Purchase |
| Black coffee / steel gear | Coffee/home brewing | Purchase |
| Oral Care | Обычная retail аудитория | Purchase |
| AI/Web3 apps | Founders, developers, creators | Qualified signup / activation |
| Creator / music / sport / auto | Сообщества и интересы | App signup / event registration |

### Важные X policy gates
- X self-serve Ads: Latvia и Switzerland есть в списке, Russia отсутствует.
- SPA: X включает health/wellness и medical/cosmetic services в ограниченную категорию. Для Латвии и Швейцарии не обнаружено общего исключения для такой категории. До paid SPA ads получить policy classification/authorization; не маскировать медицинскую услугу под wellness.
- Supplements / “smart drugs” / nootropics: X относит health/wellness supplements/substances к ограниченной категории и глобально запрещает рекламу drugs/drug paraphernalia, кроме узких исключений для определённых стран/лицензированных рекламодателей. В MVP не продавать и не рекламировать nootropics, controlled substances, prescription stimulants, cannabis, MDMA, psilocybin или сходные продукты.
- Чёрный кофе рекламировать как ordinary food/drink: roast, flavour, origin, preparation. Не обещать когнитивное или лечебное действие.
- Не использовать медицинские данные, диагнозы или специальные категории данных в рекламных audiences/events.
- Кампании остаются PAUSED/DRAFT до human approval, утверждённого funding instrument, бюджета, валюты, дат, аудитории, destination, creative и compliance gate.
- Старый предложенный $25 ad pilot из PR #149 не является одобрением. Начальный ad spend = 0 до отдельного SpendIntent authorization.

### Рекламные тексты для теста после approvals

**Water:** “Glass and stainless steel, with material details you can verify. Explore a more considered way to filter drinking water.”

**Coffee:** “Black coffee. Your roast, your ritual. Discover carefully sourced coffee and durable glass-and-steel brewing accessories.”

**SPA:** “A quiet moment in Riga. Discover a relaxing facial massage session from a locally verified provider.” Использовать только после policy classification.

**AI app:** “Turn repetitive browser and development tasks into reviewable workflows. One assistant, clear permissions, and a visible action history.”

## 10. PR / Implementation roadmap

Каждый PR — узкий Draft, отдельная проверка и SHA.

### W1 — Miniature: feat(commerce): evidence-gated supplier and SKU catalogue
- Product/Service/Supplier schemas, source evidence, claims и market restrictions.
- SKU review state machine; без checkout/order submission.
- GPSR manufacturer/responsible-person fields, water-contact evidence, food label fields.
- Acceptance: supplier missing, stale stock, unsupported claim или compliance evidence → ORDER_ENABLED запрещён.

### W2 — Miniature: feat(spa): verified provider booking request MVP
- Partner onboarding, service catalog, provider evidence, availability request, partner confirmation.
- Цена, адрес, provider, cancellation, privacy и контакты.
- Нет platform payment capture и medical claims.
- Acceptance: unverified provider не публикуется; booking не confirmed без партнёра.

### W3 — Miniature: feat(store): water filter and coffee accessory storefront
- Изначально 1 approved filter SKU, 1 coffee product и 1 steel/glass accessory.
- Product page, shipping quote, checkout выключен до seller/returns/VAT/legal gate.
- Supplier stock/tracking через mocks.
- Acceptance: все компоненты water/food-contact path инвентаризированы; claims без подтверждения блокируются.

### W4 — Miniature: feat(ads): evidence-backed X campaign draft factory
- Reuse issue #54.
- Approved claims registry, market/language matrix, creatives, URLs/UTM, pixel event contract и PAUSED drafts.
- Раздельные бюджеты, human approval.
- Acceptance: AI copy не может создавать/активировать кампанию или тратить деньги; sensitive health data блокируется.

### W5 — Miniature: feat(analytics): contribution margin and AI reinvestment ledger
- Reuse #22/#31, не создавать второй ledger.
- Order-level margin, refunds, fulfilment, ad spend, VAT, supplier payouts, AI reinvestment envelope.
- Initial reinvestment allocation = 0% до positive realized margin и owner cap.
- Acceptance: gross revenue не считается profit; refunds/chargebacks уменьшают realized margin; funding requires owner approval.

### W6 — Miniature: feat(laya): voice-driven commerce research and campaign review
- Voice → research task → evidence → SKU/partner draft → approval → ad draft.
- Chrome selected-tab evidence capture, Codex CLI task, DevTools browser testing adapters.
- Только existing Task DAG/scheduler/permissions/STOP.
- Acceptance: web content untrusted; prompt injection не может отправить заказ, оплату, пост или изменить permissions.

### W7 — SUPER: inference scale evidence
- Отдельный reproducible TP8 1214 benchmark с точным provider/hardware/runtime/model provenance.
- Не зависит от commerce и не разрешает serving customers.

### W8 — Switzerland market pack
- Swiss import, food labels, claims, VAT, consumer T&Cs, returns и fulfilment.

### W9 — Moscow/Russia market pack
- Local legal counsel, distribution and channel review.
- Не использовать X self-serve, restricted foreign platforms, VPN/proxy или ложную geolocation.
- Проверять только реально доступные локальные площадки и допустимые ordinary products.

## 11. Metrics / STOP rules

Пилотные показатели (цели к калибровке, не обещания):
- SPA: partner response time, request-to-confirmed conversion, show-up rate, refund/complaint rate.
- Water: product view-to-cart, conversion, delivery-in-full/on-time, breakage/defect, return rate, cartridge repeat purchase, contribution margin.
- Coffee: product margin, repeat purchase, subscription churn, damage/return, landed cost.
- Ads: cost per qualified visit, booking-start, purchase, confirmed booking and net contribution after returns.
- AI app: activation, task completion, weekly retention, accepted tasks, support burden, cost per accepted task.
- AI reinvestment: cleared contribution margin, reserve coverage and approved reinvestment amount.

Автоматически PAUSE SKU/campaign/provider, если:
- истекли документы или поставщик меняет модель/материалы;
- water-contact evidence или traceability отсутствует;
- stock stale, нарушен delivery/returns SLA;
- есть safety report, recall или повторяющийся дефект;
- рекламный claim не подтверждён или budget неизвестен;
- SPA provider теряет нужное уведомление/qualification/hygiene status;
- contribution margin уходит в минус за утверждённый порог;
- consent/privacy/conversion tracking не проходит проверку.

Никакого автоматического увеличения бюджета или активации кампании.

## 12. Sources checked

- X Ads self-serve eligibility: https://help.x.com/en/business-and-advertising/about-eligibility-for-x-ads
- X Health and pharmaceutical products/services: https://help.x.com/en/business-and-advertising/healthcare
- X Drugs and drug paraphernalia: https://help.x.com/en/business-and-advertising/drugs-and-drug-paraphernalia
- X geo targeting: https://help.x.com/en/business-and-advertising/geo-gender-and-language-targeting
- EU Drinking Water Directive implementation: https://green-forum.ec.europa.eu/implementation-drinking-water-directive_en
- EU Delegated Regulation 2024/370: https://eur-lex.europa.eu/eli/reg_del/2024/370/oj
- EU Delegated Regulation 2024/371: https://eur-lex.europa.eu/eli/reg_del/2024/371/oj
- Latvia Veselības inspekcija — beauty service notification: https://www.vi.gov.lv/lv/pazinosana-par-skaistumkopsanas-un-tetovesanas-pakalpojumu-sniegsanu-0
- Latvia Veselības inspekcija — beauty hygiene FAQs: https://www.vi.gov.lv/lv/higienas-prasibas-skaistumkopsana-jautajumi-un-atbildes
- Swiss FSVO food supplements: https://www.blv.admin.ch/en/food-supplements
- Swiss FSVO nutrition and health claims: https://www.blv.admin.ch/en/nutrition-and-health-claims
- Swiss FSVO food labelling: https://www.blv.admin.ch/en/food-labelling
- Swiss SME Portal — e-commerce obligations: https://www.kmu.admin.ch/en/statutory-obligations-swiss-and-european-e-commerce-laws
- Russia FAS advertising clarifications (2026): https://www.consultant.ru/document/cons_doc_LAW_551538/

## 13. Current boundaries

- Планирование בלבד; поставщик не подключён, SPA provider не проверен, SKU не одобрен, checkout/store не опубликован, X Ads campaign не создан.
- Нет рекламного бюджета, оплаты, закупки товара, supplier order или customer billing.
- Нет продаж/рекламы nootropics, prescription stimulants, MDMA, cannabis, psilocybin и других controlled substances.
- Нет hidden capture, cookies, browser-history scraping, proxy/geolocation evasion, arbitrary shell, automatic publication или automatic merge.
- PR #127 остаётся глобально FROZEN.
