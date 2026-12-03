# EU → Japan → USA: программа безразводняющего финансирования Krypton на 2027 год

**Срез источников:** 2026-12-03  
**Назначение:** funding work-package для PR #21 / issue #27  
**Режим:** research + application preparation only; no external submission

## 1. Финансовая политика

Первый капитал должен приходить из:
1. Бесплатного compute / open-source infrastructure.
2. Ваучеров и research grants без доли.
3. Оплаченных B2B-пилотов и контрактов.
4. Стратегических партнёров, которые платят за конкретный R&D.
5. Debt/ABL только после появления cash flow and eligible collateral.
6. Equity — только когда оценка и размер роста оправдывают размывание.

Не считать:
- бюджет программы доступными деньгами заявителя;
- grant application поданным или одобренным без официального receipt/award;
- reimbursement равным свободному cash в день выдачи;
- compute credits равными деньгам или выручке;
- AUM, прогноз valuation, unpaid LOI, токены или TVL залогом;
- public-market market cap средствами на банковском счёте.

Все заявки ведутся в одной funding registry с уникальным opportunity ID, юридическим applicant, program version, eligibility evidence, eligible cost, matching/co-financing, deadline, award decision, payment schedule and clawback terms. Один расход не может быть заявлен в двух программах.

## 2. Сводка по странам

| География | Крупнейшие обнаруженные non-dilutive маршруты | Реальная доступность для латвийской компании |
|---|---|---|
| Latvia / EU | LIAA vouchers; LIAA startup HQE support; EIC Accelerator grant-only; EuroHPC free compute; export support 2027 | Самый быстрый путь. Нужно проверить юридическое лицо, SME/startup criteria, TRL, eligible cost, remaining budget and co-financing |
| Japan | NEDO NEP 2027 pre-announcement; Tokyo Deep Tech Tokyo Launchpad; Tokyo strategic innovation subsidy; NEDO Globalstars | Требует японского юридического/операционного присутствия для большинства прямых заявок. Некоторые calls уже закрыты; будущие циклы не гарантированы |
| USA | NSF SBIR/STTR; DoD/DOE/agency solicitations; EDA Build to Scale ecosystem grants; state/local incentives | SBIR требует qualifying US ownership/control; EDA B2S не финансирует for-profit startup напрямую. Существующая Latvia parent не должна объявляться eligible без legal review |

**Нельзя просто сложить максимумы.** Это разные программы, периоды, applicant types и расходы. Могут быть запрет double funding, de minimis/State Aid caps, own contribution, reimbursement lag, geography and IP restrictions.

## 3. Latvia / EU — first money and free compute

### 3.1 LIAA Innovation Voucher

Официальные условия LIAA и обновление от октября 2026 сообщают:
- Introductory voucher: до €10,000 при поддержке до 100%.
- Classic voucher: до €25,000 при поддержке до 85% (максимум грантовая часть €21,250, если все €25,000 расходов допустимы).
- Design voucher: до €5,000 при поддержке до 85% (максимум грантовая часть €4,250).
- Highly qualified employee (HQE) recruitment: до €25,000 при поддержке до 45% (максимум грантовая часть €11,250, при полном допустимом бюджете).
- Общий бюджет программы был увеличен до €7,215,930, implementation deadline — 29 February 2028; applications while funds last.
- Поддерживаемые расходы включают feasibility study, industrial research, experimental development, design, intellectual property protection, testing/certification, expert services and HQE costs. Для ряда работ нужен внешний eligible service provider.

Важно: старые страницы LIAA ещё показывают прежние сроки/бюджет. Перед подачей надо использовать последнюю редакцию руководства и письменное подтверждение LIAA. €10k/€25k — верхний размер ваучера, не автоматический денежный перевод. В модели учитывать co-financing, invoice and disbursement mechanics.

Для Krypton application packages:
1. Technical feasibility: Agent Arena + reproducible open-model coding benchmark.
2. Experimental development: task-scoped coding agent orchestration, secure visual control and replay.
3. IP/testing: software security, data provenance and model licensing evidence.
4. HQE: only if actual Latvian startup/employment criteria and salary/personnel costs qualify.

