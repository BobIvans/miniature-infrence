# Krypton Web3 Commerce, Compute SaaS and Token Launch Plan

**Research snapshot:** 22 December 2026  
**Status:** product/compliance strategy; no token deployed, sale, wallet custody, bank account, flashloan or commercial compute service launched.  
**Canonical product parent:** Miniature issue #163 / PR #165.  
**Execution gate:** PR #127 remains OPEN/DRAFT/FROZEN; no GPU/cloud dispatch or paid external operations.

## Executive decision

Launch Krypton as a **Voice-to-Code + AI Compute + Creator SaaS**, with an optional non-custodial Web3 payment interface. Do **not** make a new ticker or flashloan strategy the first fundraising mechanism.

The first product should sell useful software:
1. record/import selected voice, audio, video, text and code;
2. transcribe and organize it into a local source-linked library;
3. turn spoken/typed intent into typed decisions and reviewed TaskSpecs;
4. create isolated coding/media tasks through one Miniature DAG;
5. route work to user BYOK, local models, eligible research compute or contracted commercial capacity;
6. independently test outputs and issue ArtifactReceipt/UsageReceipt;
7. bill software seats and verified metered services through authorised payment providers.

Web3 is a payment and research extension, not a way to mint cash or bypass provider rules.

## 1. Start with a SaaS offer, not a speculative ticker

### First customer product

**Krypton Studio / Voice-to-Code**
- Personal: offline-first voice/library, transcript search, typed decisions, local playback.
- Developer: project memory, repo evidence, Codex CLI user-local companion, scoped coding plans, tests and PR workflow.
- Creator: voice-to-song briefs, version history, dry/wet tracks, audio/video drafts, rights metadata and platform-ready TikTok/X packages.
- Team: shared projects, approved workflows, app/function catalogue, tenant administration and audit receipts.
- Compute add-on: measured inference, coding, ASR and media jobs from permitted capacity.

### Monetisation model

| Revenue line | What the customer pays for | Supply / billing rule |
|---|---|---|
| SaaS workspace | seat/month, storage tier, collaboration, project memory | software subscription; price tested with real customers |
| BYOK orchestration | connectors, task routing, repo workflow and evaluator | customer uses own provider credentials under their provider terms; Krypton bills software |
| Hosted inference | measured input/output tokens or accepted jobs | only company-owned or written resale-permitted contracted capacity |
| Media processing | audio/video minutes, storage and render jobs | metered usage; separate source rights and asset receipts |
| Creator Studio | version management, editing workflow, export and collaboration | subscriptions/usage; no unlicensed music/voice resale |
| Developer/API marketplace | verified app/API usage | signed manifests, permission review, publisher agreement |
| Web3 research | read-only portfolio/protocol analytics and paper route reports | software subscription/API fee; not a promise of trading profits |

Suggested launch plans are **pricing hypotheses to test**, not published prices:
- Local: free/low-cost local-only functions; no bundled hosted compute.
- BYOK Builder: monthly workspace fee + customer's own provider spend.
- Creator: monthly studio fee + measured render/ASR usage.
- Team: per-seat or workspace subscription with admin/audit features.
- Compute: separate metered quote with hardware/model/region/capacity/rights and overage disclosed.

Do not sell “unlimited AI tokens”. Show model, runtime, capacity class, usage unit, queue/concurrency, supplier terms, measured latency and cost. Consumer-plan quotas, personal ChatGPT Go/Codex allowances, promotional credits and restricted research grants are not customer inventory.

## 2. Initial funding and compute supply

Keep cash, equity, grant support and in-kind compute in separate ledgers.

### AMD Developer Cloud
- AMD's official programme describes an initial **$100 complimentary credit** for qualified developers. It may expire 30 days after account activation unless the confirmation specifies otherwise.
- Apply for the credit and use it to qualify a small workload, benchmark model/runtime compatibility and create a reproducible report.
- AMD says additional complimentary credit hours are determined at its discretion based on workload and detailed use case. A request for $10,000 is a request, not a published award or entitlement.
- Do not resell the promotional credit or use it as customer-facing compute supply unless AMD provides explicit written resale/hosting permission.

Official references:
- https://developer.amd.com/resources/
- https://www.amd.com/en/developer/resources/cloud-access.html
- Additional-credit contact shown by AMD: devcloudrequests@amd.com

### EU research compute
- LUMI AI Factory Playground lists 5,000 MI250X GPU hours for eligible EU startups/SMEs for 1–3 months, free for civilian/innovation purposes.
- LUMI AI Factory Large Scale Access lists 50,000+ GPU hours, potentially up to millions, up to 12 months, after eligibility, technical and peer review.
- Those are restricted research/service allocations, not cash grants and not automatically resellable customer capacity. Match the funded workload, company eligibility and open-output/IP terms exactly.

