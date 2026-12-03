# Krypton Unified Fee Router and Voice Spend — архитектура

**Дата:** 2026-12-03  
**Статус:** PROPOSED / docs-first / sandbox-only  
**Issue:** https://github.com/BobIvans/miniature-infrence/issues/31  
**Product owner:** Miniature Inference (оркестрация, provider cost, budgets); Studious Pancake (chain/token/payment evidence)

## 1. Цель продукта

Один голосовой интерфейс должен дать пользователю и AI-agent swarm понятный ответ на четыре вопроса:

1. Что нужно выполнить: coding task, API call, inference job, media render, approved Web3 research или платёж?
2. Какая комбинация моделей, GPU, API и open-source инструментов выполнит задачу с нужным качеством?
3. Сколько стоит вся операция: compute + API + network + swap/bridge + card/FX + tax/fees, где эти данные доступны?
4. Кто и каким способом оплачивает каждый компонент: grant/vendor credit, promotion sponsor, user fiat, stablecoin или approved internal budget?

Это единый **billing and payment orchestration layer**, а не обещание бесплатного обмена и не новая биржа.

## 2. Принципиальное решение по токену

**Не выпускать собственный transferable KRYPTON coin в первой версии.**

Сначала:
- единый internal usage/budget ledger, номинированный в EUR;
- отображение балансов по источнику: grant credit, vendor credit, user payment, sponsor budget, company cash;
- расчёт конвертации только по действительным котировкам;
- расчёт и подтверждение каждого settlement через regulated provider / approved wallet route;
- оплата API по x402, fee abstraction через Kora/Paymaster, где поддерживается.

Internal budget units — только внутренние единицы учёта выполненных услуг и лимитов, не свободно передаваемый токен, не инвестиционный актив, не обещание погашения по фиксированному курсу и не самостоятельный кошелёк/депозит. Даже voucher/prepaid design может иметь правовые последствия; требуется отдельная оценка юристом и accounting provider до продажи или выпуска.

**Не обещать 1:1, fixed peg, yield, прибыль, redemption, обмен без комиссии или гарантированную ликвидность.** Если позже появится техническая необходимость в публичном токене, сначала: utility, holder rights, issuer, reserve, redemption, transferability, distribution, jurisdictions, white paper, MiCA classification, authorisation/partner route, tax/accounting and consumer disclosures. До этого токена нет и mainnet deployment запрещён.

## 3. Слои архитектуры

### A. Voice Intent Gateway

Русский/английский голос переводится в редактируемый typed intent. Примеры:
- «Запусти coding task на Agent B, максимум €3, используй бесплатный credit сначала».
- «Оплати API call на 0.02 EURC, если итоговая сумма меньше €0.03».
- «Покажи, сколько стоило выполнение всех задач за сегодня».
- «Сделай котировки оплаты в USDC и EURC, пока ничего не отправляй».

Intent должен содержать: intent_id, user_id, task_id, session_id, agent_id, purpose, provider_allowlist, max_total_eur, asset_allowlist, chain_allowlist, recipient, slippage_bps, quote_expiry, idempotency_key, approval_scope, created_at.

Голос сам по себе не является подписью и не подтверждает перевод. UI озвучивает/показывает: кому, сколько, какая сеть, актив, курс, все комиссии, минимальный получаемый объём, срок котировки и кто субсидирует комиссию. Перед любым реальным переводом нужна отдельная сильная авторизация: wallet/hardware-key/WebAuthn/biometric, согласно выбранной схеме.

### B. Unified Cost Catalogue

Одна запись стоимости на компонент:
- LLM: input/output/cache tokens, model, provider, region, price version;
- inference: GPU model, GPU-hours, utilization, cold start, idle, queue;
- storage/network/egress;
- chain gas, account creation/rent, priority fees;
- swap spread, price impact, slippage, bridge and relayer fees;
- card issuing, authorization, interchange/FX/ATM fees where reported by issuer;
- taxes/VAT and subscription allocation where known.

Каждая сумма имеет source, denomination, price timestamp, status (VERIFIED, ESTIMATED, UNKNOWN), quote ID and expiry. UNKNOWN не равен нулю. Запрещено показывать агрегат «free» если любой компонент не проверен.

### C. Budget and Credit Ledger

Один canonical Miniature usage/cost ledger. Не заводить отдельный ledger для token balance, cards, API и GPU.

