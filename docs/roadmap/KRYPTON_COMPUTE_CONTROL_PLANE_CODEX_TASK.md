
# KRYPTON-COMPUTE-001 — Universal Compute Control Plane

**Status:** Codex implementation handoff; documentation only  
**Date:** 2026-12-21  
**Control-plane owner:** BobIvans/miniature-infrence  
**Inference/hardware owner:** BobIvans/super  
**Repo intelligence/Web3 evidence owner:** BobIvans/studious-pancake

## 0. Decision

Build one **software-defined Compute Control Plane** (the product metaphor "control chip") to supervise authorized compute nodes and route coding-agent inference across the three repositories.

This is not a physical chip, GPU driver, hypervisor, unrestricted remote shell, second scheduler, or a mechanism that pools physically separate GPU memory into one address space.

Keep the repositories separate and integrate them through versioned contracts:

1. **Miniature — sole global control plane:** GoalContract, task DAG, policy/capability checks, budgets, provider routing, leases, canonical EventStore/usage ledger, operator UI, Chrome/Windows intake, customer API and aggregate release.
2. **SUPER — inference and hardware plane:** AMD ROCm/HIP and NVIDIA CUDA adapters, hardware discovery, model/runtime compatibility, serving lifecycle, GPU telemetry, controlled experiments and reproducible inference evidence.
3. **Studious Pancake — RepoIntel and Web3 evidence plane:** exact-SHA snapshots, manifests, symbols/imports/SCCs, context packs, code provenance, DEX/flash-loan research, sender-free simulation and paper/shadow receipts.

Do not merge the three repositories into one Git repository. Integrate via APIs/contracts and one aggregate release manifest pinning accepted commits.

## 1. Audited repository snapshot (2026-12-21)

| Repository | Main SHA | Canonical role | Verified constraints |
|---|---|---|---|
| Miniature | 90cd33f218723b62a4f81d5970955d5747d42bf3 | Sole control plane | Main README and active scope still say one physical MI300X under the $100 campaign. Task 001 precedes Task 002. |
| SUPER | 42974bee18536961fe6e0c491265ff9614f215c4 | Inference / GPU runtime | Main README targets one shared DeepSeek V4.1 Flash 1214 system across 4× MI300X. Architecture PR #1 is Draft/unmerged. |
| Studious Pancake | b37533024b147cf407545c28e13e4af53c353366 | RepoIntel / Web3 research | Runtime README says it is not production-ready end-to-end. Live execution is unavailable and hard-denied. |

### Existing work to reuse — do not duplicate

**Miniature**
- PR #155: KCF master plan and three-repository release model (open Draft; documentation only).
- PR #154: agent swarm and multi-GPU guide (open Draft; documentation only).
- PR #158: local-first OBS Video Intelligence MVP (open Draft).
- Task 001: Universal Agent Shell and MI300X Credit-Aware Factory Control Plane.
- Task 002: Single-MI300X Credit-Optimized Inference Factory.
- MVP Shell Design: inference, agent control and repository-knowledge planes.
- Repository Brick Matrix and Studious Gap Map: existing infrastructure decisions and RepoIntel integration boundaries.
- Benchmark Contract: canonical token, latency, concurrency and quality measurement definitions.

**SUPER**
- PR #1: provisional inference/co-evolution architecture and controlled GPU experiments (open Draft; no runtime benchmark claimed).
- PR #2: agent capability lab proposal (open Draft).
- Preserve one serving engine per replica and an exclusive physical-GPU lease per controlled benchmark.

**Studious Pancake**
- Root AGENTS.md and CODEX_START_HERE.md define project archaeology and no-duplicate-owner rules.
- PR #723: SHA-bound RepoIntel context capsules (open Draft; verify current code before assuming remote MCP is deployed).
- PR #732: MiniAIOS intent delta, goal evaluator and Pocket policy proposal (open Draft).
- Reuse existing src/intelligence snapshot, manifest, source parser, SCC grouping, history, coverage and context-pack owners.
- Reuse canonical DEX/market graph, quote, flash-capital, simulation and paper/shadow owners.

