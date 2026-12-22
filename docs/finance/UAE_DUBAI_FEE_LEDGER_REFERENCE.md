# UAE / Dubai Fee Ledger — Reference and Accounting Boundary

**Status:** implementation prototype, not a tax opinion or financial licence.  
**Evidence checked:** 22 December 2026.  
**Owner:** Miniature Inference control plane.

## 1. Never call the 1% platform charge a tax

The first product hypothesis is:
- AI coding/task service: 1.00% platform fee on the task subtotal.
- Optional fixed alternative: USD 1.00 per task.
- Percentage and fixed fees are mutually exclusive by default. They can be combined only when a fee schedule explicitly selects combined mode and the customer sees it before approval.

Examples before any applicable indirect tax:
- USD 10 task × 1% = USD 0.10 platform fee.
- USD 100 task × 1% = USD 1.00 platform fee.
- USD 100 task with fixed mode = USD 1.00 platform fee.

These are product prices, not UAE government taxes. Provider/API/compute pass-through cost is reported separately from platform revenue.

## 2. UAE tax references

The UAE Federal Tax Authority and Ministry of Finance references describe:
- Ordinary corporate tax: 0% on taxable income up to AED 375,000 and 9% on taxable income above AED 375,000.
- Qualifying Free Zone Person: 0% on qualifying income and 9% on non-qualifying taxable income, subject to all conditions. A free-zone incorporation by itself does not establish entitlement.
- General VAT: 5%, unless a specific zero-rate or exemption applies.
- Financial-services VAT guidance distinguishes interest on lending (generally exempt) from explicit fee/commission based financial services (generally 5% VAT).

Corporate tax is calculated on taxable income under the entity's regime; it is not a 1% per-transaction levy. The fee engine must not auto-apply a corporate tax rate to individual task receipts.

Actual VAT treatment for AI SaaS, task marketplace, payment facilitation and financing platform fees depends on the legal supply, entity, customer, place of supply, registration and current rules. Default applicability is UNKNOWN until reviewed for the actual operating entity. The module therefore requires explicit VAT status and does not infer a rate from the customer's selected market alone.

## 3. Lending and borrowing

The calculator is PAPER_ONLY and does not make an offer, match a lender and borrower, underwrite credit, accept deposits/client money, disburse principal, custody assets or settle payment.

Show separate fields for:
- principal;
- APR / interest and duration assumption;
- lender fee;
- platform fee (1% OR USD 1 fixed, selected explicitly);
- PSP/payment fee;
- VAT status and amount;
- repayment total and any unknowns.

Do not label a 1% or USD 1 platform charge as interest or tax. Do not select or recommend an APR. The calculator currently uses transparent ACT/365 simple-interest arithmetic only; it is not a regulated loan pricing model.

UAE Federal Decree-Law No. 6 of 2025, Article 60 prohibits carrying on or promoting licensed financial activities without the required authorisation. The CBUAE Loan-Based Crowdfunding Activities Regulation covers loan crowdfunding platforms; DFSA authorisation is separately required for financial services in/from DIFC. The exact route depends on the entity, structure, activity and geography. Keep live lending disabled until UAE counsel/regulator and a licensed partner confirm the required perimeter.

## 4. Accounting and audit requirements

Every fee quote/receipt should retain:
- fee schedule ID/version and effective timestamp;
- task/tenant/currency and subtotal;
- platform fee mode, rate, fixed amount and calculated fee;
- provider cost/pass-through amount and cost evidence status;
- VAT treatment: UNKNOWN / EXEMPT / ZERO_RATED / TAXABLE, source, applicable base and rate;
- refund/reversal/dispute state;
- customer-visible quote and explicit approval reference.

Never overwrite a past fee schedule. A new schedule receives a new version and only applies prospectively. Show gross platform fee separately from provider cost and gross margin. Tax filings and accounting treatment remain outside this prototype.

## 5. Official source references

- FTA, UAE corporate tax rates: https://tax.gov.ae/en/faq.aspx?keyword=What+are+the+UAE+CT+rates
- UAE Government, corporate tax overview (updated 30 March 2026): https://u.ae/en/information-and-services/finance-and-investment/taxation/corporate-tax
- UAE Government, VAT Treatment on Selected Industries: https://u.ae/-/media/Information-and-services/Finance-and-Investment/VAt-guidelines/VAT-sectors-En.pdf
- CBUAE, Federal Decree-Law No. 6 of 2025, Article 60: https://rulebook.centralbank.ae/en/rulebook/federal-decree-law-no-6-2025-regarding-central-bank-regulation-financial-institutions-and
- CBUAE, Loan-Based Crowdfunding Activities Regulation: https://rulebook.centralbank.ae/en/rulebook/loan-based-crowdfunding-activities-regulation
- DFSA, authorisation overview for financial services in/from DIFC: https://www.dfsa.ae/what-we-do/authorisation-services/overview

This document preserves official reference summaries for product design. It does not determine the actual company's tax registration, free-zone status, VAT treatment, licensing perimeter or cross-border obligations.
