# Стоимость inference, evidence для финансирования и снижение капитальных затрат
## Miniature Inference — technical finance work package (RU), 2026-12-02

**Назначение:** дать финансовой модели из Studious Pancake #724 проверяемые измерения по inference: cost per accepted task, cash compute cost, utilisation, качество результата и фактически использованная non-cash support. Этот документ — технический companion, а не кредитная заявка и не прогноз оценки компании.

**Canonical owner:** Miniature Inference owns task DAG, budget governor, event/task ledger, inference usage/cost and quality receipts, benchmark harness and independent evaluator. Studious Pancake supplies read-only SHA-bound RepoIntel context and its own Web3 market/capital evidence.

## 1. Не создавать второй cost ledger

Переиспользовать существующие контракты и evidence:
- `docs/benchmarking/BENCHMARK_CONTRACT.md` — token counters, benchmark identity, cost accounting and cost per accepted task;
- `docs/operations/300M_TOKEN_BUDGET_PLAYBOOK.md` — per-task/run budget and run receipts;
- `docs/roadmap/INFERENCE_EVIDENCE_AND_GOODPUT_WORKSTREAMS.md` — INF-076 accepted coding-task goodput and cost-per-accepted-task comparison;
- `docs/architecture/AGENT_WORKSPACE_PROTOCOL.md` — canonical task/decision ledger, budgets, estimates and receipts;
- PR #19 — approval-gated MI300X measurement, where the GPU is physically present and the operator explicitly authorises the benchmark.

Do not create a second scheduler, usage ledger, benchmark harness, evaluator, finance CRM or RepoIntel graph. The finance pack is a projection/export from canonical immutable task/run receipts.

## 2. Что должно попадать в evidence receipt

Each run/task receipt should identify the exact workload and economic basis. Reuse an existing canonical field where one already exists; add only missing fields after a separate implementation task confirms the owner and interface.

### Workload and quality identity
- task/run ID, task class, tenant-safe reference and accepted/rejected/blocked state;
- repository/model/runtime/container/engine revision and workload-manifest SHA;
- exact GPU SKU/count, device attestation where applicable, region, host class and provider;
- input tokens, cached-input tokens, uncached prefill, committed output, code-output subset, retries and tool/model call counts;
- wall time, queue time, GPU time, utilisation, output TPS, p50/p95/p99 latency and failures;
- deterministic tests, independent evaluator result, reviewer effort and accepted-artifact hash.

### Cost and price provenance
- provider, SKU, region, currency, unit price, billing unit, billing minimum, quote/invoice ID and checked-at timestamp;
- actual billed GPU/CPU hours, storage, network/egress, load balancer, API/model charges, taxes and other invoiceable items;
- cold-start, failed-run waste, retries, idle time billed, reserved-capacity commitment and cancellation/teardown time;
- engineering/ops/review cost as a separately declared allocation, not silently hidden inside GPU cost;
- status for every monetary field: `QUOTED`, `CONTRACTED`, `INVOICED`, `PAID`, `UNPRICED` or `NOT_APPLICABLE`.

Missing provider price, unsupported billing field or unverified usage must remain `UNPRICED` / `UNKNOWN`, never silently become zero.

## 3. Считать cash cost, support value и accepted work отдельно

Primary operational KPI:

`cost_per_accepted_task = (cash_inference + cash_GPU/CPU + storage/network + tools + allocated_worker/ops + independent_review + failed_attempts_and_rework) / independently_accepted_tasks`

Rules:
1. Rejected, failed, retried and unaccepted work stays in the cost numerator; it does not enter the accepted-task denominator.
2. Acceptance comes from the independent evaluator and required tests, not from worker self-report or raw output token count.
3. Report both the total cost and its components. Do not mix input, cache, prefill, output or reasoning counters.
4. Calculate direct cash cost separately from an economic shadow price for free allocations.
5. Calculate cost per accepted task both before and after restricted discounts/credits, without counting one reduction twice.
6. If actual task acceptance is unavailable, report cost per run/token and label accepted-task economics `UNAVAILABLE`.

### Non-cash support projection

For each grant, AI Factory allocation or provider credit, record in the existing evidence system:
- programme/provider and source URL;
- application status, decision/award reference, award date, eligible service/SKU and allowed use;
- amount/quantity and currency/unit, start/end/expiry, geography and resource constraints;
- co-financing, reimbursement timing, VAT and reporting duties;
- actual usage drawn, actual cash invoice displaced and remaining balance.

Keep distinct states: `PLANNED`, `SUBMITTED`, `AWARDED`, `CONTRACTED`, `ALLOCATED`, `USED`, `REIMBURSED`, `EXPIRED`, `REJECTED`. A submitted application or advertised programme cap is not funding. A grant is cash only when actually paid/reimbursed; a compute credit is usage capacity, not cash.

## 4. Free compute before buying a fleet

The official EuroHPC AI Factories pages describe no-cost access time through their access calls. Latvia is included in the eligible-country list in the EuroHPC FAQ. The main access modes are:
- **Playground:** entry-level SMEs/startups and smaller AI allocations; continuously open/rolling access, with short 1–3 month allocations.
- **Fast Lane:** SMEs/startups familiar with HPC; medium allocations of up to 50,000 GPU-hours for up to 3 months, subject to technical assessment.
- **Large Scale:** industrial-innovation workloads requiring more than 50,000 GPU-hours; expert review and scheduled cut-offs.

