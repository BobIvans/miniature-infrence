# Krypton / Laya — master registry идей, функций, PR и Japan-first expansion

**Дата среза:** 2026-12-03  
**Статус:** CONSOLIDATED_PLAN / NOT_LIVE  
**GitHub issue:** https://github.com/BobIvans/miniature-infrence/issues/27  
**Notion project hub:** https://app.notion.com/p/42a3af2b7800812eb059e7fea3d503b6

## 0. Что объединяет этот документ

Этот реестр сводит доступные проектные идеи из текущего контекста разговоров, доступной памяти проекта, Notion-страницы и открытых PR/issues двух репозиториев. Он не утверждает, что просмотрен каждый старый разговор аккаунта или каждая ветка GitHub целиком. Источники и статусы ниже привязаны к проверенным PR/issues на дату среза; новые идеи помечены PROPOSED.

**Единый продуктовый тезис:** Krypton — desktop-first AI infrastructure & capital operations platform. Laya — персональный voice/visual interface. Miniature Inference — agent execution/inference control plane. Studious Pancake — repository intelligence, Web3/DEX/flashloan research and capital evidence. Japan — первый выбранный коммерческий рынок для проверки партнёров/клиентов и финансовых интеграций; это не автоматическое решение перенести туда parent company.

Не смешивать:
- company valuation (сколько может стоить компания);
- equity funding (деньги от продажи доли);
- debt (деньги, которые надо вернуть);
- AUM (средства под управлением клиентов/инвесторов);
- pledged collateral value (принятая кредитором стоимость конкретного залога);
- compute credits/grants (ограниченная поддержка, обычно не свободный cash);
- flashloan liquidity (временная ресурсная возможность on-chain, не корпоративный капитал).

"$1B" в этом плане — амбиция по оценке/масштабу компании, а не утверждение текущей оценки, кредитной оферты, AUM или доступного займа. Если целевой миллиард означает AUM или капитал привлечённого фонда, это отдельная финансовая цель и отдельный лицензируемый контур.

## 1. Каноническое разделение владельцев

| Продуктовая зона | Единственный владелец | Что переиспользовать |
|---|---|---|
| Goal → Task DAG, worker leases, admission, evaluator, budget, task event ledger | Miniature Inference | Existing control plane PR #10 and Task 001/002 |
| Coding agents/Hermes worker/worktrees | Miniature Inference | PR #17/#18; no second worker lifecycle without ADR |
| GPU inference/profile/benchmark/token usage | Miniature Inference | PR #19; exact one-MI300X evidence |
| Voice/desktop UI/media/session capture | Miniature Inference | PR #13/#14/#21 and issues #23/#24 |
| Memory retrieval and automation proposals | Miniature Inference | Issue #25; existing DAG/evaluator/usage ledger |
| AI provider billing, cards and spend budget | Miniature Inference | Issue #22; no second financial usage ledger |
| Repo snapshot/AST/polyglot graph/SCC/context capsules | Studious Pancake | PR #684/#700/#719/#720–#723 |
| DEX/token/pool/lender/builders/flashloan data and evidence | Studious Pancake | OCA / #683 / readiness and strategy owners |
| USDC payment verification and x402 evidence | Studious Pancake | Issue #725 |
| Corporate capital, grants, lender and collateral evidence | Studious Pancake | PR #724 and issues #726/#727 |
| Cross-repo coordinator view | Miniature UI references Studious artifacts | No duplicate graph, scheduler or financial ledger |

No second scheduler, evaluator, RepoIntel graph, quote engine, paper-trading execution authority or usage/cost ledger.

## 2. Product capability registry

Status vocabulary: **OPEN_PR** = code/docs on open PR branch; **ISSUE** = implementation task created; **DOC_ONLY** = architecture/acceptance design; **RESEARCH** = candidate not adopted; **BLOCKED** = evidence/authority missing; **PROPOSED** = new concept.