### 3.2 LIAA startup support / HQE

The Latvian startup support page describes up to €300,000 of support associated with 45% co-financing for highly qualified employees and tax benefits, for qualifying Latvian-registered high-growth startups. Criteria include innovative activity and either qualified venture investment or a product ready for early customer testing. The programme is bounded by the current call budget and deadline; an August 2026 balance is stale for December decisions. Obtain current balance and applicant-specific eligibility from LIAA before putting any amount into cash forecasts.

### 3.3 Export assistance for 2027

LIAA announced that export support operations can continue into 2027. Applications for support within available funding may be submitted through 31 December 2027; payment claims by 31 March 2028. The programme lists trade missions, national stands, business visits, events and export development. It is an expense-support path, not unrestricted cash for inference bills. Check eligible activity, rates, applicant agreement and cost rules.

### 3.4 EIC Accelerator 2027 — grant-only option

The European Innovation Council's published 2027 programme gives an indicative €578m EIC Accelerator budget, of which €428m is Open and €150m Challenges. Overall support options include grants below €2.5m and investments of €0.5m–€10m.

For a no-dilution application, select **grant-only**:
- grant component up to €2.5m, for qualifying innovation activities in TRL 6–8;
- grant-only is conditional and may only be awarded once to a beneficiary during Horizon Europe 2021–2027;
- an applicant must demonstrate how it can finance commercialisation and scale without the EIC Fund equity component;
- no guarantee of selection, payment or a full €2.5m award;
- work must be market-creating/deep-tech, not a routine software integration or generic AI agent wrapper.

Possible Krypton EIC framing, only after product evidence:
- reliable local/private inference orchestration across heterogeneous compute;
- quality-adjusted coding agent throughput and cost measurement;
- consent-first multimodal agent interaction for industrial workflows;
- verifiable action/evidence ledger, secure execution and model governance.
A flashloan bot alone is not the appropriate EIC thesis. Keep regulated financial operations and any trading/custody separate.

### 3.5 EIC schemes not to misclassify

- Pathfinder: €248m scheme budget, grants up to €4m for multidisciplinary breakthrough research teams; it is not a general SME product grant.
- Transition: €92m, grants up to €2.5m, but must build on results from specified eligible prior EU research projects.
- Advanced Innovation Challenges: €25m scheme budget; €300k lump sums for defined high-risk demand-driven challenge subjects.
- STEP Scale Up and Scaleup Europe Fund include equity investment components; exclude from the strict non-dilutive cash forecast.

### 3.6 EuroHPC AI Factories — best zero-cash compute path

Eligible Latvian/EU industrial users can apply through relevant AI Factory access modes. EuroHPC states access time through the calls is free of charge; requirements and availability depend on the call and user category. Playground/Fast Lane can be rolling; Large Scale has cut-offs.

Plan:
- submit a tightly scoped industrial innovation request for model serving / Agent Arena evaluation;
- request only a measured, reproducible benchmark allocation;
- state the hardware, hours, precision, model family, dataset and outputs;
- track the allocation as in-kind compute, never cash or revenue;
- publish required acknowledgement/report where the call requires it.

### 3.7 AMD credits — separate from grants and cash

AMD lists:
- AI Developer Program: €0 membership and a current developer benefit with $100 AMD Developer Cloud credits after eligibility, sign-up and redemption; terms/expiry apply.
- Fireworks AI alternative benefit: $50 credit on successful account creation/redeem, subject to current programme conditions.
- AMD AI Start Up Program: eligible incorporated commercial startup with functional website and active ROCm development can apply for a base allocation of $10,000 AMD Developer Cloud credits, shared CI and technical guidance. Open-source track has traction and permissive-license conditions.

Do not count the $10,000 as cash or already awarded. Do not double count it with $100 member credits or a previous campaign's $100 balance. Check the actual account receipt and expiry date. No cloud instance is launched by this plan.

## 4. Japan — second market, not first parent relocation

### 4.1 NEDO NEP 2027 — near-term watch item

