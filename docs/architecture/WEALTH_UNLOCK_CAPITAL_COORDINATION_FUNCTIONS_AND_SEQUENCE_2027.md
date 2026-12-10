# Wealth Unlock / Capital Coordination — Function Contracts and Build Sequence
## Miniature | 2027–2032

**Status:** future architecture specification. The functions below are proposed contracts, not claims that a regulated financial service is implemented.  
**Canonical reuse:** Funding Navigator PR #95, Capital Marketplace architecture PR #101, capital strategy PRs #104/#106/#112–#117, existing task/event/identity/permission systems.

## 1. Product boundary

Miniature is a software provider for source-verified funding discovery, project-readiness evidence, compute-demand aggregation, workflow and capital-flow observability. It is not automatically a fund manager, broker, investment adviser, lender, custodian, placement agent, guarantor or government programme administrator.

It must not create parallel:
- funding opportunity registries;
- project IDs and capital ledgers;
- investor CRM systems;
- function or workflow catalogues;
- memory systems;
- schedulers or event stores.

Use adapters and schema extensions to existing canonical owners.

## 2. Function sequence

### Phase A — verified opportunity and source discovery

| Order | Function contract | Required output |
|---:|---|---|
| 1 | FundingSourceAdapter | Source identity, official URL, source owner, jurisdiction, last checked date, evidence hash |
| 2 | FundingOpportunitySync | Updated award/credit/compute programme records in canonical PR #95 register |
| 3 | CapitalInstrumentTaxonomy | Standard types: grant, credit, guarantee, loan, LP commitment, equity, lease, offtake, tax credit, compute |
| 4 | CompanyEligibilityProfile | Verified company domicile, legal form, ownership/control, SME status, operating history, TRL, team and IP |
| 5 | OpportunityEligibilityRules | Mandatory gates, exclusions, co-funding, applicant type, geography, deadlines and eligible costs |
| 6 | EligibilityEvidenceResolver | Source-backed explanation, missing evidence, confidence and re-check date |
| 7 | ApplicationWorkflow | Preparation, owner, approvals, submission receipt, award, rejection, reporting and closeout states |

### Phase B — project origination and diligence evidence

| Order | Function contract | Required output |
|---:|---|---|
| 8 | TechnologyProjectIntake | Sponsor, beneficial owners, project entity, sector, stage, scope and use of funds |
| 9 | ProjectEvidenceVaultAdapter | Consented data-room index, hashes, source lineage and access logs |
| 10 | TechnicalDiligencePack | TRL, IP, benchmarks, cyber, safety, supply chain, vendors, equipment and technical risks |
| 11 | InfrastructureReadinessPack | Site, permits, power, grid, water, cooling, construction, equipment and insurance |
| 12 | DemandAndOfftakePack | Customer, contract, budget, volume, term, cancellation, counterparty and concentration |
| 13 | ProjectCashFlowModel | Build costs, operating costs, revenues, timing, taxes, debt service and downside case |
| 14 | ProjectRiskRegister | Credit, technology, counterparty, construction, energy, regulatory and liquidity risks |
| 15 | ProjectReadinessGate | Missing gates and evidence-based status; never an investment approval |

### Phase C — institutional mandate and financing structure

| Order | Function contract | Required output |
|---:|---|---|
| 16 | CapitalProviderMandateAdapter | Provider, manager, fund, jurisdiction, sectors, stage, ticket, tenor and instrument mandate |
| 17 | LPCommitmentStatusAdapter | Commitment, uncalled amount, investment period, remaining authority and source evidence |
| 18 | FacilityCapacityAdapter | Facility limit, amount drawn, undrawn availability, expiry, conditions and recourse |
| 19 | CapitalStackScenarioEngine | Equity/debt/grant/lease/guarantee/offtake alternatives, cost, risk and dilution sensitivity |
| 20 | PublicCreditEligibilityAdapter | Programme statute, appropriation, credit subsidy, ceiling, eligible borrower/project and rules |
| 21 | GuaranteeExposureModel | Maximum liability, covered percentage, expected loss, fee, recovery and stress case |
| 22 | CollateralAndLienRegistryAdapter | Identified asset, owner, valuation date, haircut, priority, pledge, encumbrance and release |
| 23 | FundAndSPVStructureMap | GP/LP, fund, project SPV, borrower, lender, sponsor, beneficial owner and related-party links |
| 24 | MandateMatchWorkflow | Potential fit plus exclusions and evidence gaps; no automatic recommendation or solicitation |
| 25 | IndependentUnderwritingHandoff | Controlled evidence package for a qualified lender/investment manager to decide independently |

### Phase D — commitments, closings and capital-flow truth