| Capability | Product behavior | Source/status |
|---|---|---|
| Universal Agent Shell | Intake request, inspect repos, plan DAG, owners/scopes, leases, worktrees, ChangeIntent, evaluator, halt | Miniature #10 OPEN_PR; Task 001 P0 |
| Single-GPU inference factory | One physical MI300X, OpenAI-compatible endpoint, exact model/ROCm/engine pins, bounded decode admission | #19 OPEN_PR; Task 002 P0 |
| Token/goodput accounting | Separate input/cached/prefill/output/code/reasoning/tool calls, accepted task/hour, cost/task | #19 + benchmark docs; measured result still required |
| 30M output tokens/hour | Earlier stretch target = 8,333 output tokens/sec across configured hardware | UNQUALIFIED target; do not report as measured |
| 500M committed output tokens/hour | Current README research north star = 138,889 committed output tokens/sec | UNQUALIFIED and not Definition of Done |
| Laya Russian voice agent | Voice/text intent → editable transcript → TaskSpec → repo/task execution | #13/#14/#21 OPEN_PR; runtime activation not implied |
| Visual Agent Control Room | Select one agent/session, show screenshots/UIA state, click preview, voice-targeted actions | #24 ISSUE |
| UI-TARS Desktop visual worker | Evaluate archived upstream in isolated adapter/fork; no arbitrary shell or unscoped control | #26 ISSUE; archived upstream means self-maintenance burden |
| PC automation | Allowlisted UIA/Playwright/window actions, detached worktrees, preview/diff, halt | #13/#24; DOC_ONLY/ISSUE |
| Repo memory/context | SHA-bound snapshot, parser/symbol graph, task-specific context capsules, staleness | Studious #684/#700/#703/#719/#723 and Miniature #16 OPEN_PR |
| Conversation/memory retrieval | Import selected exports/chats/notes/PRs/recordings, cite exact line/time/hash, conflict/staleness control | #25 ISSUE |
| Automation discovery | Extract recurring workflow proposals, deduplicate against issue/work-package registry, rank P0–P3 | #25 ISSUE |
| Video generation | Google Veo paid API or self-host ComfyUI + Wan/LTX after license/runtime test | #21 docs; #23 ISSUE |
| Production & Licensing Marketplace | Generate original apps, workflows and media; verify quality/provenance/cost; rent or licence ready-to-use independent alternatives | #21 DOC_ONLY; dedicated marketplace spec; reuses #22/#23/#24/#25/#28/#31/#32/#34 |
| Video/audio capture | OBS WebSocket + Playwright recording + FFmpeg montage, separate session artifacts | #23 ISSUE |
| Live translation | Russian speech → transcript → English translation/captions/voice output; preserve source | #23/#24 scope, not runtime-ready |
| Open-source media stack | whisper.cpp/faster-whisper, FFmpeg, MakeMyClip Editor; compare before integrating | Research candidates; not vendored |
| Open-source agent stack | UI-TARS, Browser Use, Activepieces, OpenHands, Qdrant/Letta assessed against canonical owners | Research/Issue #26 and #27; no duplicate orchestrator |
| AI provider billing | Provider registry, price snapshots, free credits, hard caps, invoice reconciliation | #22 ISSUE |
| Digital spend cards | Issuer-approved virtual cards, merchant/MCC caps, per-agent sublimits, tokenized references, receipts | #21 docs/#22 ISSUE |
| Web3 payments | Non-custodial connect, Solana Pay, native USDC verifier, x402 unsigned intent | Studious #725 ISSUE |
| New chain map | Solana P0; Base/Arc payment experiments; Sui secondary; Stellar payouts/RWA; Monad watch; Tempo/Plasma observe | Studious #724 OPEN_PR |
| Flashloan research | Universal Arbitrage Graph, nonlinear profit solver, event-driven market state, snapshot shadow-only routes | Studious #666/#717/#718 OPEN_PR/research; execution remains sender-free |
| Lender qualification | Project 0/MarginFi, Jupiter Lend, Kamino treated as separate capital legs; exact reserve/builder/state evidence | Studious #669/#677/#678/#718 and #724 |
| Industrial/rare-gas AI | Krypton industrial-agent workstream, external evidence gates | Miniature #15 OPEN_PR |
| Capital/valuation/fund dashboard | Cash runway, cap table, grants, loans, collateral, valuation sensitivities, lender/investor data room | Studious #724 OPEN_PR; #726/#727 issues |
| Managed PE fund app | Read-only analytics/admin first; actual discretionary management and fund solicitation only by authorized regulated entity | PROPOSED; Japan/EU legal perimeter required |
| Japan-first expansion | Japanese customer/partner/investor research and local fintech/product pilot before subsidiaries | New capital plan in Studious #727 |

