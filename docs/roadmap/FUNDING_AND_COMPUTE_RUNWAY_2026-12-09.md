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
