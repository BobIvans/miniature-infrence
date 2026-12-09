# Miniature Capital Market, Function Marketplace and Universal Compute Consortium

**Date:** 9 December 2026  
**Status:** architecture and execution proposal; no capital, government award, partnership, mandate, compute capacity or investment return is represented as secured.  
**Repository relationship:** extends the capital/funding architecture and Funding Navigator in PR #99; complements the broader user-facing roadmap in PR #100. PR #95 remains the canonical funding and compute opportunity register.  
**Canonical engineering language:** English. **Founder discussion language:** Russian.

---

## 1. Executive decision

Miniature should become a **technology and capital-routing network**, not a single mega-fund and not a broker that informally pools investor money.

The network has three connected but legally and operationally separate planes:

1. **User plane — Function and Compute Workspace.** Users create, upload, test, share, publish and monetize software functions and agent workflows. They also request AI compute and receive transparent usage, permission and cost receipts.
2. **Market plane — Function, Compute and Project Marketplace.** Buyers discover approved functions, compare compute supply, procure services, publish project requirements and access independently verified project data rooms.
3. **Capital plane — Capital Formation and Project Finance Network.** Qualified capital providers, licensed fund managers, lenders, project developers, equipment suppliers and public programmes evaluate opportunities and finance projects through their own regulated entities and contracts.

The shared Miniature layer provides identity/organisation metadata, permissions, evidence, discovery, workflow orchestration, immutable receipts, cost accounting and audit reporting. It does not take custody of client funds, assume the duties of an investment manager, guarantee a return, or make an investor's decision.

### North Star and measurement contract

Keep the founder's ambitions visible:

- **$4T annual technology-flow ambition:** a long-term ecosystem-level ambition to coordinate and evidence an industry-scale flow of AI/technology expenditure and financing. It is not a forecast that Miniature can raise $4T of fresh cash in one year.
- **$8T universal-compute ambition:** a long-term social-access and infrastructure ambition. It is not a claim that the U.S. government has an $8T compute appropriation or that $8T of free compute can be delivered in year two.
- The system must always report capital commitments, financing closed, cash drawn, deployed project capital, non-cash compute value, gross marketplace throughput, annual AI expenditure and Miniature revenue separately.

### Four non-interchangeable ledgers

| Ledger | What it records | What it must never be confused with |
|---|---|---|
| Commitments | Signed LP commitments, credit commitments, purchase orders, guarantees and contracted contributions | Cash already received or drawn |
| Financing closed | Executed equity/debt/project-finance documents and committed counterparties | Announced pipeline or non-binding interest |
| Capital deployed | Unique cash disbursed into eligible projects/assets, counted once at the disbursement/source level | AUM, NAV, repeated refinancing or the same underlying asset counted by every intermediary |
| Compute delivered | Actual GPU-hours, CPU-hours, model/API units, storage, network and service-level evidence | Cash grants, cash revenue or nominal retail value of unused credits |

Every record also stores the currency, conversion convention, reporting period, source, transaction ID, beneficial owner, legal entity, project ID, status and evidence link. Refinance, secondary transfers, loan drawdowns and downstream capex must be related by a transaction graph so a single dollar is not reported as several new dollars of ecosystem capital.

---

## 2. Market reality and the meaning of $4T / $8T

### 2.1 The $4T benchmark

Gartner's 12 November 2026 forecast estimates worldwide AI spending at approximately **$4.05T in 2027**, including approximately **$2.397T of AI infrastructure spending**. This is worldwide expenditure across AI infrastructure, software and services. It is not a pool of unallocated cash, not U.S. federal funding, and not a single fundraise.

IEA reports that the largest hyperscalers are set to spend more than $700B of capex in 2026, mostly on data centres; nearly 70% of the referenced investment is in the United States. This demonstrates the scale of existing buyer capex, not capital that Miniature can redirect without contracts.

The U.S. federal government recorded approximately $7.4T in total FY2026 outlays. An $8T annual public compute programme would exceed that entire fiscal-year spending total before considering any other federal obligation. The $8T figure must therefore remain a long-term ecosystem/compute-value ambition, not a proposed one-year federal appropriation.

### 2.2 The difference between market flow and new capital

A consortium can coordinate a portion of existing annual technology expenditure without raising the same amount as new equity. For example, a hyperscaler may pay for a data-centre project using operating cash, an SPV may finance the equipment with debt, and a tenant may pay for reserved compute. These are related economic flows, not three independent pools of new capital.

Miniature should publish two separate top-line metrics:

- **Verified annual technology flow influenced:** unique, evidence-backed project financing and procurement flows for which the network has a documented role.
- **New capital directly originated by the network:** unique financing commitments or cash disbursements created by a transaction where the platform's role is documented.

Only the second is evidence that Miniature originated new capital. The first is a market-throughput metric.

### 2.3 Initial probability assessment

The following are founder-planning judgements, not statistical forecasts:

