# Private-share collateral, no-dilution capital and JPY / EUR / USD treasury risk

**Date:** 2026-12-03  
**Owner:** Miniature Inference Capital Desk  
**Tracking:** https://github.com/BobIvans/miniature-infrence/issues/30  
**Mode:** research + scenario modelling only; no live lending or FX execution

## 1. The core ownership correction

A company's issued shares are ownership claims held by its shareholders. They are not an asset the company owns and can simply pledge to itself.

There are distinct structures:
1. **Shareholder-backed loan:** a founder/shareholder pledges personally owned shares; the shareholder is normally the borrower and owes the debt. The loan is not company cash by default.
2. **Holding-company loan:** a genuine holding company pledges shares in its subsidiary; borrower, corporate benefit, guarantees, transfer restrictions and jurisdiction need legal review.
3. **Operating-company loan:** the business borrows against its own eligible assets, receivables, cash flows, equipment or guarantees. It normally cannot treat its own issued equity value as an asset.
4. **Shareholder support / on-lending:** a founder may separately provide a loan to the company, but it creates a related-party debt, transfer-pricing, tax, corporate-authority and insolvency analysis.
5. **Equity funding:** new shares are issued to an investor; the company receives cash but ownership is diluted.

Do not state “the company borrows against its own $1bn private shares” as if this were ordinary bank collateral finance. The company valuation and the shareholder's collateral are separate data.

## 2. What €2.5m borrowing would require

A specialist lender commentary gives indicative share-backed LTV bands of 15–25% for early-stage/minority holdings and 25–40% for established private companies with stronger financials. These are not lender quotes, not universal market terms and may not be available in Latvia/EU/Japan for this issuer.

Required collateral value before additional haircuts:
| Illustrative lender LTV | Collateral value needed for €2.5m facility |
|---:|---:|
| 15% | €16.67m |
| 20% | €12.50m |
| 25% | €10.00m |
| 30% | €8.33m |
| 40% | €6.25m |
| No lender accepts shares | €0 facility |

This calculation applies to the **accepted value of the exact shares pledged**, not the whole-company headline valuation. A $1bn valuation cannot be applied to shares the borrower does not own, restricted minority shares, preferred/common securities with different waterfalls or shares already pledged.

Lenders can reject the shares completely. Require written lender underwriting of:
- borrower and beneficial owner;
- exact number, class and ownership of pledged shares;
- latest audited accounts, cash flow and cap table;
- preferred-share liquidation waterfall and fully diluted valuation;
- transfer/pledge consent, ROFR, liens, negative pledge and enforcement rights;
- exit/secondary market path, lock-up and forced-sale discount;
- independent valuation and stress haircuts;
- loan currency, margin, default, collateral maintenance, recourse and covenants.

A share-backed loan does not eliminate dilution risk in every sense: it avoids issuing new shares at inception, but default can result in loss of the pledged stake and voting control.

## 3. Practical non-dilution capital stack

Order by evidence and availability, not headline maximum:
1. LIAA Innovation Voucher: up to €10k intro at 100%; classic up to €25k at 85%; design up to €5k at 85%; HQE up to €25k at 45%. Eligible expenditure and remaining budget apply.
2. EIC Accelerator 2027 Grant-only: up to €2.5m for qualifying start-ups/SMEs and TRL 6–8; grant-only may be awarded once per beneficiary over Horizon Europe 2021–2027 and requires credible commercialisation capacity without EIC equity.
3. EuroHPC AI Factories: free compute time for eligible access calls, counted as in-kind rather than cash.
4. Customer-paid pilots, annual prepayments and strategic R&D contracts.
5. Vendor credits and cloud discounts: not cash or revenue.
6. Corporate ABL/receivables/equipment finance after real invoices and assets.
7. Bespoke share-backed borrowing only with a written term sheet and accepted pledged shares.
8. Minimum primary equity round only if the residual cash need cannot be met with grants, revenue or sensible debt.

