# Krypton Riga / EU Compute Access, Vendor-Neutral Compute OS & X Launch Plan

**Status:** Draft planning contract, 2026-12-03  
**Parent:** Miniature PR #64 (capital, CUDA/ROCm and compute governance)  
**Product owner:** Krypton / Miniature control plane  
**Purpose:** Turn the existing NVIDIA/AMD compute-governance work into a realistic Riga-based access, qualification, funding and go-to-market workstream.

## 1. Executive decision

Krypton should be a vendor-neutral AI compute control plane, not a new hardware operating system and not a claim that it owns NVIDIA or AMD infrastructure.

- Reuse the existing Krypton Task DAG, scheduler, leases, budgets, evaluator and usage/evidence ledger.
- Support NVIDIA CUDA and AMD ROCm through separate, version-pinned node/runtime adapters.
- Use Linux on enrolled compute nodes. Kubernetes is an optional later multi-node placement substrate; it is not required for a single-node or hosted-API MVP.
- Prefer eligible, approved EU AI Factory access and documented credits before paid GPU rentals.
- Keep hardware provisioning, grant applications, paid compute and advertising behind separate human approvals.

This document is a plan and evidence contract. It does not provision GPUs, secure funding, establish vendor partnerships, submit applications, or publish advertisements.

## 2. Riga and Latvia: verified EU access routes

### AIFA-LAT / Latvia AI Factory Antenna

The European AI Factory network includes a Latvia antenna. The CORDIS project record identifies AIFA-LAT (grant agreement 101262604), coordinated by Riga Technical University, running from 1 July 2026 to 30 June 2029, with total project cost €7,727,490 and EU contribution €3,863,745.03.

Krypton should approach the Latvian antenna as an ecosystem/onboarding and technical-support route, not assume that the grant budget is a cash grant available to Krypton.

Actions:
1. Identify the current AIFA-LAT contact and published service catalogue.
2. Ask about SME/startup onboarding, model-porting support, GPU access routes, data residency, application windows and eligibility.
3. Prepare a short technical dossier: Latvian/EU entity details, use case, model and workload, data classification, expected GPU-hours, storage/network needs, impact and evaluation plan.
4. Record the response and the exact programme/call before representing access as available.

### EuroHPC AI Factories / LUMI

EuroHPC AI Factory access calls can provide compute time free of charge to eligible applicants, subject to the specific call, technical/peer review and access policy. Latvia is listed among eligible countries for relevant access routes; eligibility of the applicant and workload must still be checked against each call.

The LUMI AI Factory publishes:
- Playground access: up to 5,000 GPU-hours on the AMD MI250X partition for eligible EU-based startups/SMEs, for 1–3 months, free for eligible civilian/innovation use.
- Large-scale access: more than 50,000 GPU-hours, potentially up to much larger allocations and up to 12 months, following eligibility and technical/peer review.

These are application pathways, not guaranteed allocations. The hardware described here is MI250X; it is not evidence of an available MI300X. Availability of specific partitions can change and must be confirmed before an application names a target system.

For every application, store the call URL, call revision/date, applicant eligibility evidence, requested hours, approved hours, allocation period, eligible costs, reporting duties and decision receipt. Never book unapproved GPU-hours as committed capacity.

### Latvia AI Gigafactory Northern initiative

LIAA reported on 20 November 2026 that Latvia is included in the Northern European AI infrastructure initiative and that the consortium intended to participate in the EuroHPC AI Gigafactory competition. The Latvian government had allocated up to €15 million over five years to reserve AI compute capacity for public-sector needs.

The EuroHPC Gigafactory tender deadline was 12 November 2026; selection is expected in early 2027. This is a consortium/infrastructure procurement route, not an open individual grant for Krypton and not a presently confirmed GPU allocation. Krypton may explore supplier, software, workload or ecosystem-partner participation only through a legitimate published route and a written partner response.

## 3. NVIDIA + AMD Compute OS architecture

### Control-plane ownership

Miniature remains the sole owner of:
- Task DAG and scheduler;
- node admission, leases, fencing and worker lifecycle;
- budget governor and spend approval;
- task cancellation and lease expiry;
- independent evaluation and integration queue;
- canonical usage, cost and evidence ledger.

Do not create another scheduler, agent ledger, provider router or billing authority in a GPU adapter.

