# Krypton Capital, CUDA/ROCm Evidence и 30M Accelerator-Hour Governance

**Дата проверки:** 2026-12-03  
**Owner:** Miniature Inference / Krypton  
**Parent:** Repo → Agent Swarm PR #57, затем master roadmap PR #38  
**Cross-repo dependency:** Studious Pancake RepoIntel PR #723 (Draft/unmerged; not production-ready)  
**Status:** architecture, compliance gates and implementation work packages only

## 0. Executive decision

Krypton должен объединять AI engineering, GPU evidence, capital-readiness и repo automation под одним control plane, но не смешивать юридические/финансовые полномочия с управлением вычислениями.

Эта спецификация вводит единые политики и измерения для пяти независимых контуров:

1. CUDA/NVIDIA profiler evidence.
2. ROCm/AMD profiler evidence.
3. Vendor-neutral Compute OS и workload/runtime adapters.
4. Resumable GitHub task execution для больших инженерных целей.
5. U.S. non-dilutive funding, private-equity/equity readiness и IP licensing governance.

**Не является обещанием:** бесплатных миллиардов долларов, государственного гранта, инвестиции, публичной оценки startup, подписанного AMD/NVIDIA partnership, 30M реально доступных GPU-hours, совместимости любого CUDA binary с AMD или автоматической продажи shares.

Документы и автоматизация могут подготовить evidence и заявки. Только уполномоченные люди и контрагенты могут делать юридические representations, получать awards, принимать инвестиции, заключать договоры, продавать акции, утверждать расходы или активировать GPU capacity.

## 1. Product and ownership boundaries

### 1.1 Miniature Inference — Krypton control plane

Единый владелец:
- GoalContract и Task DAG;
- task admission, priorities, leases, fencing и retries;
- worker dispatch и provider/model routing;
- execution budget, spend intents и usage ledger;
- ChangeIntent и фактическая проверка diff;
- artifact/evidence receipts;
- независимый evaluator;
- единственная integration queue и approval-gated release.

Reuse canonical owners:
- #36 — agent shell and task control plane;
- #25 — canonical memory, provenance and retrieval;
- #22 — provider usage/cost ledger;
- #31 — spend/payment approval;
- #28 — model and workload benchmark;
- #53 — AMD/NVIDIA node adapters;
- #55/#56 — repo, Chrome, two-repo and ChatGPT task intake;
- #57 — ChatGPT Repo-to-Swarm integration contract.

Нельзя создавать второй scheduler, второй memory DB, второй billing ledger, второй RepoIntel graph или альтернативную merge authority.

### 1.2 Studious Pancake — RepoIntel and Web3-domain producer

Studious remains canonical owner for its repository intelligence and Web3/flashloan domain:
- repository snapshot and manifest;
- source parser/symbol/import graph;
- SCC, dependency and impact context;
- coverage and history/delta;
- evidence capsules pinned to exact source SHA;
- separate Web3 protocol, asset, lender, quote and paper evidence.

Miniature consumes an accepted read-only RepoIntel interface. It does not copy source graph/parser/SCC/context-pack code and does not receive signing, sender, borrowing, trading, transaction or spend authority.

PR #723 is a candidate producer contract only. At the observed head on 2026-12-03 it remains Draft/unmerged and the repository-verification workflow has two package-contract failures. Until the Studious owner fixes and verifies its dependency closure, the consumer is fixtures-only / BLOCKED_NOT_READY.

## 2. CUDA and ROCm profiler evidence products

### 2.1 NVIDIA lane

Use official NVIDIA profiling outputs from owned workloads:
- Nsight Compute CLI (ncu) for per-kernel execution and hardware counter evidence;
- retain original .ncu-rep report;
- retain command line, sections, target application, profiler version and collection mode;
- produce CSV views from imported reports, including raw/details/session pages where useful;
- optionally capture Nsight Systems timeline evidence as a separate artifact class.

An example workflow for an already collected report is conceptually:

    ncu --import <profile.ncu-rep> --page raw --csv

The parser must not assume every metric is present or that every GPU architecture exposes the same counters. Preserve unit, scope, instance, replay mode and collection warnings.

### 2.2 AMD lane