| Order | Function contract | Required output |
|---:|---|---|
| 26 | CapitalEventLedgerAdapter | Unique source/project/instrument/transaction IDs |
| 27 | CommitmentEvidenceCapture | Executed commitment, signatories, conditions, expiry and evidence |
| 28 | FinancingCloseReceipt | Definitive close date, legal entity, principal, equity and financing type |
| 29 | DrawdownReceipt | Cash advanced, date, lender, borrower and settlement reference |
| 30 | DeploymentEvidenceReceipt | Cash paid to project uses, invoice/payment evidence and classification |
| 31 | RefinanceAndSecondaryClassifier | Repaid principal, recycled capital, secondary transfer and genuinely incremental amount |
| 32 | RepaymentRecoveryLedgerAdapter | Principal, interest, recovery, loss, write-off and closeout |
| 33 | AntiDoubleCountReconciler | Duplicate/overlap detection across funds, SPVs, lenders, project cash and refinancing |
| 34 | InKindComputeReceipt | Provider, allocation, usable hours, workload, consumed credits, expiry and replacement-value method |

### Phase E — risk, impact and strategic reporting

| Order | Function contract | Required output |
|---:|---|---|
| 35 | PortfolioConcentrationMonitor | Sector, geography, counterparty, technology, lender and power concentration |
| 36 | CollateralCoverageMonitor | Current value, haircut, lien priority, borrowing base and covenant triggers |
| 37 | GuaranteeStressEngine | Defaults, recovery, correlation, tail loss and public maximum exposure |
| 38 | DebtSustainabilityScenarioEngine | Interest cost, credit subsidy, primary balance, additional receipts, GDP/productivity sensitivity |
| 39 | ProductivityImpactLedger | Baseline, counterfactual, output, productivity, jobs, energy and public benefit |
| 40 | CapitalMobilisationDashboard | Opportunity → match → IC approval → signed → closed → drawn → deployed → repaid |
| 41 | IndependentAuditExport | Source lineage, approvals, immutable event timeline, exceptions and calculation method |
| 42 | InvestorAndPublicReportingPack | Audience-specific, permissioned reporting with no unsupported claim or confidential-data leakage |

## 3. Reusable capital status enum

Each transaction must use a monotonic, evidence-backed state machine:

DISCOVERED → ELIGIBILITY_CHECKED → MANDATE_MATCHED → DILIGENCE_IN_PROGRESS → IC_APPROVED → COMMITTED → CLOSED → DRAWN → DEPLOYED → MONITORED → REPAID | DEFAULTED | RECOVERED | WRITTEN_OFF

A transaction may be rejected, withdrawn, expired or cancelled at the relevant stage. Do not silently skip a stage. IC_APPROVED is not COMMITTED; COMMITTED is not CLOSED; CLOSED is not DRAWN; DRAWN is not DEPLOYED.

## 4. Data and control contracts

Every record must include:
- source and evidence URI/hash;
- owner and legal entity;
- jurisdiction and governing law;
- created/observed/verified timestamps;
- currency and conversion method;
- instrument class;
- unique project, fund, facility and transaction IDs;
- amount plus amount type;
- status and next evidence gate;
- data classification and access rights;
- reviewer/approval and audit event references.

Critical distinction fields:
- gross commitment;
- funded commitment;
- remaining uncalled commitment;
- undrawn facility;
- cash drawn;
- cash deployed;
- guarantee maximum exposure;
- expected loss;
- collateral gross value and haircut-adjusted value;
- refinanced/recycled amount;
- net incremental cash;
- in-kind compute allocation and actual use.

## 5. Permissions and legal gates

- Public information retrieval may be automated with source/version tracking.
- Private investor mandates and LP data require permission and contractual access.
- No scraping or treating confidential client AUM as an available funding pool.
- No automatic capital solicitation, distribution, placement, investment recommendation or suitability determination.
- No custody, transfer, loan origination, securities issuance, fund management or payment execution.
- No collateral pledge, guarantee, borrowing or investment action from an AI workflow.
- Any regulated activity must be assessed by qualified counsel and authorised providers.
- Investor matching output is a lead/research aid, not a financial recommendation or placement.
- All material communications and commitments require human approval.

## 6. Build order

**Build first:** source adapters, funding eligibility, project intake, evidence vault adapter and capital-state taxonomy.

**Build second:** diligence packs, demand/offtake, mandate adapter and capital-stack scenario engine.

**Build third:** commitment/close/draw/deployment receipts, anti-double-count reconciliation and capital observability.

**Build fourth:** guarantee/collateral stress and productivity/fiscal impact reporting.

**Build later:** institutional data integrations, licensed-manager workflows, regulated securities/payment rails and cross-border reporting.

No function should be marked IMPLEMENTED until it has code, schema, permission/effect classification, tests, source evidence and a real execution receipt where applicable.

## 7. Definition of success

Miniature earns trust by showing exactly:
- what capital opportunity existed;
- which provider had a matching mandate;
- what was approved and committed;
- what closed and was drawn;
- how much reached project uses;
- what portion was genuinely new rather than refinancing;
- how much public risk was assumed;
- what compute/productivity/economic outcomes resulted.