### Node and runtime adapters

Define typed contracts:
- `NodeIdentity`: host identity, OS image, region, operator and attestation reference;
- `AcceleratorCapability`: vendor, device model, device count, memory, architecture and driver/runtime versions;
- `RuntimeProfile`: CUDA or ROCm, framework/engine version, container digest, model revision and tokenizer hash;
- `WorkloadRequirements`: model compatibility, memory, precision, throughput/latency class, data region and security constraints;
- `ComputeQuote`: provider, SKU, region, price unit, quote timestamp/expiry, included storage/network and source evidence;
- `ComputeLeaseReceipt`: approved hours, actual start/end, usage counters, cost receipt and teardown evidence.

NVIDIA lane: preserve native CUDA, driver and Nsight artifacts.  
AMD lane: preserve native ROCm, driver and ROCprofiler artifacts.  
Normalize only metrics with demonstrably comparable definitions and units. Retain original files, hashes, tool versions and collection metadata.

PyTorch is an optional workload/framework adapter, not the operating system or scheduler. Kubernetes may later schedule across enrolled Linux nodes using vendor device plugins; a single GPU qualification does not require Kubernetes.

### Admission and safety

- Unknown device identity, runtime compatibility, price, region or authorization means DENY.
- No firmware, BIOS, BMC, voltage, clock or driver mutation by an agent.
- No automatic cloud provisioning, paid rental, grant commitment or provider activation.
- Every paid lease requires a human-approved provider/SKU/region/quote, maximum hours, maximum USD, expiry and kill switch.
- Start with mocked node adapters and offline tests; then read-only inventory; then explicitly approved qualification on a real node.
- Keep production/live execution disabled by default.

## 4. Qualification and evidence gates

1. **G0 — Contract tests:** typed schemas, deterministic capability matching, invalid/unknown input refusal and fake-node tests.
2. **G1 — Inventory:** read-only device and runtime discovery on an explicitly enrolled machine; retain native vendor output.
3. **G2 — Compatibility:** exact model revision, tokenizer hash, container digest, framework/engine commit, driver and runtime matrix.
4. **G3 — Benchmark:** separate prefill, cached input, uncached input and committed output; record quality, latency, throughput, GPU-hours and total cost per accepted task.
5. **G4 — Independent evaluation:** clean-checkout reproduction, correctness checks, mutation/property tests where relevant and signed evidence manifest.
6. **G5 — Paid capacity:** only after quote review and explicit spend approval.

Never equate raw token throughput, GPU count, theoretical peak or provider marketing figures with accepted coding-task goodput. No 30M device-hour portfolio target is a funded allocation or spend authorization.

## 5. Funding and capital-readiness tracks

Keep these tracks separate in the project ledger:

- **EU compute access:** EuroHPC/AIFA-LAT allocations are access time and support, not unrestricted cash.
- **Latvian business support:** check current LIAA/ALTUM and EU structural-fund calls for the actual applicant, activity, eligible costs, co-financing and deadlines. Do not rely on expired digitisation calls.
- **EU R&D programmes:** match Horizon Europe/Digital Europe/EIC opportunities to the entity, consortium, TRL, work programme and required co-funding.
- **US federal R&D:** SBIR/STTR and agency programmes require a qualifying US small-business applicant and programme-specific ownership, work-location, PI and other eligibility conditions. A Latvian company is not automatically eligible.
- **Private investment/debt:** separate primary equity proceeds, secondary share-sale proceeds, secured borrowing and customer revenue. No valuation, loan capacity or share collateral value is assumed.

Deliverable: a dated opportunity register with official call source, deadline, applicant eligibility, eligible costs, co-funding, required partners, evidence gaps, owner and next decision. Draft applications only; submission and legal representations require owner approval.

## 6. X marketing and public launch

Reuse the existing marketing work package in Issue #54. Do not create a second marketing agent or advertising spend ledger.

### Positioning

Krypton: **one control plane for AI agents and heterogeneous compute** — connect approved repositories, coordinate bounded coding/research workers, route workloads to compatible NVIDIA/AMD or eligible EU compute, and measure cost per accepted task.

