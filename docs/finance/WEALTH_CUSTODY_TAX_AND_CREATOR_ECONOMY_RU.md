# Wealth Custody, Tax Residency & Creator Economy — Operating Guide

**Date checked:** 2026-12-21  
**Status:** RESEARCH / DESIGN ONLY — not personal financial or tax advice.  
**Purpose:** safe custody architecture for Krypton and a compliant creator-economy pilot.

## 1. Correct the Dubai 1% premise

No general annual 1% individual net-wealth tax in Dubai/UAE was identified in the current sources checked.

- UAE sources say individuals are not subject to UAE Corporate Tax on dividends, capital gains and other income from owning shares or securities in their personal capacity.
- A current tax reference reports no personal net-wealth tax in the UAE.
- This does not mean every business, property, employment, fee, VAT or corporate-income item is tax-free.
- Dubai municipal/property charges are not the same as an annual tax on an individual's worldwide net wealth.

Official / professional source links:
- https://tax.gov.ae/en/faq.aspx?keyword=Will+an+individual+be+subject+to+UAE+CT+on+investment+returns%3F
- https://u.ae/en/information-and-services/finance-and-investment/taxation/other-taxes
- https://taxsummaries.pwc.com/united-arab-emirates/individual/other-taxes

## 2. Residence is separate from custody location

A UAE bank account, a company registration, a property purchase, a crypto wallet address or a UAE residence visa does not automatically make a person non-resident in Latvia.

Latvian VID guidance says a person may be treated as a Latvian tax resident where their permanent place of residence is Latvia or they spend at least 183 days in any relevant 12-month period. The wider facts and personal/economic ties matter; departure for work by itself does not necessarily end Latvian residence.

The UAE Federal Tax Authority lists domestic natural-person tax-residence routes including:
- physical presence for 183 days or more in the relevant 12-month period;
- 90–182 days with the qualifying residence permit/national status plus UAE home or employment/business condition;
- usual or primary residence and centre of financial and personal interests in the UAE.

Important treaty nuance: the in-force Latvia–UAE treaty text defines an individual UAE resident for that treaty as an individual who is a UAE national and has the specified presence/home/ties. That wording is different from the UAE's domestic tax-residence certificate routes. A Latvian national should not assume that a UAE residence permit or domestic tax-residency certificate alone automatically qualifies them for treaty benefits. Obtain written advice on the exact current treaty text, any applicable protocol/MLI changes and the person's circumstances before relying on treaty relief.

References:
- https://www.vid.gov.lv/en/node/828
- https://www.tax.gov.ae/en/services/issuance.of.tax.certificates.aspx
- https://likumi.lv/ta/lv/en/starptautiskie-ligumi/id/19

## 3. Latvia-specific items to model before moving assets

- VID currently states 25.5% personal income tax on capital gains, including qualifying gains from disposing of crypto-assets; the calculation is based on disposal proceeds less acquisition value and allowable acquisition-related investments under the applicable rules.
- Classification depends on facts: investing, frequent trading, business activity, staking, rewards, lending and other crypto operations may not all receive identical treatment.
- DAC8/CARF reporting collection applies from 1 January 2026. VID says 2026 is the first reporting period and providers' first reports are due by 30 June 2027. Do not assume self-custody or a foreign platform makes taxable activity invisible.
- Keep transaction-level evidence: acquisition cost, timestamps, wallet/account, transaction hash, fees, swaps, transfers between own wallets, fiat conversion and the source of funds.
- The Latvia–UAE treaty includes an elimination-of-double-taxation mechanism, but treaty eligibility and the credit available depend on the exact tax, person and facts. It is not a flat 1% wealth-tax route.

References:
- https://www.vid.gov.lv/lv/ienakuma-nodoklis-no-kapitala-pieauguma
- https://www.vid.gov.lv/lv/starptautiskie-ligumi-un-administrativa-sadarbiba
- https://taxation-customs.ec.europa.eu/taxation/tax-transparency-cooperation/administrative-co-operation-and-mutual-assistance/directive-administrative-cooperation-dac/dac8_en

## 4. Wealth custody: separate the risks

No country, bank, custodian, hardware wallet or blockchain is a complete guarantee. Use different protection mechanisms for different assets.

### A. Bank liquidity

- Keep operational cash and near-term living/business reserves in regulated deposit-taking banks.
- Under the Latvian deposit guarantee scheme, eligible deposits are protected up to EUR 100,000 per depositor per bank/credit union, aggregated across accounts at that institution.
- For larger cash balances, evaluate more than one regulated institution and jurisdiction; check each institution's actual home-state scheme and whether the specific account/product is eligible.
- Deposit protection is not the same as protection for securities, e-money, crypto, brokerage cash sweep products or money held by an unlicensed intermediary.

Reference: https://www.bank.lv/en/operational-areas/customer-protection/operation-of-guarantee-funds