| Objective within 12 months of a new Miniature-led consortium | Assessment |
|---|---|
| Miniature itself raises $4T of fresh cash | Effectively unattainable for a new company; planning confidence below 0.01% |
| New consortium raises and deploys $4T of fresh money in one year | Below 0.1% absent an existing sovereign/hyperscaler-scale mandate and a pre-existing capital network |
| Miniature tracks $4T of worldwide AI-industry expenditure as a market benchmark | The market-size benchmark is supported by Gartner's forecast; it is not Miniature-originated flow |
| Miniature obtains a first public/private R&D and compute partnership | A concrete, testable first objective, subject to eligibility and competitive selection |
| An $8T U.S. citizen compute benefit in year two | Not a credible annual federal funding target; must be reframed as a long-term, multi-source compute-access programme |

**Planning principle:** pursue the $4T ambition by building the evidence, transaction and partnership rails that can support an industry-scale market. Do not promise that a new Miniature entity can raise, borrow or deploy $4T in year one.

---

## 3. The consortium: participants and legal boundaries

### 3.1 Participant classes

1. **Demand owners:** enterprises, hyperscalers, public agencies, universities, laboratories, software companies, SMBs, researchers and individual users.
2. **Technology providers:** model/API vendors, AI software teams, function creators, cloud providers, GPU cloud operators, chipmakers, server vendors, network and storage providers.
3. **Infrastructure developers:** data-centre developers, land/building owners, utilities, generation operators, grid-equipment suppliers, cooling providers and fibre networks.
4. **Capital providers:** banks, private-credit managers, insurers, pension funds, sovereign funds, family offices, VC, growth equity, buyout PE and corporate venture.
5. **Public and development partners:** national research programmes, public procurement bodies, laboratories, universities, development banks and export-finance agencies.
6. **Regulated market infrastructure:** licensed AIFMs/GPs, fund administrators, depositaries, custodians, placement agents, investment firms, law firms, auditors, valuers and rating providers.
7. **Independent assurance:** security assessors, AI safety evaluators, technical due-diligence firms, power engineers and financial auditors.
8. **Miniature:** software/orchestration, evidence collection, project readiness, matching, market discovery and reporting.

A participant's presence in a directory is not an endorsement, funding commitment or partnership. Each organisation controls its own eligibility, due diligence, investment decisions, fiduciary obligations, customer relationship and contracts.

### 3.2 Target entity structure

**Miniature HoldCo**
- Owns platform IP and shares in operating subsidiaries.
- Keeps corporate capital, liabilities and shareholder reporting separate from fund and client assets.
- Does not casually guarantee project-SPV debt.

**Miniature Software OpCo**
- Builds the Work OS, ContextBundle, function runtime, provider routing, compute scheduler and enterprise API.
- Earns subscriptions, implementation revenue and software licensing.

**Miniature Marketplace OpCo**
- Operates discovery, function listings, provider catalogues, project data rooms, procurement workflows, reporting and evidence receipts.
- Provides software infrastructure. Any investment advice, securities placement, arranging, custody, order handling, asset management or operation of a regulated venue is performed only by appropriately authorised firms under separate agreements.

**Independent licensed fund managers / GPs**
- Form, market and manage funds within their own mandate and regulatory perimeter.
- LP subscriptions and portfolio assets remain fund property.
- Miniature receives only disclosed, properly contracted software or permitted service economics.

**Compute / Infrastructure SPVs**
- One site, asset, project or risk pool per vehicle where commercially and legally justified.
- Own or lease identified assets; have independent accounts, contracts, covenants and reporting.
- Match revenue currency, debt currency, power and offtake commitments.
- No cross-guarantees by default.

**R&D Consortium**
- Universities, research institutes, eligible companies, laboratories and vendors.
- Separately documents each work package, cost, co-funding contribution, data rights, IP ownership, publication rights and reporting duty.

Do not create empty subsidiaries to multiply grant eligibility. Each entity must perform a genuine activity, maintain substance, accounts and governance, and satisfy the relevant jurisdiction's rules.

---

## 4. Product functions: user uploads → trusted marketplace → paid usage

This is the first major product line. User-uploaded functions must be useful, inspectable, permissioned and safe to run. Uploading code does not automatically make it public or executable.

### 4.1 User-side function lifecycle

**A. Create / upload**
- Upload a function package, workflow, agent template, prompt bundle, MCP tool definition, API connector or local automation.
- Accept source code, container/WASM packages and declarative workflows only through explicit format-specific validators.
- Default visibility is PRIVATE. The creator separately chooses private, team, unlisted, open-source or paid-public distribution.
- Preserve the original source, content hash, creator, licence, version and provenance.

