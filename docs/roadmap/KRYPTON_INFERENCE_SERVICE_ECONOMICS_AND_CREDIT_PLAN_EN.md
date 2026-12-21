# Krypton Inference Service Economics & Credit-Funded Validation Plan

**Date:** 2026-12-21  
**Status:** PROPOSED / RESEARCH ONLY  
**Wave:** 005  
**Parent:** PR #144 → this proposal  
**Execution:** FROZEN; zero workers, inference, spend and GPU launch.

## 1. Executive conclusion

A single AMD Instinct MI300X cannot generate one trillion DeepSeek tokens in one hour.

The InferenceX benchmark page reports 35,369 **total tokens/s per MI300X GPU** at a 50-token/s-per-user AgentX coding-workload operating point, and a peak of 37,965 total tokens/s/GPU across its measured configurations. The run is dated 2026-12-17 and uses vLLM with FP4. These are total-token accounting figures, not output-only committed code tokens, and are not an AMD or DeepSeek SLA.

The vLLM recipe provides a four-card MI300X TP4 serving lane and states that TP2 does not fit. It also labels the referenced AgentX MI300X lane as serving the 0909 launch checkpoint; it notes that 1017 and 1214 share format/memory layout, but this is not proof of identical performance or a benchmark of the exact 1214 checkpoint. Revalidate exact checkpoint, runtime and workload before using the figure commercially.

**Normalized arithmetic for a four-card TP4 node (not an output-only or independently guaranteed SLA):**

- One MI300X-equivalent: 35,369 × 3,600 = **127,328,400 total tokens/hour** (~127.3 million).
- Four-card TP4 node, scaling the per-GPU-normalized result: 4 × 35,369 = **141,476 total tokens/s**, or **509,313,600 total tokens/hour** (~509.3 million).
- At this normalized rate, one TP4 node would need ~**1,963.4 hours** (~81.8 days) to reach 1 trillion total tokens.
- 1 trillion **total** tokens/hour would require ~**7,854 MI300X-equivalent GPUs**, or ~**1,964 TP4 nodes**, before network/serving overhead, reserve capacity and any adjustment from total tokens to output-only tokens.

The published 37,965 tokens/s/GPU peak would normalize to ~546.7 million total tokens/hour across four GPUs, but it is a peak across different benchmark configurations, not the sustained 50-token/s-per-user operating point. Do not mix the two.

Tokens are not lines of code, completed features or accepted software. Actual code-output goodput is lower than or different from total-token throughput and must be measured separately; useful production output requires compilation, tests, security checks, evaluation and human review.

## 2. Benchmark basis and limitations

Reference: https://inferencex.semianalysis.com/run/deepseek-v41-flash-on-mi300x

The current page reports:
- model family: DeepSeek V4.1 Flash;
- GPU: AMD CDNA 3 / MI300X;
- engine: vLLM;
- precision: FP4;
- run date: 2026-12-17;
- 35,369 total tokens/s/GPU at 50 tokens/s per user on the AgentX agentic coding workload;
- peak 37,965 total tokens/s/GPU across the measured configurations;
- retail TCO model: $1.30/GPU-hour and approximately $0.010 per million total tokens at the 50-token/s-per-user operating point.

The vLLM source recipe provides an MI300X TP4 lane, explains that TP2 does not fit, and identifies the AgentX MI300X lane as based on the 0909 launch checkpoint; it notes shared format/memory layout for 1017 and 1214, but does not prove equal throughput on those checkpoints. Exact-checkpoint reproduction remains required.

InferenceX describes its benchmark page as a benchmark of real MI300X hardware. Treat the results as an independent workload-specific measurement, not an AMD/DeepSeek SLA or an instance-price quotation. Results can change as serving engines and configurations are rebuilt. Reproduce the result before using it in a sales contract.

The benchmark's "total tokens" accounting must not be silently treated as output-only tokens. The future benchmark harness must measure prompt/input, cache-hit input, cache-miss input, generated output, rejected speculative tokens, useful accepted output, failures, retries, and idle time separately.

## 3. What the AMD $100 credit actually buys

AMD's current Developer Cloud page advertises an initial **$100 complimentary AMD Developer Cloud credit** for qualified AMD AI Developer Program applicants. Allocation is discretionary and requires an intended-use description. The current terms state:
- credit is for AMD Instinct MI300X GPU use;
- it expires 30 days after deposit unless the confirmation email says otherwise;
- attached volumes, object storage and backups are not covered by the GPU credit;
- a powered-off GPU instance can continue consuming credit / billing until destroyed;
- if the credit is exhausted or expires without an active payment method, the GPU VM and its data may be removed; adding a payment method can cause automatic charges after credit exhaustion.