## 3. Japan-first commercial strategy — without forced relocation

The most defensible interpretation of "Japan first" is:
1. Japan-first customer/partner and financing discovery.
2. Japan-based pilots and distribution after evidence of demand.
3. Japanese entity only when local payroll, customer contracts, regulated activity, grants or partner requirements make it economically necessary.
4. Keep current Latvia/EU HQ hypothesis until actual founders, IP, management, payroll, tax substance and customer facts determine the correct parent jurisdiction.

JETRO describes Japanese subsidiaries as KK (Kabushiki-Kaisha) or GK (Godo-Kaisha), as separate legal persons. JETRO's published setup guide says statutory capital can be as low as JPY 1, but also gives practical setup costs that can be materially higher; a 1-yen minimum is not a realistic business operating budget. Japan company setup requires a concrete plan for representative, premises, tax, employment, banking, immigration and sector licences.

Potential Japan-first product wedges:
- private inference / coding-agent deployment for Japanese SMEs and industrial customers;
- voice/video workflow automation for customer support, engineering and training;
- compliant spend management and virtual vendor cards for agent workloads;
- developer/API billing with approved fiat/stablecoin partners;
- industrial data/AI integrations and research partnerships;
- Web3 read-only market intelligence, not unlicensed exchange/custody/fund activity.

Do not form Japan, US, UK, Canada, Australia and Russia entities simultaneously for branding. A group is built around real operating substance, contracts, employees, taxes, bank accounts and transfer pricing. Russia remains a separately screened lane; no routing via third-country structures to bypass sanctions.

## 4. Japan capital and asset-backed finance — separate asset classes

### 4.1 Public listed shares / funds / deposits

Japanese bank products show that some marketable assets are financeable, but only within stated issuer/custody/eligibility conditions:
- Rakuten Bank's securities-collateral loan (checked 2026-12): published variable rates 2.625%–4.625%, eligible collateral value up to 60%, and loan limit up to JPY 100m within the accepted collateral; above that requires additional bank examination. The published eligible set is domestic listed shares, ETFs and REITs traded on TSE/Nagoya, subject to exclusions. This is not a blanket offer for foreign public shares, private company shares or a company borrower.
- SMBC Trust Bank PRESTIA Securities-Backed Loan shows up to JPY 500m for eligible PRESTIA Gold Premium customers. Its page lists eligible deposits, investment trusts, domestic listed shares, ETFs and J-REITs with different indicative advance rates; variable monthly rate and product status must be rechecked. This is not a quote or guarantee for a new startup.

Any personal facility secured by founder-owned securities remains the founder's personal debt and cash, not automatically company capital. The pledge, custodian, eligible asset, haircut, margin call and use-of-proceeds terms matter.

### 4.2 Private/unlisted equity

Unlisted shares are materially harder collateral because valuation, liquidity, shareholder restrictions, preferences and foreclosure are difficult. A standard Lombard product may exclude unlisted shares entirely. Specialist pre-IPO/private-credit structures are bespoke and rare; do not assume any universal LTV or count a target $1B valuation as accepted collateral.

Record separately:
- issuer and class of shares;
- exact legal owner and fully diluted percentage;
- preferred/common waterfall and prior liens;
- shareholder agreement, ROFR, pledge and enforcement permissions;
- independent valuation and actual secondary liquidity;
- lender advance rate, margin-call, maturity and enforcement terms.

Founder loan against founder shares ≠ parent holding-company loan ≠ operating company loan. Personal borrowing must not enter corporate cash runway or corporate revenue.

### 4.3 Gold and precious metals