This is not a promise of an MI300X allocation. The selected AI Factory must confirm system, accelerator, storage, environment, queue, support and call eligibility. Access time may be free while transfer, storage, adaptation, engineering, or other costs remain.

### Required comparison
Run an equivalent pinned workload on an allocation and on the paid alternative:
- same task set, acceptance criteria, model/runtime where supported, quality threshold and evaluator;
- measured accepted tasks, time, GPU-hours, actual billed cost, storage/egress, queue time and migration cost;
- cost avoided = paid cost genuinely displaced minus incremental allocation/migration/storage/egress costs;
- no claim of benefit before award, actual use and an accepted result.

Do not design the product around one free vendor or silently assume the AI Factory exposes MI300X/gfx942.

## 5. Finance-ready export — what a lender or grant evaluator can verify

Export from immutable canonical receipts, with source hashes and a clear reporting period:
1. workload manifest, model/runtime/GPU attestation and reproducibility references;
2. aggregate input/output/cache usage, GPU-hours, utilisation, latency, failures and accepted-task counts;
3. cost-per-accepted-task by workload class and customer/tenant-safe cohort;
4. invoices, paid usage, credits/allocations drawn and grant reimbursement evidence as separate totals;
5. gross margin per paid product, customer concentration, paid-pilot receipts, renewal/retention and support cost;
6. capacity purchased vs used vs sold, reserved-capacity commitments, idle cost and forecast scenario;
7. all unknown, unpriced or non-reproducible fields listed as blockers, not filled with estimates.

Do not export private source code, raw prompts, credentials, private customer data or unconsented recordings into a funding pack. Prefer redacted aggregate receipts and independently reproducible hashes.

## 6. Unit-economics decision model

Keep these metrics distinct:

`cash_cost_per_gpu_hour = invoiced_compute_cost / invoiced_GPU_hours`

`effective_cost_per_sold_GPU_hour = total_fixed_and_variable_compute_cash_cost / sold_GPU_hours`

`cost_per_1M_committed_output_tokens = attributable_cash_cost / (committed_output_tokens / 1_000_000)`

`cost_per_accepted_task = total_attributable_cash_cost / independently_accepted_tasks`

`gross_margin = (recognised_revenue - attributable_delivery_cost) / recognised_revenue`

A GPU-hour rate alone is not the price of an accepted code change. Report capacity and goodput with quality; don't market a throughput target as accepted output or revenue.

A paid reserved-capacity offer must be priced from measured delivery cost, support/review costs, realistic utilisation, taxes and SLA/availability exposure. Avoid selling a utilisation assumption that has not been measured. Customer prepayment is cash accompanied by delivery/refund obligations; recognise revenue under applicable accounting treatment.

## 7. Implementation-ready acceptance criteria for a future code PR

The implementation task must first inspect the existing canonical schemas and choose the existing owner; this document does not authorise a parallel implementation.

- Offline fixtures cover fully priced, partially priced and `UNPRICED` receipts.
- Replay is deterministic, idempotent and hash-bound to workload, price evidence and task outcome.
- Cost calculator separates cash charges, restricted credits, grants, shadow price, engineering allocation and customer receipts.
- No double counting between a vendor credit and the invoice it offsets; no double funding of an eligible invoice or employee hour.
- Failed attempts and rework are included in numerator; only independently accepted tasks enter denominator.
- Missing prices/usage do not become zero; missing acceptance does not become PASS.
- Finance export redacts tenant-sensitive information and secrets by construction.
- Independent evaluator owns acceptance tests; implementation owner cannot approve its own result.
- Tests use deterministic local/offline receipts only. No cloud VM, paid provider call, GPU job or application submission.

## 8. Связь с корпоративным планом финансирования

The business-level funding ladder, grant eligibility, ALTUM comparison, debt-service formulas and lender data-room checklist belong to Studious Pancake #724:
`docs/roadmap/CAPITAL_EFFICIENCY_AND_LENDER_READINESS_RU_2026-12-02.md`

The two responsibilities are deliberately separate:
- Miniature Inference proves inference economics and produces cost/quality evidence.
- Studious Pancake preserves SHA-bound RepoIntel and Web3 research/capital evidence.
- The master roadmap links both outputs; it does not create another financial ledger.

## 9. Official references checked 2026-12-02

- EuroHPC AI Factories Playground: https://www.eurohpc-ju.europa.eu/ai-factories/ai-factories-access-modes/playground-access-ai-factories_en
- EuroHPC AI Factories Fast Lane: https://www.eurohpc-ju.europa.eu/ai-factories/ai-factories-access-modes/fast-lane-access-ai-factories_en
- EuroHPC AI Factories Large Scale: https://www.eurohpc-ju.europa.eu/ai-factories/ai-factories-access-modes/large-scale-access-ai-factories_en
- EuroHPC AI Factories FAQ: https://www.eurohpc-ju.europa.eu/ai-factories/faqs-ai-factories_en

**No grant application, account, GPU allocation, cloud VM, provider activation, paid spend, credit request, loan or merge is performed by this documentation change.**
