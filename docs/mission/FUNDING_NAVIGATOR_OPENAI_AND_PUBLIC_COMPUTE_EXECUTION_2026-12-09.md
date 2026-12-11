# Funding Navigator, OpenAI Partner Pitch and Public Compute Access Plan

**Date:** 2026-12-09  
**Canonical product mission:** Miniature PR #94  
**Canonical EU/Latvia funding register:** Miniature PR #95 / docs/roadmap/FUNDING_AND_COMPUTE_RUNWAY_2026-12-09.md  
**Status:** Dated opportunity and application execution plan. No application is submitted and no grant, investment, credit, compute allocation or partnership is claimed as awarded.

## 1. Product outcome

Build a Funding Navigator inside Miniature that turns funding research into a verifiable application pipeline. The platform should find relevant programmes, explain eligibility, calculate the real resource value, prepare evidence-backed application materials and track submitted/awarded/consumed resources.

This is not a duplicate grant database. PR #95 remains the canonical funding and compute runway. The feature described here is its future UI, matching logic and execution workflow.

The system must distinguish:
- cash grant;
- reimbursable expenditure;
- compute / accelerator allocation;
- cloud or API credits;
- software/service credits;
- research contract / procurement;
- equity investment;
- debt / venture debt;
- strategic in-kind support;
- revenue-share or marketplace proceeds.

Never add those values into a single “cash raised” metric. Display cash, non-cash capacity, contracted services and speculative pipeline separately.

## 2. Funding Navigator UI

### 2.1 Opportunity cards

Each opportunity record should include:
- source organisation, programme and official source URL;
- source capture date, last-verified date and verification expiry;
- country/legal-entity eligibility, ownership/control and physical-presence rules;
- company stage/size and accepted applicant types;
- technical theme and eligible work packages;
- instrument type: grant, reimbursement, credit, compute allocation, contract, debt or equity;
- published amount range/cap, currency, match/co-financing, eligible cost basis and payment mechanics;
- application opening/deadline, review timeline and reporting duties;
- application route, named contact and required documents;
- status, responsible human, reviewer and next action;
- exact evidence supporting every eligibility claim.

### 2.2 Eligibility states

Use explicit states:
- NOT_RESEARCHED
- RESEARCHED
- ELIGIBILITY_UNKNOWN
- INELIGIBLE
- ELIGIBLE_CONFIRMED
- READY_FOR_REVIEW
- DRAFT
- INTERNAL_APPROVAL
- SUBMITTED
- CLARIFICATION
- SELECTED_PENDING_NEGOTIATION
- AWARDED
- CONTRACTED
- ALLOCATED
- CONSUMED
- REPORTED
- EXPIRED
- REJECTED
- WITHDRAWN

A programme is not eligible just because its topic sounds related. The engine must evaluate legal entity, beneficial ownership/control, geography, company stage, co-financing, IP, project scope, costs, state-aid/de-minimis and national rules. Where evidence is missing, display ELIGIBILITY_UNKNOWN rather than inventing eligibility.

### 2.3 Application workspace

For a chosen programme, assemble:
- company profile and legal entity data supplied by the founder;
- product summary and demo;
- work packages, milestones, budget and cost model;
- technical architecture and security/data-management plan;
- ownership/IP and contributor declarations;
- letters of support and genuine collaborator roles;
- measurable KPIs, evaluation methodology and risk register;
- source-backed claims and citations;
- a submission checklist and post-award reporting calendar.

Generate drafts only. A human must approve every legal declaration, eligibility assertion, financial commitment, co-funding statement, signature and external submission.

## 3. Miniature's strongest funding narrative

Present one coherent core technology, not a bundle of unrelated ventures:

**Miniature is building a provider-neutral AI workspace and inference orchestration layer that converts authorised project context into compact, source-linked Context Bundles, routes tasks to approved models and tools under explicit cost/permission limits, and returns verifiable artifacts with evaluation and usage receipts.**

The differentiation to demonstrate:
1. one user-controlled source/aim graph across approved sources;
2. token-budgeted progressive retrieval instead of loading the whole archive;
3. a visible topic map and exact source inspector;
4. provider-neutral inference routing and actual cost/usage accounting;
5. governed tool execution with approvals, pause/revoke and audit receipts;
6. independently verified outputs rather than model-only completion claims.