Proof-led content pillars:
1. Repo → agent swarm → reviewed Draft PR (show a real, redacted demo).
2. CUDA + ROCm interoperability (show actual compatibility tests, not vendor endorsement).
3. EU compute access (explain eligibility and review; never promise free/unlimited capacity).
4. Voice/video → transcript → reviewed task (only with consent and redaction).
5. Cost and quality benchmarks (publish methodology, hardware, model, sample size and limitations).

### Draft launch sequence

- Prepare a concise landing page and product demo.
- Create 3–5 short video variants with captions in English and Russian; Latvian localization can follow.
- Publish organic X posts only after product-owner review and proof links are available.
- Prepare an X Ads campaign draft with audience, geography, objective, creative, landing page, tracking and a hard daily/lifetime budget.
- Ads remain paused until a human approves the exact campaign and payment method.
- Measure qualified visits, demo requests, connected repositories, accepted tasks and cost per qualified lead—not impressions alone.

### Safe claims

Allowed when evidenced: “supports CUDA and ROCm adapters,” “designed to use eligible EU AI Factory access,” “Draft PR workflow,” and measured benchmark results with their exact test conditions.

Do not claim NVIDIA/AMD partnership or endorsement, guaranteed grant awards, guaranteed access to free compute, unlimited agents/tokens, a fixed percentage cost reduction, guaranteed fundraising, or an unsupported company valuation.

## 7. Agent work packages

| Agent | Bounded assignment | Acceptance evidence |
|---|---|---|
| EU Access Researcher | AIFA-LAT, EuroHPC/LUMI, current calls and eligibility | Dated official-source register; no inferred allocation |
| CUDA Adapter Engineer | NVIDIA inventory/runtime/profiler contract | Mock tests and native artifact manifest |
| ROCm Adapter Engineer | AMD inventory/runtime/profiler contract | Mock tests and native artifact manifest |
| Compute OS Integrator | Shared capability/quote/lease contracts over existing DAG | Contract tests; no second scheduler |
| Funding Analyst | Latvia/EU/US opportunity matrix | Eligibility and deadline evidence per call |
| X Campaign Producer | Landing-page outline, post drafts and ad variants | Evidence-linked copy; campaign remains paused |
| Independent Evaluator | Reproduce contracts and audit claims | Clean-checkout report and claim-to-evidence matrix |

All agents receive a bounded task packet with base SHA, file scope, dependencies, budget, time limit, acceptance tests and cancellation path. Agents may prepare drafts and evidence; they cannot submit applications, provision resources, spend, publish, sign or merge.

## 8. Official sources checked on 2026-12-03

- EuroHPC AI Factories overview: https://www.eurohpc-ju.europa.eu/ai-factories_en
- EuroHPC AI Factory access FAQ: https://www.eurohpc-ju.europa.eu/ai-factories/faqs-ai-factories_en
- LUMI AI Factory playground access: https://lumi-ai-factory.eu/playground-access-to-lumi-ai-factory/
- LUMI AI Factory large-scale access: https://lumi-ai-factory.eu/large-scale-access-to-lumi-ai-factory/
- AIFA-LAT CORDIS project record: https://cordis.europa.eu/project/id/101262604
- LIAA Northern AI infrastructure update (20 November 2026): https://liaa.business.gov.lv/en/news/liaa-latvias-ai-project-could-open-new-opportunities-latvian-technology-and-engineering
- EuroHPC AI Gigafactories call (30 July 2026): https://www.eurohpc-ju.europa.eu/eurohpc-joint-undertaking-launches-ai-gigafactories-call-2026-07-30_en
- Existing Krypton X marketing work package: https://github.com/BobIvans/miniature-infrence/issues/54

## 9. Definition of done

- AIFA-LAT and LUMI access routes are documented with dated eligibility and application evidence.
- The Compute OS contracts reuse Miniature's canonical scheduler, leases, budgets and evidence ledger.
- CUDA and ROCm native evidence is retained without false metric equivalence.
- Mock-node tests pass; no live hardware or spend is implied.
- Funding opportunities have verified applicant eligibility and deadlines.
- X copy and campaign drafts link to reproducible product evidence and remain unposted/unfunded pending approval.
- Independent evaluator confirms every status claim.
- This PR remains Draft until implementation owners accept the contracts and all required review gates pass.

**Non-goals:** hardware manufacturing, replacement for Linux/Windows, automatic grants, automatic cloud/GPU provisioning, autonomous ad spend, vendor exclusivity, securities solicitation, borrowing, or automatic merge.
