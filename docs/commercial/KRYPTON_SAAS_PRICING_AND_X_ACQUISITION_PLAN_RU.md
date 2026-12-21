# Krypton SaaS Pricing, Capacity Offers & X Acquisition Plan

**Date:** 2026-12-21  
**Status:** PROPOSED / DRAFT ONLY  
**Wave:** 010  
**Parent:** PR #145 — inference economics and credit-funded validation  
**Related:** PR #140 (portfolio/ad hub), PR #146 (localization and Telegram bridge), issue #22 (provider metering/cost reconciliation), issue #31 (single fee router)  
**Execution:** PARKED — no public offer, customer billing, paid campaign, GPU job or spend.

## 1. Decision summary

Build a commercial offer around **private, measurable coding work**, not a headline token number. Krypton should sell a controlled workflow that takes a bounded coding task through isolated execution, model inference, tests, security checks, evaluation and a human-reviewed pull request. Every run should produce a cost/usage receipt.

The initial price ladder below is a set of **validation hypotheses**, not published prices, approved commitments or live product capabilities:

| Offer | Initial price hypothesis | Included promise / boundary |
|---|---:|---|
| Local / Community | $0 | Local or self-hosted tools, public docs and community access. A hosted free grant is separate, capped and sponsor-funded. No unlimited hosted inference. |
| Starter | $100/month | Target package: up to 100M monthly metered model tokens after exact model, token-meter and cost qualification. This is not a promise of 100M accepted code-output tokens. |
| Pro / Team | $1,000+/month | Platform fee plus dynamic metered usage. Team workspaces, task history, usage controls, shared evaluation and priority queue only as implemented. |
| Enterprise | $10,000+/month | Negotiated base commitment plus usage. Private tenant, SSO, audit exports, support and reserved concurrency only after security and reliability gates. SLA only when tested and contractually defined. |
| Reserved Scale | $100,000+/month | Custom reserved-capacity contract. A target envelope of up to 1T monthly metered total tokens may be evaluated only after a reproducible capacity test and a written capacity reservation. Not 1T output tokens/hour. |

**Critical interpretation:** the 100M, 1T, $100, $1K, $10K and $100K figures are commercial hypotheses. Do not publish them as currently available product facts until their unit, model mix, context limits, concurrency, availability, overage rules and delivery cost have been approved.

A $0 public launch can mean a static landing page, waitlist, local demo and organic posts. It does **not** make hosted GPU inference economically free. Any hosted promotional usage must be funded by a finite vendor grant, sponsor pool or explicitly approved acquisition budget, with a hard cap and a visible subsidy receipt.

## 2. What exactly is a "token" in the offer?

Do not use the phrase "coding tokens" as if it were equivalent to accepted code. A single task may consume:
- uncached input / prompt tokens;
- cached input tokens;
- generated output tokens;
- speculative tokens that are proposed but rejected;
- tool and retrieval activity;
- retries, evaluator calls and failed attempts.

The billing contract must expose model-specific line items. The Starter's "100M" envelope, if approved, must identify whether it means raw combined input+output tokens or a priced usage allowance. It must not be presented as 100M generated code-output tokens unless that exact output metric is separately benchmarked.

Keep these metrics distinct:
1. **Metered total tokens** — input + output as defined by the provider meter.
2. **Generated output tokens** — model output only.
3. **Accepted output tokens** — output retained after the task/evaluator pipeline.
4. **Accepted coding work** — test-backed change, passing task or reviewed pull request.

Customer invoices must show the billable meter, not a marketing proxy. Product quality reporting should show cost per accepted task / accepted pull request alongside token use.

## 3. Capacity reality inherited from PR #145

PR #145 records the 2026-12-17 InferenceX MI300X reference at 35,369 **total** tokens/s/GPU at a 50-token/s-per-user AgentX coding workload. Its derived four-card TP4 arithmetic is approximately 509.3M **total** tokens/hour, not output-only tokens and not an independently measured 1214 end-to-end SLA. The referenced vLLM recipe identifies the benchmark lane as based on the 0909 launch checkpoint; that does not prove equal performance for the 1214 checkpoint.

