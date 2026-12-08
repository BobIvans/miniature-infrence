# Funding and Compute Runway — 2026-12-09

**Decision-log snapshot:** 2026-12-09, Europe/Riga  
**Repository:** `BobIvans/miniature-infrence`  
**Status:** Public planning document; Draft PR; no grant, accelerator place, provider credit, GPU allocation, investment or customer is claimed as awarded.  
**Purpose:** Record a dated, evidence-based sequence for financing and qualifying the first private AI-orchestration demonstrator, then expanding only when results justify it.

> **Public positioning:** *One workspace. A whole AI workforce.*  
> One founder, a carefully governed software-agent workforce, and a budget governor whose favourite feature is saying “not today” before the cloud bill does. The agents are product/runtime components, not human company personnel or partners.  
> We do not promise infinite tokens. We aim to make every GPU-hour earn its keep.

This document is a planning record, not a funding application, legal opinion, accounting instruction, investor offer or proof of technical performance. Program terms and remaining budgets must be rechecked immediately before applying.

---

## 1. Product and first demonstrator

### Product thesis

Build one application that lets a user delegate a software/research objective to a governed AI workforce. The application coordinates approved models, authorised compute, durable task state, project memory, isolated workspaces and independent evaluation.

The product thesis is not “many agents” or “the most features”. It is:

**More independently verified useful work per euro, GPU-hour and unit of context.**

The first coherent demonstrator is a founder-operated, closed R&D environment with one initial human operator. It should prove one complete workflow:

1. Capture a goal and convert it into a bounded, testable task graph.
2. Select an allowed model/provider or an approved open-weight model on authorised compute.
3. Dispatch bounded agents into isolated workspaces with explicit file ownership.
4. Preserve source-linked project memory and recover context after interruption.
5. Apply budget, time, token, GPU-hour and concurrency limits at service boundaries.
6. Run tests and an independent evaluator; record evidence, costs and failures.
7. Require human approval for publication, merge, deployment, paid external actions and other consequential operations.

The current implementation plan remains local-first and fail-closed. A simulated worker is not a real worker; a queued task is not a running task; a model load is not a qualified serving result. Current hardware work remains scoped to the existing single-MI300X credit campaign. Full-model single-card feasibility must not be claimed without independent evidence.

### Staged validation

| Stage | Intended users | Evidence required | Gate to next stage |
|---|---:|---|---|
| Founder-only closed experiment | 1 | End-to-end task completion, reproducible tests, recovery, bounded spend and cost per accepted result | Stable, repeatable workflow |
| Design-partner validation | 3–5 | External users can complete selected workflows; usability and value feedback | Permission, reliability and economics review |
| Closed beta | 10–20 | Tenant isolation, abuse controls, support, repeatability and measured retention | Product/security readiness |
| Broader launch | Evidence-led | Commercial demand, unit economics and operational readiness | Explicit release approval |

One user is sufficient for the first technical experiment; it is not evidence of product-market fit. The private phase is deliberate, not a claim that external users are unnecessary forever. It limits data exposure and prevents premature scaling before reliability and unit economics are known.

---

## 2. Public chronology and evidence boundaries

This section records when the project publicly documented its direction. GitHub commit and PR timestamps can show that a plan or artifact existed in this repository by a particular date. They do **not** prove that the idea was globally first, that an invention is patentable, that a feature is implemented, that a benchmark is valid, or that a funding body must prioritise the company.