**B. Function manifest**
Every publishable package must declare:
- stable function name and version;
- purpose, input/output schema and supported workflows;
- dependencies, model/provider requirements and optional hardware profile;
- data classifications, source scopes and retention behaviour;
- network, file, browser, microphone, camera and local-PC permissions requested;
- CPU, memory, GPU, wall-time, token and API-call budgets;
- expected cost range and billing unit;
- failure modes, fallback behaviour and user-visible output;
- licence, rights, attribution and commercial-use permissions;
- author, maintainer, support contact and change log.

**C. Quarantine / validation**
- Static analysis, dependency and malware checks.
- Secret/credential scanning and software-bill-of-materials generation.
- Signed artefact and source-provenance checks.
- Schema validation and deterministic unit tests.
- Dynamic sandbox execution with network/file/device access denied by default.
- Permission-diff review between versions.
- Resource limits, timeouts, rate limits and runaway-job termination.
- Test against adversarial inputs and prompt/tool injection.
- Separate approval gates for financial, health, identity, government, high-impact and safety-sensitive workflows.

**D. Review / publish**
- Creator previews the exact listing, data use, permission prompts, pricing and licence.
- Human approves release.
- Marketplace moderation checks prohibited content, impersonation, rights and misleading claims.
- Signed version is immutable; fixes ship as a new version.
- Show a verified status only for the precise version that passed the checks.
- Provide report, takedown, revocation and rollback controls.

**E. Install / execute / earn**
- User sees scopes, price, estimated resource use and side effects before first run.
- Each privileged action requires an explicit grant and visible execution receipt.
- User may run locally, in a controlled cloud sandbox or on a selected provider.
- Store usage, accepted-output, failure, cost and refund receipts.
- Creator revenue share is defined in a transparent contract and fee schedule, not assumed in advance.
- Payouts use a supported, compliant payment provider; Miniature does not hold creator funds unless it obtains the required permissions.

### 4.2 User-facing function marketplace

Search and comparison should support:
- use case and expected outcome;
- free/open-source, paid, internal or enterprise-only;
- required permissions and data categories;
- cloud/local deployment and supported operating systems;
- supported models and compute backends;
- price per execution, task, minute, token or capacity unit;
- measured latency, cost per accepted task and reliability;
- benchmark dataset and evaluation method;
- version age, maintenance and security status;
- user reviews, verified enterprise references and incident history.

Never rank a function only by downloads or engagement. Show reliability, accepted-task rate, security state, price and recency.

### 4.3 Function creator economics

Potential Miniature revenue:
- creator subscription for private/team function management;
- paid listing and distribution fee;
- execution metering and payment-provider fee where permitted;
- enterprise licence and private catalogue;
- function hosting, monitoring and support;
- certified security/evaluation service.

Do not charge for or take a share of a transaction before the terms, rights, service delivery and refund rules are explicit. Creator revenue and marketplace revenue must be separately recorded.

---

## 5. Compute marketplace and user access

### 5.1 Compute supply catalogue

Providers can upload capacity offers with:
- provider and facility identity;
- accelerator model, memory, CPU, interconnect and storage;
- available quantity, region and time window;
- power, cooling and network constraints;
- price, minimum reservation, billing period and cancellation terms;
- measured benchmark and provenance;
- data residency, encryption, access and tenant-isolation controls;
- SLA, maintenance window, outage policy and support;
- permitted workload classes and safety restrictions.

A provider offer is not an allocated resource. Track OFFERED → VERIFIED → RESERVED → PROVISIONED → RUNNING → COMPLETED → SETTLED, with explicit failure/refund states.

### 5.2 Compute routing

The scheduler selects between local PC, donated/voluntary contributor node, university/HPC, cloud credit, paid cloud and dedicated GPU capacity using:

**Total Cost per Accepted Outcome = compute + storage + network + model/API + orchestration + failure/retry + human review + energy/availability risk**

Optimize for cost per verified accepted task, not headline GPU-hour price alone.

The scheduler must account for model quality and task suitability, latency, throughput, availability, data sensitivity and region, export-control and customer requirements, budget and user quotas, fallback and failover, and environmental disclosures where available.

No hidden resale of residential compute, no undisclosed network proxying, no provider quota circumvention and no execution on a contributor's PC without explicit, revocable purpose-specific consent.

### 5.3 Citizen / research compute account

Use a non-transferable **Compute Entitlement Ledger**, not a speculative token:

- entitlement source: government, school, university, philanthropic sponsor, employer, provider or Miniature promotion;
- user or institution eligibility evidence;
- granted unit, model/backend class, region and expiry;
- per-task and per-period ceiling;
- eligible uses and restricted uses;
- actual usage and remaining balance;
- sponsor reimbursement or allocation record;
- appeal, suspension and renewal state.

The platform must never represent unused compute credits as cash, dividends or a transferable financial asset.

---

## 6. Capital marketplace: from demand to a financeable project

### 6.1 Project intake