ALTUM's innovation-product loan programme previously advertised EUR 300k–5m loans and capital rebate up to EUR 1.5m (up to 30% of principal) but the official page currently states applications have been suspended. Do not model this as open financing unless ALTUM reopens it and confirms eligibility.
ALTUM's current general Start-up Loan page advertises EUR 2k–150k and interest from 6.5%, with collateral/guarantee rules; this is far below the €2.5m target.

No current source establishes a guaranteed no-equity €2.5m credit line for this specific company. EIC grant-only is the more direct non-dilutive route if the project reaches the required TRL and passes selection.

## 4. Currency choice: lowest central-bank rate is not lowest business cost

As at 2026-12-03, latest published reference points:
- Bank of Japan: uncollateralised overnight call rate around 1.25%, effective after its September 2026 decision. Next policy meeting is 17–18 December 2026.
- ECB: deposit facility 2.50%, main refinancing 2.65%, marginal lending 2.90% effective 16 September 2026.
- Federal Reserve: target federal funds range 3.75%–4.00% after its 28 October 2026 decision.

These are monetary-policy reference rates, not commercial borrowing offers for a private start-up. Actual facility pricing adds credit spread, underwriting, fees, collateral haircut, FX basis, hedge expense, covenant costs and possibly deposit requirements.

All-in comparison:
All-in effective cost = base funding cost + lender spread + upfront/commitment fees + FX hedge cost + basis/collateral cost + taxes and operating cost.

Borrowing JPY and earning EUR/USD creates a currency mismatch unless revenue is also in JPY or the exposure is hedged. A forward/cross-currency hedge can consume much or all of the apparent rate advantage. An unhedged yen strengthening increases the EUR repayment value.

Illustration on €2.5m equivalent:
- 5% adverse JPY appreciation = approximately €125k higher EUR value of the principal before interest and fees.
- 10% adverse JPY appreciation = approximately €250k.
- Comparing ECB's 2.50% deposit rate with BOJ's 1.25% policy rate gives a 1.25 percentage-point headline reference gap, only €31,250 on €2.5m per year as an arithmetic illustration. It is not achievable carry income or a loan quote. A 5% FX move would be four years of that simple spread.

If the startup's paying customers are in EUR, EUR borrowing or EUR-linked financing often makes cash-flow matching easier even with a higher headline rate. JPY debt becomes more defensible if there is stable JPY revenue or a robust fully priced hedge. USD debt similarly requires USD revenue or hedging.

## 5. JPY short / carry-trade automation — paper risk engine only

A strategy that borrows yen and sells it for a higher-yielding currency is a short-JPY carry trade. It may earn positive carry under some conditions, but exchange-rate changes and policy repricing can overwhelm that income.

Current context:
- BOJ's published policy reference remains about 1.25% on 3 December.
- Its next meeting is 17–18 December 2026.
- Reuters reported on 30 November that Governor Ueda's remarks strengthened market expectations of a possible 1.5% increase at that meeting. This is a market expectation, not a BOJ decision.
- Therefore, selling yen just because it has the lowest nominal benchmark rate carries event risk and potential short-squeeze / carry-unwind risk.

AI research workflow:
1. ingest official BOJ, ECB, Fed policy decisions and official release calendar;
2. record spot/forward, swap points, funding rates, cross-currency basis, bid/ask and broker fees;
3. backtest long/short FX carry and fully hedged funding on historical data, including adverse gaps;
4. run stress tests for BOJ rate hikes, intervention headlines, 5–10% yen appreciation, volatility spikes, margin increases and funding withdrawal;
5. produce a daily paper report with carry after costs, drawdown, VaR/expected shortfall, liquidity and hedge ratio;
6. independent reviewer checks data freshness, survivorship, spread, swap conventions and look-ahead bias.

No live orders, leverage, CFDs, broker API, auto-conversion, stop or margin account are enabled by this specification. Use a corporate treasury hedge only to manage actual business cash flow, not to speculate with borrowed funds.