Do not lead an early-stage institutional application with an unproven consumer TikTok competitor, pharmacy marketplace, leveraged Web3 finance or claims of unlimited free compute. Those can be later verticals. The fundable early R&D proposition is the auditable context/data federation and inference control plane.

## 4. OpenAI access routes — do not conflate them

### 4.1 OpenAI Partner Network

The public partner application currently distinguishes:
- **Technology:** build products/platforms/integrations powered by OpenAI;
- **Marketplace:** build and sell software products through the OpenAI Marketplace;
- **Services:** help customers adopt, implement and deploy OpenAI solutions.

For Miniature, the best initial fit to investigate is Technology, with Marketplace when a real product and customer-ready integration exist. Choose Services only if Miniature can demonstrate actual delivery capacity and customer implementations. The network describes co-selling, solution delivery, technical enablement and growth resources; it does not promise a cash grant, free compute, equity investment or a guaranteed revenue share.

Application preparation checklist:
- a functioning 3–5 minute product demonstration;
- a published product/company website and valid company contact;
- the exact supported OpenAI product/API/Apps SDK/MCP integration used;
- one measurable customer workflow and independently reproducible result;
- security, privacy, tenant isolation and source-permission model;
- usage and cost methodology;
- customer/reference evidence where genuinely available;
- a clear request: technical feedback, integration guidance, marketplace eligibility and potential co-sell fit.

Do not describe Miniature as an official OpenAI integration or partner until accepted and technically approved.

### 4.2 OpenAI for Startups

OpenAI's published startup FAQ says startups backed by participating VC partners may be eligible for API credits, rate-limit upgrades, technical support and founder resources. The credit route asks for a unique referral code from the VC, a product/API-use description, company details and funding details.

Therefore the actionable route is:
1. build a minimal working Miniature demo;
2. identify venture firms that are officially in OpenAI's VC partner network;
3. approach those firms for a real investment/accelerator discussion;
4. ask a participating VC for its startup referral code if the startup qualifies;
5. apply with the actual Miniature company and measured use case.

Do not assume that signing up for OpenAI for Startups automatically grants credits. Credits are conditional, limited and may transition to standard billing after exhaustion.

The OpenAI VC Partnerships application is for **venture capital firms** seeking to join as VC partners. It is not the founder's direct application for startup credits.

### 4.3 OpenAI Ads Manager

Ads Manager is a paid advertising channel, not a startup funding programme. Current OpenAI country documentation lists Latvia for advertiser self-service, with the legal entity that advertises and is billed required to be in a supported country. Campaign creation/spend still requires separate budget, billing, policy and human approvals.

Do not describe an advertiser prompt, Ads Manager access or ad delivery to ChatGPT users as a startup investment, free distribution deal or API-credit entitlement.

## 5. EU/Latvia compute and funding route

Use PR #95 as the detailed source of truth for LIAA, Latvia business support, LUMI 2027, EuroHPC access modes, cloud credits and provider programmes. Do not fork that list into a second tracker.

The current EuroHPC AI Factories page says the EU has established 19 AI Factories and 13 AI Factory Antennas offering free customised support to SMEs and startups; the published network includes a Latvia antenna. Playground Access is designed for SMEs, startups and entry-level users, offers small allocations on a single system for one, two or three months, and states that eligible requests can be assessed within two working days. The two-day statement is an access-mode target after an application passes eligibility and technical checks, not a guaranteed GPU allocation.

Funding Navigator should therefore:
- match a real Latvia-based applicant and proposed workload to the current AI Factory/antenna route;
- separate technical guidance from a compute allocation;
- capture GPU model, accelerator-hours, memory, storage, start/end date and access mode;
- record actual allocation and consumed usage;
- preserve reporting, acknowledgment and publication obligations;
- reuse PR #95's LUMI/EuroHPC 2027 and Latvia/LIAA work packages.

The first practical compute request should be small and reproducible: a context-ingestion benchmark, multilingual retrieval evaluation or open-model inference prototype with defined inputs, outputs, token rate, latency, quality and energy/cost metrics.

## 6. Current U.S. Genesis Mission opportunity — strict eligibility gate