A project developer creates a standard project record with:
- beneficial owner and legal entities;
- jurisdiction, permits, site control and land rights;
- asset description, technical design, capacity and construction plan;
- grid connection, substations, transformers and power purchase agreements;
- water/cooling, fibre and network availability;
- GPU/server procurement and delivery evidence;
- contracted customers, offtake, prepayments and minimum-use obligations;
- capex, contingency, operating cost and maintenance plan;
- revenue currency and expected collection schedule;
- debt, equity, collateral and maturity requirements;
- DSCR, sensitivity cases and break-even utilisation;
- data security, sovereignty, export control and environmental disclosures;
- independent engineering, legal, technical and financial reviews.

A project's power request is not its available capacity. Require evidence of interconnection, permits, supplier lead times, financing and real customer demand. Exclude duplicate speculative grid requests from bankable pipeline reports.

### 6.2 Readiness and transaction states

Use one canonical state machine:

LEAD → SOURCED → IDENTITY_VERIFIED → ELIGIBILITY_SCREENED → FEASIBILITY → CUSTOMER/OFFTAKE_EVIDENCE → SITE/POWER_VERIFIED → TECHNICAL_DD → FINANCIAL_DD → LEGAL_DD → INVESTMENT_COMMITTEE → TERM_SHEET → DOCUMENTATION → FINANCING_CLOSED → DRAWN → BUILD → OPERATIONAL → MONITORED → REPAID/EXITED

Other outcomes: REJECTED, WITHDRAWN, PAUSED, DEFAULT, RESTRUCTURED, DISPUTED.

State transitions require named owners and source evidence. Non-binding interest cannot progress to closed financing.

### 6.3 Capital-provider portal

Providers publish their investment mandate, not just their brand:
- sector, project size and stage;
- country and legal structures accepted;
- instrument: senior secured debt, unitranche, preferred equity, common equity, LP commitment, equipment lease or purchase/offtake;
- currency and tenor;
- minimum/maximum cheque size;
- collateral, loan-to-value and DSCR rules;
- return target, risk limits and concentration restrictions;
- ESG/energy requirements;
- control rights and covenant preferences;
- required audit, valuation, legal and technical evidence;
- decision process and time-to-close;
- conflicts and restrictions.

Matching is a shortlist for human review, never a promise that a provider will invest.

### 6.4 Secure deal room

- Per-project, per-provider and per-adviser permissions.
- Immutable document version and evidence hash.
- Watermark, download and retention rules.
- NDA and access expiry.
- Beneficial ownership, sanctions/AML and conflict checks handled by qualified parties.
- Independent technical, power, financial and legal reports.
- Q&A and red-flag log.
- Term sheet and document comparison.
- Closing checklist and signed-document record.

Miniature is the workflow and evidence layer. Money moves through banks, custodians, fund administrators and authorised counterparties, not a general-purpose Miniature wallet.

---

## 7. Capital stack: combine the instruments in the right order

The cheapest capital is not necessarily the currency with the lowest central-bank policy rate. The right comparison is the **fully hedged, all-in cost** for the actual borrower, security, tenor and cash flow.

### 7.1 Funding priority for an early technology company

| Priority | Mechanism | Best use | Why it comes early |
|---|---|---|---|
| 1 | Research grants, vouchers and public compute allocations | Eligible R&D and scientific access | Non-dilutive; but restricted and competitive |
| 2 | Customer-paid pilots and services | Product validation | Cash plus proof of demand |
| 3 | Customer prepayments and reserved-capacity contracts | Compute and software with real buyers | Non-dilutive when backed by delivery obligations |
| 4 | Vendor credits, equipment discounts and supplier financing | Development and infrastructure inputs | Reduces initial cash burden; not cash raised |
| 5 | Equipment leasing / asset-backed facilities | Servers, accelerators, networking and cooling | Repayment can be matched to asset use |
| 6 | Senior secured project finance / bank loans | Permitted, contracted, operational assets | Can be cheaper when collateral and cash flow are strong |
| 7 | Private credit / infrastructure debt | Larger projects with verified contracts | Scale and flexible structures; higher cost and covenants |
| 8 | Infrastructure equity and project co-investments | Data centres, power and fibre | Transfers construction and demand risk to equity |
| 9 | Growth equity / PE | Established revenue, acquisitions and scaling | Funds expansion and operational improvement |
| 10 | VC / strategic equity | High-risk software, models and IP | Appropriate where collateral and predictable cash flow do not exist |
| 11 | Secondaries / continuation funds / NAV facilities | Mature portfolios and investor liquidity | Useful after assets and a track record exist; not the first financing source |

### 7.2 Currency and hedge engine

Every financing quote is compared using:

**All-in cost = reference rate + credit spread + arrangement/origination fees + commitment fees + collateral/liquidity cost + FX hedge cost + cross-currency basis + operational/legal costs**

The model stores draw currency and project revenue currency, benchmark rate and reset dates, spread and fees, amortisation and covenants, collateral haircut and margin-call thresholds, hedge notional and forward points, basis and roll dates, unhedged residual exposure, and early repayment/refinancing penalties.