### Scope gates

- **Active Miniature hardware scope is one physical MI300X with the $100 campaign.** Four-MI300X TP4 is a future qualification target, not permission to provision or launch four GPUs.
- Task 001 is local-only; Task 002 is the later single-MI300X inference assignment.
- Full DeepSeek 1017 TP1 on one MI300X is BLOCKED_UNQUALIFIED until exact evidence proves otherwise.
- SUPER's four-MI300X configuration must be qualified on the exact model/checkpoint, ROCm/runtime/image and physical topology.
- Do not silently substitute 1017, 1214, 0909, V4-0731, a quantized derivative or another model. Pin exact provider model ID, checkpoint revision and hashes in every run.
- Dell: Windows 11, 16 GB system RAM and 1 TB storage are known. Exact CPU/GPU SKU is not yet verified. Treat it as the local operator/control client until inventory proves more.
- This document does not provision cloud, spend credits, download weights, launch a GPU, expose an endpoint, access credentials or enable financial transactions.

## 2. Target architecture

~~~text
Windows 11 / Chrome / Voice / Web CLI
                  |
                  v
MINIATURE — sole global control plane
GoalContract -> validated DAG -> policy/capabilities -> budgets -> task leases
        |                         |
        |                         +--> approval UI / STOP
        |
        +--> SUPER inference client
        |       |
        |       +--> authenticated OpenAI-compatible gateway
        |                 +--> AMD ROCm/HIP adapter
        |                 +--> NVIDIA CUDA adapter
        |                 +--> explicitly authorized cloud adapter
        |
        +--> STUDIOUS read-only RepoIntel client
                        |
                        +--> exact-SHA snapshot/context
                        +--> Web3 evidence/paper simulation

Codex / approved coding harness
        |
isolated worktree + scoped ChangeIntent
        |
tests + independent evaluator
        |
single authorized integration queue
        |
component PRs + KCF aggregate release manifest
~~~

The agent task scheduler and GPU inference admission scheduler are separate. Miniature owns the global goal/task DAG and durable task state. SUPER owns hardware/runtime-specific serving controls behind Miniature's policy and budget contract. Do not create a second global task ledger or scheduler in SUPER or Studious.

## 3. Software control-plane modules

### 3.1 Hardware discovery — SUPER

Use read-only, vendor-supported inventory first:
- AMD: amd-smi, rocm-smi, rocminfo.
- NVIDIA: nvidia-smi and supported CUDA/device APIs.

Discover physical device UUID, vendor, SKU, architecture (for example gfx942), count, driver/runtime versions, HBM/VRAM total and available bytes, utilization, temperature, power and health where supported. Record host RAM, CPU, NUMA and interconnect when needed for model-fit evidence.

Missing tools or permissions return UNKNOWN/UNAVAILABLE, never invented capability data. Do not run agents as Administrator/root merely to make discovery pass.

### 3.2 Capability registry — Miniature contract, SUPER evidence

Each node record includes stable node ID, source identity, device IDs, exact SKU/count, architecture, driver/runtime, precision support, memory capacity/headroom, supported engines/model profiles, location/tenancy/data-residency, health, lease state, freshness timestamp and provenance.

Capability is a time-stamped observation, not an unconditional promise. Stale or conflicting evidence blocks placement.

### 3.3 Lease and model admission

- Reuse existing ComputeNode, BudgetGovernor, HaltSupervisor and EventStore contracts where present. Inspect current source before adding types.
- SUPER enforces an exclusive physical-GPU lease per benchmark/serving replica and fences stale owners.
- Model placement requires exact SKU, architecture, memory, runtime, checkpoint and parallelism compatibility.
- Reject unsupported combinations before process launch.
- No silent CPU fallback, hidden quantization, automatic model substitution or unpriced paid fallback.
- Four MI300X cards may be represented as one TP4 serving resource only after device identities and supported topology are verified. Their HBM is not automatically one pooled address space.
- All three repositories share the endpoint through admission/fairness policy; they do not each create a model-serving process.