Official references:
- https://lumi-ai-factory.eu/playground-access-to-lumi-ai-factory/
- https://lumi-ai-factory.eu/large-scale-access-to-lumi-ai-factory/

### Customer-paid capacity
Only add sellable compute after:
- hardware is actually registered and benchmarked;
- an owned-commercial or written resale-permitted supply contract exists;
- multi-tenant isolation, quotas, cancellation and STOP pass;
- exact metering and receipts exist;
- pricing covers supplier cost, energy, network, storage, failures, support, tax and target margin.

Until then, sell the workspace and BYOK orchestration, not a pretend GPU pool.

## 3. Flashloans are not startup capital

Aave's official docs say flash-loan principal plus fee must be returned before the same transaction ends, otherwise the transaction reverts; Aave documents a 0.05% fee at deployment and says governance may change it. Query the actual on-chain premium for the specific deployment before using it. Other protocols have different fee parameters and liquidity.

For a $10 notional at 0.05%, the fee is $0.005 before gas, DEX fees, slippage, priority fees, failed execution and MEV. For $100m notional, the same nominal 0.05% would be $50,000, but there is no guarantee of accessible liquidity or profitable route.

A flashloan opportunity exists only if:

`net = executable gross spread − DEX fees − lender premium − gas/priority − price impact/slippage − MEV/failed-run reserve`

Requirements:
- compare executable quotes for the same notional and timestamp; do not compare only oracle/spot prices;
- pin chain ID, token mint/contract, pool/program IDs, route, decimals and block/slot;
- model route depth and price impact on the full size;
- include current premium, all fees, gas and risk reserve;
- use historical/local-fork fixtures and paper/shadow outcomes first;
- mark stale/missing quotes as no-trade;
- independent security review and human approval for any future regulated execution workflow.

The initial monetisable product should be **Web3 Opportunity Intelligence** (data, analytics, risk reports, route simulation, app testing), not a promise that customers earn money through flashloans. Do not sell guaranteed yield or a guaranteed arbitrage bot.

Aave docs:
- https://aave.com/docs/aave-v3/guides/flash-loans
- https://aave.com/docs/aave-v3/smart-contracts/pool

## 4. Token decision and MiCA boundary

### Recommended sequencing
- MVP: no new token.
- Accept fiat payments via authorised PSP/bank and, if commercially needed, supported stablecoin settlement via an authorised provider.
- Use customer wallet self-custody; Krypton does not hold seed phrases, private keys or pooled customer funds.
- If a future token adds a genuinely useful function, first prove that the service exists, identify the token's actual rights and legal classification, then obtain a written EU/US/UAE/Swiss legal analysis before minting, pre-sale, exchange listing or marketing.

### Why not launch a ticker to fund the startup immediately?
A token does not create business value, compute capacity or cash by itself. A public sale may trigger white-paper, marketing, consumer, market-abuse, CASP, securities, AML and tax requirements. Do not imply that token holders own equity or receive profit share unless the instrument is legally structured for that and all required rules are met.

Under MiCA:
- Offers/admission for crypto-assets other than asset-referenced tokens (ARTs) and e-money tokens (EMTs) generally involve a crypto-asset white paper and notification under Article 8, unless a specific Article 4 exemption applies.
- Article 4 includes narrowly defined exemptions, including some offers below EUR 1m over 12 months and certain utility tokens for goods/services already in operation; these must be assessed against the exact offer and do not provide a blanket exemption for every presale or token.
- An EMT referencing an official currency requires its issuer to be authorised as a credit institution or electronic money institution and to comply with Article 48; do not create a “Krypton euro/dollar” payment token without the required issuer status.
- Custody, exchange, transfer, execution or other crypto-asset services for clients may require CASP authorisation depending on the actual service.

Official ESMA MiCA rulebook:
- https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-4-offers-public-crypto-assets-other
- https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-8-notification-crypto-asset-white
- https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-48-requirements-offer-public-or

### If a token is ever justified
- define utility and redemption rights; no vague “AI compute goes up” promise;
- no automatic infinite minting or revenue/profit guarantee;
- fixed, disclosed supply/issuance rules or transparent bounded emissions;
- upgrade authority in a documented multi-signature + time-lock governance process;
- public allocation, vesting, treasury and insider lockups;
- independent contract audit, security incident plan and user disclosures;
- separate customer compute balances from any transferable token;
- no token-funded lending or algorithmic stablecoin until separately assessed and authorised.

## 5. Chain and payment network selection

Do not choose solely by a low headline network fee. Evaluate supported customer wallets, stablecoin liquidity, developer stack, finality, account/contract model, audits, indexer/data availability, bridge exposure, provider support and regulatory partner coverage.