NEDO's preliminary announcement for the 2027 NEP Yakushin course indicates:
- expected application window: late December 2026 to late January 2027;
- expected applicant type: corporations only; the entity must be established before applying;
- planned tracks include up to ¥5m and ¥30m in eligible project costs, at 100% subsidy rate in the relevant tracks;
- expected project period about 8–9 months;
- the pre-announcement warns that the public call can change or not run depending on government budget/policy.

This is the most actionable Japan watch item, but not a guaranteed grant. Need verify the final guideline, required Japanese corporate/R&D base, founders' control, costs, selection and payment schedule before establishing a Japanese entity solely for the programme.

### 4.2 Deep Tech Tokyo Launchpad

The published programme aimed at attracting overseas deep-tech companies to Tokyo and includes AI/Data Science among supported sectors. Its current published subsidy structure shows up to ¥100m over three years:
- Year 1: up to ¥40m at 4/5 of eligible expenses;
- Year 2: up to ¥35m at 3/5;
- Year 3: up to ¥25m at 2/5.
Eligible costs include personnel, recruitment, office rent, consulting, company setup, translation, business matching and exhibitions.

The published current cohort deadline was 30 September 2026, so this is not an open application as of 3 December 2026. The current cohort starts in December 2026. Track future cohorts; do not model ¥100m as available to a new applicant today.

### 4.3 Tokyo Strategic Innovation Promotion

The published FY2026 scheme gives up to ¥80m over up to three years at 2/3 eligible costs, with a ¥15m lower threshold. Applicant conditions require substantive business activity through a Tokyo head office/branch or an individual concretely planning to establish there. The 2026 entry window ran 9 July–12 August 2026 and is closed. Keep as future-call watchlist, subject to a real Tokyo R&D operation and next guidelines.

### 4.4 NEDO international Globalstars

The currently described NEDO international joint R&D programme has:
- up to ¥100m per project;
- subsidy up to 2/3 of total eligible project cost;
- around 2–3 year period;
- Japanese unlisted SME applicant with main R&D bases in Japan and Japan-resident principal investigator;
- partners/subcontractors from eligible partner countries.

The 2026 partner list includes Canada, UK, Lithuania and Estonia, among others, but not Latvia in the displayed list. This route needs an eligible Japanese lead and exact call country matching. Do not assume a Latvian entity can lead or be a funded partner under every call.

### 4.5 Japan realistic forecast

| Case | Amount | Current status |
|---|---:|---|
| NEP Yakushin 2027 | up to ¥30m (one of the planned tracks) | Preliminary announcement only; final rules and Japanese entity eligibility pending |
| Deep Tech Tokyo Launchpad | up to ¥100m over 3 years | Current cohort deadline passed; future round unknown |
| Tokyo Strategic Innovation | up to ¥80m, 2/3 | Current application period passed; next round unknown |
| Globalstars R&D | up to ¥100m / project at up to 2/3 | Requires eligible Japanese lead and partner-country fit |

Japan should be added only after EU product proof, a Japanese customer/design partner, local research partner and a real eligible entity. Do not form an entity for grant arbitrage alone.

## 5. USA — third expansion stage

### 5.1 NSF SBIR/STTR

NSF solicitation NSF 26-510 publicly lists:
- Phase I: up to $305,000;
- Phase II: up to $1,250,000;
- Fast-Track: up to $1,555,555;
- 2027 full proposal dates include 4 March and 7 July 2027.

However, NSF SBIR eligibility requires:
- fewer than 500 employees including affiliates;
- at least 51% owned and controlled by US citizens or permanent residents (or qualifying US-owned small businesses);
- principal investigator more than 50% employed by the small business during the project.

Therefore, a Latvian/EU-owned parent should not count NSF SBIR as available. An American subsidiary controlled by a foreign parent does not automatically solve the ownership/control requirement. Do not restructure or sell founder control just to chase a grant. Investigate only if a genuinely US-owned eligible applicant independently meets rules and the IP/control relationship is lawful.

SBIR/STTR was reauthorized through 30 September 2031; individual agencies still issue their own solicitations and topics.

### 5.2 EDA FY2027 Build to Scale

The EDA FY2027 competition has approximately $145m total:
- Emerging Path: up to $1m over 36 months;
- Growth Path: up to $7m over 48 months;
- deadline: 26 February 2027.