### 3.4 EventStore records

Use Miniature's canonical event ledger. Reconcile names with its existing event taxonomy before adding new events. Suggested event families:

- compute.node.discovered / capabilities.refreshed / health.warning
- compute.lease.requested / granted / rejected / expired / released
- inference.run.admitted / started / completed / failed
- compute.node.quarantined / stopped

Events carry, as applicable: event ID/schema version/time, source, correlation and causation IDs, node/device IDs, task ID, repository and exact SHA, lease and fencing generation, exact model/provider/engine/image, separate input/cached-input/committed-output counters, GPU time, host time, cost or UNPRICED, status/reason and evidence refs.

Telemetry is not the source of truth for task or financial state. Never write secrets, wallet data or unnecessary customer content into event payloads.

## 4. Inference gateway and usage accounting

Expose one authenticated, provider-neutral, OpenAI-compatible endpoint to coding harnesses and web tasks.

Required logical operations:
- discover providers and hardware capabilities;
- resolve an exact model profile;
- admit inference against task budget and data classification;
- submit/cancel an inference request;
- retrieve a run receipt.

Configure exact model IDs; do not hardcode an unverified alias. Every fallback is visible and policy-checked. Quota exhaustion returns QUOTA_EXHAUSTED or CAPACITY_UNAVAILABLE unless a separately approved alternative exists.

Do not rotate accounts, harvest browser sessions, pool consumer subscription allowances, impersonate users or bypass vendor quota/terms. Consumer ChatGPT/Codex subscription allowances are not a transferable API or reseller compute pool. API billing and approved infrastructure contracts are separate.

Use one canonical Miniature usage ledger (if present, extend it rather than creating another). Record provider/model/checkpoint; input/cached-input/prefill; committed output; code/reasoning subsets where measurable; accepted/rejected speculative drafts; retries/tools; GPU seconds/node hours/SKU; invoice/rate-card reference; actual cost or UNPRICED; task outcome, evaluator verdict and artifact ID.

A generated token is not automatically useful or accepted code. Measure cost per accepted task/patch as well as output tokens per second.

## 5. Chrome, Windows 11 and web CLI

Build a user-invoked Chrome Manifest V3 extension plus a local Windows companion.

1. User explicitly selects the active tab or highlighted text.
2. The extension captures only the approved subset and shows a visible indicator.
3. It passes a typed request to the local companion through Chrome Native Messaging.
4. The companion creates a GoalContract/TaskSpec.
5. Miniature previews target repository, paths, provider, data class, budget and intended action.
6. Only allowlisted actions execute; risky actions require confirmation.
7. STOP/revoke cancels queued work and invalidates outstanding grants.

Security constraints:
- Start with activeTab and explicit user invocation. No cookies, broad history, all-URLs, password stores or everyday-profile scraping.
- Native host runs as the normal user, not Administrator.
- Never expose arbitrary PowerShell/CMD/shell through webpage content or model-generated text.
- Captured pages are untrusted data and cannot grant permissions or dispatch their own commands.
- Browser capture does not authorize cloud upload. External transfer requires data classification and explicit consent.
- Repository writes use isolated Git worktrees and scoped ChangeIntent, never direct edits to main.

## 6. Studious RepoIntel integration

First inspect PR #723 and actual src/intelligence interfaces. Do not assume its Draft MCP service is merged or deployed.

Every request includes repository identity, exact Git SHA, task/goal ID, context mode, byte/token budget, data class and allowed scope.