| Date | Public artifact | What it records |
|---|---|---|
| 2026-11-29 | [Active MI300X $100 scope](./ACTIVE_SCOPE_MI300X_CREDIT_100.md) | Single-card, credit-aware inference campaign; useful work per dollar; local-first control plane; explicit limits on unqualified model claims |
| 2026-12-03 | [EU startup competition/readiness tracker — PR #69](https://github.com/BobIvans/miniature-infrence/pull/69) | Earlier dated funding, competition and readiness research; Draft and stacked at the time |
| 2026-12-04 onward | [Canonical Command Center and agent-swarm mission — PR #94](https://github.com/BobIvans/miniature-infrence/pull/94) | Unified product/workflow architecture, task graph, bounded workers, evidence, budget governance, evaluation and safety gates |
| 2026-12-09 | This document | Funding/compute sequencing, provider-credit distinctions, closed-demo stages, investor disclosure boundaries and dated application targets |

The PRs cited above are planning and engineering artifacts with their own review and merge states. Their existence is not evidence that every described capability is implemented or running.

**IP caution:** This public roadmap intentionally stays at product and system-contract level. It does not disclose private prompts, credentials, customer information, detailed proprietary algorithms or sensitive implementation recipes. Public disclosure can affect patent novelty in some jurisdictions. Obtain qualified IP advice before publishing any invention that may need patent protection. Do not describe a GitHub timestamp as a patent-priority date.

---

## 3. Funding taxonomy: cash, reimbursement and compute are different assets

Every opportunity must be classified before it is included in a company budget:

- **Cash grant/subsidy:** may pay eligible costs after approval and under the programme's payment rules.
- **Voucher/reimbursement:** supports a defined eligible service or invoice; it is not necessarily money paid into the company's unrestricted bank balance.
- **Cloud/compute credits:** promotional account credit for eligible provider services; not cash, not freely transferable and not automatically an accounting R&D investment.
- **HPC allocation:** access to specified compute capacity for a defined period; not cash and not a fungible cloud-credit balance.
- **Loan:** repayable capital, not a grant.
- **Accelerator:** mentoring, network, compute and investor exposure; no guaranteed cash award unless the call explicitly says so.

Do not add all headline maximums together and call the sum “secured funding”. Record the actual status of each application: **not researched / researched / eligibility checked / draft / submitted / approved / credits issued / consumed / closed**.

### 3.1 Latvia — LIAA Innovation Voucher

**Priority: high for a sharply scoped external R&D work package.**

As checked on 2026-12-09, the LIAA Innovation Voucher programme page reports applications open while programme funding remains. The page shows an overall remaining programme allocation of approximately **€1.073 million as of 2026-12-07**; this is not a reserved amount for this company or a promise of availability at the time of application.

Current voucher forms include:
- **Introduction voucher:** up to €10,000, up to 100% of eligible costs.
- **Classic innovation voucher:** up to €25,000, up to 85% of eligible costs.
- Other forms include design and highly qualified employee support, each with its own rates and eligibility conditions.

The eligible project must concern a qualifying new product or technology and eligible innovation/R&D activities. For the relevant outsourced development work, an eligible external service provider performs the agreed work. The voucher is a guarantee/support instrument for an agreed project scope; it is not a €10,000 unrestricted cash advance to the founder. LIAA's published workflow includes application, presentation/evaluation, agreement, service-provider contract and eligible work/payment steps. LIAA states an evaluation/contracting period of up to one month; this is not a guarantee of cash in the company's bank account within one month.

**Proposed approach:** obtain a written quote for one bounded experimental-development/technical-feasibility package. Use the €10,000 introduction voucher as the first scope only if the independent provider, scope and costs meet the current rules. Consider the €25,000 classic voucher only if a larger, measurable package and the company's co-financing are justified. Do not inflate the budget to reach a ceiling.

Official pages:
- [LIAA Innovation Voucher Support](https://liaa.business.gov.lv/atbalsta-iespejas/inovaciju-vauceru-atbalsts)
- [LIAA English support portal](https://liaa.business.gov.lv/en)

### 3.2 Latvia — LIAA support for preparing European Commission project proposals

**Priority: strategic 2027 opportunity; not the first source of product-development cash.**

LIAA announced this support on **2026-12-03**. It supports up to **50% of eligible project-proposal preparation costs, capped at €15,000 per company**. Reaching the cap therefore requires up to €30,000 in eligible preparation expenditure. Eligible preparation activities and costs are defined by the programme; the support is not a general grant for adding application features or purchasing arbitrary GPU hours.

The published conditions say at least one qualifying outcome/condition must apply. Two particularly relevant pathways are:
1. the EC proposal has been submitted and the company's **last closed financial-year report** records R&D investment; or
2. the EC proposal has been submitted and the company is the project coordinator or sole applicant.

For the R&D-report pathway, the LIAA announcement says no minimum amount is set, but the investment must be positive and reflected in the last closed annual report. For the coordinator/sole-applicant pathway, the report-based R&D route is not the only possible route. The company must still satisfy all other programme and call requirements.

**Important accounting boundary:** the existing personal **$100 AMD developer credit is not automatically a company-paid R&D investment**. A promotional credit is not cash spent by the company. Do not book a personal credit or free usage as a paid company R&D expense merely to meet this criterion. Obtain written advice from the accountant and LIAA on eligible company transactions, the company's first financial year and the actual evidence required. Founder work performed before the company existed cannot automatically be backdated as company expenditure.

The LIAA announcement specifically encourages qualifying companies to make properly documented R&D investments by year-end 2026 and reflect them in the 2026 report. This does not justify sham transactions or artificial purchases. Only real, necessary, arm's-length and correctly recorded company activity should be considered.

Official announcement:
- [LIAA, published 2026-12-03: support for preparing EC-funded programme applications](https://www.liaa.gov.lv/lv/jaunums/latvijas-uznemumi-var-pieteikties-eiropas-komisijas-finansetajam-programmam-ar-mazaku-finansiālo-risku)

Relevant potential EC programmes include Horizon Europe, Digital Europe and other calls listed by LIAA. A successful EC application can be materially larger than a voucher, but competition, co-financing, consortium and work-package requirements are separate. Do not include an EC grant in the financing base case before the call and consortium have been validated.

### 3.3 European Innovation Council (EIC) Accelerator — later-stage target

**Priority: strategic 2027 pipeline; not a fast first-grant route.**

The EIC Work Programme 2027 was published on 2026-11-05. The EIC Accelerator 2027 has an indicative programme budget of €578 million. For individual successful companies, the support can include a grant component of up to €2.5 million for innovation activities (the EIC page specifies TRL 6–8) and an investment component of €0.5–€10 million for scaling (TRL 6–9). The Accelerator is intended for startups and SMEs with a genuinely breakthrough product/business model and credible scale-up ambition, not an ordinary feature backlog or an unvalidated early demo.

The application begins with a short proposal that may be submitted at any time. The EIC page says feedback normally takes approximately 4–6 weeks; only a successful short proposal is invited to prepare a full proposal. The 2027 full-proposal batching dates published on the page are 2027-01-20, 2027-03-17, 2027-09-01 and 2027-11-04. The first date is not a direct deadline for an applicant who has not yet passed the short-proposal stage.

**Our gate:** do not make EIC the base-case source for the first founder-only prototype. Revisit after a working product, independent evidence of material technical novelty, measurable performance/economic advantage, credible IP/FTO strategy, market validation and a team/scale-up plan are in place. We should ask the Latvian EIC National Contact Point about fit before investing heavily in a full proposal.

Official pages:
- [EIC 2027 funding opportunities](https://eic.ec.europa.eu/eic-funding-opportunities/eic-funding-opportunities-2027_en)
- [EIC Accelerator eligibility, amounts and application process](https://eic.ec.europa.eu/eic-funding-opportunities/eic-accelerator_en)

### 3.4 NVA business-starting support

**Priority: monitor, but currently unavailable for new applications.**

The NVA business-starting/self-employment programme page currently says applications are temporarily closed. No reopening date should be assumed. Preserve eligibility and request written clarification about the effect of company incorporation, company-board status and any commercial activity before taking steps that could change an existing unemployment status. A prior period of unemployment should be documented accurately; do not assume that it creates a fast-track or a guaranteed place when the programme reopens.

Official page: [NVA support for starting a business](https://www.nva.gov.lv/en/support-starting-business)

### 3.5 ALTUM

**Priority: contingency only; debt is not a grant.**

A startup loan may be considered if a credible cash-flow plan shows that debt can be repaid and there is a specific eligible use. Do not borrow merely to pay for compute that can be obtained through a suitable EuroHPC allocation or provider credits. Obtain written confirmation of eligible software-development costs, decision time, collateral/guarantee requirements, pricing and disbursement timing before including a loan in the runway.

Official page: [ALTUM startup loan](https://www.altum.lv/en/services/enterprises/loan-for-starting-a-business/)

---

### 3.6 LIAA pre-incubation, business incubation and Idea Cup

These are useful supporting routes, but they are not all immediate cash funding:

- **Business pre-incubation:** non-financial consultations, training and mentoring for qualifying Latvian innovative/export-oriented companies up to three years old; the published availability runs until 2027-06-30. It provides no grant.
- **Business incubation:** a future intake route for Latvian micro, small and medium companies no older than five years that have an MVP/product/technology at least around TRL 4/BIMRL 5. The published admission windows are in spring and autumn; the last listed intake was 2026-03-09 to 2026-03-31, so monitor the next intake rather than assume immediate admission. The programme lists 70% support, with detailed grant ceilings and eligible cost types governed by its call and participant status.
- **Idea Cup (Ideju Kauss):** a competition for individual business-idea authors, with mentoring/training and cash prizes up to €10,000 (de minimis); the next availability is planned for August 2027. This is worth tracking as an individual-founder route, but it is not immediate December funding.

Official pages:
- [LIAA ideas and startups — pre-incubation and Idea Cup](https://liaa.business.gov.lv/en/support-opportunities/ideas-and-start-ups)
- [LIAA development and innovation — business incubation](https://liaa.business.gov.lv/en/atbalsta-opportunities/development-and-innovation)

## 4. EU compute and accelerator targets

### 4.1 EuroHPC AI Factories — Fast Lane

**Priority: P0 compute target.**

EuroHPC describes Fast Lane as intended for startups and SMEs performing AI activities that need medium-sized allocations. The published access mode provides:
- up to **50,000 GPU-hours**;
- an allocation period of one, two or three months;
- one selected system per allocation;
- expert support through the selected AI Factory;
- an advertised approval/assessment turnaround of **four working days**.

This is an allocation, not cash. Four working days is the published assessment target, not a guarantee that every request is approved or that a particular GPU type/model is awarded. The proposal should define an executable workload, why HPC is needed, the system requested, the amount of time, model/licence considerations, data policy and measurable outputs. The company must meet the applicable applicant and registration/VAT requirements in the current call.

Official information: [EuroHPC Fast Lane access](https://www.eurohpc-ju.europa.eu/ai-factories/ai-factories-access-modes/fast-lane-access-ai-factories_en)

### 4.2 LUMI AI Factory x 28DIGITAL Accelerator

**Priority: P0 application deadline — 2027-01-11, 17:00 CET.**

The published call describes a free 12-week programme beginning 2027-02-15, selecting 10 AI startups/SMEs. Benefits include LUMI supercomputing access, AI/data services, technical and business mentoring, network access and a Demo Day with investor/European stakeholder exposure. It requires no fee and no equity.

Latvia is among the eligible company-registration countries. At the application deadline, the company must have been registered for no more than three years. The call asks for:
- a credible AI product/service or development project;
- a working prototype, existing solution or technically credible plan;
- a team covering technical and business domains;
- a real need for the AI Factory compute/data/services;
- a credible IP strategy;
- at least one senior team member who can participate throughout, including the in-person Demo Day;
- company registration certificate, English deck of up to 15 slides and CVs of participating members.

The call explicitly asks for a team covering both technical and business domains and requests CVs of all participating team members. Do not assume a solo application satisfies this condition; ask the programme at the 2026-12-14 information session whether one founder with demonstrable competence in both domains is acceptable or whether an additional human participant is expected. ChatGPT, Gemini, Codex or any other AI application/model is a software integration, not a human team member, co-founder, employee, adviser or confirmed partner. Do not list one as a person or represent it as having agreed to participate. Only real people who have explicitly agreed may be listed, with their actual roles and permission to disclose.

The official page lists an information session on **2026-12-14 at 10:00 CET** and the application deadline above.

Official page: [LUMI AI Factory Accelerator](https://lumi-ai-factory.eu/accelerator-program/)

### 4.3 Latvia AI Factory Antenna (AIFA-LAT)

AIFA-LAT is a national infrastructure/competence-centre project coordinated by Riga Technical University, not a €7.73 million startup-grant pool. Its project budget is approximately €7.73 million over 2026–2029. Its strategic value to this company is potential access to Latvian AI expertise, services and the wider European AI Factory ecosystem. A company does **not** need to create its own RTU consortium merely to pursue EuroHPC/LUMI access.

A separate national AI infrastructure initiative or public-sector compute reservation should not be confused with startup grant money. Approach the relevant team for service access, onboarding, technical support and calls; do not apply for the entire project budget.

---



### AI tools are product integrations, not human team members

Miniature's product may coordinate or hand off work among ChatGPT, Gemini, Claude, Codex, Grok, DeepSeek and other AI applications through user-authorized exports, supported APIs, MCP apps or provider-specific connectors. These are external software integrations and reasoning/execution surfaces. They are not members of the company's human team, co-founders, advisers, mentors, employees, contractors or confirmed partners. No endorsement, sponsorship, commercial partnership or commitment is implied by designing an integration.

The company's first closed technical experiment may be operated by one human founder. If a programme requires coverage of technical and business domains by a team, this must be met by real, consenting human participants or clarified in writing with the programme. An AI agent does not satisfy a human-team requirement.

## 5. US/EU provider credits for open-weight model experiments

Provider credits can make eligible cloud infrastructure cheaper. They are **not free unrestricted cash**, and they are not all interchangeable. The company should run open-weight models only on eligible provider resources and within each model's licence and service terms. “Open-weight” does not always mean OSI-open-source.

| Provider/programme | Published headline opportunity | What it funds | Current priority / caveat |
|---|---:|---|---|
| AMD AI Developer Program | $100 developer credit | Short AMD Developer Cloud experiment; personal/developer pathway, generally time-limited | Use for a small smoke test; not company R&D expenditure by itself |
| AMD AI Startup Program | $10,000 base compute-credit target | AMD Developer Cloud and startup technical enablement | High priority after eligible company, website and active ROCm work are established; approval is not guaranteed |
| AWS Activate Founders | Starts at $1,000; selected startups can receive up to $5,000 | Eligible AWS services; potentially infrastructure used to host open models, subject to service eligibility, GPU quota and region | Apply directly if self-funded and eligible; AWS publishes a 5–10 business-day response window, not a credit award guarantee |
| AWS Activate Portfolio | Up to $200,000 | Eligible AWS services | Requires an Activate Provider organisation ID (e.g. eligible accelerator/VC/angel); not a direct automatic founder tier |
| Google for Startups Cloud — Start | $2,000 | Eligible first-party Google Cloud consumption | Requires a working MVP, company/business presence and matching business domain information; generally 5–7 days for response, sometimes longer |
| Google Scale / Scale AI | $200,000–$350,000 | Eligible Google Cloud consumption | Requires verifiable Pre-Seed to Series A funding and tier-specific eligibility; not a realistic base-case assumption for an unfunded pre-MVP company |
| Microsoft for Startups | Up to $200 initially; can unlock up to $150,000 over time | Eligible Azure services and Azure AI | $150,000 is a progression ceiling, not the initial award; depends on verified progress and service usage |

Official programme pages:
- [AMD AI Startup Program](https://www.amd.com/en/developer/programs/ai-start-up-program.html)
- [AMD AI Developer Program](https://www.amd.com/en/developer/resources/ai-developer-program.html)
- [AWS Activate Credits](https://aws.amazon.com/startups/credits/)
- [Google for Startups Cloud](https://cloud.google.com/startup)
- [Microsoft for Startups](https://www.microsoft.com/en-us/startups)

**Open-weight compute interpretation:** a cloud credit may pay for an eligible GPU VM or managed service where the open-weight model is deployed, but the exact GPU SKU, region, account status, quotas, storage/egress and service eligibility must be verified before forecasting it as usable compute. Credits do not automatically pay for third-party marketplace products or external API calls. Do not claim that a program provides free model inference from every open model.

**No credit pooling or resale:** do not transfer, split, resell or aggregate promotional credits across unrelated accounts. Google explicitly prohibits sharing, splitting and resale. AWS, Microsoft and AMD have their own promotional and acceptable-use terms. A future product can support customer-owned provider accounts/credentials with explicit customer authorisation (BYOC); this is not the same as reselling or pooling promotional credits.

**No double counting:** credit value should be recorded as in-kind provider support only when it has actually been awarded and its terms/value are known. Do not list a $200,000/$350,000/$150,000 headline cap as committed runway or cash raised.

---

## 6. Funding sequence and request discipline

### Priority order

| Priority | Action | Why |
|---|---|---|
| P0 | Prepare and submit EuroHPC Fast Lane request | Direct compute allocation; avoids using scarce cash for initial GPU experiments |
| P0 | Attend LUMI AI Factory information session on 2026-12-14 and submit accelerator application by 2027-01-11 | Combined compute, expertise, business mentoring and investor Demo Day |
| P0 | Confirm NVA eligibility/closure and the effect of SIA/board status in writing | Avoid unintentionally losing an existing status or benefit |
| P0 | Scope LIAA Introduction Voucher with a qualified external provider | Potential €10k/100% funding for one defined eligible R&D package |
| P1 | Apply to AMD AI Startup Program once company/website/ROCm evidence is ready | Potential $10k compute credits |
| P1 | Apply to AWS Activate Founders and Microsoft for Startups | Early-stage cloud-credit runway; credits, not cash |
| P1 | Apply to Google Start when the public MVP, company site/domain and billing setup satisfy eligibility | $2k first-stage cloud support |
| P2 | Join LIAA pre-incubation; monitor the next business-incubation intake and August 2027 Idea Cup | Mentoring and a later potential grant/competition route; pre-incubation itself is non-financial |
| P2 | Build a credible European proposal and assess LIAA EC proposal-preparation support | Up to €15k reimbursement for eligible proposal-preparation costs, not product feature development |
| P3 | Prepare an EIC Accelerator short proposal only after TRL, novelty, market, IP and team gates are credible | Up to €2.5m grant and €0.5–€10m investment are programme ceilings for later-stage qualifying innovations, not a near-term forecast |
| P2 | Consider larger LIAA classic voucher, EU calls or ALTUM only after scope/co-financing/repayment is evidenced | Avoid premature overfunding or debt |

### How much should be requested?

Do not write a single request for “the maximum available across all providers”. Separate the budgets by cost category and purpose:

1. **First closed demonstrator:** a narrow external R&D package, potentially up to €10,000 only where a provider quote and LIAA eligibility justify it.
2. **Compute:** request a measured EuroHPC allocation in GPU-hours based on the selected model, run count, test set, expected utilisation and duration. Provider credits are additional capacity if awarded.
3. **European project development:** treat LIAA's up-to-€15,000 preparation support as a later, separate application-preparation budget with its own co-financing and eligibility evidence.
4. **Hiring:** seek employee-related support only when a specific eligible role, candidate profile, salary budget and eligible start date are known.
5. **Scaling:** seek larger EU/provider support only after benchmarks, external validation and company eligibility justify it.

The budget should be derived from a workload and external quotation—not from the maximum headline amount. A €10,000 voucher is a sensible first experiment ceiling if the defined external work fits; it is not enough to build the entire long-term platform.

### Applying to multiple sources in parallel

Parallel applications are reasonable when each opportunity is independently eligible and the same cost is not claimed twice. Maintain one aid/funding ledger with:
- source and programme;
- application/submission date;
- application status;
- award/credit value actually approved;
- period and allowed services/costs;
- invoices/cost lines assigned to it;
- co-financing and de minimis state-aid information where relevant;
- reporting and disclosure requirements.

Do not ask agencies to “beat” one another or imply that speculative provider-credit ceilings are already secured. Ask each institution separately for:
- earliest complete-application date;
- published assessment deadline and expected payment/credit-activation timing;
- required company age, SME, VAT, team, IP and financial-report evidence;
- whether a parallel application or award must be disclosed;
- confirmation that proposed cost categories do not overlap.

Be open about other **actual awards and applications** wherever the form asks. Do not claim the same invoice, employee month, provider service or GPU cost against two programmes. A request for an expedited timeline is reasonable; an assertion that the applicant should receive priority because it is applying elsewhere is not supported by the published rules.

---

## 7. Investor messaging and controlled disclosure

### What to disclose publicly

- The problem, user workflow and product outcome.
- The staged roadmap and current demonstrator status.
- Verified metrics, limitations and the next validation gate.
- The type of compute strategy: EuroHPC/HPC access, company-owned provider credits and user-authorised BYOC.
- Funding status separated into requested, applied, approved and consumed.
- A dated public record of product-development intent.

### What not to over-disclose

- Credentials, account identifiers, private prompts, keys, customer data or internal security details.
- Detailed proprietary routing algorithms, memory internals, orchestration heuristics or unfiled patentable implementation details.
- Unawarded provider-credit ceilings described as committed capital.
- Unsupported user counts, model-performance claims or “unlimited/free AI” promises.

An investor can receive a controlled technical diligence pack under an appropriate NDA when justified. A public landing page does not need to expose implementation recipes. A funding agency, auditor or qualified service provider may need the technical scope and budget details necessary for assessment; confidentiality and lawful disclosure should be handled through the agency's process, not by withholding required information.

### Short investor language

**“One workspace. A whole AI workforce.”**  
“Give one goal to the workspace. It plans, delegates, remembers, tests and reports—while the owner sets the boundaries.”

A few optional lighter lines:
- “One founder. A small army of agents. One budget governor that still says no.”
- “We don't promise infinite tokens; we try to stop wasting the ones we have.”
- “Our agents can work in parallel. Our invoices still have to pass review.”

These are positioning lines, not factual claims about features that have not yet been implemented.

---

## 8. Immediate dated action log

| Date | Action | Evidence to save |
|---|---|---|
| 2026-12-09 | Freeze this public funding/compute strategy snapshot; verify current programme terms before applications | This Git commit/PR plus official source links |
| 2026-12-09 to 2026-12-13 | Confirm NVA and SIA implications before incorporation; ask LIAA/accountant about first financial year, qualifying R&D expenses and IP transfer | Written NVA/LIAA/accountant replies; no backdating |
| 2026-12-14 | Attend LUMI AI Factory info session at 10:00 CET | Notes, eligibility answers, action items |
| By 2026-12-31 | If SIA is established and it is commercially/legally appropriate, record only genuine eligible R&D activity and expenses with contracts, deliverables and accounting evidence | Provider contracts, invoices, payment proof, work products, IP rights, accounting classification |
| By 2027-01-11 17:00 CET | Submit LUMI AI Factory Accelerator application if team, company and project are eligible | F6S submission receipt, final English deck and team CVs |
| After first reproducible local benchmark | Submit EuroHPC Fast Lane request with exact hardware/workload allocation need | Benchmark receipt, run plan, requested GPU-hours and expected outputs |
| After SIA website and active ROCm work are real | Apply for AMD AI Startup Program | Company record, site, ROCm evidence, use case |
| Once working MVP and business domain are ready | Apply for AWS Activate Founders, Microsoft for Startups and Google Start | Separate account IDs, provider status, terms and credit receipts |

No activity above is represented as completed unless a dated receipt is added.

---

## 9. Success criteria for the closed experiment

The first investor-facing demo should show one reliable, repeatable task—not a catalogue of unfinished functions.

Minimum evidence:
- a user goal is converted into an auditable task plan;
- task/worker state survives process restart;
- work executes in an isolated workspace with bounded permissions;
- token/tool/time/compute budget is enforced outside the prompt;
- a real STOP prevents further dispatch;
- test/evaluation results are reproducible and independent of the implementation agent;
- provider/model selection is policy-controlled and logged;
- source-linked memory restores the right project context without dumping entire repositories;
- accepted task success, regression rate, latency and cost per accepted result are measured against a single-agent baseline.

The primary metric is **verified accepted work per euro and per GPU-hour**, not the number of agents, total tokens, or the largest advertised grant.

---

## 10. Official sources checked on 2026-12-09

- [LIAA — Innovation Voucher Support](https://liaa.business.gov.lv/atbalsta-iespejas/inovaciju-vauceru-atbalsts)
- [LIAA — EC proposal preparation support announcement, 2026-12-03](https://www.liaa.gov.lv/lv/jaunums/latvijas-uznemumi-var-pieteikties-eiropas-komisijas-finansetajam-programmam-ar-mazaku-finansiālo-risku)
- [NVA — Business-starting support](https://www.nva.gov.lv/en/support-starting-business)
- [ALTUM — Startup loan](https://www.altum.lv/en/services/enterprises/loan-for-starting-a-business/)
- [EIC 2027 funding opportunities](https://eic.ec.europa.eu/eic-funding-opportunities/eic-funding-opportunities-2027_en)
- [EIC Accelerator](https://eic.ec.europa.eu/eic-funding-opportunities/eic-accelerator_en)
- [LIAA ideas and startups](https://liaa.business.gov.lv/en/support-opportunities/ideas-and-start-ups)
- [LIAA development and innovation](https://liaa.business.gov.lv/en/atbalsta-opportunities/development-and-innovation)
- [EuroHPC — Fast Lane AI Factory access](https://www.eurohpc-ju.europa.eu/ai-factories/ai-factories-access-modes/fast-lane-access-ai-factories_en)
- [LUMI AI Factory — Accelerator programme and 2027 call](https://lumi-ai-factory.eu/accelerator-program/)
- [AMD — AI Startup Program](https://www.amd.com/en/developer/programs/ai-start-up-program.html)
- [AMD — AI Developer Program](https://www.amd.com/en/developer/resources/ai-developer-program.html)
- [AWS Activate Credits](https://aws.amazon.com/startups/credits/)
- [Google for Startups Cloud](https://cloud.google.com/startup)
- [Microsoft for Startups](https://www.microsoft.com/en-us/startups)

**Review rule:** re-verify every programme's active status, eligibility, caps, co-financing, call deadline and payment procedure at the time of submission. The values above are programme ceilings and published parameters checked on the date shown, not awards to this company.


---

## 8. December 2026 decision sprint — current programme status and realistic urgency

**Research snapshot:** 2026-12-09. Re-check each live portal and call administrator before submission; balances and eligibility can change.

### 8.1 Three currently open LIAA grant instruments to screen in parallel

These are national Latvian programmes that can be accessed by eligible applicants in Riga. They are not three Riga municipal grants, and none is an unrestricted personal cash grant.

| Priority | Programme | Published ceiling / coverage | What it actually finances | Founder-stage fit |
|---|---|---|---|---|
| A | Innovation Voucher | Up to €10,000 introductory voucher at 100%; up to €25,000 classic at 85%; design voucher up to €5,000 at 85%; highly qualified employee route up to €25,000 at 45% | Eligible technical-economic feasibility, industrial research, experimental development, design, IP, testing/certification or eligible highly qualified R&D employment | **First to pre-screen** if a Latvian-registered SME and a qualified external R&D provider are in place |
| B | EC proposal-preparation support | Up to €15,000, covering 50% of eligible proposal-preparation cost | Staff/project-management and eligible technical, legal, accounting or other external support directly preparing a defined European Commission proposal | **Second**, if a real Horizon Europe / Digital Europe / other eligible call and a credible RIS3 project proposal are identified |
| C | Latvian start-up support | Up to €300,000 (de minimis ceiling); up to 45% of actual eligible highly-qualified employee pay plus tax incentives | Salary co-financing for qualified employees conducting defined R&D / technological problem-solving / new-product development | **Conditional / later**: company must be a high-growth Latvian innovative start-up with qualifying VC investment or a product ready for testing with initial customers |
 
LIAA's current platform marks all three routes open while funds remain. The €300,000 is a programme maximum, not a founder grant, cash advance or compute-credit ceiling. The 45% is applied to eligible highly qualified employee remuneration based on actual hours, not automatically to the founder's work.

A fourth LIAA route is open but only for a narrower IP origin: **Support for knowledge-intensive start-ups** (up to €150,000 and up to 80%). The company must commercialize a product/technology developed by a qualifying research institution and hold the necessary transferred/licensed rights, or meet the specified scientist-founder condition. No such university-origin IP transfer has been verified for Miniature; do not present this as an available route unless documentary evidence exists.

### 8.2 Innovation Voucher — strongest practical R&D route, but not free cash

Current portal snapshot:
- Applications are open while the programme has remaining funds; implementation ends no later than 2028-02-29.
- Published total programme budget: €7,215,930.
- Published remaining balance: **€1,072,623.70 as of 2026-12-07**.
- A Latvian Commercial Register legal entity is required; the applicant must satisfy SME, tax-debt, insolvency, sanctions and de minimis conditions.
- The eligible R&D activity generally has to be delivered by a qualified external service provider. The voucher operates as a payment guarantee to that provider for an approved scope; it is not unrestricted cash paid to the founder.
- Current 2026-11-12 rule change: the old voucher-compliance certificate is no longer submitted at application; a conflict-of-interest declaration for the selected service provider is now required, and the service agreement is provided at the voucher-payment stage.
- LIAA publishes an evaluation period of up to one month. The sequence then includes approval, voucher issuance, provider contract, delivery of the work, payment request and LIAA payment of its share to the provider.

Recommended Miniature scope to assess with LIAA: a bounded R&D package for a novel, independently evaluated context-aware AI orchestration / inference-routing prototype. Possible eligible work packages to confirm include technical feasibility, experimental development of a provider-neutral execution/routing layer, privacy-preserving context lineage, or independent benchmark/testing. The project must identify genuine technological uncertainty and new knowledge; ordinary website development, routine integration, product marketing or a generic API wrapper should not be relabelled as R&D.

**Urgency evidence:** the remaining balance is finite and was quantified by LIAA on 7 December. It is legitimate to ask whether the balance is current and whether a complete application can enter the current evaluation queue. It is not legitimate to claim that LIAA must spend its annual allocation by 31 December or to ask for preferential treatment on that assumption.

### 8.3 EC proposal-preparation support — the real 31 December planning issue

Current route:
- Applications are open while funds remain; total programme allocation is €1,260,000.
- The ceiling was increased to **€15,000 per company**, covering up to 50% of eligible costs (therefore the maximum grant requires up to €30,000 of eligible proposal-preparation costs).
- It finances preparing an actual European Commission programme proposal (e.g. Horizon Europe, Digital Europe, European Innovation Fund, European Defence Fund, I3), not the full product build or general monthly operating costs.
- Eligible costs start **no earlier than the day the application is submitted** on the LIAA platform.
- The applicant must be a Latvian-registered legal entity meeting the programme's SME / other stated conditions.
- LIAA publishes an evaluation target of up to one month. The payment request is tied to submission of the EC proposal and relevant call/result timetable; it is not December working capital.

The 2026-12-03 LIAA notice explains a possible route for 2027 applicants: one of the conditions allowing the company to request payment soon after EC proposal submission is that its latest closed financial-year report shows R&D investment. For a company whose financial year matches the calendar year, actual eligible company R&D investment made in 2026 and correctly reflected in the 2026 annual report can therefore matter for 2027. The programme does not set a minimum amount; the amount must be real and above zero. Another qualifying condition can be that the applicant is the proposal coordinator or sole applicant, among the listed alternatives.

**Do not manufacture this urgency.** No personal pre-company work, free promotional credits, donated usage, unpaid founder hours or paper invoices may be represented as company R&D spending. Do not backdate an expense. Ask LIAA and the accountant in writing what constitutes eligible R&D for the 2026 report, how the applicant's company must be formed, and whether the coordinator/sole-applicant route is more appropriate. If the company does not legally exist and cannot incur a real, proper expense, do not rush incorporation merely to create a year-end entry.

### 8.4 NVA and founder legal-status gate

NVA's current business-start measure says applications are **not being accepted** (page updated 2026-08-13). It is therefore not a December funding route today; ask when a new intake may open and whether a waiting/interest list exists.

Separately, NVA's published unemployed-status criteria say a person must not be employed/self-employed under the applicable social-insurance law and must not carry out commercial activity (unless the activity is formally suspended under the rules). NVA provides a formal-information request process in Latvian for an individual legal assessment.

Before registering an SIA, becoming a board member (paid or unpaid), registering self-employment or beginning commercial activity, obtain a written NVA answer about the exact proposed arrangement and its effect on:
- current unemployed status and benefits;
- whether holding shares alone differs from joining the board;
- whether an unpaid board role is treated differently from a paid role;
- dormant / non-trading company status, first invoices and actual commercial activity;
- required notice timing and any transitional rules.

This is a personal legal-status gate, not a public investor claim. Do not publish the founder's private benefit details in the PR or application materials. Do not register first and ask NVA afterwards.

### 8.5 Other routes: compute, loans and closed intakes

- **EuroHPC AI Factories Fast Lane:** currently an open rolling in-kind compute call for industry/SME/startup users familiar with HPC; up to 50,000 GPU-hours for one to three months, with a stated access target within four working days. The applicant must meet the industrial-user / organization criteria and should have a prepared HPC workload and technical plan. It is compute allocation, not cash; partition availability can be constrained by demand.
- **LUMI AI Factory x 28DIGITAL Accelerator:** free 12-week programme, no equity, 10 selected startups; LUMI compute, data/AI services, mentoring and investor Demo Day. Info session: 2026-12-14 10:00 CET. Application deadline: **2027-01-11 17:00 CET**. It requires a Latvian or other eligible-country registered company no more than three years old, an AI use case, technical and business coverage, an IP plan and CVs of actual human participants. Ask the programme directly whether a solo founder demonstrably covering both domains is acceptable. AI tools are software integrations and cannot be named as human team members.
- **ALTUM Start-up Loan:** up to €250,000 at a fixed rate from 4.9%, with an application possible before company formation if a clear business plan exists. This is debt, not a grant. Do not borrow for compute or runway without independently validated repayment capacity and a clear commercial use.
- **NVA business-start support:** intake closed as above.
- **LIAA business-incubation intake:** the 2026 autumn application window closed in September; monitor the next intake rather than describing it as currently open.
- **Riga municipal programmes:** check only if the proposal genuinely meets their purpose. The municipality's social-enterprise grant is up to 90% / €15,000 for social-impact activity, not a general commercial AI SaaS grant; the storefront/historic-building support is not relevant to software R&D. Do not invent a Riga-only tech grant where the live city call does not support one.

### 8.6 Should applications be made in parallel?

**Yes for parallel eligibility checks and preparation; yes for separate formal applications where each programme's applicant and activity rules are met. No for double-claiming the same work or invoice.**

Recommended parallel tracks:
1. LIAA Innovation Voucher: one defined R&D/experimental-development scope, external provider, quote, deliverables and independent evaluation plan.
2. LIAA EC proposal-preparation support: a different work package for preparing a named 2027 EC proposal, with separate staff/expert hours, quote, outputs and eligible-cost start date.
3. LIAA start-up support: screen only if a Latvian company, qualified employee role, first-customer test readiness or qualifying VC status actually exists.
4. EuroHPC Fast Lane: technical compute application with workload, GPU-hour estimate and HPC experience; no cash expenditure is claimed.
5. LUMI: prepare the January application after the 14 December Q&A and confirm real team eligibility.
6. NVA: submit the formal personal legal-status question before company registration or board appointment.
7. ALTUM: ask for a loan consultation only as a separate fallback; do not book it as grant income.

LIAA has specifically confirmed that an Innovation Voucher and a commercialization project can run simultaneously where the projects are unrelated or eligible activities are sequential and do not overlap. This is not a blanket waiver of every programme's rules. Before submitting multiple applications, obtain written confirmation for the exact combination, the applicant company, de minimis calculation, eligible periods and cost lines. Maintain a cost-allocation ledger and never submit one invoice/time record to two programmes.

### 8.7 Honest urgency points to request faster decisions

Use procedural facts, not pressure tactics:

- **Finite voucher balance:** ask LIAA to confirm the latest remaining allocation and whether the application can be admitted to the current queue.
- **One-month evaluation windows:** both the voucher and EC proposal-preparation pages describe evaluation within up to one month. Ask for the earliest complete-file review date and any missing-document pre-check; do not imply that the award or cash arrives in the same month.
- **2026 reporting cutoff:** only relevant if a real legal entity can validly make and account for genuine R&D investment before its 2026 financial year closes. Ask an accountant/LIAA before incurring it; do not manufacture a spend.
- **Different scope and no double funding:** explicitly show separate work packages, deliverables, provider invoices and accounting codes; this helps the agency assess rather than reconcile ambiguity later.
- **NVA rights at risk:** explain factually that a company-registration/board decision is being held pending NVA's written status assessment. Ask for a written response or named case owner, not a favourable exception.
- **January compute/application dates:** the LUMI Q&A is on 14 December and the call closes on 11 January 2027; EuroHPC Fast Lane is rolling but workload eligibility must be proved.

Do not claim that public institutions have an incentive to exhaust annual budgets, that filing in several programmes automatically increases priority, or that an award is guaranteed before 31 December. The strongest urgency is a complete, eligible application tied to a published remaining balance, a genuine financial-year condition or a real programme deadline.

### 8.8 Suggested 9–31 December action calendar

| Date | Action | Evidence to retain |
|---|---|---|
| 9–10 Dec | Send separate written pre-screen requests to LIAA voucher and EC proposal support; ask about applicant formation, eligible R&D, supplier criteria, combination of programmes and fastest complete-file review | Email / e-address receipts and written answers |
| 9–10 Dec | Send NVA a Latvian formal-information request about SIA share ownership, board membership, pay/no-pay, non-trading status and current benefit continuity | Securely signed request and acknowledgement |
| 10–11 Dec | Ask ALTUM for a non-binding eligibility / repayment consultation only if a debt fallback is genuinely required | Indicative loan terms, not booked funding |
| 10–13 Dec | Prepare separate voucher and EC-proposal work packages and costs; obtain service-provider quotes and check the supplier conflict-of-interest declaration | Scope, quote, CV/experience, deliverable and cost-allocation records |
| 14 Dec, 10:00 CET | Attend LUMI AI Factory information session and ask the solo-founder/team-coverage question | Notes, eligibility answer and follow-up |
| By 18 Dec | Decide whether any formal LIAA application can be submitted without risking NVA status or misaccounting | Written pre-screen answers and professional advice |
| By 31 Dec | Close 2026 books normally; recognise only genuine eligible company R&D expenditure supported by source documents | Invoices, contracts, timesheets, payment evidence and accountant sign-off |
| By 11 Jan 2027, 17:00 CET | Submit LUMI application only if the company/team and technical plan qualify | F6S submission receipt, deck and actual human CVs |

**December success definition:** a complete eligible application submitted where legally possible, written NVA clarity, written LIAA combination/cost confirmation, and a January compute application ready. December cash-in-bank is not the base-case expectation.

### 8.9 Official source register checked 2026-12-09

- LIAA Innovation Voucher live eligibility/status and balance (balance dated 2026-12-07): https://liaa.business.gov.lv/atbalsta-iespejas/inovaciju-vauceru-atbalsts
- LIAA 2026-10-05 update and simultaneous project rule: https://www.liaa.gov.lv/lv/jaunums/inovaciju-vauceriem-palielinats-finansejums-un-paplasinatas-atbalsta-iespejas
- LIAA EC proposal-preparation support: https://liaa.business.gov.lv/atbalsta-iespejas/atbalsts-eiropas-komisijas-projektu-izstradei
- LIAA 2026-12-03 R&D / 2026 annual-report notice: https://www.liaa.gov.lv/lv/jaunums/latvijas-uznemumi-var-pieteikties-eiropas-komisijas-finansetajam-programmam-ar-mazaku-finansialo-risku
- LIAA start-up support: https://liaa.business.gov.lv/en/atbalsta-iespejas/jaunuznemumu-atbalsts
- LIAA knowledge-intensive start-up support: https://liaa.business.gov.lv/atbalsta-iespejas/atbalsts-zinatnietilpigiem-jaunuznemumiem
- NVA business-start measure and current closed intake: https://www.nva.gov.lv/lv/komercdarbibas-uzsaksana
- NVA unemployed status criteria and formal-information request route: https://www.nva.gov.lv/en/acquiring-status-unemployed-person
- ALTUM start-up loan: https://www.altum.lv/en/services/enterprises/loan-for-starting-a-business/
- EuroHPC Fast Lane: https://www.eurohpc-ju.europa.eu/fast-lane-access-ai-factories_en
- LUMI AI Factory Accelerator: https://lumi-ai-factory.eu/accelerator-program/

This section is an opportunity-screening and planning record, not a legal eligibility opinion or an award notice. Revalidate each programme before committing a cost, company structure, employee hire or loan.