As checked on 2026-12-09, the Genesis Mission Platform R&D Partnerships Program is open until **January 15, 2027 at 5:00 p.m. Eastern Time**. It anticipates approximately **$20 million total**, with individual awards expected up to **$2 million**. The most relevant topic to investigate for Miniature is Topic Area 3: data infrastructure, federation and stewardship, which mentions data provenance, workflow orchestration, data rights and multi-entity governance for science and engineering workflows.

This is a specific R&D programme, not a $30 billion token pool. The published eligibility conditions are material:
- the applicant must be a U.S. domestic entity organised under U.S. state/territory law;
- it must have majority domestic ownership and control;
- it must have a physical place of business in the United States;
- foreign entities are listed as ineligible;
- the application must include a lead institution and at least one collaborating institution;
- the official Genesis Mission Consortium membership is required before an award can be finalised;
- the programme FAQ states a required 20% cost share, and consortium membership resources cannot be counted toward it.

A Latvian company alone does not meet the domestic-entity conditions. Do not submit a Latvian company as though it were a U.S. domestic entity. Do not create a nominal/front entity or misstate beneficial ownership, control, address, staffing or workshare. Only investigate a U.S. applicant route if a genuine, legally compliant operating entity already meets every ownership, control, physical-presence, research-security and cost-share condition, with real collaborators and counsel review.

Possible fit is limited to the data-federation component: a source-rights-aware, provenance-rich ContextBundle pipeline and workflow orchestration integration for a defined science/engineering use case. Generic SaaS, creator content or an unsupported promise of 30 billion coding tokens is not enough.

The older FY2026 Genesis Mission RFA with larger headline totals has separate phase deadlines and should not be represented as a new open generic startup grant. Funding Navigator must track the exact phase and who may apply.

## 7. “Trump compute deal”, GENIUS Act and 30B-token correction

The repository already contains an unsent public-compute access letter draft for the White House/OSTP/NSF/DOE. It is a proposal draft only. It is not a negotiated deal, a federal award, a partnership commitment or a guaranteed resource allocation.

No verified current U.S. programme was found that grants a startup a guaranteed 30 billion coding tokens or $30 billion in free inference. If such a request is proposed, specify:
- model and version;
- input and output tokens separately;
- accepted coding output versus raw generation;
- workload and benchmark suite;
- target throughput, utilisation and service window;
- equivalent GPU-hours / hardware / energy assumptions;
- security and data handling;
- maximum monetary value and reporting;
- why existing public and commercial programmes cannot meet the need.

The GENIUS Act is the U.S. stablecoin regulatory framework, signed on July 18, 2025. It is not an AI grant, free-compute programme or token allocation. It may matter later to a separate regulated payment/stablecoin strategy, but it does not fund Miniature's inference workloads by itself.

## 8. Capital types and institutional collaboration design

The Navigator should classify sources by how they actually fund the company:

| Capital/resource type | Target organisations | What Miniature must prove | Treatment |
|---|---|---|---|
| Non-dilutive grant | LIAA, EU programmes, EuroHPC R&D calls, eligible U.S. R&D programmes | Eligible applicant, workplan, costs, milestones, public benefit | Cash only when awarded and contracted |
| Compute allocation | EuroHPC AI Factories, LUMI, universities, cloud/HPC partners | Technical workload, allocation need, benchmark and usage controls | Non-cash capacity, not revenue |
| API/cloud credits | OpenAI through eligible VC route, AMD, AWS, Google, Microsoft and other provider programmes | Product demo, supported usage, company and referral eligibility | Non-cash credits with expiry and service restrictions |
| VC equity | AI/workflow SaaS investors, accelerator funds, seed funds | Repeat use, retention, accepted workflows, gross margin, defensibility | Dilutive capital |
| Strategic/CVC | Model, cloud, enterprise software and hardware companies | Product integration, real customer/workload access, strategic complementarity | Equity, contract, credits or services; terms vary |
| Family offices / private wealth | Direct investors or VC syndicates with AI mandates | Credible diligence, governance, traction and clear round terms | Equity or structured financing; not free capital |
| Private equity / growth equity | Later-stage funds | Revenue scale, predictable margins, governance and acquisition/expansion strategy | Ownership/control transaction or growth capital |
| Venture debt / private credit | Banks and specialist lenders | Recurring revenue, equity backing, collateral, covenants and repayment capacity | Debt, not a grant |
| Procurement / R&D contracts | Public agencies, universities, enterprises, national labs via eligible routes | Customer problem, delivery capability, compliance and fixed milestones | Contract revenue with delivery obligations |
| Marketplace / creator revenue | Developers, publishers, creators, advertisers, end customers | Users, activity, trust, billing, payout and support operations | Net revenue after costs and payouts |