### B. Securities / investment custody

- Use authorised brokers/custodians; verify the legal entity, regulator register, client-asset segregation, omnibus custody structure, sub-custodians and insolvency treatment.
- Understand that segregation/custody rules do not cover market losses or every shortfall scenario.
- Do not use an obscure offshore platform because it offers a high yield or claims to be insured.
- Keep statements and reconcile positions independently.

### C. Crypto / Phantom

- Keep the existing Phantom account for connected dApps and controlled operational use; do not make a browser/mobile hot wallet the only repository for all long-term wealth.
- Consider a separate hardware-backed cold wallet for long-term holdings, with an offline recovery process and independent verification of the device and firmware.
- Use distinct wallets for (1) cold holdings, (2) routine dApp activity, (3) creator/business receipts and (4) experimental DeFi.
- Never type the seed phrase into ChatGPT, an agent prompt, browser extension, website, issue, cloud drive or ordinary PC note.
- Never send a seed phrase to support, a developer or an AI agent.
- Test recovery using a small-value test setup before moving material balances.
- For organisational/treasury funds, evaluate multisig with independently held signers and a clear lost-device/recovery procedure.
- Keep DeFi exposure separate from long-term holdings; do not place essential reserves in bridges, lending markets, LPs or flashloan strategies.
- Before signing, decode every instruction and verify network, program ID, mint, amount, destination, approvals, fees and simulation. The user approves inside the wallet.
- Do not allow the agent to change a recipient, amount or program after approval.

Phantom KMS is a distinct policy-controlled agent-wallet architecture documented by Phantom. Treat it as a candidate for a separate, limited agent wallet — not as proof that the user's current personal Phantom wallet is already protected by that KMS arrangement.

References:
- https://docs.phantom.com/solana/integrating-phantom
- https://docs.phantom.com/phantom-mcp-server/how-kms-works
- https://help.phantom.com/articles/security-tips-for-phantom-users-13515761228051

## 5. Jurisdiction comparison — use for questions, not a ranking

| Place | Useful fact | Important limitation |
|---|---|---|
| UAE | No general personal net-wealth tax identified; no UAE Corporate Tax on personal-capacity share/securities returns per FTA FAQ | Tax residency, treaty eligibility, business income, licensing, banking access and Latvian exit must be analysed |
| Latvia / EU | Deposit guarantee up to EUR 100,000 per eligible depositor per bank; clear EU regulatory framework | Latvian tax residence can continue despite offshore accounts or assets |
| Singapore | IRAS says capital gains from personal investments in shares/financial instruments are generally not taxable | Trading/business classification and genuine residence still matter |
| Switzerland | FINMA describes deposit protection up to CHF 100,000 at authorised banks; securities custody assets are legally segregated from the bankruptcy estate | Cantons/communes levy annual individual wealth tax; not a 0%-wealth-tax solution |

Do not choose a residence based only on the headline tax rate. Compare political/legal stability, banking access, deposit and custody protections, CRS/CARF reporting, tax residency, estate/succession rules, source-of-funds checks, currency risk and actual cost of living.

References:
- https://www.finma.ch/en/supervision/banks-and-securities-firms/depositor-protection/
- https://www.estv.admin.ch/dam/en/sd-web/i8eiHb5Gk0xl/ch-steuersystem-en.pd
- https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/what-is-taxable-what-is-not/gains-from-sale-of-property-shares-and-financial-instruments

## 6. Krypton wealth-safety architecture

1. **Identity and residency records:** store encrypted tax-residency evidence, account owner/legal entity, KYC status, and source-of-funds documents under strict access control.
2. **Asset inventory:** bank deposits, listed securities, private interests, real estate, crypto tokens, NFTs, business IP and receivables, each with a legal owner and valuation method.
3. **Wallet inventory:** public addresses only, network, wallet purpose, custodian/signers, multisig threshold, risk tier and backup status. Never store private keys in the memory graph.
4. **Transaction ledger:** append-only records from bank/custody statements and blockchain transaction hashes; provenance and acquisition basis must be auditable.
5. **Tax lot and reporting engine:** cost-basis calculation, disposal classification, foreign tax/withholding receipts, DAC8/CARF exports and accountant review.
6. **Risk policy:** concentration limits, counterparty limits, hot-wallet cap, bridge/DeFi exposure cap, sanctions/AML screening and emergency freeze procedures.
7. **Recovery:** two independent encrypted backups, documented recovery ceremony, tested restore, designated trusted successors only where lawfully configured.
8. **Human approvals:** no agent can move money, open accounts, alter KYC, change beneficiaries, withdraw, pledge, bridge or invest without a per-action approval.

## 7. Russian-language music social enterprise — Money 2.0 creator economy

Interpret "Money 2.0 / reset" as a product narrative about fairer creator ownership and transparent revenue — not as a factual claim that the US dollar or monetary system is being reset.

