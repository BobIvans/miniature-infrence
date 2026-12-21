# Krypton Netherlands Wellness Commerce, Product Compliance & Creator Vlog

**Дата:** 21 декабря 2026  
**Статус:** PROPOSED / RESEARCH ONLY  
**Wave:** 007  
**Родитель:** PR #146  
**Исполнение:** PARKED. Репозиторий FROZEN; dispatch=false, workers=0, spend=$0.

## 1. Цель

Собрать законную платформу для небольшого commerce + creator бизнеса в Нидерландах:
- дропшиппинг обычных товаров: водяные фильтры, расходники и системы обслуживания, кофемашины и аксессуары;
- проверенные пищевые продукты и пищевые добавки с разрешённым составом и корректной маркировкой;
- B2B software и SaaS для контроля ассортимента, поставщиков, качества, заказов, возвратов и customer support;
- нидерландский vlog: поездки, культура, кофейная техника, вода, бытовые продукты, creator production;
- голосовой AI-контроль разрешённых задач, видео-монтаж, субтитры, перевод и analytics.

**Граница:** не создаём интернет-магазин, рекламу, платёжный маршрут или курьерскую доставку для каннабиса, псилоцибиновых грибов, иных наркотиков, контролируемых психоактивных веществ, research chemicals или рецептурных препаратов. Система не должна помогать обходить Opiumwet, муниципальные правила или запреты онлайн-продажи и доставки.

## 2. Нидерландские правила по контролируемым веществам

Официальные источники на дату исследования:
- Government.nl: политика терпимости к небольшим продажам каннабиса внутри соответствующих coffeeshops и строгие муниципальные условия: https://www.government.nl/themes/family-health-and-care/drugs/toleration-policy-regarding-soft-drugs-and-coffee-shops
- Business.gov.nl: coffeeshop не может предлагать hash/weed онлайн и не может доставлять наркотики клиентам; действуют возрастные, резидентские, рекламные, количественные и муниципальные ограничения: https://business.gov.nl/regulations/cannabis-sale-coffeeshop/
- Douane Nederland: наркотики, охваченные Opiumwet, нельзя заказывать онлайн для доставки почтой или курьером: https://www.douane.nl/onderwerpen/online-shoppen-en-pakketpost/shoppen-bij-een-buitenlandse-webwinkel/dit-mag-u-niet-online-kopen/drugs-online-bestellen/
- Trimbos: псилоцибиновые paddos запрещены, truffles не запрещены в описанной правовой классификации; психоделики могут вызывать тревогу, спутанность, длительные реакции и психоз у предрасположенных людей; смешивание с алкоголем и другими веществами повышает риск плохого опыта: https://www.trimbos.nl/wp-content/uploads/2025/10/PFG79047-Folder-7-dingen-die-je-moet-weten-over-Tripmiddelen.pdf

Из этого нельзя делать вывод, что любая позиция, продаваемая как smart-shop product, автоматически легальна для всех форм импорта, рекламы, пересылки, интернет-продажи или трансграничной доставки. Truffle / smart-shop SKU не включать в автоматизированный каталог или checkout до отдельного письменного заключения нидерландского юриста о составе, форме, классификации продукта и канале продажи.

## 3. Допустимые commerce-направления для MVP

| Категория | Статус MVP | Автоматизация |
|---|---|---|
| Домашние водяные фильтры и картриджи | candidate | supplier QA, catalogue, delivery, returns |
| Кофемашины, кофемолки и аксессуары | candidate | catalogue, product comparison, support |
| Обычные пищевые продукты | conditional | food safety, labelling, traceability |
| Пищевые добавки с разрешённым составом | conditional | ingredient, label, claim and supplier checks |
| Oxygenated / oxygen water | research_only | не допускать медицинских обещаний без разрешённого подтверждения |
| Вейп/вапорайзер hardware | research_only | не публиковать, не рекламировать и не продавать до отдельной проверки Dutch product rules |
| Рецептурные лекарства и fasting drugs | blocked | никаких заказов/продажи/доставки; только referral к лицензированным медслужбам |
| Каннабис, псилоцибиновые грибы и контролируемые вещества | blocked | нет каталогизации, рекламы, платежей, заказа, исполнения и доставки |
| Research chemicals / designer drugs / неясные смеси | blocked | fail-closed; никакой продажи под маркировкой "not for human consumption" |

Статусы относятся к программной политике MVP, а не являются юридическим разрешением продавать конкретный продукт.

## 4. Compliance engine для каждого SKU