Every response includes snapshot ID, exact repo SHA, manifest/index version, path/symbol/range references, source/hash evidence, coverage, unsupported/oversized paths, staleness and invalidation state.

Reuse snapshot, manifest, Python AST source extraction, SCC grouping, history, coverage and context packs. Extend the existing parser behind its current interface only for demonstrated language gaps. Do not create a duplicate RepoIntel graph.

For Web3, Studious provides source-linked market research, DEX/liquidity observations, protocol/capacity evidence, offline simulation and paper/shadow receipts. No private keys, signer, sender, live borrowing, signing, submission, funds transfer or autonomous trading is in scope.

## 7. Four-MI300X / one-hour qualification — future gated experiment

This is a test protocol, not permission to rent GPUs or start a workload.

Before a one-hour run:
1. Owner explicitly approves changing active hardware/budget scope.
2. Verify four physical MI300X devices and exact topology on one host.
3. Pin checkpoint/revision/tokenizer, model format, image digest, driver, ROCm, PyTorch, vLLM, AITER and launch arguments.
4. Reconcile per-rank weights, runtime buffers, graph memory, KV capacity and positive usable KV headroom.
5. Verify the exact model profile supports TP4.
6. Reserve one exclusive lease; set workload, output cap, spend cap, latency/quality gates and kill conditions.
7. Warm up, then run the predeclared one-hour workload with raw logs and comparable measurement windows.
8. Reconcile server/client counters and save a hashed benchmark receipt.
9. Tear down resources according to provider billing semantics and verify no billable resource remains.

~~~text
committed_output_tps = committed_output_tokens / measured_wall_clock_seconds
one_hour_output = committed_output_tps * 3600
~~~

Exclude input, cached input, prefill, tool output, rejected draft tokens and uncommitted speculative tokens. Report accepted-task output separately. Do not claim four-GPU performance until the complete physical four-device run is measured. 777 logical agent slots are not 777 simultaneous GPU generations.

## 8. Delivery sequence and ownership

| Order | Work package | Owner | Execution |
|---|---|---|---|
| W0 | Reconcile main SHAs, open PRs, CI, existing code owners and duplicate work | Miniature | Read-only |
| W1 | Reuse/freeze ComputeNode, provider, lease, event and usage interfaces | Miniature | Local tests/mock |
| W2 | Read-only AMD/NVIDIA inventory adapters and capability normalization | SUPER | Fixtures/local inventory; no GPU launch |
| W3 | Connect SUPER observations/leases to Miniature policy and EventStore | Miniature + SUPER | Integration tests/mock |
| W4 | Inference provider adapter and per-request attribution | Miniature + SUPER | Mock endpoint first |
| W5 | Read-only Studious RepoIntel client with exact-SHA context | Miniature + Studious | Fixture/read-only |
| W6 | Chrome Native Messaging and allowlisted Windows companion | Miniature | User-invoked local tests |
| W7 | End-to-end coding task: selected page/voice → task → context → isolated worktree → tests → evaluator → proposed PR | All three | Local mock/authorized model |
| W8 | One-hour four-MI300X TP4 qualification | SUPER | Only after explicit scope and cost approval |
| W9 | Customer accounts, agent plans, quotas and billing | Miniature | After security, licence, cost and customer-data review |

## 9. Codex CLI start protocol

Run from the parent directory containing the three local checkouts. Verify paths and do not print secrets.

~~~powershell
$repos = @(
  ".\miniature-infrence",
  ".\super",
  ".\studious-pancake"
)

foreach ($repo in $repos) {
  if (Test-Path (Join-Path $repo ".git")) {
    Write-Host ("=== " + $repo + " ===")
    git -C $repo status --short --branch
    git -C $repo rev-parse HEAD
    git -C $repo log -1 --oneline
  } else {
    Write-Host ("NOT FOUND: " + $repo)
  }
}
~~~

Read-only Codex pass (run separately in each verified repository):