The first rule is **match debt currency to revenue currency**. For a U.S. data-centre project with USD revenues and USD liabilities, USD funding often reduces risk even when another currency has a lower policy rate.

Reference rates are not corporate borrowing quotes. On the located 2026 releases, the SNB policy rate was 0%, the Fed's target range was 3.75–4.00%, the ECB deposit rate was 2.50%, and the Riksbank rate was 2.00%. A Miniature borrower would pay a credit spread, fees and potentially a hedge cost on top of relevant market benchmarks. These figures must be refreshed before a live decision.

Do not build the business on an unhedged CHF/JPY/SEK carry trade. The FX loss from a funding-currency appreciation can exceed the interest saving. The funding engine should compare actual bank and private-credit term sheets and reject a structure when a stress scenario breaches the project's liquidity or covenant limits.

### 7.3 Private-fund strategy sleeves

Keep different mandates and risk profiles separate:

1. **Senior secured AI infrastructure credit:** contracted assets, equipment, receivables and power/compute offtake.
2. **Development and construction finance:** milestone-drawn facilities, completion guarantees and independent technical monitoring.
3. **Infrastructure equity:** data-centre and energy assets with long-term contracts and operational controls.
4. **Growth / buyout PE:** established companies with recurring revenue and measurable operational improvements.
5. **Early-stage VC:** software, workflow and model innovation with high dispersion and long holding periods.
6. **Secondaries / continuation vehicles:** liquidity for existing investors after valuation and conflict controls.
7. **R&D / public-interest pools:** grants, philanthropy and sponsored research that may produce strategic and social value rather than financial return.

Do not label all sleeves as a single high-return portfolio. Risk, holding period, cash yield, IRR and mark-to-market are different measures.

### 7.4 Evidence-based return expectations

Historical benchmarks do not guarantee forward returns. McKinsey reports:
- top-quartile global buyout pooled IRR of approximately 8% for 2025, with the 2015–2025 average around 6%;
- pooled net private-credit IRR of approximately 8.5% for 2025.

These results do not support a blanket 20–70% annual return assumption for a trillion-dollar mixed portfolio.

For a hypothetical **$4T fully deployed at the beginning of a year**, use the following sensitivity only:

| Scenario | Assumed gross portfolio change | Value change on $4T |
|---|---:|---:|
| Stress | -10% to -15% | -$400B to -$600B |
| Cautious | +2% to +4% | +$80B to +$160B |
| Base planning range | +4% to +8% | +$160B to +$320B |
| Upside | +9% to +12% | +$360B to +$480B |

If capital is deployed progressively through the year and average time invested is six months, the approximate exposure-based result is half those amounts. This is before funding interest, management fees, servicing expenses, defaults, taxes, hedge costs and illiquidity discounts. Private-fund IRR is not the same as annual cash yield or realised profit.

Use the actual portfolio model to calculate gross asset return, interest and hedge cost, expected credit loss and recovery, operating and management expenses, unrealised valuation changes, realised distributions, fund waterfall and carried interest, net investor return and cash-on-cash multiple.

### 7.5 Manager and platform economics

Potential revenue streams must be separately measured:

- Software subscriptions and enterprise licences.
- Compute scheduling / operations / monitoring services.
- Function marketplace and creator tooling fees.
- Project data-room and monitoring SaaS.
- Contracted project administration and servicing.
- Management fees and carried interest only through properly authorised and contracted fund structures.
- Origination or placement economics only where the entity and activity are legally permitted.

Sensitivity examples, not current Miniature revenue:
- $100B fee-paying AUM × 0.5–1.0% effective management fee = $500M–$1B annual gross management-fee revenue.
- $4T completed, eligible transactions × 0.25–0.5% permitted transaction fee = $10B–$20B gross fees before partner splits and expenses.

Neither AUM nor transaction volume is Miniature's cash. A fee is not profit; carry depends on realised profits, the fund waterfall, hurdles, clawbacks and timing.

---

## 8. U.S. public-sector partnership strategy

The right request to the U.S. government is not “give Miniature $4T.” It is a structured proposal for measurable public value and a partnership in which the public sector controls its own procurement and programme decisions.

### 8.1 Existing channels to investigate

**DOE Genesis Mission**
- The Genesis Mission Consortium already demonstrates a public/private model combining compute resources, credits, models, cloud infrastructure, scientific expertise and direct funding.
- DOE announced more than $800M in partner commitments in July 2026; those commitments include non-cash resources and must not be described as $800M of cash.
- On 2 December 2026, DOE announced up to $20M for Genesis Mission Platform R&D Partnerships, with anticipated awards up to $2M and a 15 January 2027 application deadline.
- The current opportunity requires a lead institution and at least one collaborating institution, plus consortium membership before award. Eligibility must be confirmed before submission.

