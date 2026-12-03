# Krypton Unified AI Agents Hub, Compute OS, RepoIntel and Web3 Research

**Date:** 2026-12-03  
**Status:** architecture/work-package consolidation; Draft only; no runtime activation.  
**Parent:** Miniature Inference PR #38 (`docs/krypton-google-first-us-saas-dag-2026-12-03`, base SHA `873a44c0461bdd35290f1b124a5fec6a72d1d615`).  
**Cross-repository producer:** Studious Pancake RepoIntel / Web3 research. Each repository keeps its own branch, tests, CI and merge authority.

## 1. Executive decision

Krypton is one user-facing AI Agents Hub and one governed control plane. Miniature Inference owns the operator experience, task DAG, scheduler, worker leases, budget governor, evaluator, compute placement and PR creation. Studious Pancake owns the read-only repository intelligence graph, provider/strategy research, Web3/flashloan domain evidence and its own qualification/runtime evidence. Laya is the operator workbench, not a second scheduler. The system consumes only pinned SHA-bound context capsules and evidence from the other repository.

Do not copy the Studious graph, create another task ledger, duplicate Memory, or combine two repositories into one GitHub PR. This PR is the Miniature integration contract; Studious remains separately reviewable.

## 2. Capability/function catalogue

### A. AI Agents Hub

- Voice/text/video intake; editable RU/EN transcript; explicit source selection and import preview.
- Personal context import from Chrome History (latest 100 visit events), user-selected media and user-requested official chat exports.
- One canonical, provenance-backed memory owner: deduplication, SHA-256, timecodes, redaction, retention, revoke/delete and cited retrieval.
- Repo intelligence: repository overview, task context, context expansion, graph query, symbol search, trace path, impact query, history query and domain catalogue.
- Task planning: goal decomposition, dependency DAG, acceptance criteria, exact repo/ref/SHA pins and budget estimates.
- Bounded swarm roles: coordinator/planner, repository analyst, implementer, test engineer, security reviewer and independent evaluator.
- Isolated per-task worktrees/branches; non-overlapping path ownership; leases/fencing; checkpoints; retry budgets; cancellation and resumability.
- Evidence ledger: input hashes, tool receipts, diff hashes, test outputs, model/provider usage, evaluator decision and provenance.
- Output types: research brief, patch, tests, documentation, Draft PR, media/translation/music brief and approval request.
- Human gates for writes, uploads, provider activation, spend, publication, wallet signing, transactions, deployment and merge.

### B. Compute OS — vendor-neutral orchestration, not a replacement OS

- Inventory nodes and accelerators; report device identity, memory, architecture, driver/runtime versions, health and available capacity.
- Workload contracts: model/runtime, precision, VRAM, batch/context, latency target, throughput target, data region, privacy class and cost ceiling.
- Capability-based placement across CPU, AMD ROCm and NVIDIA CUDA; do not pretend ROCm and CUDA are binary-compatible.
- Node adapters preserve native vendor telemetry and profiler artifacts; normalize only comparable metrics and retain units, versions and source hashes.
- Compute quote/lease lifecycle: quote → explicit approval → lease → heartbeat → cancellation/expiry → teardown receipt.
- Runtime qualification matrix by exact GPU SKU, OS, kernel, driver, ROCm/CUDA, framework and serving runtime.
- PyTorch is an optional workload/framework adapter. Kubernetes is an optional multi-node placement substrate. Neither replaces the single Miniature Task DAG.
- No BIOS/BMC/firmware, voltage, clock, fan or power-limit mutation in V1. No arbitrary host shell/root.

### C. Native GPU diagnostics and reading outputs

**NVIDIA:** CUDA runtime/driver and Nsight Systems/Compute evidence, including original report/export files, command line, device/driver/tool versions, kernel names, occupancy, memory throughput, SM utilization, launch latency, kernel duration and relevant counters where available.

**AMD:** ROCm/HIP and rocprofiler/rocprofv3 evidence, including native rocpd traces/converted reports, device/runtime/tool versions, kernel names, occupancy, memory activity, wavefront and dispatch timing where supported.