A single relationship can produce several types of value, but each must have its own written agreement and accounting line. For example, an AI Factory may provide compute and technical support; an enterprise customer may pay a pilot contract; a VC may invest; a cloud provider may add time-limited credits. Do not add these together as cash raised.

### 8.1 Creative consortium structures worth testing

1. **EU AI Factory + university + Miniature:** a research group supplies a defined domain workflow and scientific validation; Miniature supplies provenance-aware context/inference workflow; the AI Factory supplies access guidance and possible compute allocation. Each party keeps its agreed IP and publication rights.
2. **OpenAI Technology partner + VC partner portfolio route:** Miniature builds an official API/App integration; a participating VC invests or accepts the company into its portfolio; the VC referral route may then unlock API credits if eligibility is confirmed.
3. **Cloud/HPC provider + design-partner customer + LIAA/EuroHPC:** one paying or committed pilot customer defines the workload, one provider supplies a bounded credit/allocation, and an eligible grant funds the R&D work package. Separate cost ledgers and no double funding.
4. **Open-source tool maintainers + enterprise design partners:** Miniature contributes reusable connectors, evaluation adapters and data-governance capabilities; enterprise buyers pay for governed deployment and support.
5. **Creator community + sponsors + compute partner:** creators produce rights-cleared original content; sponsor contracts fund limited production/compute credits; Miniature earns disclosed subscription/marketplace fees. User data is not sold to sponsors.
6. **U.S. science institution + eligible U.S. operating company:** only for programmes whose actual eligibility permits the proposed entity and workshare. Do not assume a Latvian entity can act as a U.S. lead or funded performer.

### 8.2 Private equity and Acquisition.com

“Free private equity” is not an appropriate funding category. A private equity investment purchases an ownership/economic interest or structured rights and may require governance, control or exit terms. Acquisition.com should be treated as a possible investor/operator education or commercial outreach target only after a currently open investment mandate, portfolio fit and actual application/inbound route are verified. It is not counted as a grant or committed financing source. The Navigator must refuse to infer investment availability from the organisation's name or public founder content.

## 9. Capital-flow forecasts and the 30% / 300% ambition

Build a scenario engine, not a promise of market growth.

Report separately:
- cash actually received;
- signed but unpaid grant/contract milestone value;
- eligible reimbursable costs;
- awarded but unconsumed compute hours;
- API/cloud credits actually issued and remaining;
- signed equity proceeds;
- debt principal and repayment schedule;
- revenue collected and gross margin;
- probability-weighted but unsigned pipeline.

A 30% annual increase in funding secured by Miniature is a management target that must be measured from the actual prior-year baseline. A 300% case is a stretch scenario from a small base, not an industry-wide funding forecast and not a guaranteed compound growth rate.

For each scenario define:
- starting base, time period and currency;
- cash versus non-cash amounts;
- source-specific probability and stage;
- application/award lag;
- dilution, repayment or matching obligation;
- concentration risk and expiry;
- execution capacity required to consume the resource.

The dashboard should show a waterfall from discovered → eligible → application-ready → submitted → selected → contracted → allocated/received → consumed → reported. Only cash actually paid appears in “cash received”; only issued/usable quota appears in “compute available”. A 30% or 300% growth rate is calculated after the period closes from receipts, not from leads or headlines.

## 10. Miniature OpenAI Partner application draft — not submitted

### Programme selections to investigate

- Technology: primary fit for a product/platform integration.
- Marketplace: secondary fit once a functioning product, demo and customer-ready listing exist.
- Services: only if actual services delivery, customer references and implementation capacity are demonstrated.

### Draft company/product description

Miniature is building a provider-neutral AI workspace and inference orchestration platform. It helps teams connect authorised project sources, build compact source-linked context, discover unfinished work, route tasks to approved AI models and tools, and verify outputs through reproducible artifacts, tests and usage receipts.

Our technical focus is reducing duplicated context and operational friction across AI-assisted workflows while preserving user control, source provenance and cost transparency. The initial workflow converts a user-approved project conversation or repository issue into a navigable Aim/Topic map, a bounded ContextBundle, an authorised implementation task and an independently evaluated result.