**NSF / NAIRR**
- NAIRR coordinates compute, datasets, models, software, education and training for research and learning communities.
- Miniature can investigate a resource-provider, research-partner or workflow-integration role, but must not claim universal citizen entitlements under NAIRR.
- A public-access product should be designed to interoperate with official allocation and access mechanisms, not bypass them.

**DOE SBIR/STTR**
- These are competitive R&D mechanisms for qualifying U.S. small businesses.
- The current DOE programme page states U.S. small-business eligibility and describes Phase I/II/III progression.
- A non-U.S. Miniature entity must not claim eligibility without an authoritative programme determination.

**EXIM ExportAI**
- Provides financing tools such as guarantees, direct loans and insurance for qualifying U.S. AI exports.
- Potential fit: export finance for U.S.-built servers, networking, data-centre systems, software or AI solutions sold to qualified overseas buyers.
- It is not an unrestricted grant or free domestic compute allocation.

**Federal procurement and national laboratories**
- Pursue paid pilot contracts, research partnerships, lab collaboration and clearly scoped procurement.
- Each solicitation must be checked for set-aside, place of performance, security, ownership, export control, domestic content, IP and subcontracting requirements.

### 8.2 Proposed U.S. initiative

Prepare a proposal titled:

**American Universal AI Compute & Research Access Consortium**

Proposed workstreams:
1. Citizen and small-business AI productivity access.
2. University and scientific compute allocations.
3. AI software/function publishing and evaluation.
4. Research automation and reproducibility.
5. AI-safety evaluation, incident reporting and independent safeguards research.
6. Public-interest compute procurement and provider interoperability.
7. Domestic compute supply-chain, power and grid coordination.

The proposal should ask for a scoped demonstration contract or research award, access to relevant programme and procurement pathways, introductions to eligible U.S. universities, laboratories and infrastructure partners, evaluation of a provider-neutral compute allocation layer, permission to test a capped public-access pilot, and an evidence-based scale-up decision after a published evaluation.

It should not ask an agency to endorse Miniature, guarantee investment returns, pre-approve private fundraising or bypass competitive procurement.

### 8.3 Public-interest compute allocation

Use a transparent entitlement model:
- citizen/basic tier;
- education tier;
- university/research tier;
- SMB/startup tier;
- frontier R&D tier;
- critical infrastructure tier.

Each tier has explicit eligibility, unit limit, provider list, allowed workloads, maximum cost, renewal, audit and appeal rules. Use vouchers or direct service contracts rather than cash grants where the programme allows. Government and sponsor money stays within its authorised purpose and procurement/accounting rules.

---

## 9. AI safety, science and research automation as a first-class market

Miniature should not simply sell maximum compute. It should make compute safer, more productive and more auditable.

### 9.1 Research automation
- literature and evidence search with provenance;
- experiment planning and preregistration support;
- simulation and reproducible code execution;
- dataset validation and data lineage;
- lab workflow orchestration under authorised controls;
- model-assisted scientific review;
- replication, uncertainty and negative-result reporting.

### 9.2 AI safety and safeguards
- model capability and risk evaluations;
- tool-permission and privilege-escalation checks;
- prompt-injection and data-exfiltration tests;
- sandboxed red-team workflows;
- dangerous capability access controls;
- incident and near-miss reporting;
- independent evaluation, versioned safeguards and remediation tracking;
- public transparency reports that do not disclose harmful operational details.

### 9.3 Safety gates

- High-risk functions are not public by default.
- Use isolated environments, least privilege, explicit approvals and egress controls.
- No model may expand its own permissions.
- Every run has an owner, purpose, budget, source and cancellation path.
- Unresolved safety findings block public release and public compute allocation.
- Independent reviewers can reproduce the evaluation against the exact model/function version.

---

## 10. Recommended 12-month sequence

The platform should be able to serve a user before it tries to coordinate capital at institutional scale.

### Phase A — Core product proof
- Finish the approved-context → function → inference → tool execution → verification loop.
- Ship function manifest, private upload, sandbox, signed version and one-click revocation.
- Demonstrate a user workflow with a measured accepted-result rate and total cost.
- Publish a private creator catalogue before public listing.

### Phase B — Marketplace beta
- Open creator and user onboarding.
- Add function listings, pricing, version review, usage receipts and creator analytics.
- Onboard a small set of verified compute providers.
- Support provider comparison and customer procurement without holding client funds.
- Publish security and incident response controls.

### Phase C — Capital network pilot
- Build the verified project intake and standard data room.
- Onboard one qualified project developer and one actual technology buyer/offtaker.
- Obtain real lender/fund-manager mandates.
- Route one financing case through an appropriately authorised partner.
- Record commitments, financing close, drawdown and deployed capital separately.