Physical bullion/jewellery is a separate custody-backed collateral class. A Japan specialist RB Art Asset page advertises lending secured by bullion/precious metals, art and other valuables and identifies Japanese moneylender and pawnbroker registrations. This demonstrates that specialist collateral finance exists; it does not establish a general corporate facility, a public LTV, a loan rate or suitability for this company.

Before counting gold collateral, require:
- exact metal type, weight, purity, refiner/serial and proof of ownership;
- independent assay/valuation, price timestamp and liquidation spread;
- custodian, insurance, storage, chain-of-custody and audit;
- LTV/haircut, interest, term, maintenance margin and default-sale rights;
- separate legal borrower and owner.

Gold ETFs are securities; physical bullion is a custody commodity. Do not mix their price, custody or lending terms.

### 4.4 AI/IP, compute assets and receivables

No general Japanese bank offer was verified that lends a standard large amount solely against a new AI model, tokens generated, prompts or a code repository. The more plausible corporate credit path is to prove recurring contracts, customer receivables, eligible equipment and cash flow.

Development Bank of Japan explains ABL against inventory, accounts receivable, cash and deposits. For the AI company this suggests building:
- signed B2B pilots and recurring inference contracts;
- invoice acceptance/payment receipts and assignability;
- ARR/MRR quality, renewal/churn and concentration;
- GPU equipment/lease values where lender accepts them;
- IP chain of title, licence rights, customer data rights and defensible distribution;
- gross margin and cost per independently accepted task.

A grant, compute credit, token count, projected revenue or unsigned LOI is not cash collateral.

### 4.5 Web3 assets / token collateral

Separate:
- self-custody corporate treasury;
- custodian-held digital assets;
- stablecoins accepted as payment;
- crypto-asset collateral loans;
- on-chain flashloan capacity (transaction-scoped liquidity, not company credit).

Any third-party custody, exchange/intermediation, stablecoin issue/redemption or customer asset management must be classified under Japan's Payment Services Act / applicable financial rules before launch. The FSA says domestic crypto-asset exchange services require registration; electronic payment instrument exchange/handling services are separately registered; a new crypto/electronic-payment services intermediary framework took effect June 1, 2026 for limited intermediary acts on behalf of registered providers. Do not treat a wallet front end or smart contract as an automatic exemption.

## 5. Japan digital cards and financial payment app

### 5.1 Product model

Krypton Capital Desk can present:
- one corporate spend dashboard;
- card programs supplied by a bank/issuer/authorized issuing partner;
- virtual cards by cost center/vendor, with per-agent sublimits;
- merchant category and merchant allowlists;
- daily/monthly caps, expiry, freeze/revoke, transaction webhooks and invoice reconciliation;
- FX transparency for JPY/EUR/USD;
- payment approval from the human owner and exact task_id/reason;
- card token or issuer reference, never raw PAN/CVV in model context, repo or logs.

"Private" means access-controlled, tokenized, scoped, logged and not exposed to the AI. It does not mean anonymous or outside KYC/KYB/AML. Do not claim Stripe Issuing/Eisy or any candidate has approved this business; obtain a Japan country/product-specific issuer quote, legal program structure and partner approval.

### 5.2 Stablecoin and card rails

Fiat cards/bank settlement, prepaid value, regulated funds-transfer, electronic payment instruments, crypto exchange and company self-custody are separate systems. For own purchases of goods/services, Japan FSA notes that using electronic payment instruments solely to pay for goods/services may not require the same registration as operating an exchange/wallet service; selling/exchanging/managing instruments for customers is a different regulated activity. Counsel must classify exact flow, custody and customer interface.

Never auto-sweep USDC into a card, convert currencies, bridge or fund accounts without a distinct user-approved workflow and licensed provider.

## 6. Japan private equity / fund management application

Build V1 as a Capital Operations & Evidence Desk:
- cap table / ownership / dilution scenarios;
- personal and corporate collateral register;
- debt, APR/IRR, FX and repayment calendar;
- grants/credits/awards status;
- portfolio monitoring as read-only data or reporting for a licensed partner;
- investment thesis/evidence and scenario analysis;
- lender and investor data room.

Do not pool investors' funds, custody their assets, make discretionary investment decisions, place securities orders, solicit fund subscriptions or promise yields without the relevant Japanese legal qualification and permissions.