Common comparison fields: workload ID, model/commit, input shape, precision, warmup, repetitions, batch size, tokens/sec, time-to-first-token, p50/p95 latency, peak VRAM, power/energy if measured, failure rate, throughput per dollar and output-quality score.

Preserve the raw native artifact and SHA-256. A normalized dashboard is a projection, not a substitute for the original. Never claim that reading CUDA profiler output grants control over GPU hardware. Krypton schedules workloads through documented OS/runtime interfaces; vendor drivers control devices.

### D. Studious Pancake — repository graph and Web3 intelligence

Canonical read-only graph and query backend remains in Studious. Candidate surfaces already documented in open PRs:

- PR #684: deterministic LLM-free repository graph and task_context/expand_context.
- PR #685: task-type routing, directory references, continuation cursor; reported golden recall 42/42 on its pinned corpus.
- PR #686 and #703: one read-only query backend exposed through allowlisted MCP; PR #703 describes nine read-only tools.
- PR #700: polyglot extraction and repository-wide structural graph.
- PR #702: tokenizer-aware, loss-aware context packing and benchmark receipts.
- PR #717: strategy_research and web3_data_trace operations; catalog reports 76 strategy cards (60 IMPLEMENTED, 16 DOC_ONLY) and clearly distinguishes runtime-observed evidence from documentation.
- PR #723: SHA-bound context capsule exporter, currently Draft and blocked for Miniature runtime consumption until its dependency-contract CI failures are fixed and its exact head/ancestry is revalidated.

Miniature consumer candidates: PR #16 verifies and consumes capsules; #17 is a gated coding runner; #18 connects workers to leases/worktrees/evidence; #57 defines Repo-to-Agent-Swarm ChatGPT app integration.

### E. Flashloan / Web3 research lane

Studious owns strategy/provider research, source contracts, static graph, snapshots, simulator qualification, flash-capital evidence and paper/shadow experiments. Krypton may orchestrate read-only research and offline replay, but does not turn a research card into a live route automatically.

Required stages:
1. Source and program/version provenance; pinned commit, chain, slot/block, account owner and data timestamp.
2. Static strategy/provider discovery; distinguish DOC_ONLY, IMPLEMENTED, TESTED, CAPTURED and RUNTIME_OBSERVED.
3. Offline fixture/snapshot replay; deterministic scenario manifest and expected terminal statuses.
4. Independent simulator qualification; verify state isolation, batch-vs-isolated parity, reproducibility and error taxonomy.
5. Read-only quote/capacity observation; advertised liquidity is not borrow capacity.
6. Paper/shadow PnL with fees, slippage, priority fees, latency, failed legs, liquidation/repayment constraints and confidence bounds.
7. Live path remains separately blocked until lender atomicity, exact account/state decoding, signer/sender authorization, limits, audit and explicit owner approval are evidenced.

All defaults remain fail-closed: `live_enabled=false`, `sign_enabled=false`, `send_enabled=false`, `execution_authority=NONE`. No wallet keys, borrowing, swaps, signing, sending, mainnet execution or paid provider activation from this integration PR.

### F. Product and monetization functions

- Freemium local-first Laya desktop workbench.
- Team/enterprise GitHub-connected agent swarms with per-repository permissions and audit exports.
- Private session-memory and approved media processing with explicit retention and tenant isolation.
- Measured inference/compute routing and benchmark reports; sell managed outcomes, not unsupported claims of unlimited GPU.
- AI music workflow: original lyrics/composition briefs, licensed generation/rendering adapters, stems, translation/localization, audio QA, vertical video and creator drafts.
- Wearables as optional push-to-talk/camera inputs only through supported device SDKs and visible consent; phone/PC gateway first.
- Payments and billing remain sandbox/test-only until regulated provider, KYB, legal and country availability gates are satisfied.

## 3. Cross-repository ownership and dependency map