Use ROCprofiler-SDK / rocprofv3 on owned ROCm workloads:
- default to the native .rocpd SQLite artifact for full-fidelity capture;
- preserve the original database and hash;
- create CSV/trace views through rocpd conversion;
- preserve rocprofiler, ROCm, driver and AMD SMI versions;
- record unsupported counters and capture errors.

An illustrative conversion is:

    rocprofv3 -- <application>
    rocpd convert -i <capture>_results.db --output-format csv

Do not rely on direct rocprofv3 CSV as a universal durable format: current ROCprofiler documentation warns direct CSV/PFTrace/OTF2 generation is deprecated for some features and recommends native rocpd followed by conversion.

### 2.3 Normalized evidence schema

Keep native and normalized namespaces side by side:

- EvidenceEnvelope: evidence_id, task_id, run_id, tenant_id, source_sha256, artifact_sha256, captured_at, consent_grant, retention_class.
- HardwareIdentity: vendor, product, architecture, PCI IDs, physical device count, HBM/VRAM, topology, firmware where exposed.
- SoftwareStack: OS, kernel, driver, runtime, compiler, profiler, container image digest, libraries, model/weights revision.
- Workload: application commit, model, tokenizer, input shape, batch, concurrency, precision, sequence lengths, launch parameters.
- MetricSample: native_metric_id, native_metric_name, normalized_metric_id optional, raw_value, unit, aggregation, scope, device/instance, start/end timestamps, validity.
- ResultQuality: complete/partial/unsupported/failed, warnings, missing fields, sampling/replay effects, error receipts.
- Outcome: correctness, latency percentiles, output TPS, total TPS, memory, energy/power if supported, cost per accepted task.

**Unknown is not zero.** Missing metric, unsupported counter, different measurement scope or mismatched kernel must remain explicit.

Cross-vendor metrics may be grouped by a normalized concept (e.g. elapsed time or bytes transferred) only where definitions and scope genuinely match. Do not equate vendor-specific occupancy, cache, wave/warp, instruction or counter names without a documented mapping and test.

### 2.4 AI-assisted analysis

The AI may:
- summarize a selected report section;
- identify slow kernels and anomalous metrics;
- explain profiler warnings;
- propose a local code change or test;
- prepare an isolated patch and reproduce the measurement.

It may not:
- modify or decompile proprietary vendor SDK binaries;
- bypass vendor licence restrictions;
- convert a profiler report into a claim of source-level compatibility;
- change a benchmark baseline, hide failed trials or fabricate metric values;
- self-approve its optimisation.

Every suggestion points to exact artifact hash, report section, kernel/dispatch and source SHA. Implementation and independent evaluation remain separate.

## 3. Two interoperable software products, not a competitor non-compete

Krypton may package two separately versioned adapters under one application:

- Krypton NVIDIA/CUDA Evidence Adapter.
- Krypton AMD/ROCm Evidence Adapter.

They share common interfaces, task orchestration, reports and customer workflows. They retain separate vendor runtimes, dependencies, native metrics and hardware qualification.

### 3.1 Preferred agreement structure

If third parties or vendors participate, use counsel-reviewed:
- non-exclusive SDK/API and compatibility licences where permitted;
- integration or co-development statements of work;
- background-IP and newly-developed-IP schedules;
- patent grants with defined field, territory, term and termination;
- narrow confidentiality and security disclosure clauses;
- attribution, trademark and benchmark-publication permissions;
- warranty, indemnity, liability, export-control and support terms;
- explicit ownership of customer code, generated patches and benchmark artifacts.

### 3.2 Prohibited agreement pattern

Do not draft a "non-compete" that allocates customers, territories, prices, capacity, markets or future product decisions between competitors. Do not coordinate bids, prices, output, customer assignments or refusal to supply. Do not exchange competitively sensitive roadmap/pricing/customer information outside counsel-approved safeguards.

FTC guidance distinguishes potentially beneficial competitor collaboration from agreements that stop firms competing; price fixing, bid rigging and market division are especially serious antitrust risks. Every real collaboration needs U.S. antitrust counsel review.

No statement may imply AMD, NVIDIA or any upstream project has endorsed Krypton unless a signed authorization exists.