Отдельные accounts / sub-ledgers по источнику:
- grant_in_kind — ресурсные квоты, не cash;
- vendor_compute_credit — скидка/compute credit, не cash;
- sponsor_subsidy — ограниченный promotional pool;
- company_cash — реальные денежные расходы;
- user_fiat_payment — оплата пользователя у PSP;
- user_crypto_payment — точный asset/chain receipt;
- provider_payable — начисленный провайдеру расход;
- internal_usage_budget — лимит, не redeemable asset.

У каждой записи — double-entry accounting references, immutable event ID, source document/receipt, currency, fx rate source/time, tax status, task ID, agent ID, evaluator result, idempotency key and reconciliation status.

### D. Quote and Fee Router

Собирает сравнительные котировки, но в V0 не отправляет сделку:
- Chain fee abstraction: Solana fee payer / Kora; EVM ERC-4337 Paymaster.
- Agent/API micropayments: x402 adapter (and later compatible protocols such as MPP, subject to technical review).
- Solana token/USDC invoice: native mint + exact chain + amount + recipient + memo/reference; Studious verifier owns chain truth.
- EVM tokens and account abstraction: allowlist of chain IDs, canonical contract addresses and decimals.
- Fiat bank/card: licensed PSP / issuer integration only.
- Cross-chain conversion / off-ramp: quote via approved provider/CASP; no bridge router before risk and regulatory review.

Route score compares all-in delivered cost:
input amount + network fee + provider fee + spread + price impact + slippage allowance + bridge/relayer + FX + tax + risk buffer.

It also compares quote age, execution probability, settlement finality, liquidity, sanctions/jurisdiction eligibility, issuer freeze/blacklist controls, token admin risk and provider availability. Cheapest quote is not automatically best if it has unsafe token, weak liquidity, stale price or no supported settlement.

Token identity must be chain_id + canonical mint/contract + decimals + issuer; ticker/symbol alone is never sufficient. Never infer that two tokens with the same ticker are interchangeable.

### E. Gas and fee abstraction

- Solana: Kora / transaction fee payer can sponsor network gas or accept an allowlisted SPL fee token; the sponsor still pays underlying SOL cost and must guard its payer key, program allowlist, amounts and rate limits.
- EVM: ERC-4337 Paymaster can cover gas for supported UserOperations, subject to deposits, validation rules and sponsor budget.
- x402: let an agent/API client pay per HTTP request using supported stablecoin scheme. It is not a general wallet, bridge or universal free payment rail.
- Sponsorship policy is explicit by campaign and capped per account, user, agent, task, day and month. Sponsored cost is booked as sponsor spend, not erased.

### F. Agent Spend Permissions

Each agent gets a narrow grant:
- task/session-specific;
- limited duration;
- maximum amount in EUR and per asset;
- allowed providers, chain IDs, programs, recipients, tokens and endpoints;
- maximum quote slippage and priority fee;
- approval threshold;
- transaction count and rate limits;
- no permission to alter its own budget or approve its own payment.

The user asset transfer approval and fee sponsor approval are separate. A sponsor cannot silently authorize a transfer of user assets. No agent receives seed phrases, private keys, bank credentials, card PAN or CVV.

### G. Cards and Fiat

Virtual cards are issued by a bank/regulated issuer through an approved programme. Krypton is a control/metadata layer only:
- provision/lock/freeze through issuer's sandbox API only in test release;
- per-agent merchant/category/amount/time controls;
- webhooks → idempotent authorization/clearing/reversal ledger;
- store provider token/reference, event ID and only masked display metadata if permitted;
- do not store PAN/CVV, full bank credentials or raw authentication factors;
- KYC/AML, sanctions, safeguarding, card scheme obligations and chargeback rules belong to issuer/PSP according to contract and law.

Privacy means data minimization, encryption, separation and controlled access — not anonymous financial services or bypass of KYC/AML.

## 4. Что значит «бесплатно»

Нулевой счёт пользователя возможен только когда стоимость покрыта кем-то другим:
- grant-funded eligible compute;
- AMD/EuroHPC/vendor credits;
- a capped promotional sponsor budget;
- internal open-source/self-hosted infrastructure already paid for;
- bundled customer plan where the cost is included in a paid subscription.

UI показывает три значения: gross_cost, sponsor_paid, user_paid. Если sponsor budget закончился, задача останавливается или просит пользователя утвердить новую цену. Не использовать безлимитные gasless relayers, бесплатную FX conversion или бесконтрольный API spend.

## 5. Откуда брать уже существующую технологию