### Phase D — Public research / compute pilot
- Approach eligible Genesis Mission, NAIRR and U.S. university collaborators.
- Prepare one scoped R&D work package with a real lead and collaborator.
- Apply only after confirming applicant and work-package eligibility.
- Start a capped access pilot with a published allocation and evaluation policy.
- Report compute delivered, users served, research outputs, cost per accepted task and safety incidents.

### Phase E — Institutional scale
Only after a successful pilot:
- add additional project SPVs with bankable offtake and power;
- add infrastructure-credit and project-equity partners;
- expand to family offices, insurers, pension investors and sovereign funds;
- add additional specialist funds under licensed managers;
- deploy portfolio-monitoring and secondaries workflows when real assets exist.

---

## 11. Proposed implementation PR order

This PR is the architecture and contract layer. The following are future implementation slices, to be created only after a repository-wide symbol/task collision audit. Do not create a second funding register, function registry, user ledger or scheduler.

| Order | Future PR scope | Outcome | Depends on |
|---|---|---|---|
| 1 | Function Upload Contract | Manifest, package hash, source/version/licence metadata and private-by-default upload | Existing Function Registry |
| 2 | Function Quarantine and Sandbox | Static/dynamic checks, least privilege, resource caps and revocation | Upload Contract |
| 3 | Creator Publishing and Marketplace | Listing, review, version pinning, install, billing receipt and rollback | Quarantine |
| 4 | Compute Supply Catalogue | Provider identity, hardware, price, region, SLA and verified capacity | Existing provider/router contracts |
| 5 | Compute Entitlement Ledger | Non-transferable compute vouchers, allocation, usage and sponsor reconciliation | Compute Catalogue |
| 6 | Project Intake and Readiness | Standard project record, demand evidence, permits, power, offtake and diligence states | Existing funding register |
| 7 | Capital Provider Mandates | Lender/LP mandate schema, constraints and evidence-backed matching | Project Intake |
| 8 | Secure Deal Room and Due Diligence | Permissioned records, evidence hashes, Q&A, review and closing checklist | Project Intake + Mandates |
| 9 | Financing and Drawdown Receipts | Equity/debt commitments, close, drawdowns, collateral and transaction relationships | Deal Room; authorised counterparties |
| 10 | Portfolio and Capital Flow Reporting | Unique capital flow, AUM, deployed capital, revenue, defaults and returns | Financing Receipts |
| 11 | Public Compute / Research Pilot | Eligibility, programme access, vouchers, institution workflows and audit | Compute Entitlements + programme register |
| 12 | AI Safety Evaluation Exchange | Versioned evaluation suites, risk findings, remediation and release gates | Function Marketplace + Research Pilot |

### PR execution rules
- Every implementation PR owns a disjoint scope and exact acceptance tests.
- Existing canonical registry, ledger, scheduler and permission models are reused.
- New capability names are provisional until checked against the generated function inventory and mission manifest.
- All functions and provider offers have exact version identifiers.
- Financial actions, signatures, borrowing, subscriptions, public publishing, grant submission and spend require explicit human approval.
- Test fixtures are labelled simulated and never counted as live funding, users, compute or returns.

---

## 12. Scorecard and stage gates

### User and function marketplace
- time from upload to validated private function;
- percent of packages passing security checks;
- accepted-task rate and reproducibility;
- cost per accepted task;
- revocation and rollback time;
- creator retention and net creator earnings;
- verified incident and abuse rate.

### Compute market
- verified vs advertised capacity;
- provisioned vs delivered hours;
- cost per accepted task;
- provider availability and SLA performance;
- utilisation, failure and retry rate;
- allocation equity and sponsor reconciliation.

### Capital network
- unique verified projects;
- signed offtake and customer prepayments;
- qualified lender/LP mandates;
- due-diligence completion;
- signed commitments;
- financing closed;
- cash drawn and deployed;
- cost of capital after hedge and fees;
- project DSCR, defaults, recoveries and realised returns;
- Miniature revenue attributable to the network.

### Public value and safety
- eligible users served;
- research teams supported;
- public-interest tasks completed;
- scientific reproducibility;
- AI-safety evaluations performed;
- critical findings resolved before release;
- incident reporting and remediation;
- cost per outcome and public value per dollar.

### Mandatory stage gates

**Gate 0 — Product proof:** one real workflow and independent acceptance evidence.  
**Gate 1 — Marketplace safety:** signed functions, permission prompts, sandbox and rollback.  
**Gate 2 — Compute reliability:** actual provider capacity, metering and settlement receipts.  
**Gate 3 — Capital readiness:** verified buyer, project owner, site/power, contracts, independent due diligence and qualified financing partner.  
**Gate 4 — Public programme readiness:** applicant eligibility, real collaborators, work-package budget, IP and reporting.  
**Gate 5 — Institutional scale:** audited accounts, realised performance, governance, risk concentration and independent assurance.

No later gate can be claimed as passed because a document, pitch, PR, model-generated report or non-binding LOI exists.

---

## 13. Evidence references checked on 9 December 2026