We intend to build with supported OpenAI APIs and, where approved, official ChatGPT Apps SDK/MCP surfaces. We are seeking partner feedback on technical integration, marketplace readiness and a measurable customer workflow. We are not claiming an existing OpenAI partnership, endorsement, special quota or customer deployment unless separately evidenced.

### Proposed technical demonstration

1. Import an authorised source and display its provenance.
2. Show the Russian-first Topic Map and open Aim.
3. Compile a bounded ContextBundle with estimated token budget and included/excluded source IDs.
4. Route one task through a supported model/API and display the provider usage receipt.
5. Execute a repository task through an approved tool.
6. Run independent tests/evaluation and display the artifact receipt.
7. Compare this against a pinned manual/full-context baseline on the same task set.

### Specific request

We request guidance on the appropriate Technology/Marketplace partner application route, technical review of the proposed official integration, and the eligibility path for startup technical resources. We understand that application, admission, compute credits, co-selling, investment and marketplace placement are separate decisions and are not guaranteed.

## 11. Immediate action plan

| Priority | Action | Output | Gate |
|---|---|---|---|
| P0 | Build the real ContextBundle + usage receipt demo | Reproducible product recording and benchmark | No claims before test evidence |
| P0 | Refresh PR #95 and run current EuroHPC/LUMI/LIAA eligibility checks | One source-backed EU compute application pack | Human approves applicant and cost plan |
| P1 | Prepare OpenAI Technology application materials | Company profile, demo, integration map, privacy model | Submit only after company/product facts are verified |
| P1 | Identify OpenAI VC partner route | List of funds, genuine warm introductions, referral-code request | No credit claim before valid referral and approval |
| P1 | Review Genesis Mission domestic-entity gate | Written GO/NO-GO eligibility memo | Latvian entity alone is NO-GO |
| P2 | Add customer design-partner pilot and procurement pipeline | Pilot workplan, statement of work, acceptance receipts | No unpaid bespoke delivery without scope |
| P2 | Develop capital room / investor diligence pack | Cap table, IP ownership, metrics, budget, runway, risk register | Legal/accounting review before circulation |

## 12. Public-claim and safety boundary

Do not claim:
- $30B of U.S. free coding tokens is available;
- the White House or President has agreed to a Miniature compute deal;
- OpenAI has offered a $40B–$50B investment or agreed to lead a financing round;
- 300% annual funding growth is guaranteed;
- EuroHPC/LIAA/DOE has awarded Miniature any grant or compute;
- private equity or Acquisition.com provides free equity;
- Ads Manager is a funding channel;
- a VC partnership or OpenAI startup credit is approved before a referral and award receipt.

The saved White House letter remains an unsent proposal draft. Update it only with an exact resource unit, eligible applicant and transparent technical pilot. The correct objective is to build evidence that earns access to each separate programme—not to blend programme headlines into fictitious committed capital.

## 13. Official reference set checked 2026-12-09

- OpenAI Partner Network: https://openai.com/business/partners/
- OpenAI Partner application: https://partners.openai.com/partner-application
- OpenAI for Startups: https://openai.com/startups
- OpenAI VC Partnerships application (for funds): https://openai.com/form/vc-partnerships-application/
- OpenAI Ads Manager country availability: https://help.openai.com/en/articles/20001245-ads-manager-availability-by-country
- EuroHPC AI Factories: https://www.eurohpc-ju.europa.eu/ai-factories_en
- EuroHPC Playground access: https://www.eurohpc-ju.europa.eu/ai-factories/ai-factories-access-modes/playground-access-ai-factories_en
- Genesis Mission Platform R&D Partnerships: https://www.genesismissionconsortium.org/funding-opportunities/platform-rd-partnerships
- U.S. DOE Genesis Mission R&D announcement: https://www.energy.gov/science/articles/energy-department-announces-20-million-funding-advance-genesis-mission-platform
- U.S. GENIUS Act text: https://www.govinfo.gov/content/pkg/PLAW-119publ27/html/PLAW-119publ27.htm

**Canonical owners:** PR #95 funding register; W6-19 partner discovery; W6-22 capital readiness; W7-08 investor model; W7-12 funding research; W7-16 market qualification; W7-18 paid ads; W7-22 compute opportunity gateway; W7-23 growth network.