For EU retail CFDs, the established intervention framework limits leverage to 30:1 for major currency pairs, requires margin close-out and negative-balance protection and imposes risk warnings; national measures and the product's exact classification must be checked before any offering or account. ESMA's 2026 warning also notes that many crypto perpetual derivatives may fall within existing CFD measures. A corporate treasury or professional-client arrangement is not the same as a retail CFD product and needs separate legal analysis.

## 6. Capital Desk and agent responsibilities

Reuse Miniature's existing task DAG, budget gate, worker lifecycle, evidence ledger and evaluator.

Roles:
- Grant Scout: find current, official, no-equity programmes, expiry and eligible costs.
- Eligibility Analyst: verify applicant, ownership, country, TRL, de minimis/state-aid position and co-funding.
- Lender Evidence Agent: build a private-share/corporate-collateral data room and request-for-information draft; no application submission.
- LTV and Covenant Modeler: calculate accepted collateral scenarios, haircut, recourse, DSCR and default stress.
- FX Treasury Analyst: collect official policy rates and spot/forward/hedge costs; produce paper-only currency mismatch analysis.
- Independent Reviewer: challenge rates, legal form, valuation, assumptions and data age.
- Human CFO/owner: approve all external submissions, borrowings, pledges, treasury trades and commitments.

Store each evidence item with source URL, publisher, timestamp, currency, instrument, jurisdiction, status and expiry. No benchmark or policy rate is valid after its freshness window without refresh.

## 7. Safety invariants

- No merge, account opening, loan application, lender communication, share pledge, card issue or transaction without separate approval.
- No live FX API/broker integration, short position, leverage, auto-hedge, treasury conversion or trade.
- No private keys, bank credentials, card numbers or investor data in LLM context.
- A $1bn valuation aspiration is not a collateral value, cash, ARR or credit approval.
- Shareholder debt is not company cash until separately and lawfully advanced to the company.
- A loan with a capital rebate remains debt until the programme conditions are met and the rebate is confirmed.
- Grants, compute credits, AUM, collateral and revenue are distinct ledgers.
- Unknown or expired rates/terms remain UNKNOWN, not 0%.

## 8. Sources checked 2026-12-03

- LIAA Innovation Voucher updated 5 October 2026: https://www.liaa.gov.lv/en/article/funding-innovation-vouchers-has-been-increased-and-support-options-have-been-expanded
- LIAA live programme entry: https://liaa.business.gov.lv/en/atbalsta-iespejas/inovaciju-vauceru-atbalsts
- EIC Accelerator 2027 work programme PDF: https://eic.ec.europa.eu/document/download/ed9ab103-1ffb-4d5f-a6ad-168ac3b36900_en?filename=EIC-2027-Work-Programme.pdf
- EIC grant-only FAQ: https://eic.ec.europa.eu/eic-frequently-asked-questions/faqs-eic-accelerator_en
- ALTUM innovation-product loan (currently suspended): https://www.altum.lv/en/services/enterprises/for-the-development-of-innovative-products/
- ALTUM Start-up Loan: https://www.altum.lv/en/services/enterprises/start-up-loan/
- Enness Global specialist private-share lending overview (indicative only): https://www.ennessglobal.com/us/insights/blog/can-you-borrow-against-private-company-shares-how-share-backed-lending-works
- Bank of Japan home / current policy reference and next meeting: https://www.boj.or.jp/en/
- Reuters 30 November 2026 on BOJ December hike expectations: https://www.reuters.com/markets/us/boj-will-make-appropriate-rate-decision-including-next-meeting-ueda-says-2026-11-30/
- ECB key policy rates: https://www.ecb.europa.eu/stats/policy_and_exchange_rates/key_ecb_interest_rates/html/index.et.html
- Federal Reserve 28 October 2026 statement: https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm
- ESMA 2026 CFDs / perpetual-futures reminder: https://www.esma.europa.eu/press-news/esma-news/esma-reminds-firms-their-obligations-under-cfd-product-intervention-measures

No borrowing, share pledge, grant claim, FX order or treasury transfer has been initiated.