1. Gartner, 12 November 2026 — Worldwide AI spending to reach $4.05T in 2027; infrastructure $2.397T: https://www.gartner.com/en/newsroom/press-releases/2026-11-12-gartner-forecasts-artificial-intelligence-infrastructure-spending-to-represent-59-percent-of-total-global-artificial-intelligence-spending-in-2027
2. IEA — Powering Artificial Intelligence: https://www.iea.org/reports/powering-artificial-intelligence/executive-summary
3. U.S. Treasury — FY2026 receipts and outlays: https://fiscaldata.treasury.gov/static-data/published-reports/treasury_bulletin/Treasury_Bulletin_2026_12.pdf
4. U.S. DOE, 22 July 2026 — More than $800M in Genesis Mission partner commitments: https://stage.energy.gov/undersecretaryforscience/articles/us-department-energy-announces-more-800-million-partner
5. U.S. DOE, 2 December 2026 — Genesis Mission Platform R&D Partnerships, up to $20M: https://www.energy.gov/science/articles/energy-department-announces-20-million-funding-advance-genesis-mission-platform
6. NSF — National Artificial Intelligence Research Resource: https://www.nsf.gov/focus-areas/si/nairr
7. EXIM — ExportAI Initiative: https://exim.gov/about/special-initiatives/export-ai-initiative
8. McKinsey, 2026 — Global Private Markets Report: buyout returns: https://www.mckinsey.com/industries/private-capital/our-insights/global-private-markets-report/private-equity
9. McKinsey, 9 June 2026 — Private credit 2025 performance: https://www.mckinsey.com/industries/private-capital/our-insights/global-private-markets-report/private-credit
10. Federal Reserve — FOMC rate decision, 28 October 2026: https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm
11. SNB — Monetary policy assessment, 24 September 2026: https://www.snb.ch/en/publications/communication/press-releases-restricted/pre_20260924
12. White House — America's AI Action Plan, 23 July 2025: https://www.whitehouse.gov/releases/2025/07/white-house-unveils-americas-ai-action-plan/

Market figures are time-stamped snapshots and must be refreshed before an investor presentation, loan request, financial model or public-programme submission.

---

## 14. Non-claims and legal / operational boundaries

- No $4T capital raise, $8T federal compute appropriation or government guarantee is secured.
- No Genesis Mission, NAIRR, NSF, DOE, EXIM, White House or OpenAI endorsement is claimed.
- No fund, GP, AIFM, SPV, lender, placement agent, custodian or regulated marketplace is created by this document.
- No investment advice, securities offer, solicitation, brokerage, custody, transaction execution or fund-management activity is activated.
- No guaranteed return, currency carry profit, 20–70% annual PE return or risk-free leverage is assumed.
- No user-uploaded function is automatically public, trusted or entitled to execute.
- No government, customer, contributor or research data is reused outside its authorised scope.
- No private user conversation or personal data is automatically committed to the public repository.

**Definition of done for this architecture PR:**
1. This document exists on the PR branch.
2. The PR description links the parent funding architecture and related roadmap.
3. The PR clearly labels forecasts, assumptions, actual market data, eligibility and non-claims.
4. No duplicate canonical registry or mission task IDs are introduced.
5. No runtime, financial or government-facing action is claimed.
6. Keep Draft pending founder, engineering, security, legal and independent financial review.


---

## Follow-up research and founder-intent archive

This architecture is expanded by two companion documents in the same PR:

- [Miniature U.S. AI Capital Consortium and Compute Roadmap 2027 — Russian deep dive](MINIATURE_US_AI_CAPITAL_CONSORTIUM_AND_COMPUTE_ROADMAP_2027_RU_2026-12-09.md) — deeper review of OpenAI/ChatGPT pathways, Acquisition.com, NVIDIA and the existing $500B capital-platform initiative, U.S. government programmes, lawful policy alignment, the $6T/$12T borrowing scenarios, open-weight models and inference optimizations, durable conversation/PR memory, and the complete function-to-capital implementation sequence.
- [Founder request: $100B/$900B, Trump, OpenAI and U.S. AI capital consortium — verbatim archive](../archive/2026-12-09_USER_100B_900B_TRUMP_OPENAI_CAPITAL_CONSORTIUM_BRAINSTORM_VERBATIM.md) — preserves the user-provided prompt as historical brainstorming, not verified evidence.

The follow-up explicitly corrects the $60B misconception: the public NVIDIA reference is approximately $50–60B of estimated build cost for a 1-GW AI factory, not a $60B free-compute programme for startups. It also distinguishes the OpenAI/NVIDIA letter of intent for up to $100B of staged intended investment from the separate NVIDIA/six-financial-institution MOU targeting more than $500B of third-party capital.

These additions remain documentation-only. No application, government outreach, OpenAI partnership, investor solicitation, fund formation, loan, FX trade, asset purchase, compute provisioning or external spend was initiated.