## 4. PyTorch, CUDA, ROCm and Kubernetes architecture decision

### 4.1 PyTorch

Treat PyTorch as a supported AI workload framework and runtime adapter, not as the hardware control plane:
- maintain separate tested CUDA and ROCm environments;
- pin PyTorch, Python, compiler, CUDA/ROCm, driver and image versions;
- verify exact GPU/model/operator support for every profile;
- support native CUDA/HIP/Triton and other workloads that do not use PyTorch;
- do not make PyTorch mandatory for non-ML repository tools, profiler parsing or generic GPU inventory.

PyTorch distributions expose distinct CUDA and ROCm choices. A supported PyTorch package is not proof that every model, custom kernel or GPU architecture is compatible.

### 4.2 Kubernetes

Kubernetes is a later deployment and placement layer, not a GPU driver or universal chip operating system.

Phase 0–1 (single node / qualification):
- keep the existing safe local supervisor and process/container boundaries;
- use vendor-specific pinned host drivers and runtime images;
- collect inventory and run mock admission tests;
- no Kubernetes cluster is necessary for the first one-GPU proof.

Phase 2 (multi-node / multi-tenant):
- use Kubernetes device plugin or Dynamic Resource Allocation contracts;
- NVIDIA GPU Operator for NVIDIA node pools;
- AMD GPU Operator for AMD node pools;
- pin each node's OS, driver, runtime, operator, device plugin and container image;
- maintain separate vendor node pools and expose normalized capability records to the Krypton scheduler.

One Krypton API may place jobs across both vendor pools. It must not pretend to combine AMD HBM and NVIDIA VRAM into one shared hardware memory pool.

### 4.3 Decision

- PyTorch: include as an optional workload/runtime family now, but do not require it for the control-plane MVP.
- Kubernetes: define the adapter contract now; defer production cluster implementation until multi-node or multi-tenant demand and test infrastructure exist.
- CUDA and ROCm: separate independently qualified runtime profiles.
- Krypton: one vendor-neutral control plane, not a third vendor runtime.

## 5. Thirty-million accelerator-device-hour portfolio scenario

### 5.1 Define the unit

Use accelerator-device-hour as the accounting unit: one physical accelerator device allocated for one elapsed hour. Do not mix it with node-hours, host-hours, GPU-hours per server, token-hours or model-hours. If vendor SKU exposes a multi-device accelerator card/module, record both physical board count and accelerator devices and pin the selected accounting convention.

### 5.2 Scenario arithmetic (not a quote)

A public cloud GPU price index dated 2026-12-02 listed an MI300X median/observed price of about $2.59 per GPU-hour and an H100 SXM median of about $3.73 per GPU-hour. At those illustrative rates:

- 30,000,000 × $2.59 = $77,700,000 GPU time.
- 30,000,000 × $3.73 = $111,900,000 GPU time.

These are simple multiplication scenarios, not provider quotes, availability guarantees or complete TCO. They omit storage, CPU, network, egress, orchestration, idle reservations, redundancy, tax, support and engineering operations. Actual pricing varies by provider, region, contract, reservations and time.

Continuous capacity equivalents:
- 1 device 24/7: approximately 3,425 years to consume 30M device-hours.
- 1,000 devices 24/7: approximately 3.42 years.
- 10,000 devices 24/7: approximately 125 days.

Therefore 30M device-hours is a long-horizon portfolio ceiling and commercial scale scenario, not an MVP deliverable or an immediate one-card benchmark target.

### 5.3 Enforced zero-unless-funded policy

Machine-readable defaults:

    portfolio_ceiling_accelerator_device_hours = 30000000
    approved_paid_accelerator_device_hours = 0
    approved_cloud_spend_usd = 0
    funded_capacity_state = UNFUNDED_PORTFOLIO_CEILING
    paid_compute_admission = DENY

The 30M ceiling is a maximum accounting boundary only. It never grants permission to rent GPUs or incur a bill.

Every actual lease requires a separately approved ComputeSpendIntent:
- tenant, project and task IDs;
- exact provider, SKU, region, device count and pricing unit;
- quote timestamp and expiry;
- maximum device-hours and USD;
- cost inclusions/exclusions and overage policy;
- exact workload, image/model digest and data route;
- owner approver and evidence;
- stop deadline, kill switch and unused-capacity release behavior.