Critical eligibility correction: this programme supports regional startup ecosystems. Eligible applicants include government bodies and supported nonprofit/university/public-private/economic-development organizations. For-profit startups are not eligible direct recipients, and award funds cannot simply be passed through to an individual startup. It may be relevant through a US accelerator/research park/PPP partner, but do not book it as Krypton revenue or GPU credits.

### 5.3 US customer-funded capital

Before setting up a US subsidiary, prioritize:
- US enterprise design partners;
- paid pilots and annual inference/coding contracts;
- channel partners with data/privacy commitments;
- vendor credits and co-selling where terms are explicit;
- state/local programmes only after choosing the real operating state and checking local eligibility.

A US customer contract can be more useful to corporate debt capacity than an ambitious market-size slide.

## 6. Public markets and the smallest possible share sale

There is no "free share" mechanism that produces cash without compensation. Public listing is not a grant.

Two different transactions:
- **Primary sale:** company issues new shares; cash goes into company; existing holders are diluted.
- **Secondary sale:** founder/early investor sells existing shares; proceeds go to that holder, not the company. It does not issue new shares, but founder ownership/control declines.

Illustrative dilution (before fees and option pool changes):

| Pre-money valuation | New capital | New investor ownership after financing |
|---:|---:|---:|
| $100m | $5m | 4.76% |
| $100m | $10m | 9.09% |
| $500m | $10m | 1.96% |
| $1bn | $10m | 0.99% |
| $1bn | $50m | 4.76% |
| $1bn | $100m | 9.09% |

Formula: new-money ownership = new capital / (pre-money valuation + new capital). A $1bn pre-money valuation is a hypothetical illustration, not a current valuation.

To preserve ownership:
1. non-dilutive grants and in-kind compute first;
2. customer prepayments and annual contracts;
3. supplier credits and paid strategic R&D;
4. receivables/equipment ABL once there is actual cash flow/collateral;
5. smallest necessary primary equity round;
6. secondary liquidity only where the founders deliberately decide to sell personal shares.

US IPO requires a Securities Act registration statement, audited financials, prospectus/risk disclosures and ongoing public reporting; Nasdaq has financial, public-float, price, shareholder and market-maker standards. Listing creates recurring legal, audit, governance, IR and exchange costs; it does not guarantee valuation or liquidity. A direct listing can register existing shares for resale but does not, by itself, put cash into the company's treasury.

No forecast of stock-market earnings is credible without share count, entry valuation, earnings, dilution, lock-ups, market liquidity and exit date. The app can model scenarios, not promise gains.

## 7. Funding agent workflow — automation without unauthorized submissions

One canonical Task DAG in Miniature. Agent roles are task types, not separate schedulers:
1. Opportunity Scout: scan LIAA, Funding & Tenders, EIC, EuroHPC, NEDO, Tokyo, JETRO, NSF and local calls; store source/date/open window.
2. Eligibility Analyst: verify applicant, jurisdiction, ownership, activity, TRL, geography, partner, eligible cost and exclusions against official rules.
3. Grant Strategist: rank by fit, non-dilutive percentage, cash timing, co-financing, reporting effort and expected probability.
4. Evidence Curator: assemble legal entity proof, repo SHA/PR, product demo, benchmark outputs, IP ownership, customer letters/contracts, security and data plans.
5. Budget Agent: produce costed work packages, procurement quotes, cash bridge and own contribution; prevent duplicate charging of the same invoice.
6. Application Drafter: create form answers and narrative in draft only; never submit.
7. Red-Team Reviewer: check eligibility, claim/source accuracy, financial realism, conflict of interest and prohibited costs.
8. Human owner: approve final text, budget, applicant entity, partner declarations and external submission.

Every application task records a versioned official guideline, URL, retrieval date, owner, deadline/timezone, applicant, amount, grant rate, co-financing, ineligible costs, IP rights, reporting, payment cadence and clawback. Expired calls close automatically with a reason; agents never fabricate a deadline or remaining budget.

## 8. Proposed budget bands and current cash answer