| Функция | Первый кандидат | Что он решает |
|---|---|---|
| Solana fee abstraction | Kora / native fee payer | Снимает необходимость SOL у конечного пользователя, но sponsor pays fees |
| EVM gas sponsorship | ERC-4337 Paymaster | Спонсирует gas для валидных UserOperations |
| Agent/API micro-payments | x402 | Оплата HTTP/API-запросов в поддерживаемом stablecoin rail |
| On-chain invoice verification | Studious Pancake issue #725 | Проверяет точный USDC mint/chain/recipient/raw amount/reference/finality |
| Provider billing | Miniature issue #22 | Канонический расход моделей, API и GPU |
| Voice/control UI | Miniature issue #24 | Русский voice command → typed intent → approval |
| Funding/credits | Miniature issue #29 | Поиск грантов и non-cash compute credits |
| Benchmark | Miniature issue #28 | Стоимость за принятую задачу, а не только tokens/hour |

## 6. EU regulatory boundary

MiCA Article 59 предусматривает авторизацию для компаний, оказывающих crypto-asset services в ЕС, если не действует применимое исключение/иной регулируемый статус. ESMA указывала конец переходного режима для существующих провайдеров — 1 July 2026; на 3 December 2026 нельзя полагаться на общую переходную поблажку. Проверять актуальный реестр ESMA и компетентного латвийского регулятора по каждому контрагенту.

Если Krypton хранит пользовательские активы, обменивает их, исполняет переводы, маршрутизирует сделки или выпускает токен, правовая классификация зависит от конкретных ролей/контроля и может потребовать CASP/EMI/PSP или партнёрскую модель. Stablecoin issuance (ART/EMT) специально исключена из текущей версии. Не выдавать собственный KRYPTON token как платёжный/e-money token.

## 7. Release sequence

### P0 — docs, mock and read-only
- typed intent schema and state machine;
- fee catalogue and one ledger mapping;
- test quote interface;
- Solana Kora / EVM Paymaster / x402 architectural adapters;
- issuer/PSP contract and card-data boundary;
- offline fixtures for fee math, price freshness, idempotency and budget;
- no external payment or signing.

### P1 — devnet / sandbox
- deterministic Solana invoice verifier with fake/devnet receipts;
- x402 test server and testnet-only client;
- Kora local instance with local/devnet keypairs and hard caps;
- EVM local-chain Paymaster tests;
- sandbox issuer/PSP, no actual card issuance or charge.

### P2 — partner due diligence
- MiCA/CASP / PSP/EMI / e-money / cards legal review;
- regulated liquidity/on-off-ramp providers;
- custody decision (prefer non-custodial; avoid key custody);
- privacy assessment, DPIA when applicable, fraud/chargeback/AML controls;
- security audit, incident response, liquidity and sponsor insolvency treatment.

### P3 — controlled production
Only after explicit approval and all licences/partner agreements, security tests, limits, monitoring and kill-switch are complete. No auto-deploy and no automatic wallet/issuer/provider activation.

## 8. Required acceptance tests

- Exact all-in fee calculation and reconciled double-entry records.
- Unknown/stale fees block execution and are never reported as zero.
- Expired quote, unsupported token mint, fake ticker, wrong chain, wrong decimals, replay, RPC disagreement, partial/overpayment, wrong recipient, changed amount and failed settlement all reject.
- Agent cannot raise its spend limit, widen allowlist, replace recipient or reuse an approval.
- Sponsor pool exhausted → halt; no negative balance.
- Voice transcript ambiguity → ask user or produce preview only; spoken "yes" is not cryptographic payment authorization.
- Card test payloads never contain PAN/CVV; webhook dedup and reversal tests.
- Kill switch blocks all payment/swap/bridge/FX/issuer writes.
- Tests use deterministic local fixtures and never send mainnet funds.

## 9. Sources

- EU MiCA Article 59: https://eur-lex.europa.eu/eli/reg/2023/1114/oj/eng
- ESMA MiCA register, updated 5 November 2026: https://www.esma.europa.eu/esmas-activities/digital-finance-and-innovation/markets-crypto-assets-regulation-mica
- ESMA transitional measures, Article 143: https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-143-transitional-measures
- Solana fee abstraction with Kora: https://solana.com/developers/docs/payments/send-payments/payment-processing/fee-abstraction
- Solana payment architecture: https://solana.com/developers/docs/payments
- Solana fee sponsorship: https://solana.com/developers/cookbook/transactions/fee-sponsorship
- ERC-4337 Paymasters: https://docs.erc4337.io/paymasters/index.html
- Coinbase x402 overview: https://www.coinbase.com/developer-platform/discover/launches/x402
- x402 protocol repository: https://github.com/x402api/coinbase

No token has been issued, no smart contract deployed, no user wallet connected, no card issued, no provider account activated and no real payment or conversion executed.