Official references:
- https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html
- https://developer.amd.com/resources/

### 3.1 Approximate credit-to-compute conversion

For an illustrative retail cost of $1.30 per MI300X GPU-hour from the benchmark's cost model:

- $100 ÷ $1.30/hour = **76.9 GPU-hours**.
- A four-GPU TP4 node costs approximately **$5.20 per wall-clock hour** at that rate, so $100 corresponds to **~19.2 TP4 node-hours**.
- 19.2 hours × 509.3136 million normalized total tokens/hour = **~9.79 billion benchmark-equivalent total tokens**.

This estimate assumes the published per-GPU throughput scales across four TP4 ranks and that the retail hourly rate applies to every GPU. It is an experiment-planning estimate, not a confirmed AMD instance quotation. It assumes continuous load and excludes setup, downtime, storage, network, orchestration, evaluation and support overhead. Confirm the actual four-GPU instance price and billing meter before launching.

The credit is a prototype budget, not the basis for continuous commercial uptime. At the illustrative $5.20/hour TP4 rate, uninterrupted use consumes $100 in about **19.2 hours**. AMD's 30-day validity is the redemption window, not 30 days of continuous four-GPU compute.

## 4. Google Cloud credits are separate

Google Cloud currently advertises $300 for eligible new customers to build a proof of concept. It is a Google Cloud credit, with separate eligibility, billing account and product coverage. It is not automatically transferable to AMD Developer Cloud or redeemable as MI300X GPU credit.

Possible separation:
- AMD $100: MI300X model loading, ROCm/vLLM compatibility, single-GPU benchmark and limited concurrency test.
- Google Cloud credits (only if the account is eligible): API gateway, authentication, metering, usage ledger, job queue, customer dashboard, CI, logs and small control-plane services on eligible Google Cloud products.
- Keep GPU rental, control plane, storage, egress and third-party APIs as separate cost lines.

Official Google offer: https://cloud.google.com/free

Never treat the combined nominal value as $400 of interchangeable GPU compute.

## 5. Product strategy: sell accepted work, not just tokens

Candidate commercial products:

### A. Private inference API
- OpenAI-compatible endpoint for selected open-weight model(s).
- Per-tenant API keys, quota, concurrency limits and rate limits.
- Meter input, cache-hit input, cache-miss input and output separately.
- Customer-configurable retention; encrypted private logs; no training on customer inputs by default unless explicitly agreed.
- Clear model revision, context limits, latency and availability information.

### B. Private Code Agent
- Isolated Git repository analysis and patch generation.
- Build/test/security scans and reproducible TaskReceipts.
- Human-reviewed aggregate pull requests.
- Price by task or subscription with explicit token / runtime allowances.
- Sell an accepted, test-backed change rather than raw generated tokens.

### C. Smart Contract Security Review
- Read-only repository and bytecode analysis.
- Static analysis, dependency and provenance checks, fork/testnet simulation and report generation.
- Human security review before a report is represented as an audit.
- No autonomous deployment, wallet custody, key handling, trading or profit guarantee.

### D. Private Knowledge / RAG
- Tenant-isolated document indexing, retrieval and citations.
- Data minimization, encryption, configurable retention and deletion.
- Price by indexed data, query volume, model use and service tier.

### E. Agent Automation Runtime
- Customer workflows described as typed tasks.
- Capability tokens, tool allowlists, budget ceilings, sandboxing and audit receipts.
- Separate approval gates for publishing, payment, deployment and irreversible actions.

## 6. 24/7 service architecture

A continuous commercial service needs more than a running GPU process:

1. API gateway: authentication, tenant isolation, quotas, abuse protection.
2. Usage ledger: immutable per-request metering and model/version metadata.
3. Scheduler: queue admission based on GPU availability, task class, context length, latency class and budget.
4. Model serving: pinned vLLM/ROCm/model/quantization image and exact model hash.
5. Observability: GPU utilization, memory, queue depth, TTFT, TPOT, tokens/s, error rate and cost per accepted result.
6. Reliability: health checks, graceful draining, restart, backup route and capacity reservation.
7. Customer controls: limits, usage export, API key revocation, retention and incident notifications.
8. Billing: prepaid credits or metered invoice, with rate limiting when balance is exhausted.