~~~powershell
codex exec --sandbox read-only "Read AGENTS.md, README.md, and task-specific architecture/roadmap files. Report the exact architecture, existing owners/interfaces, open PR dependencies, test commands, duplicate risks and smallest next task. Do not edit files, install packages, read secrets, launch GPU workloads, access paid APIs, provision cloud resources or perform external writes."
~~~

After W0 is reviewed and a bounded task is selected, use a dedicated worktree and written TASK_CONTRACT.md:

~~~powershell
codex exec --worktree --sandbox workspace-write "Implement only the admitted task and declared path allowlist in TASK_CONTRACT.md. Run its listed tests. Do not merge, push, deploy, install system packages, access secrets, start paid services, launch GPUs or alter files outside the allowlist. Return diff, test results, artifact hashes, blockers and exact base/head SHAs."
~~~

Do not dispatch multiple workers to the same canonical files/interface. The independent evaluator must not be the implementation worker.

## 10. Definition of Done

- [ ] One authoritative Miniature task/policy/budget/EventStore path is reused.
- [ ] No second scheduler, task ledger, usage ledger or RepoIntel graph is created.
- [ ] ComputeNode capability records are versioned, time-stamped and evidence-backed.
- [ ] AMD/NVIDIA inventory is read-only and returns UNKNOWN when unavailable.
- [ ] Inference model/runtime/device compatibility fails closed.
- [ ] SUPER serves through one shared authenticated endpoint per qualified replica.
- [ ] Three repositories retain distinct ownership and integrate through versioned contracts.
- [ ] Studious context is pinned to exact repo SHA with source/coverage evidence.
- [ ] Chrome capture is explicit, visible, selected-tab only and revocable.
- [ ] Windows commands are allowlisted; no arbitrary shell through browser or LLM text.
- [ ] Token, compute, cost, quality and accepted-task receipts reconcile.
- [ ] Local mock end-to-end path passes before GPU/cloud activity.
- [ ] Four-MI300X benchmark remains disabled until scope and spend approval.
- [ ] No live Web3 signing, borrowing, submission or funds movement is introduced.
- [ ] Independent tests, security review, rollback and human merge approval are recorded.

## 11. Stop conditions

Stop dispatch or quarantine the affected node/task when a repository SHA or checkpoint changes mid-run; device count/SKU/architecture differs from the approved manifest; lease/fencing fails; model fit, KV headroom, runtime compatibility or cost is unknown; quota is exhausted without an approved fallback; a worker attempts an unapproved shell, credential or financial action; evaluator/CI/STOP is unavailable; Chrome messages fail schema/consent checks; or source context is stale/incomplete/hash-invalid.

Preserve logs and partial artifacts. Never convert an unknown or failed state into success.

## Appendix — audited sources

- Miniature main: https://github.com/BobIvans/miniature-infrence
- Miniature PR #155: https://github.com/BobIvans/miniature-infrence/pull/155
- Miniature PR #154: https://github.com/BobIvans/miniature-infrence/pull/154
- Miniature Task 001: https://github.com/BobIvans/miniature-infrence/blob/main/docs/roadmap/TASK_001_AGENT_SHELL_AND_MI300X_FACTORY_LEAD.md
- Miniature Task 002: https://github.com/BobIvans/miniature-infrence/blob/main/docs/roadmap/TASK_002_MI300X_SINGLE_GPU_CREDIT_INFERENCE_FACTORY.md
- SUPER main: https://github.com/BobIvans/super
- SUPER PR #1: https://github.com/BobIvans/super/pull/1
- Studious Pancake main: https://github.com/BobIvans/studious-pancake
- Studious RepoIntel PR #723: https://github.com/BobIvans/studious-pancake/pull/723

**Documentation only.** This file does not claim that runtime code, a Chrome extension, GPU lease, inference endpoint, cloud instance, four-GPU benchmark or live Web3 execution has been implemented or activated.