До публикации товара система создаёт ProductComplianceRecord:
- SKU, GTIN, supplier, manufacturer, country of origin;
- полный состав, концентрация/количество, CAS/EC identifier где применимо;
- назначение и intended use;
- классификация: ordinary consumer good / food / supplement / medicine / controlled substance / unknown;
- EU/Dutch regulatory checks, novel-food checks и import requirements;
- доказательства поставщика, сертификаты и тест-отчёты;
- label language, required warnings, batch / expiry and traceability;
- claims inventory для product page, ads, social posts and influencer scripts;
- jurisdiction and channel: NL domestic / cross-border / B2B / online / physical retail;
- approved reviewer, review date and expiry date.

Правило: **unknown ingredient or unclear classification = BLOCKED**. Нельзя разрешать товар только потому, что поставщик, маркетплейс или smart shop его предлагает.

## 5. Добавки, грибы как пища и wellness products

Business.gov.nl и NVWA указывают, что пищевые добавки и травяные препараты подпадают под специальные Dutch/EU требования:
- разрешённые ингредиенты и предельные количества;
- безопасность, гигиена и supplier due diligence;
- информация и предупреждения на этикетке на нидерландском языке;
- рекомендуемая суточная порция и активные ингредиенты;
- недопустимость запрещённых веществ;
- запрещены медицинские claims для продуктов питания и добавок;
- health claims допускаются только если они разрешены и подтверждены.

Официальные материалы:
- https://business.gov.nl/regulations/making-selling-food-supplements/
- https://www.nvwa.nl/onderwerpen/voedselveiligheid/voedingssupplementen/voedingssupplementen-importeren-produceren-of-verkopen
- https://www.nvwa.nl/onderwerpen/voedselveiligheid/voedingsclaims-en-gezondheidsclaims/regels-voor-online-promoten-van-levensmiddelen

Обычные съедобные культивируемые грибы — отдельная пищевая категория, но проверка идентичности, происхождения, безопасности и food labelling всё равно обязательна. Психоактивные грибы, трюфели и психоактивные смеси в этот MVP не включать.

## 6. Водяные фильтры, oxygen water и кофе

### Фильтры и картриджи
- вести точную модель, серийный номер, материалы корпуса, ресурс картриджа и совместимость;
- запрашивать независимые тест-отчёты по конкретным загрязнителям и условиям испытаний;
- не заявлять "удаляет всё", "лечит", "детоксицирует" или "лечит болезни";
- ясно указывать, какие загрязнители уменьшаются, при каких условиях, ресурс и ограничения;
- автоматизировать напоминания о замене картриджа и обслуживание.

### Oxygen water
- классифицировать как пищевой продукт/напиток, если таковым является;
- не заявлять, что питьё кислородной воды лечит гипоксию, повышает насыщение крови кислородом или заменяет медицинский кислород без надлежащего разрешённого доказательства и правовой проверки;
- любые health claims проходят EU/NL claims review.

### Кофе и кофемашины
- разрешить обзоры, сравнение моделей, maintenance tutorials и каталог аксессуаров;
- публиковать честные характеристики, гарантию, совместимость и стоимость обслуживания;
- отделить affiliate link от редакционного рейтинга и явно раскрывать коммерческие отношения.

## 7. Вейп / vaporizer / материалы без пластика

Для исследовательской спецификации материалов, а не руководства по употреблению веществ:
- предпочитать документированные материалы и подтверждённую производителем спецификацию;
- для деталей, контактирующих с горячим воздушным потоком, исследовать боросиликатное стекло, документированную керамику и подходящую нержавеющую сталь;
- исключать неизвестные покрытия, неизвестные эластомеры, клеи и пластмассы в горячем воздушном тракте;
- запрашивать состав, температурные пределы, миграционные/выщелачивающие тесты и соответствие для intended use;
- не считать наличие water attachment доказательством безопасности или фильтрации всех вредных веществ;
- не пить воду из камеры/водяного адаптера и не использовать её для питья;
- не добавлять в ингаляционный тракт масла, ароматизаторы, бытовую химию, витамины или кислородную воду;
- любые продажи самого vaporizer, никотиновых/THC продуктов или аксессуаров с конкретным drug use-case оставить blocked/research_only до отдельной legal/product review.

Важная медицинская оговорка: вода в водяной камере не делает THC безвредным, не отменяет impairment и не подтверждает, что ингаляция безопасна. CDC сообщает о рисках для памяти, внимания, принятия решений, о рисках концентратов и возможных загрязнителей; дым каннабиса повреждает ткани лёгких. Источник: https://www.cdc.gov/cannabis/faq/