| Network | Documented cost/characteristic | Product implication |
|---|---|---|
| Solana | Official payment docs describe a 5,000-lamport base fee per signature, plus optional priority fee; creating a token account can add rent deposit | Candidate for low-value payment UX and Solana DeFi research; network fees still vary by priority/account setup |
| Sui | Gas depends on computation units and storage units, minus storage rebate; epoch reference price gives a predictable anchor | Candidate for app/payment experiments where object model and wallet/users fit |
| Ethereum | Mainnet gas is demand-sensitive; L2s have separate fee/security/trust assumptions | Relevant if customer demand, stablecoins and DeFi integrations require EVM compatibility; compare L2 rather than assuming L1 |

Sources:
- Solana fees: https://solana.com/developers/docs/core/fees
- Solana payments: https://solana.com/developers/docs/payments/how-payments-work
- Sui gas: https://docs.sui.io/develop/transaction-payment/gas-in-sui
- Ethereum gas: https://ethereum.org/en/developers/docs/gas/

For MVP, abstract payments behind a provider adapter and support **one** customer-requested network first. Do not deploy the same speculative token on Solana, Sui and Ethereum at launch; bridging and fragmented liquidity increase complexity and attack surface.

## 6. Web3 Payment App and customer fund separation

Ledger classes:
1. company operating treasury (company-owned bank funds);
2. investor capital (equity or debt, with separate cap table/loan docs);
3. restricted grant funds and in-kind research compute;
4. provider promotional credits (separate expiry/terms);
5. customer payment/settlement balances held by authorised providers;
6. customer self-custody wallets (keys remain with customer);
7. Krypton SaaS usage ledger (entitlement and metering; not a bank deposit).

Krypton must not pool customer wallets, use one customer's funds for another customer, auto-route money into lending, promise APY, or give agents unrestricted payment/signing rights. Payments use exact amount, payee, order, invoice, idempotency key and accessible human confirmation.

## 7. First launch offers and proof milestones

**Offer A — Voice-to-Code Workspace**
- selected voice capture → transcript → local memory → typed decision → task plan → repo tests → Draft PR;
- BYOK or local inference;
- first customer: one developer/team and one measurable workflow.

**Offer B — Creator Studio**
- recording/session capture, live DSP/autotune on local audio path, dry/wet tracks, song version timeline, alternate mixes, TikTok/X drafts;
- user-owned/licensed material only;
- measure reduced editing time and repeat exports.

**Offer C — Compute Marketplace**
- begin as transparent quote/reservation UI;
- enable sellable capacity only after supply rights, benchmarks, receipts and tenant isolation;
- no personal free-plan pooling.

**Offer D — Web3 Opportunity Lab**
- read-only pool/token data, exact identifiers, freshness, route simulation and premium calculator;
- paper-only and public-data-first;
- sell analytics/workflow software, not promised trading profit.

### Milestones before raising serious capital
1. working local demo and one end-to-end user journey;
2. 10–20 user interviews and at least 3 design partners (not claimed until obtained);
3. 1–3 paid pilots or verifiable letters of intent;
4. source provenance, security, privacy, rights and provider-term controls;
5. measured model/hardware benchmark receipts;
6. a credible unit-economics sheet showing cost per accepted coding/media task;
7. clear IP assignments, incorporation and cap table;
8. funding request by instrument and use of proceeds: VC equity, grant, cloud credit and equipment financing kept separate.

## 8. Go-to-market claims and rules

Permitted claims when evidenced:
- “Local-first voice-to-code workspace.”
- “Route approved tasks across supported models.”
- “Compare measured compute offers.”
- “Prepare Web3 route simulations with quoted fee/premium inputs.”
- “Version and export music/video drafts from rights-cleared sources.”

Avoid:
- “free unlimited compute”;
- “guaranteed flashloan profit”;
- “risk-free arbitrage”;
- “investment return / token appreciation guaranteed”;
- presenting grant hours or personal plan quotas as commercial supply;
- calling Krypton a bank, custodian, exchange or broker without authorisation.

## 9. Action queue

- **NEXT:** finish the UI calculator with explicit flashloan premium and break-even calculation, manual inputs only.
- **NEXT:** build provider-neutral quote schemas for Jupiter/AMM routes and oracle references; retain source, block/slot, timestamp and staleness.
- **NEXT:** prepare AMD $100 credit application and a separately worded request for additional compute allocation; no $10k award assumed.
- **NEXT:** submit/prepare eligible LUMI AI Factory applications for research workloads; no resale.
- **NEXT:** validate the BYOK Voice-to-Code workflow and first paid customer before a token.
- **BLOCKED:** token issuance/public sale until legal classification, white paper/exemption analysis, issuer and CASP role, tax and marketing review are complete.
- **BLOCKED:** any real flashloan, wallet signing, token treasury, banking or customer-money movement until an authorised partner/legal scope and authenticated approval controls exist.

This document is a technical/commercial planning note, not investment, legal, tax or banking advice. Figures, protocol fees, programme eligibility and network costs must be rechecked before a live offer or transaction.