For rough planning only, 35,369 total tokens/s/GPU multiplied by a 30-day month is about 91.7B total tokens/GPU-month at a theoretical 100% sustained utilization. A 1T monthly total-token envelope therefore pencils to about 11 GPU-equivalents at 100% utilization, about 22 at 50%, or about 44 at 25%, before output-only adjustment, service overhead, failover reserve, workload mismatch and checkpoint reproduction. TP4 placement rounds those numbers up to complete serving groups.

A **1T tokens/hour** claim is entirely different: PR #145 estimates about 7,854 MI300X-equivalent GPUs / 1,964 TP4 replicas using the normalized total-token reference, before overhead and output-only adjustment. Never let a monthly capacity target be mistaken for an hourly throughput claim.

The $100 AMD Developer Cloud credit discussed in PR #145 is an application-based, time-limited experiment budget, not recurring free compute, not a production capacity pool and not evidence for a customer SLA. Re-check the actual provider offer, expiry, instance rate and billing meter on the date of activation.

Reference: [PR #145 — MI300X inference economics](https://github.com/BobIvans/miniature-infrence/pull/145).

## 4. Dynamic pricing contract

Use one canonical usage/cost ledger. Do not introduce a second pricing database, wallet, billing engine or token balance. Reuse:
- Miniature issue #22 for provider/model/region price snapshots, usage events, cash vs non-cash credit, invoice reconciliation and unknown-price hard stops;
- Miniature issue #31 for the typed SpendIntent / fee quote / approval boundary;
- Studious Pancake only for its existing source and on-chain payment evidence; it does not own customer inference billing.

Proposed invoice formula:

`Monthly charge = platform base + uncached input usage + cached input usage + generated output usage + reserved capacity + storage/egress + optional support/SLA + applicable taxes/fees - disclosed promotion credit`

Every variable rate must be keyed by provider, model, region, meter type, currency and effective timestamp. Usage receipts must carry task/session ID, model revision, request ID, idempotency key and evaluation result where applicable.

Rules:
- Show input, cached input and output rates separately whenever the provider does.
- Show a monthly included allowance, hard cap and overage rate before the customer starts work.
- Customer-configured hard limits must stop or queue new work before a charge exceeds the limit.
- Unknown, stale or missing provider price means **block paid-work admission**; never treat unknown cost as zero.
- Promotions must show gross provider cost, sponsor contribution and customer payment separately.
- Never silently charge a card, top up a wallet or increase a customer's approved maximum.
- Dedicated capacity, private networking, data retention and support are priced separately where they create real cost.

## 5. Packaging details

### 5.1 Local / Community — $0

- Free documentation, local demo and a self-host/local-runtime path where licensing permits.
- No promise of hosted 24/7 inference or free GPU access.
- Optional hosted beta credits only from a named and capped grant/sponsor pool; display the remaining allowance and stop at zero.
- Do not use a provider's free tier for private or customer code unless its current terms explicitly permit that data use.

### 5.2 Starter — $100/month hypothesis

- One developer workspace, visible monthly allowance, normal queue and usage export.
- Test the proposed "up to 100M monthly metered tokens" allowance only after exact meter definitions and unit economics are signed off.
- Do not label it "100M accepted coding tokens" or "100M code-output tokens".
- No dedicated GPU, custom SLA or unlimited context. Model availability and context ceilings are disclosed per SKU.
- Overage defaults to a hard stop, not an automatic charge.

### 5.3 Pro / Team — $1,000+/month hypothesis

- Monthly platform commitment plus dynamic usage based on model, cache state, input/output split, concurrency and reserved capacity.
- Multiple users/workspaces, team policies, shared task history, private repository workflows, evaluator receipts and priority admission as those capabilities become production-ready.
- Configurable spend limit, usage exports and admin controls.
- No guaranteed output volume until a per-model benchmark is attached to the quote.

### 5.4 Enterprise — $10,000+/month hypothesis

- Negotiated monthly base commitment plus itemized consumption.
- Single-tenant or isolated execution, SSO, access policy, audit exports, retention/deletion controls, deployment-region choice where supported, security review and named support.
- Concurrency and service-level terms only after load, isolation, recovery and incident-response acceptance.
- A service-level objective is not an SLA unless the contract defines the remedy, exclusions and measurement window.

### 5.5 Reserved Scale — $100,000+/month hypothesis

- Negotiated minimum commitment for capacity reservation, private deployment and operational support.
- Evaluate a target of up to **1T metered total tokens per 30-day billing month**, only after exact-checkpoint benchmark, admission-control test, failover reserve and invoice reconciliation.
- Generated-output-only or accepted-code-output quotas require a separate capacity plan and price. They must not inherit the total-token figure.
- This is not a price-per-token quote and must not be sold as a 1T/hour tier.
- Capacity is not sold twice: the scheduler must reserve the promised concurrency and failover headroom before accepting the contract.

## 6. Unit-economics gate

Before a numeric quota becomes a public commitment, model at least 25%, 50% and 70% realized utilization, including:
- exact GPU/provider hourly price and region;
- measured prompt/cache/output split for the target coding workload;
- target checkpoint, quantization, serving runtime and physical GPU topology;
- scheduler idle time, queueing, retries, failed requests and evaluator overhead;
- redundancy / failover, storage, network egress, logs, observability and backups;
- payment processing, FX, taxes, support and incident response;
- credits and promotions as separate non-cash subsidies.

Required outputs:
- cost per 1M metered tokens by meter type;
- cost per 1M generated output tokens;
- cost per accepted code task / passing PR;
- gross contribution per tier at each utilization scenario;
- maximum concurrent sessions and p50/p95/p99 latency;
- break-even utilization and required reserved capacity.

Set and approve the minimum gross-margin floor before publishing prices. If any tier becomes loss-making under the planned concurrency or workload envelope, reduce its quota, raise its price, add an overage or remove the offer. Never solve a negative margin by hiding customer usage or relying on indefinite grants.

## 7. Positioning and X launch

### 7.1 Positioning

Primary promise: **"From coding request to reviewable, test-backed change—with transparent usage and cost receipts."**

Proof points, only when implemented:
- private repository isolation;
- bounded task execution and explicit tool permissions;
- model/provider routing with a visible model revision;
- build, test and security evidence attached to a proposed change;
- usage and cost receipts;
- human review before merge or external action.

Avoid:
- "superhuman", "infinite agents", "unlimited free coding";
- guaranteed output speed or accepted code volume not measured on the exact model/runtime;
- "1T tokens/hour" based on a monthly total-token capacity projection;
- "$0 for 100M tokens" unless a specific sponsor-funded promotion is active and its full conditions are disclosed;
- claims that generated tokens are equivalent to shipped software, revenue or profit.

### 7.2 Zero-cash launch

1. Publish one organic X post and a simple landing page / waitlist. This can be a $0 marketing experiment, but it does not include free hosted inference.
2. Offer a limited, human-qualified private beta. Collect target workload, model preferences, expected monthly volume and security requirements.
3. Use a demo repository and synthetic tasks until tenant isolation, privacy, metering and support are accepted.
4. Share benchmark reports with exact model, hardware, runtime, precision, workload and token accounting.
5. Turn on paid ads only after the landing page, privacy notice, waitlist flow, conversion measurement and offer terms are reviewed.

### 7.3 Paid X campaign pilot

X Ads has no platform minimum spend, but paid delivery is auction-based: cost depends on objective, bid, relevance, audience competition and campaign settings. "No minimum spend" does not mean ads are free.

Suggested first test after explicit approval:
- objective: Website Traffic initially; switch to a conversion objective only when the signup / qualified-demo event is firing and validated;
- geography: choose a small English-speaking developer audience and a separate EU test, rather than one broad global audience;
- creative tests: accountable coding agent / private code workflow / transparent unit economics;
- landing CTA: "Join the private beta" or "Request a technical demo";
- tracking: UTMs, privacy-respecting signup events and a manual record of qualified demo and first successful accepted task;
- proposed spend cap: **$25 total maximum** for the first learning test, with a daily cap and automatic stop. This is a draft cap, not an approved spend authorization;
- stop if signups are unqualified, the landing page misstates capability, privacy/consent is incomplete or acquisition cost cannot be measured.

Do not optimize for likes alone. Track qualified signups, attended demos, successful first tasks, conversion to paid pilots, contribution margin and CAC payback. Do not scale spend until the first customers' actual usage and support costs are reconciled.

Official X references:
- [X Ads pricing](https://help.x.com/en/business-and-advertising/ads-pricing)
- [Bidding and auctions](https://help.x.com/en/business-and-advertising/bidding-and-auctions-faqs)
- [Campaigns 101](https://help.x.com/en/business-and-advertising/campaigns-101)
- [Deceptive and fraudulent content policy](https://business.x.com/en/help/ads-policies/ads-content-policies/unacceptable-business-practices)

X prohibits misleading claims and promotion of offers that are unavailable or omit material pricing/payment conditions. All numeric ads must match an active offer page and its terms.

## 8. Draft X creatives (not published)

### English — pinned organic post

> Krypton is building a more accountable coding workflow: private repo context, bounded coding tasks, tests, reviewable pull requests and transparent usage receipts.
>
> Not a promise of infinite agents or magic tokens. We want to measure useful, accepted work per dollar.
>
> We're opening a small technical beta. Join the waitlist: [LANDING_PAGE_URL]

### English — paid ad variant A

> Your coding agent should show its work.
>
> Krypton is designed to turn bounded engineering tasks into reviewable changes with test evidence, permission controls and usage receipts.
>
> Request private beta access.

### English — paid ad variant B

> More than tokens: measure the change that passed.
>
> Explore a private coding workflow with repository isolation, task budgets, tests and reviewable pull requests.
>
> Apply for the Krypton technical beta.

### English — pricing transparency copy (use only after prices are approved)

> Planned packages: free local/community access, Starter from $100/month, Pro from $1,000/month, Enterprise from $10,000/month and custom reserved-capacity contracts. Hosted usage is metered; quotas, models, availability and overages are shown before purchase.

### Russian — organic post

> Krypton строит более прозрачный процесс AI-кодинга: приватный контекст репозитория, ограниченные задачи агентов, тесты, проверяемые pull request и отчёт по расходам каждого запуска.
>
> Не обещаем бесконечных агентов или «магические» токены. Измеряем полезную работу, которая прошла проверку, на каждый потраченный доллар.
>
> Открываем ограниченную техническую бету. Заявка: [LANDING_PAGE_URL]

All copy is draft text. Replace the placeholder only after a real landing page and privacy notice exist. Do not publish the prices block until the final approved price sheet and terms are live.

## 9. Release and customer-protection gates

- The exact model checkpoint, serving image, hardware and benchmark protocol are pinned.
- The 100M and 1T meter definitions are unambiguous and customer-visible.
- Usage accounting is tested against provider receipts and cannot double-count cached input or rejected speculative tokens.
- Per-tenant isolation, abuse prevention, retention/deletion, API key revocation and support runbooks are accepted.
- Price snapshots are current and an UNKNOWN price blocks admission.
- Quotas, overages, cancellation, refunds, taxes, currency, data processing and model/data terms are published.
- The free tier and every promotion have a named subsidy source and hard stop.
- Legal review covers EU/Latvia consumer and B2B terms, privacy, data processing, VAT and any payment-provider boundary.
- A separate owner approval authorizes any public launch, customer billing, deployment, paid ads or spend.

## 10. Ownership and execution boundary

| Concern | Canonical owner |
|---|---|
| Product and offer registry, pricing UX, campaign approval and global controls | Miniature Inference |
| Provider/model usage and cost evidence | Miniature issue #22 |
| Payment quote / typed spend-intent interface | Miniature issue #31 |
| MI300X benchmark and capacity economics | Miniature PR #145 |
| Inference serving implementation | SUPER repository |
| RepoIntel/source intelligence and any Web3 settlement evidence | Studious Pancake |
| Existing umbrella ads/sponsorship roadmap | Miniature PR #140 |

This PR adds no second scheduler, usage ledger, billing engine, payment router, RepoIntel graph or model-serving implementation.

**Execution remains disabled:** no ads created or published, no X campaign, no campaign spend, no public price page, no checkout, no customer invoice, no paid provider, no GPU, no inference, no worker, no API or deployment. The PR is documentation-only and does not unfreeze PR #127.