The FSA's financial business guidebook distinguishes Investment Management Business, Investment Advisory and Agency, and Type I/Type II Financial Instruments Businesses. Managing customer assets/funds generally requires Investment Management Business registration; soliciting or selling fund interests/securities may require Type I or Type II registration. Special Permitted Business pathways exist for defined foreign-investor/qualified-investor structures, but are not general exemptions. A software company should integrate a licensed fund manager/distributor instead of pretending that the app itself is an AIFM.

## 7. Agent privacy and residential IP — safe design

The privacy target is to isolate agent traffic and avoid exposing the user's workstation, not to disguise traffic as unrelated households.

Recommended:
- local-first inference for confidential repository/audio/video data;
- per-agent isolated browser profile, worktree, filesystem and credentials;
- private overlay network (WireGuard/Tailscale-class) between laptop, GPU worker and control plane;
- a company-controlled fixed egress gateway / static IP per environment or region;
- DNS and outbound domain allowlists, TLS end-to-end, mTLS between services, short-lived credentials;
- separate development/test/production egress and spend policy;
- redact query strings, tokens and sensitive URLs from telemetry; log only required domain/bytes/status/timing and approval refs;
- no packet content inspection unless required and expressly authorized;
- disable remote ingress by default; require signed task grants and out-of-band halt.

Do not sell or assemble a proxy pool from other people's home connections without clear informed participation and a lawful service contract. Do not rotate residential IPs to evade site/API limits, geoblocks, account controls, anti-bot rules or sanctions. Japan's communications secrecy guidance requires particularly specific and clear consent for handling communications secrecy data; broad click-through consent is not a substitute. A residential IP is an identifiable network endpoint in context, not a privacy cloak.

If a future network test uses a participant's own residential connection, limit it to a one-shot measurement against fixed first-party endpoints, with transparent data/retention terms. It must not relay unrelated web traffic or expose participants' IPs to third parties.

## 8. $1B ambition — milestone and evidence ladder

This is a target scenario, not a current valuation or loan entitlement.

| Stage | What must be proven | Capital route to investigate |
|---|---|---|
| 0 — Product proof | one stable local agent workflow, one accepted coding/media task, privacy and security tests | Founder-funded bounded prototype, open-source infrastructure, existing compute credits |
| 1 — Japan market entry | Japanese design partners, paid pilots, lawful data handling, support and contracting partner | Customer-funded R&D, NEDO/Tokyo calls if eligible, strategic partner |
| 2 — Repeatable sales | renewals, ARR, gross margin, cost per accepted task, reliable inference | Equity/strategic CVC, customer prepayments, equipment lease |
| 3 — Financeable scale | audited statements, DSCR, contracts, recurring receipts, eligible securities/receivables | Bank/ABL/secured credit, listed securities-backed borrowing only if eligible |
| 4 — Global scale | local substance and customers, cross-border IP/tax/transfer pricing, authorised payment/fund partners | Growth equity, project finance, structured debt |
| 5 — $1B valuation scenario | comparable revenue multiples, quality, distribution, margins, team, IP, governance and actual funding evidence | Independent valuation and properly documented growth financing |

Do not choose debt amount before repayment cashflow. Compare debt and equity on all-in cost, dilution, personal guarantees, FX stress, covenants and downside. A Japanese yen rate below another currency's nominal rate does not guarantee cheaper EUR/USD financing after FX conversion and hedge basis.

## 9. Grants and Japanese expansion candidates

- NEDO Deep-Tech Startups Support Fund / international joint R&D page describes a program period FY2023–FY2031 and total 2bn JPY program budget; it supports qualifying high-risk R&D and international joint projects.
- The 2026 Globalstars partner country list on the cited NEDO page includes Canada, UK, Austria, Belgium (Flanders), Estonia and Lithuania among others; Latvia is not in the shown list. A Japanese eligible lead SME may be required, and exact call rules determine whether a Latvian partner can join.
- NEDO's DTSU program shows a large multi-year national budget, but that is not an entitlement to a particular company.
- Tokyo Metropolitan Government's Deep Tech Tokyo Launchpad page shows a 2026 application period ending September 30, 2026, with final selection expected early December; that application window is past as of this document. Watch the next call rather than claiming current eligibility.
- JETRO provides the foreign company setup guide and local investment support; use it for an entity feasibility memo before incorporating.