The admission service checks task, project, provider and aggregate budgets atomically. Any missing price, unknown billing unit, expired quote, over-cap allocation or absent approval fails closed.

### 5.4 Current campaign boundary

The active qualification scope remains the existing single-MI300X / $100-credit lane already documented in the project. This PR does not enlarge it, activate another SKU, authorize paid GPU rentals or turn the 30M-hour scenario into a spend instruction.

## 6. U.S. capital readiness: grants, contracts and equity are different instruments

### 6.1 Non-dilutive grants and R&D awards

SBIR/STTR were reauthorized by the Small Business Innovation and Economic Security Act on 2026-04-13 through 2031-09-30. DOE's Fall 2026 topic notice describes more than $200M in opportunities across 25 topics and multiple phases. That is a competitive programme pool across opportunities, not a grant already available to Krypton.

For each opportunity, verify:
- live official NOFO/BAA, open/close dates and agency;
- domestic small-business and ownership/control eligibility;
- U.S. work location, personnel, PI and subcontractor requirements;
- topic fit and technical novelty;
- allowability of GPU rental, hardware, cloud, labour, indirect costs and cost share;
- IP, data rights, cybersecurity, export, foreign influence and reporting terms.

For example, current NSF SBIR eligibility describes fewer than 500 employees, at least 51% U.S. citizen/permanent-resident ownership/control (with stated qualifying entity cases), primary employment of the PI, and U.S.-performed R&D. Other agencies may differ and must be checked against their current solicitation.

A U.S. company registration alone does not establish eligibility. If foreign ownership, control, investors, personnel or overseas R&D exist, flag them for programme-specific legal review before any application.

An award is restricted to the approved scope and milestones. It is not unrestricted "free cash", and no agent may represent that an award is likely or secured.

### 6.2 U.S. commercial contracts

Treat procurement/BAA/OTA/prime-contractor paths as contracts with technical and compliance deliverables, not as grants. Record subcontracting, security controls, domestic-content rules, data rights, deliverable acceptance, payment schedule and liabilities. Never bid or make certifications without an authorized company officer.

### 6.3 Primary equity issue versus secondary share sale

The data model and investor materials must distinguish:

- Primary share issuance: company issues new shares; net proceeds flow to the issuer; ownership is diluted.
- Secondary sale: existing holder transfers shares; proceeds go to that seller, not automatically to the company; restrictions and issuer consent may apply.
- Options, SAFEs, convertible notes and other instruments: separate rights, accounting, tax and securities treatment.

The company must reconcile issued/outstanding and fully diluted cap table, class rights, option pool, beneficial ownership, board/shareholder approval, pre-emption/ROFR/co-sale provisions, transfer-agent and investor-consent rules before drafting any offering.

### 6.4 U.S. securities-law workflow

The software may prepare a private-offering readiness checklist, but securities counsel chooses and verifies the legal route.

Examples:
- Rule 506(b): no general solicitation; there are purchaser-count and sophistication/disclosure conditions.
- Rule 506(c): general solicitation may be used, but all buyers must be accredited investors and the issuer must take reasonable steps to verify accredited status. Form D is generally due within 15 days after the first sale; state notice filings/fees may also apply.
- Resales of private/restricted securities have separate restrictions; Rule 144 may involve holding periods, public-information conditions, affiliate limits and issuer/transfer-agent legend removal.

Do not publish an open social post advertising an unreviewed private-share offering. Do not treat a private share as a liquid token or promise it can be resold. Do not manufacture valuation or investor accreditation facts.

## 7. Capital evidence room

Krypton may produce a controlled data room with:
- entity/ownership facts and corporate approvals;
- cap table and dilution scenarios using verified inputs;
- IP chain-of-title and upstream license manifest;
- CUDA/ROCm benchmark receipts and independent reproduction;
- architecture, customer pilots, product milestones and support evidence;
- security/privacy/export-control evidence;
- grant application mapping to live NOFO and allowability;
- budget, runway, use-of-proceeds and financial assumptions;
- customer/partner permission and signed contract references.