For a currently eligible Latvian SME, the defensible initial planning band is:
- €0 before award;
- up to €10k LIAA intro voucher as the first application target;
- up to €21.25k grant component on €25k eligible classic-voucher expenditure;
- a further HQE/design/export support package only if separate rules, available funds and non-overlap permit;
- up to €2.5m EIC grant-only as a high-ambition 2027 application ceiling, not a forecast or expected award;
- EuroHPC/AMD credits tracked separately as in-kind compute.

Japan:
- ¥0 before Japanese eligibility and award;
- NEP planned ceiling up to ¥30m in the announced track, subject to final call/entity criteria;
- Tokyo programmes up to ¥80m/¥100m are future/closed-cohort opportunities, not a current cash entitlement.

USA:
- $0 direct federal grant assumption for the current non-US-controlled entity;
- NSF SBIR ceiling up to $305k Phase I only where the applicant satisfies the 51% US ownership/control rule and all solicitation conditions;
- EDA B2S is not a direct startup grant.

**Do not sum all country maxima.** For a conservative board model, show probability-weighted expected grant = Σ(program ceiling × eligibility probability × award probability × eligible cost share × payment timing haircut) and separately show own contribution and reimbursable cash gap. Keep the unweighted programme maximum out of runway.

## 9. Official sources verified 2026-12-03

Latvia / EU:
- LIAA Innovation Voucher updated announcement: https://www.liaa.gov.lv/en/article/funding-innovation-vouchers-has-been-increased-and-support-options-have-been-expanded
- LIAA programme entry: https://liaa.business.gov.lv/en/atbalsta-iespejas/inovaciju-vauceru-atbalsts
- LIAA startup support: https://liaa.business.gov.lv/en/atbalsta-iespejas/jaunuznemumu-atbalsts
- LIAA 2027 export support: https://liaa.business.gov.lv/en/news/export-support-entrepreneurs-currently-also-available-2027-operations
- EIC 2027 work programme: https://eic.ec.europa.eu/eic-funding-opportunities/eic-funding-opportunities-2027_en
- EIC grant-only FAQ: https://eic.ec.europa.eu/eic-frequently-asked-questions/faqs-eic-accelerator_en
- EuroHPC AI Factories FAQ: https://www.eurohpc-ju.europa.eu/ai-factories/faqs-ai-factories_en
- EuroHPC Large-Scale access: https://www.eurohpc-ju.europa.eu/large-scale-access-ai-factories_en
- AMD AI Startup Program: https://www.amd.com/en/developer/programs/ai-start-up-program.html
- AMD AI Developer Program benefits: https://developer.amd.com/resources/

Japan:
- NEDO NEP 2027 preliminary notice: https://www.nedo.go.jp/koubo/CA1_100549.html
- NEDO Globalstars / international joint R&D: https://www.nedo.go.jp/english/activities/activities_ZZJP_100262.html
- Deep Tech Tokyo Launchpad: https://www.deeptech-tokyo.metro.tokyo.lg.jp/
- Tokyo Strategic Innovation Promotion: https://www.tokyo-kosha.or.jp/support/josei/jigyo/tokyo-innovation.html

USA:
- NSF 26-510 solicitation: https://www.nsf.gov/funding/opportunities/small-business-innovation-research-small-business-technology/nsf26-510/solicitation
- NSF ownership eligibility: https://seedfund.nsf.gov/solicitation-eligibility/
- SBIR reauthorization: https://www.nist.gov/tpo/small-business-innovation-research-program-sbir
- EDA FY2027 Build to Scale: https://www.eda.gov/funding/funding-opportunities/fiscal-year-2027-build-scale
- EDA eligibility FAQ: https://www.eda.gov/funding/programs/build-to-scale/2027/frequently-asked-questions
- SEC Going Public: https://www.sec.gov/resources-small-businesses/going-public
- SEC registration statement: https://www.sec.gov/resources-small-businesses/going-public/what-registration-statement
- Nasdaq listing rules: https://listingcenter.nasdaq.com/rulebook/nasdaq/rules/nasdaq-5400-series

No grant application, account, company, card, bank, credit facility, equity sale, public offering or provider spend has been initiated.