All grant eligibility must be checked against company age, ownership, Japan R&D substance, residency, eligible costs, co-funding, partner and application deadline. Pending/maximum grant amounts are not cash or collateral.

## 10. Consolidated repository map as of 2026-12-03

### Miniature Inference
- #10 control plane and offline replay — implementation branch, open Draft.
- #11–#12 portable context/capability registry — Draft documentation/implementation path.
- #13–#14 visible voice workspace and voice-to-paper — Draft stacked documents.
- #15 industrial/rare-gas AI — Draft.
- #16 RepoIntel context consumer — Draft.
- #17–#18 Hermes coding runner and scheduler worker — Draft; linked worktrees are not OS/container isolation by themselves.
- #19 approval-gated MI300X benchmark — Draft; no measured 30M/h claim.
- #20 consent-first wearable input — Draft.
- #21 master Laya/AMD/cards/Web3/voice/media integration — Draft; this document is part of the consolidated registry.
- #22 provider billing/cost reconciliation; #23 media engine; #24 visual agent control; #25 memory/automation discovery; #26 UI-TARS evaluation; #27 master registry — open issues.

### Studious Pancake
- #666 RepoIntel/Web3 strategy research blueprint.
- #679 campaign governance and evidence gates.
- #684/#700 repository graph, retrieval and coverage owners.
- #683 and #691–#718 data intake, hard-bound asset identity, source capabilities, runtime capture, paper/readiness gates and diagnostics.
- #719 function → problem → tool index.
- #720 voice-to-task RepoIntel contract.
- #721 two-repo shell runbook.
- #722 industrial RepoIntel handoff.
- #723 SHA-bound context capsule exporter.
- #724 corporate finance / Web3 / chain / EU-US master roadmap — Draft.
- #725 native USDC invoice verifier; #726 private-share/global-group evidence; #727 Japan-first capital plan — open issues.

PR states, branch ancestry and CI can change. Fetch current GitHub metadata before implementation/merge; PRs are not necessarily on main, and stacked PRs must be integrated in dependency order.

## 11. Implementation priority

**P0 — current core**
1. Finish Miniature Task 001 control-plane and Task 002 single-MI300X qualification using exact active base SHA.
2. Reconcile open stacked worker/context PRs and ensure one canonical worker/task/evaluator lifecycle.
3. Preserve existing Studious market-data and flashloan qualification gates; no LIVE authority.