| Capability | Canonical owner | Consumer / UI | Gate |
|---|---|---|---|
| Repo graph, AST/import graph, query APIs | Studious Pancake `src/intelligence` | Miniature capsule verifier / Laya | Fresh graph + exact SHA + CI |
| Web3 strategy/provider/flash-capital research | Studious Pancake | Miniature task planner | Evidence-state classification |
| Task DAG, scheduler, leases, workers | Miniature Inference | Laya / ChatGPT App | Budget + scope + clean worktree |
| Personal memory and chat import | Miniature canonical Memory #25 | Laya | Explicit export/import + provenance |
| Media capture/transcription | Laya #32 and existing media owners | Memory #25 | User-selected source + consent |
| GPU inventory, placement and spend | Miniature Compute OS / #64 / #65 | Laya dashboard | Exact runtime qualification + approved quote |
| Native benchmark evidence | Miniature #28 / #60 and vendor adapters | Evaluator | Raw artifacts + hashes + reproducibility |
| Billing/spend intent | Miniature #22 / #31 | Product UI | Separate spend approval |

## 4. Security and research experiments

Required experiments before a production claim:

- Context retrieval: golden-question recall/precision, critical-fact retention, token-budget compliance, stale-SHA rejection and determinism.
- Graph: clean-build reproducibility, incremental-vs-clean parity, coverage accounting, dangling-edge count, parser-version drift and unsupported-file reporting.
- Agent swarm: patch acceptance per dollar, regression rate, duplicated work, conflict rate, cancellation latency, lease fencing and checkpoint recovery.
- Security: prompt injection in imported pages/transcripts, secret canaries, path traversal, symlink escape, SSRF/egress allowlist, tenant isolation, permission revocation, log redaction and data deletion.
- Supply chain: pinned dependencies, license/provenance manifest, SBOM, signed build receipts and secret scanning.
- Compute: no-network local mode, fake-cluster tests, quota/budget enforcement, lease expiry, runtime mismatch refusal, AMD/NVIDIA raw artifact preservation.
- Web3: replay determinism, snapshot freshness, account-owner validation, simulator incompatibility detection, explicit failure accounting and no RPC/signer/sender in offline tests.
- Flashloan economics: amount-specific re-quote, atomic borrow→swap→repay proof, fee/slippage/priority-cost sensitivity, liquidity/capacity distinction and adversarial failure injection.

Every benchmark records environment, commit, command, seeds, workload, repetitions, raw artifact hashes, expected result, actual result and known limitations. Mocks/fixtures never count as live evidence.

## 5. Work-package sequence

**P0 — reconcile current state:** validate Miniature #38/#57/#64/#65/#70 stack; verify Studious #684→#685→#686→#700→#702→#703→#723 ancestry and CI. Do not consume #723 until fixed and accepted.

**P1 — one working agent-hub vertical:** selected input → Studious read-only capsule → Miniature verifier → bounded 3-role swarm → isolated patch → independent tests/security evaluator → Draft PR. Start CPU/local and fixtures; no GPU spend.

**P2 — Compute OS offline slice:** typed node/workload/quote/lease contracts, fake AMD/NVIDIA inventory adapters, capability matcher, native evidence manifest and budget-denial tests.

**P3 — measured accelerator qualification:** one approved node/SKU at a time; first local or grant-provided GPU; exact CUDA/ROCm environment; preserve raw Nsight/rocprof artifacts; compare quality-adjusted cost per accepted task.

**P4 — Web3/flashloan research integration:** read-only catalogue and offline simulator evidence; retain all Studious fail-closed controls; no live execution.

**P5 — product/revenue:** paid pilot only after user value, rights, data protection, support and unit economics are demonstrated. X campaign remains draft-only until copy, landing page, tracking, budget and platform policy are reviewed.

## 6. English X ad copy — rhyming draft

> **Code in the flow, let your agents grow.**  
> One task, one swarm, with proof in every row.  
> From repo graph to tested PR,  
> Keep your work in sight — know what changed and why.  
> **Krypton AI: build with evidence, ship with control.**

Short variants:
- **Less busywork, more build.** Your agents plan, code, test and show their work.
- **Your repo, your rules.** A bounded AI swarm. Verified patches. Human-approved merges.
- **From voice to code, from idea to flow — Krypton keeps every task in control.**

All copy is a draft. No X Ads account, audience, spend, campaign or performance claim is asserted.

## 7. Funding and $1bn capital distinction