**Pilot concept:** a creator cooperative / social enterprise for Russian-language independent music and video creators.

### Initial product

- Creator onboarding and rights registration.
- Split sheets and rights metadata for composition, master recording, stems, performer, producer, video and name/likeness.
- Licensed distribution and sync-ready audio/video catalogue.
- Brand campaign marketplace with clear budgets, approvals and performance reports.
- Membership/fan subscriptions, ticketing, merch and direct supporter funding.
- Transparent revenue shares and creator payout ledger.
- Optional stablecoin settlement only where the provider, recipients, jurisdiction and transaction are lawful and supported.

### Artist collaboration rule

Names such as OG Buda, Babu Cute and Egor Kreed are potential market references or outreach prospects only. No affiliation, endorsement, rights, stems, image, voice, samples or participation is implied. Any campaign or remix requires a written agreement from the correct rights holders and the artist/management where appropriate.

### Revenue model

- SaaS/campaign management fee.
- Creator/label distribution service fee.
- Paid brand campaign production and reporting.
- Fan membership / subscription platform fee.
- Rights-cleared sync and licensing administration.
- Transparent producer/artist/label revenue splits.

### Tokenisation boundary

- Start with ordinary contracts, invoices and payment-split ledgers.
- Hash/Merkle receipts can verify contract/version and payout evidence without putting contracts or personal data on-chain.
- Do not sell fractional royalty tokens, future revenue claims or "artist investment coins" before specialist securities, consumer, tax, AML and licensing review.
- A smart contract cannot make an invalid copyright licence valid or bypass bank/payment sanctions.

### Russian / EU compliance boundary

As of 17 December 2026 the EU's 22nd sanctions package added further restrictions targeting Russian financial institutions and crypto/payment platforms, including operators in third countries. Every artist, label, beneficial owner, bank, exchange, custodian, platform and payment route must be screened before contracting or paying. Do not route payments through a third-country intermediary, stablecoin or wallet to evade an EU restriction. A Russian-language artist is not automatically sanctioned; screen the actual people/entities and transaction.

References:
- https://finance.ec.europa.eu/news/eu-adopts-22nd-package-sanctions-against-russia-2026-12-17_en
- https://www.bank.lv/en/operational-areas/supervision/aml-cft/frequently-asked-questions-about-the-european-union-sanctions-imposed-on-russia-and-belarus
- https://nfmi.ru/en

## 8. X / creator ads operating guide

First sell campaign outcomes, not "impressions":
1. Define one measurable campaign objective: qualified clicks, track saves, video completion, email sign-ups, ticket conversions or merch orders.
2. Establish rights and brand-safety approval before creative production.
3. Produce 3–5 distinct creative hypotheses, each with a clear hook and one audience.
4. Run organic tests first where appropriate; use paid X Ads only with approved access, correct disclosures and policy compliance.
5. Track link-level and first-party consented conversions; report attribution limits.
6. Pay creators only on a documented deliverable/metric contract; detect duplicated views, bots and invalid traffic.
7. Publish a simple payout receipt and settle only after human-approved reconciliation.

**Content pillars for an artist/social-enterprise account:**
- New music and behind-the-scenes.
- Creator ownership and transparent payouts.
- Short-form remix/visual experiments using rights-cleared content.
- Artist stories and measurable community impact.
- Product build-in-public: demos, lessons, verified metrics and open calls.

The X Ads API requires application/access approval. Do not scrape X user data or treat platform-level ad inventory as available to an unapproved app.

Reference: https://docs.x.com/x-ads-api/getting-started/step-by-step-guide

## 9. Next 30-day actions — manual approval gates

| Order | Action | Output | Gate |
|---|---|---|---|
| 1 | Get a Latvia/UAE cross-border tax opinion before moving residence or realising large gains | Written residence/treaty memo | No transfer/restructuring based on headline rates |
| 2 | Build an asset and wallet inventory without private keys | Encrypted asset map + cost-basis records | User reviews ownership and completeness |
| 3 | Audit existing Phantom account hygiene | Wallet separation and recovery checklist | User performs and verifies any wallet action |
| 4 | Draft Memory Vault storage and recovery design | Encryption/key hierarchy + restore test plan | No broad PC ingestion without explicit folder approval |
| 5 | Run a rights-first creator pilot with 3–5 independent artists | Signed rights/profit-share templates + campaign brief | No public artist names or content before permission |
| 6 | Produce one X/short-video campaign experiment | 3–5 creatives + measurement sheet | Human approval before publishing/paid ads |
| 7 | Reconcile DeFi capability and evidence in Studious Pancake | Evidence gap report for one exact lender/strategy | Remain paper/shadow; no live trade |

No automated wallet, banking, tax filing, artist payment or public ad action is authorised by this guide.