Do not advertise 24/7 availability until load, failure, security, billing, support and recovery tests pass. A single GPU is a single point of failure.

## 7. Unit economics formula

Let:
- (G) = GPU rental cost per hour;
- (T) = billable, accepted tokens per hour;
- (U) = realized utilization (0–1);
- (P) = customer price per million billable tokens;
- (F) = payment, storage, network, API, support and operations cost per hour.

Then:
- token revenue/hour = (T × U ÷ 1,000,000 × P);
- gross contribution/hour = token revenue/hour − (G) − (F);
- break-even price/M tokens = ((G + F) ÷ (T × U) × 1,000,000).

Do not equate aggregate benchmark tokens to billable generated output without instrumentation. For code services, track cost per accepted patch / passing task in addition to token accounting.

## 8. Pricing and go-to-market hypotheses

Test several packaging options rather than choosing a fixed public price from a GPU benchmark:
- pay-as-you-go inference with separate input/output rates;
- subscriptions with quotas and transparent overage;
- project pricing for code and smart-contract review;
- private deployment / dedicated instance for customers who need isolation or predictable capacity.

Differentiation should focus on private execution, reproducibility, capability-limited agent actions, audit receipts, model choice, and verified work. Token price alone is not a durable moat.

Use the current DeepSeek API pricing page as a market reference, not as our revenue forecast: https://api-docs.deepseek.com/quick_start/pricing/  
It lists DeepSeek-V4.1-Flash-1214 and distinct input cache-hit, input cache-miss and output rates. Recheck before publishing prices.

## 9. Stablecoin settlement

First version should invoice the customer's ordinary software / inference service in fiat terms and optionally accept stablecoin settlement through a qualified, appropriately authorized payment provider.

Record invoice ID, amount, token, network, transaction hash, quote / FX timestamp, fee, confirmation status, refund policy and accounting treatment.

Do not issue a proprietary stablecoin, custody customer assets, run an exchange, bridge assets, offer yield or transmit assets on behalf of customers in this MVP. Those are different product and regulatory perimeters.

For an EU/Latvia-facing business, obtain a written MiCA/CASP classification before professionally providing crypto-asset services. Latvijas Banka states that legal persons professionally providing crypto-asset services must be appropriately authorized under the EU framework.

Reference: https://www.bank.lv/en/operational-areas/licensing/crypto-asset/crypto-asset-service-providers

## 10. AMD credit experiment plan (proposal only)

If AMD approves the credit and an owner-approved execution manifest unfreezes the repo, allocate the credit to produce evidence, not to promise a production service:

- 10%: environment setup, model artifact verification, ROCm/vLLM boot and smoke tests.
- 20%: reproducible correctness and quality baseline; validate output and code-task evaluations.
- 35%: controlled throughput / concurrency sweep; report the full latency-throughput frontier.
- 20%: long-context, cache, failure, restart and thermal / quota behavior.
- 10%: usage metering, request accounting and service load simulation.
- 5%: final evidence export, shutdown, data cleanup and invoice reconciliation.

This split is only a suggested experiment budget. If model loading or compatibility fails, stop and preserve the remainder rather than spending the credit on uninformative runs.

Before shutdown: export logs, benchmark JSON, hashes and TaskReceipts to approved persistent storage; confirm storage billing; destroy the GPU instance rather than merely powering it off. Never rely on ephemeral VM data as the only copy.

## 11. Acceptance gates before selling inference

- Reproduce the exact MI300X benchmark on the target checkpoint and runtime.
- Publish separate input/output/cache metrics and p50/p95/p99 latency.
- Demonstrate a stable load test and failure recovery.
- Verify model licence, runtime licences, provider terms and customer-data processing terms.
- Implement per-tenant isolation, secret boundaries, quota and abuse controls.
- Measure cost per million accepted output tokens and cost per accepted task.
- Demonstrate billing accuracy and payment reconciliation.
- Complete security review and legal classification of the payment flow.
- Reserve capacity and a tested backup path before committing to an SLA.

## 12. Current execution boundary

This is research and product documentation only. No credit was claimed or redeemed, no GPU launched, no inference workload run, no customer sold service, no API exposed, no wallet/payment connected and no transaction executed. PR #127 FROZEN remains in force: zero workers, zero inference requests, zero spend, GPU launch disabled, payment and wallet operations disabled. Implementation requires explicit owner approval and a new versioned GoalContract / execution profile.