Never conflate these targets:

- $1bn company valuation: price implied by an equity transaction, not cash available.
- $1bn fund AUM: assets managed for LPs; not the startup's balance-sheet cash.
- $1bn fundraise: committed capital from LPs, subject to fund documents, manager track record, strategy, custody/admin, compliance and deployment capacity.
- $1bn company financing: actual primary capital raised by the company, generally requiring extraordinary traction and investor demand.
- $1bn collateral/credit facility: lender-accepted eligible collateral and covenants; not equal to headline share valuation.

At the current 2026 market evidence, European AI/ML pre-seed/seed medians are approximately €5.2m (Q2 2026 dataset); Series A/B grouped median approximately €55.2m. US AI-native seed and Series A benchmarks are materially higher in the cited market datasets. These are comparables, not a Krypton valuation.

March 2027 cannot be forecast precisely. A valuation must be tied to actual stage, revenue, retention, gross margin, accepted tasks, compute economics, IP rights, customer contracts, team, security posture and financing terms. Until a functioning product, users and revenue exist, do not present a $1bn valuation as an attainable or defensible current price.

Suggested milestones rather than promises:
- Pre-seed evidence: working local demo, 3–5 design partners, reproducible benchmarks, clear IP/data rights, security baseline.
- Seed evidence: repeatable paid pilots, retention, gross margin after inference/storage, accepted patches/tasks per dollar, reference customers and team.
- Institutional scale: audited accounts, multi-year contracts, low concentration, governance, compliance, incident response, independent security review and credible deployment capacity.

Funding routes to investigate first: Latvian LIAA innovation voucher (up to €25,000, 45–100% eligible support, application while budget remains, project deadline 29 Feb 2028); LIAA incubation for qualifying Latvian SMEs with MVP/TRL conditions; EIC 2027 competitive calls; and EuroHPC/AIF compute allocations. Grants are restricted and competitive; compute allocations are not cash.

US private-equity/share collateral is not a shortcut to $1bn: private shares may be illiquid, restricted and unacceptable to lenders. A secondary sale pays the selling shareholder, not the company. A primary issue funds the company but dilutes owners. Fund formation/management, securities offers, custody, lending and cross-border solicitation require specialist legal and regulatory review in each jurisdiction.

## 8. Acceptance and release gates

- This PR must remain Draft and documentation-only until owner review.
- Cross-repository refs are pinned by repository + PR + exact head SHA + CI evidence; revalidate before consumption.
- No duplicate graph, memory, scheduler, evidence ledger or payment rail.
- No unbounded swarm, unlimited memory, free GPU guarantee or 30M/1B capacity claim.
- No cloud/GPU provisioning, paid API, advertising spend, grant submission, share sale/pledge, loan, wallet, signer, sender, merge or deployment.
- Each implementation child PR changes one canonical owner and contains tests, security review, exact evidence receipts and rollback plan.
- No single PR can atomically merge both GitHub repositories. Cross-repo release is coordinated but independently approved.

## 9. Primary linked work

Miniature Inference: #38 master DAG; #57 Repo-to-Agent-Swarm; #64 capital/CUDA/ROCm governance; #65 Riga/EU compute; #70 personal-data import; #32 Laya workbench; #16 capsule consumer; #17–#18 worker execution; #19 MI300X qualification.

Studious Pancake: #684 graph; #685 retrieval; #686 read-only data plane; #700 polyglot graph; #702 tokenizer-aware context; #703 MCP; #717 Web3 strategy research; #723 SHA-bound capsule exporter; #665 offline flashloan/AMM qualification; #724 finance/capital roadmap.

## Evidence status at authoring time

GitHub metadata was inspected for the referenced PRs. Miniature #38, #57, #64, #65, #70 and #32 are open Draft/unmerged. Studious #684/#685/#686/#700/#702/#703/#717/#723/#724 and #665 are open/unmerged (draft status differs by PR). Studious #723 is Draft and must not be treated as a ready runtime producer. PR metadata and descriptions are not substitutes for re-running CI or reviewing the complete diffs. This document is a consolidation map, not proof that every listed function is implemented or production-ready.