## 8. E-commerce architecture для разрешённых товаров

Разрешённый MVP:
1. supplier onboarding + KYC/KYB там, где требуется;
2. SKU compliance ingestion;
3. product catalogue и локализация на NL/EN/RU;
4. pricing, inventory и обычная доставка разрешённых товаров;
5. customer consent, checkout, VAT/accounting records;
6. fulfillment, tracking, returns и refunds;
7. customer support и warranty workflows;
8. supplier scorecards, defect/return analytics;
9. fraud/chargeback controls;
10. audit log и product recall workflow.

Не включать:
- drug category checkout;
- courier routing or delivery status for controlled substances;
- hidden product aliases or misleading product descriptions;
- evasion of age, residency, advertising or jurisdiction controls;
- stablecoin route designed to conceal seller, buyer, location, beneficial owner or transaction purpose.

Web3 платежи для разрешённых товаров — отдельный этап после проверки MiCA/CASP, AML, sanctions, consumer-protection, tax and accounting obligations. MVP может использовать обычный лицензированный PSP; не выпускать собственный stablecoin и не хранить клиентские средства.

## 9. Creator / Netherlands vlog

Разрешённые creator pipelines:
- planning → filming → consent check → transcript → subtitles → translation → editing → accessibility QA → draft export;
- обзоры фильтров воды, кофе, бытовой техники и законного wellness;
- travel / culture / technology vlog с уважением к приватности людей и местным правилам съёмки;
- лицензированная музыка или оригинальный звук;
- rights registry и source attribution;
- ручное подтверждение перед публичной публикацией или расходом на рекламу.

Не строить drug promotion, наркотические call-to-action, affiliate funnels для контролируемых веществ или инструкции для их приобретения.

## 10. Эксперименты с веществами и приоритет защиты мозга

Этот commerce-проект не должен создавать протоколы употребления, дозировки или автоматические эксперименты с веществами.

Для пользовательской безопасности:
- не смешивать вещества, включая каннабис, психоделики, стимуляторы, алкоголь, рецептурные препараты и "smart drugs";
- не воспринимать последовательность "по одному в течение дня" как доказательство безопасности: эффекты, остаточное действие и взаимодействия могут перекрываться;
- не использовать неизвестные продукты или research chemicals;
- не управлять автомобилем, велосипедом или техникой под влиянием психоактивных веществ;
- лекарства и добавки проверять с врачом или фармацевтом, особенно при заболеваниях или других препаратах;
- при боли в груди, затруднении дыхания, судорогах, потере сознания, сильной спутанности или психозе обращаться за экстренной помощью (112 в Нидерландах и Латвии).

Если цель — максимально сохранить память, внимание и психическое здоровье, самый надёжный вариант — не проводить drug experiments. Каннабис может ухудшать память, внимание и решения; психоделики могут вызывать паническую реакцию, спутанность и психоз у людей с предрасположенностью. Никакой AI-дневник или "brain score" не может гарантировать безопасность таких экспериментов.

## 11. Wave 007 workstreams

| ID | Направление | Статус |
|---|---|---|
| W7-A | SKU classification and controlled-substance fail-closed filter | parked |
| W7-B | Dutch/EU supplements, ingredients, labels and claims compliance | research_only |
| W7-C | Water filter supplier QA, certification and cartridge lifecycle | parked |
| W7-D | Coffee machine catalogue, servicing and content | parked |
| W7-E | Oxygen-water product claims / food compliance assessment | research_only |
| W7-F | Vaporizer material safety and NL product-law research | research_only |
| W7-G | Legal ordinary-goods dropshipping workflow | parked |
| W7-H | Netherlands vlog and localized creator pipeline | parked |
| W7-I | Tax/VAT/consumer rights/returns and licensed PSP classification | research_only |
| W7-J | Wellness safety policy and health-claim moderation | parked |

## 12. Условия запуска

- PR #127 официально разморожен владельцем и создан новый GoalContract;
- юрист Нидерландов письменно классифицировал каждый non-standard SKU;
- supplier and ingredient evidence complete;
- food/supplement registration, safety, labelling and claims validated;
- product recall and incident workflows tested;
- PSP and Web3/payment classification completed;
- VAT, customs, consumer returns and cross-border rules checked;
- no controlled drug commerce, no drug delivery and no drug advertising;
- human approval before publication, paid ads or irreversible external action.

**Состояние:** документация и исследовательская классификация. Не создано ни заказов, ни поставщиков, ни платёжных маршрутов, ни доставки контролируемых веществ. Никакие товары не выставлены на продажу.