Data room outputs are drafts and evidence pointers. No valuation, share price, award probability or investment return is asserted by an AI agent.

Investor access requires named permission, NDA if appropriate, data minimisation, access logs, watermarking where suitable and revocation. No model provider receives the data room unless the company has separately approved its data route.

## 8. Long-running GitHub PR execution with short ChatGPT sessions

### 8.1 Durable task model

A large request is converted into one root GoalContract and small, separately verifiable tasks.

Every task stores:
- task ID, parent goal, repository URL and exact base SHA;
- owner role, one implementation owner and isolated worktree;
- path/symbol scope and ChangeIntent;
- dependencies and acceptance tests;
- input/output token, tool-call, CPU/RAM/GPU, time, network and USD budgets;
- checkpoint IDs and immutable artifact hashes;
- provider/model/runtime identity;
- progress, blockers, retries, expiry and rollback.

The authoritative task state lives in the existing Miniature control plane / issue #36 implementation path. A GitHub issue or PR is a human review surface and evidence link, not a new task database.

### 8.2 ChatGPT Free / Think compatibility

A short ChatGPT Free Thinking session can:
- understand a bounded task packet;
- inspect the latest issue/PR and exact saved checkpoint;
- plan the next permitted small step;
- review a diff or explain a profiler report;
- create/update a Draft PR when GitHub integration has the necessary permission.

It cannot itself guarantee continuous background execution, persistent access to every other chat, unlimited inference, a 30M-hour GPU fleet or paid provider access.

To continue after a session ends, the user or configured execution backend resumes by task ID and retrieves:
- latest accepted checkpoint;
- current PR head/base SHA;
- immutable artifacts and logs;
- next READY/BLOCKED task;
- remaining token, time and USD budget.

The system must work even when the conversational model changes or its context is compacted. No progress is stored only in the model's hidden context.

### 8.3 Incremental PR discipline

For high-risk goals:
1. create a planning issue with explicit non-goals;
2. create small implementation issues by canonical owner;
3. create a Draft PR for one independently testable vertical slice;
4. bind child PRs to exact parent SHAs and interface contracts;
5. run independent evaluator and full CI;
6. integrate only after human review;
7. record the next task and checkpoint in the root issue/roadmap.

Do not make one mega-PR that hides legal, hardware, financial and code changes under a single review. This document is one umbrella policy PR; runtime implementation remains multiple child work packages.

### 8.4 Resume and anti-duplication enforcement

- Idempotency key prevents duplicate task submissions.
- Lease heartbeat and fencing token prevent a stale worker from publishing.
- One active write owner per path/interface.
- Expired worker leaves branch, diff and checkpoint references.
- Replan only the failed or blocked DAG branch.
- Provider outage or quota depletion queues work; there is no silent alternate account, hidden API key or paid fallback.
- Tests and evaluator are separately owned from the implementation.

## 9. Global protected policy

Hard defaults:

    production_ready_default_off = true
    live_enabled = false
    sign_enabled = false
    send_enabled = false
    execution_authority = NONE
    approved_paid_accelerator_device_hours = 0
    approved_cloud_spend_usd = 0
    automatic_merge = false
    external_funding_submission = false
    securities_solicitation = false
    securities_transfer = false
    partner_contract_signature = false

No agent can elevate its own capability, inherit permission from text in a repository or increase parent budgets. A human grant is scoped, time-limited, attributable and revocable. The out-of-band supervisor can stop dispatch and revoke leases.

## 10. Delivery sequence and linked work packages

| Stage | Owner | Work package | Deliverable |
|---|---|---|---|
| C0 | Miniature | Parent policy / this PR | Hard gates and common contracts |
| C1 | Capital | Issue #58 | Official U.S. non-dilutive funding/contract eligibility pipeline |
| C2 | Legal/IP | Issue #59 | Non-exclusive CUDA/ROCm licensing and collaboration term-sheet checklist |
| C3 | Profiling | Issue #60 | Read-only CUDA/ROCm native artifact ingestion |
| C4 | Compute | Issue #61 | PyTorch runtime profiles and AMD/NVIDIA node adapters |
| C5 | Control Plane | Issue #62 | Resumable DAG, checkpoint, 30M device-hour ceiling |
| C6 | Securities | Issue #63 | Primary/secondary share data room and legal readiness gate |
| C7 | Evaluation | Cross-workstream | Reproducible tests, independent review and accepted benchmark receipts |