**P1 — product shell**
4. Visual agent Control Room and scoped voice commands (#24).
5. Memory retrieval over approved ChatGPT export, GitHub/Notion and repo receipts (#25).
6. OSS component audit, UI-TARS isolated fork evaluation (#26), local STT and editing candidates.
7. Offline media capture/edit V0 and mock ComfyUI/Gemini provider adapters (#23).

**P2 — commercial product marketplace and payments**
8. Krypton Production & Licensing Marketplace: original ready-to-use apps/media/workflows, asset provenance, quality cards, licences and fully loaded cost per accepted deliverable.
9. Provider cost receipts/limits (#22) and marketplace cost manifests; no second ledger.
10. Japan/Latvia issuer/virtual card partner discovery; no card issuance until approval.
11. Native USDC invoice verifier and x402 unsigned intent (#725).

**P3 — Japan capital and global growth**
12. Japan counsel/regulatory classification, JETRO setup and customer discovery (#727).
13. Securities/receivables/gold/IP/crypto collateral register with separate owner/title, custodian, valuation, haircut and liens.
14. Japan VC/CVC/NEDO/strategic and bank/ABL partner discovery after paid pilot evidence.
15. Global subsidiaries only after operating triggers; Russia separate sanctions review.

**P4 — marketplace and global scale**
16. Publish only products with verified rights, independent quality cards and actual cost manifests.
17. Add seller onboarding, entitlement, licensing and payouts only after tax, KYB, consumer and PSP gates.
18. Evaluate Swiss/US entities when customer, people, IP and funding facts justify them.

## 12. Immutable safety and finance constraints

- No merge without explicit user approval.
- No production/live trading, signer, sender, wallet authority, borrowing, card issue, top-up, bank transfer, securities order, fund management or loan application.
- No cloud/GPU/API spend, provider activation or model download without a separate explicit budget/approval.
- No credential, PAN, CVV, private key or personal content in repository, context, screenshots or LLM memory.
- Capture off by default; explicit per-source/per-session permission and visible stop.
- No residential proxy pool, evasion, IP rotation or hidden traffic relay.
- Personal assets, corporate assets and investor/fund assets are separate ledgers and legal owners.
- Do not double-pledge collateral or count the same revenue, credit, share or asset in more than one financing case.
- Unknown price/usage/finality/value/eligibility remains UNKNOWN, not zero or PASS.
- Mock/fixture evidence is never live-chain/production proof.
- Projected valuation, token throughput, TVL, pending grants and unpaid LOIs are not revenue or collateral.

## 13. Research sources checked 2026-12-03

- Japan FSA investment management registration guidebook: https://www.fsa.go.jp/en/policy/marketentry/guidebook/02.html
- Japan FSA qualified-investor/fund rules: https://www.fsa.go.jp/en/policy/marketentry/guidebook/04.html
- Japan FSA crypto/electronic payment instruments: https://www.fsa.go.jp/policy/virtual_currency02/index.html
- Japan FSA registration list: https://www.fsa.go.jp/en/regulated/licensed/
- Japan FSA intermediary registration effective 2026-06-01: https://www.fsa.go.jp/common/shinsei/denanchuukai/index.html
- Rakuten Bank securities-backed loan: https://www.rakuten-bank.co.jp/loan/securities-collateral/
- Rakuten Bank collateral eligibility: https://www.rakuten-bank.co.jp/loan/securities-collateral/details/
- SMBC Trust PRESTIA securities-backed loan: https://www.smbctb.co.jp/wealth/sdbl.html
- DBJ Asset-Based Lending: https://www.dbj.jp/en/service/abl/
- RB Art Asset gold/precious metal collateral financing: https://www.rb-artasset.co.jp/lp_202604/
- NEDO international joint R&D program: https://www.nedo.go.jp/english/activities/activities_ZZJP_100262.html
- NEDO Deep-Tech Startup Support Program: https://www.nedo.go.jp/english/activities/activities_ZZJP_100250.html
- Tokyo Deep Tech Launchpad: https://www.investtokyo.metro.tokyo.lg.jp/en/oursupports/deep-tech-tokyo-launchpad.html
- JETRO business setup: https://www.jetro.go.jp/en/invest/setting_up/
- Japan PPC / telecom privacy guidance: https://www.ppc.go.jp/files/pdf/230616_telecom_GLs_description.pdf
- Japan cybersecurity legal guidance on communications secrecy: https://security-portal.cyber.go.jp/guidance/law-handbook/v2-07.html
- Stripe Issuing Japan information: https://stripe.com/en-jp/issuing
- Krypton Production & Licensing Marketplace specification: docs/marketplace/KRYPTON_PRODUCTION_AND_LICENSING_MARKETPLACE_RU_2026-12-03.md
- X Ads / financial and crypto policy: https://help.x.com/en/business-and-advertising/financial-services ; https://ads.x.com/en/help/ads-pre-authorization/financial-products-services/crypto
- European IP Helpdesk generative AI copyright checklist: https://intellectual-property-helpdesk.ec.europa.eu/news-events/news/artificial-intelligence-and-copyright-use-generative-ai-tools-develop-new-content-2024-07-16_en
- US Copyright Office AI output / human-authorship report: https://www.copyright.gov/newsnet/2025/1060.html
- Swiss SME legal forms and establishment: https://www.kmu.admin.ch/en/home/concrete/setting-up-sme/legal-forms.html

**No loan, collateral pledge, card, bank account, fund, securities transaction, crypto transfer, residential proxy, GPU service, company entity or live automation is activated by this registry.**