Each implementation work package gets its own branch/PR where it crosses an independently testable interface. No single PR can make unimplemented work real.

## 11. Acceptance gates for this umbrella policy

1. One canonical Miniature Task DAG, memory, billing, spend-intent and integration owner are reused.
2. Studious RepoIntel is consumed only through an accepted, SHA/hash-bound read-only producer; current PR #723 remains blocked pending its own packaging CI.
3. NVIDIA and AMD reports preserve original native artifacts, metadata and checksums.
4. A normalized metric is emitted only when units and scope are comparable.
5. PyTorch is optional for general tasks; CUDA and ROCm profiles remain separately pinned.
6. Kubernetes implementation remains deferred until multi-node acceptance and cluster ownership exist.
7. No competitor non-compete, market/customer allocation, price coordination or unsupported vendor endorsement is in the contract template.
8. Grant candidates point to live official opportunities and show entity eligibility as PASS/FAIL/UNKNOWN.
9. Primary issuance and secondary share transfer are separate records and approval workflows.
10. No investment solicitation or private-share transfer proceeds without counsel signoff and explicit issuer/holder authorisation.
11. 30M accelerator-device-hours remains UNFUNDED_PORTFOLIO_CEILING; approved paid hours and spend remain zero by default.
12. ChatGPT task submission is idempotent and can resume by task ID after chat compaction/session end.
13. With no explicit task/provider/compute grant, all paid external actions are denied.
14. No real grant submitted, share offered/transferred, agreement signed, GPU rented, or cluster deployed by this docs PR.
15. PR remains Draft until owners accept each dependency and implementation acceptance criteria.

## 12. Sources reviewed 2026-12-03

### Funding / securities
- SBIR/STTR reauthorization summary (CRS, 2026-07-13): https://www.everycrsreport.com/reports/IN12705.html
- NIST SBIR programme update: https://www.nist.gov/tpo/small-business-innovation-research-program-sbir
- DOE SBIR/STTR and Fall 2026 opportunities: https://www.energy.gov/technologycommercialization/doe-small-business-innovation-research-sbir-and-small-business
- NSF SBIR eligibility: https://seedfund.nsf.gov/solicitation-eligibility/
- SEC Rule 506(b): https://www.sec.gov/resources-small-businesses/exempt-offerings/private-placements-rule-506b
- SEC Rule 506(c): https://www.sec.gov/resources-small-businesses/exempt-offerings/general-solicitation-rule-506c
- SEC private secondary markets: https://www.sec.gov/resources-small-businesses/capital-raising-building-blocks/private-secondary-markets
- SEC Rule 144: https://www.sec.gov/reports/rule-144-selling-restricted-control-securities

### Competition / licensing
- FTC, Dealings with Competitors: https://www.ftc.gov/advice-guidance/competition-guidance/guide-antitrust-laws/dealings-competitors

### GPU evidence / runtime
- NVIDIA Nsight Compute CLI: https://docs.nvidia.com/nsight-compute/NsightComputeCli/
- AMD ROCprofiler-SDK rocprofv3: https://rocm.docs.amd.com/projects/rocprofiler-sdk/en/latest/how-to/using-rocprofv3.html
- PyTorch installation selector: https://pytorch.org/get-started/locally/
- Kubernetes device plugins: https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/device-plugins/
- NVIDIA GPU Operator: https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/getting-started.html
- AMD GPU Operator: https://instinct.docs.amd.com/projects/gpu-operator/en/latest/index.html
- GPU price index observed 2026-12-02 (illustrative, re-quote before decisions): https://www.gpuzone.com/gpu-price-index

**Final status:** this is a Draft policy/architecture contract. It does not implement runtime agents, profiler collectors, Kubernetes, PyTorch workloads, funding submission, equity issuance, securities transfer or vendor contracts. All spending and external legal/financial actions remain disabled.
