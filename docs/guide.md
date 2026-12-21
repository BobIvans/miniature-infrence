# Fastest Agent-Swarm Automation & 8× MI300X Guide

**Date:** 2026-12-21  
**Status:** implementation guide / research-backed proposal; not an execution authorization  
**Primary owner:** \`BobIvans/miniature-infrence\`  
**Related repositories:** \`BobIvans/super\`, \`BobIvans/studious-pancake\`

## Executive decision

Build the fastest useful workflow by reusing the three existing repositories as one system:

- **Miniature Inference** is the only control plane: goal intake, task DAG, permissions, model/provider routing, budgets, event/decision receipts, integration queue and user-facing API.
- **SUPER** owns the inference implementation and reproducible AMD GPU experiments.
- **Studious Pancake** owns RepoIntel, source evidence, Web3/flashloan research and simulation.

Do not create a second scheduler, task graph, memory database, repository graph, cost ledger or Web3 execution authority.

**First model to qualify:** DeepSeek-V4.1-Flash-1214 on the exact eight-MI300X host, using the current vLLM + ROCm + AITER path as the primary serving candidate. Compare (a) a single TP8 replica and (b) two independent TP4 replicas. Do not assume either wins before a matched benchmark.

**Best explicit eight-MI300X alternative:** Qwen3.5-397B-A17B-FP8. The current vLLM recipe explicitly says its configurations are verified on 8× MI300X/MI355X and provides a DP8 + Expert Parallel throughput-focused mode.

**Do not pick Kimi K3.1 Pro as the first MI300X launch.** AMD's published eight-GPU recipe is for MI355X, not MI300X. That is not evidence that the same configuration works on gfx942.

This is a guide and read-only preflight proposal. It does not unfreeze Miniature's active scope, authorize hardware expansion, spend cloud credits, launch GPUs, download weights, deploy a public endpoint, or enable financial actions.

---

## 1. Fastest safe way to automate a process with an agent swarm

The fastest route is a bounded, event-driven task pipeline, not an unrestricted swarm of hundreds of agents.

### One request → one verified result

1. **Capture the goal.** Accept a voice transcript, text request, selected browser tab, issue/PR URL or repository task. Preserve source, time, language and hash.
2. **Compile a typed GoalContract.** Extract objective, non-goals, repository, base SHA, allowed paths, tools, data classification, deadline, token/tool/GPU/USD budgets and acceptance criteria.
3. **Retrieve only relevant context.** Ask Studious RepoIntel for an exact-SHA snapshot, manifest, coverage, symbols/imports/SCCs, history delta and a task-sized context pack. Do not send all three repositories to every worker.
4. **Plan before dispatch.** One coordinator proposes a dependency DAG. Deterministic validation rejects cycles, missing owners/tests, over-budget children, stale SHAs, duplicate tasks and overlapping canonical write scopes.
5. **Claim and isolate.** Give each implementation task one owner, one lease, one detached worktree/branch, one ChangeIntent and one artifact directory. Claims/heartbeats expire; stale workers are fenced from publishing results.
6. **Run focused workers.** Research, implementation, tests, security review and evaluation are separate roles. Helpers can review or reproduce another worker's result, but only the declared owner edits its canonical files.
7. **Evaluate independently.** Apply patches to a clean checkout pinned to the exact base SHA. Run deterministic tests, type/security checks, fixture replay and task-specific acceptance tests. The evaluator must not be the implementation worker.
8. **Integrate once.** A serialized integration authority checks changed paths, dependencies, tests, provenance, licences, budget and evaluator receipt. A human maintainer approves merge.
9. **Store a durable receipt.** Save goal/task IDs, model/runtime, repo SHA, patch hash, input/cached/output tokens, tool usage, test results, cost or UNPRICED, reviewer verdict and next action.

### Initial swarm size

Start with:

- 1 coordinator / planner;
- 2–3 implementation workers for genuinely independent work;
- 1 research or repository-intelligence worker;
- 1 independent evaluator / security reviewer.

That is **3–5 active implementation/research workers plus coordination and evaluation**, not 500 simultaneous generations. Expand toward 4–8 active focused workers only when measured accepted-task throughput rises and integration, CI and inference capacity can keep up.

The GPU inference scheduler is separate from the agent task scheduler. Hundreds of logical tasks can wait on tools, tests, reviews and external work; only a measured, budgeted number of model generations should be admitted to the serving engine.

### Reuse the smallest viable toolchain

| Function | First choice | Boundary |
|---|---|---|
| AMD model serving | vLLM + ROCm + AITER | One serving engine per replica; pin exact image digest |
| Coding workers | \`multi-agents\` harness | Alpha; isolated worktrees; it is not an OS permission sandbox |
| Live worker awareness | AgentSync MCP | Advisory claims/overlap only; Git/CI remain authoritative |
| Repository intelligence | Existing Studious \`src/intelligence\` | Read-only, exact-SHA context producer |
| Language parsing | Existing Python AST interface; Tree-sitter only for a proven unsupported language | No parallel graph/parser registry |
| Workflow control | Existing Miniature Task DAG / leases / evaluator | Sole control authority |
| API surface | OpenAI-compatible inference endpoint behind Miniature facade | Provider credentials remain server-side |

Do not add Ruflo, LangGraph, Temporal, a second agent SDK or a new graph database just because they are available. Add a component only when a task-matched benchmark proves a real missing capability.

---

## 2. Eight AMD MI300X: model and topology choice

Eight MI300X cards provide 8 × 192 GB nominal HBM capacity (1,536 GB total across devices). This is **not one automatically pooled memory space**. Actual usable capacity depends on per-rank weights, KV cache, runtime buffers, XGMI topology, CPU RAM/NUMA and the selected parallelism strategy.

### Candidate models

| Model | Evidence on AMD | Recommendation |
|---|---|---|
| **DeepSeek-V4.1-Flash-1214** | Current vLLM recipe defines an FP8 1214 model variant. The MI300X recipe uses gfx942-specific workarounds and TP4 as the default. The recipe says 1017 and 1214 share format and memory layout with the measured launch lane, but older performance points were served on 0909. | **Primary project target.** Reproduce the exact 1214 checkpoint; do not relabel 0909 measurements as 1214 results. Compare 2×TP4 against TP8 only with a pinned, supported run configuration. |
| **Qwen3.5-397B-A17B-FP8** | Current vLLM recipe explicitly says configurations are verified on 8× MI300X/MI355X. It documents DP8 + Expert Parallel for throughput-focused text-only and multimodal serving. | **Strong eight-GPU challenger / alternate serving lane.** Use the official FP8 checkpoint and recipe; measure coding-agent quality against DeepSeek on the same task set. |
| **Kimi K3.1 Pro** | AMD's published 8-GPU serving article is for 8× MI355X, with a large host-memory requirement. It does not establish MI300X/gfx942 compatibility. | Keep as an external frontier reference; do not schedule an MI300X deployment until AMD/upstream publishes and verifies that exact target. |
| **Smaller Qwen models** | Useful for low-cost task classes where an exact AMD recipe exists. | Evaluate as worker models only after capability, tool-call quality and licence checks. |

### DeepSeek 1214: first topology experiment

The current vLLM model recipe records:

- Model variant: \`deepseek-ai/DeepSeek-V4.1-Flash-1214\`, \`fp8_1214\`.
- Updated 2026-12-14 weights using the same mixed MXFP4/MXFP8 format and memory layout described in the recipe.
- MI300X/gfx942 default TP4 path with Engram CPU offload.
- gfx942-specific full-decode-graph capture; breakable CUDA graphs disabled.
- AITER MoE backend enabled in the AMD override.
- TP2 is explicitly not offered for MI300X because a measured configuration could not reserve KV-cache memory.

For an eight-card host, qualify these as separate experiments:

**Experiment A — two TP4 replicas**
- Two independent four-GPU replicas, each with its own model process, KV pool and health check.
- Route requests across replicas using a stable router and session affinity where prefix reuse matters.
- This is the lower-risk baseline because TP4 is the documented MI300X default.
- Measure whether the node actually has two clean four-GPU XGMI groups and adequate CPU/NUMA bandwidth.

**Experiment B — one TP8 replica**
- Only use an exact upstream TP8 preset / run command that is confirmed to target MI300X, the chosen 1214 checkpoint and the installed image.
- Treat TP8 as a separate matched experiment, not as “twice the memory therefore twice the speed.”
- Measure collective overhead, per-rank KV capacity, TTFT, decode throughput, tail latency, tool-call completion and accepted coding tasks.

Do not launch either topology until the local inventory verifies eight physical MI300X devices and the owner approves an immutable experiment manifest.

### Qwen3.5 397B challenger

The vLLM recipe documents two 8-GPU modes:

- Text-only throughput: DP8 + Expert Parallel, \`--language-model-only\`, prefix caching.
- Multimodal: DP8 + Expert Parallel, data-parallel multimodal encoder and shared-memory processor cache.

For tool calling, the recipe documents \`--enable-auto-tool-choice\` and \`--tool-call-parser qwen3_coder\`. Use a separate serving profile and compare it against DeepSeek; do not load both large models into one eight-card replica simultaneously.

### Metrics required for every 8-GPU run

Record:
- Exact checkpoint revision, quantization and tokenizer / prompt format.
- GPU serial/model count, XGMI topology, ROCm/driver, host RAM, NUMA, NIC and image digest.
- TP/EP/DP, rank mapping, Engram/KV offload and cache policy.
- Input tokens, cached input tokens and generated output tokens separately.
- TTFT, TPOT/ITL, p50/p95/p99, prefill TPS, decode TPS and total TPS.
- Agent benchmark: completed tasks/hour, accepted patches/hour, test pass rate, regressions and cost per accepted task.
- Quality on the same fixed coding/reasoning/tool-use suite.
- Run duration, warmup, sample count, retries, failures and raw logs.

Never count cached prompt, prefill, rejected speculative drafts or synthetic acceptance lengths as committed code output. Never multiply a single-GPU result by eight and label it a measured eight-GPU result.

---

## 3. Current three-repository ownership and state

Remote GitHub snapshot checked on 2026-12-21. Local worktrees may differ; refresh all SHAs before coding.

| Repository | Main SHA checked | Canonical responsibility |
|---|---|---|
| \`BobIvans/miniature-infrence\` | \`90cd33f218723b62a4f81d5970955d5747d42bf3\` | Universal control plane, Task DAG, permissions, memory integration, provider routing, budgets, product UX and integration |
| \`BobIvans/super\` | \`42974bee18536961fe6e0c491265ff9614f215c4\` | DeepSeek inference, ROCm/vLLM/AITER, AMD GPU placement, kernel tuning and reproducible hardware evidence |
| \`BobIvans/studious-pancake\` | \`b37533024b147cf407545c28e13e4af53c353366\` | RepoIntel producer, code snapshots/context packs, source provenance, Web3 research and offline/paper simulation |

Relevant currently open proposals at the snapshot:

- Miniature PR #127 remains **OPEN / DRAFT / FROZEN**. Its freeze/accelerator scope is not silently overridden by this guide.
- Miniature PR #145 contains an inference economics proposal, not proof that the 1214 TP4/TP8 benchmark has been reproduced.
- Miniature PR #150 aggregates Laya/control-plane requirements; it is a documentation aggregator, not an implementation mega-PR.
- SUPER PR #1 is an open Draft architecture baseline; it is not merged into \`main\`.
- Studious PR #733 is an open Draft institutional AI capital research document.

Before implementation, Codex must inspect current main, open PR ancestry and statuses, exact docs/branches, local changes and CI. Do not stack a code PR on a stale or unmerged document branch without explicitly resolving its dependency.

### Preserve existing owners

**Miniature**
- \`AGENTS.md\`, \`README.md\`, \`docs/roadmap/TASK_001_AGENT_SHELL_AND_MI300X_FACTORY_LEAD.md\`
- \`docs/roadmap/ACTIVE_SCOPE_MI300X_CREDIT_100.md\`
- \`docs/architecture/MVP_SHELL_DESIGN.md\`
- \`docs/integrations/REPOSITORY_BRICK_MATRIX.md\`
- \`docs/integrations/STUDIOUS_PANCAKE_GAP_MAP.md\`
- \`docs/agents/ROLE_ASSIGNMENT_PLAYBOOK.md\`
- \`docs/roadmap/MVP_WORKSTREAMS.json\`

Important current-scope conflict: Miniature's main README/active scope still describe a **single physical MI300X** local-first credit campaign. Its Task 001 says not to silently expand to 4/8 GPUs. The current PR #127 freeze also remains in force. This guide records an eight-GPU future qualification route only; it does not change those controls.

**SUPER**
- Main README targets one DeepSeek-V4.1-Flash-1214 service across four MI300X GPUs.
- PR #1's proposed architecture branch adds a continuous co-evolution and experiment framework, but it is still Draft/unmerged.
- Read \`AGENTS.md\`, \`ROADMAP.md\`, \`ARCHITECTURE_DECISIONS.md\` and the controlled-GPU-experiment skill on the current relevant branch.
- Do not let an eight-GPU experiment silently overwrite the four-GPU baseline or historical architecture decisions. Record an explicit new capacity profile and compare it with the existing baseline.

**Studious Pancake**
- Read root \`AGENTS.md\`, \`CODEX_START_HERE.md\`, \`MULTI_AGENT_EXECUTION_PLAN.md\`, \`PROJECT_KNOWLEDGE_BASE_MAP.md\`, \`TASK_INDEX.md\` and relevant immutable technical dossiers.
- Reuse \`src/intelligence/repo_snapshot.py\`, \`repo_manifest.py\`, \`repo_source.py\`, \`repo_groups.py\`, \`repo_history.py\`, \`repo_coverage.py\` and \`context_pack.py\`.
- The current inspected RepoIntel parser has Python AST coverage; other languages can report unsupported. Extend behind its existing interface only when the code audit confirms the gap.
- Do not copy its graph into Miniature or create another financial/market graph, quote engine, simulation authority or trading execution backend.

---

## 4. The very first code to run now: read-only repository + GPU handoff

**Do this before installing packages, editing code, launching GPUs or changing branches.** Open PowerShell in the parent folder containing these three checkouts. Paste the script below. It collects local SHAs, branches, dirty worktrees, recent commits, PR lists (if GitHub CLI is authenticated) and AMD GPU visibility. It deliberately omits remote URLs, environment variables, credentials and file contents.

\`\`\`powershell
$ErrorActionPreference = 'Continue'
$repoNames = @('miniature-infrence', 'super', 'studious-pancake')
$outFile = Join-Path (Get-Location) 'repo-handoff.md'
$lines = [System.Collections.Generic.List[string]]::new()

function Add-Block([string]$Title, [string]$Body) {
    $lines.Add("## $Title")
    $lines.Add('')
    $lines.Add(($Body.Trim()))
    $lines.Add('')
}

$lines.Add('# Local Repository & AMD GPU Handoff')
$lines.Add("Collected: $(Get-Date -Format o)")
$lines.Add("Host: $env:COMPUTERNAME")
$lines.Add('')

foreach ($name in $repoNames) {
    $path = Join-Path (Get-Location) $name
    if (-not (Test-Path (Join-Path $path '.git'))) {
        Add-Block $name "NOT FOUND as a Git checkout at: $path"
        continue
    }

    $head = (& git -C $path rev-parse HEAD 2>&1 | Out-String).Trim()
    $branch = (& git -C $path branch --show-current 2>&1 | Out-String).Trim()
    $status = (& git -C $path status --short --branch 2>&1 | Out-String).Trim()
    $recent = (& git -C $path log -8 --date=short --pretty=format:'%h %ad %s' 2>&1 | Out-String).Trim()
    $branches = (& git -C $path branch --all --no-color 2>&1 | Select-Object -First 40 | Out-String).Trim()
    $diff = (& git -C $path diff --stat 2>&1 | Out-String).Trim()
    $tracked = (& git -C $path ls-files 2>&1 | Select-Object -First 250 | Out-String).Trim()

    Add-Block "$name — local state" @"
Path: $path
Branch: $branch
HEAD: $head

### Status
$status

### Recent commits
$recent

### Branches (first 40)
$branches

### Uncommitted diff summary
$diff

### Tracked files (first 250)
$tracked
"@
}

if (Get-Command gh -ErrorAction SilentlyContinue) {
    foreach ($repo in @('BobIvans/miniature-infrence','BobIvans/super','BobIvans/studious-pancake')) {
        $prList = (& gh pr list --repo $repo --state open --limit 80 --json number,title,headRefName,baseRefName,isDraft,updatedAt 2>&1 | Out-String).Trim()
        Add-Block "$repo — open PRs (GitHub CLI)" $prList
    }
} else {
    Add-Block 'GitHub CLI' 'gh is not installed; remote PR state must be read from GitHub.'
}

if (Get-Command amd-smi -ErrorAction SilentlyContinue) {
    $gpu = (& amd-smi list 2>&1 | Out-String).Trim()
    Add-Block 'amd-smi list' $gpu
}
if (Get-Command rocm-smi -ErrorAction SilentlyContinue) {
    $gpu = (& rocm-smi --showproductname --showmeminfo vram 2>&1 | Out-String).Trim()
    Add-Block 'rocm-smi product + VRAM' $gpu
}
if (Get-Command rocminfo -ErrorAction SilentlyContinue) {
    $gpu = (& rocminfo 2>&1 | Select-String 'Name:|Marketing Name:|gfx942|Agent' | Select-Object -First 100 | Out-String).Trim()
    Add-Block 'rocminfo GPU summary' $gpu
}

$lines | Set-Content -Path $outFile -Encoding utf8
Write-Host "Created: $outFile"
Write-Host "Please upload repo-handoff.md to the ChatGPT conversation."
\`\`\`

If the three repositories are not sibling folders, change the three paths in \`$repoNames\` / \`$path\` to the actual local checkout paths and rerun. If the GPUs live on a remote Linux host, run the GPU commands there and append their output; do not infer that the Windows development machine owns the MI300X cards.

**What to send back:** upload \`repo-handoff.md\`. This tells us which branches and local changes Codex must preserve and whether eight MI300X devices are visible. Do not upload \`.env\`, shell history, tokens, cookies, SSH keys, wallet files, model credentials or full browser profiles.

---

## 5. First implementation after the handoff: one bounded preflight task

The first code task should be a read-only **cross-repository preflight / inventory command**, not the full agent swarm and not a GPU launch.

Suggested task ID: \`MINI-BOOT-001\`

**Owner:** Miniature control-plane maintainer  
**Inputs:** the three exact repo SHAs; explicit local paths; optional read-only hardware discovery  
**Writes:** one timestamped JSON + Markdown report under a user-selected output directory outside the repositories  
**Capabilities:** read-only Git inspection, file inventory, known-doc discovery, optional \`amd-smi\` / \`rocm-smi\` / \`rocminfo\`  
**Must not:** change branches, modify tracked/untracked files, install dependencies, read secrets, enumerate browser cookies, launch GPUs, download model weights, access paid APIs, create cloud instances or execute Web3 transactions

Acceptance:
- Captures exact SHA, branch and dirty state for each repository.
- Lists open PR metadata when GitHub CLI is available; otherwise explicitly records NOT_CHECKED.
- Records model/runtime/GPU availability as observed or UNKNOWN, never inferred.
- Finds the required AGENTS/README/ROADMAP/architecture/decision docs by repository.
- Produces deterministic, hashable JSON and a human-readable report.
- Clean-checkout test uses temporary fixture repositories and proves no source files were changed.

Only after this report is reviewed should the coordinator select the first implementation task from the actual DAG.

---

## 6. Proposed delivery sequence

| Order | Task | Owner | Execution |
|---|---|---|---|
| 0 | Collect three-repo + GPU handoff | User / Codex | Read-only |
| 1 | Reconcile main, local branches, PR stacks, owners and blockers | Miniature | Read-only |
| 2 | Build or verify the local mock control-plane path | Miniature | No GPU / no cloud |
| 3 | Verify Studious RepoIntel read-only context adapter | Studious producer + Miniature consumer | Fixture / read-only |
| 4 | Verify Hermes/multi-agents worker, lease, halt, worktree and evaluator lifecycle | Miniature | Local mock worker |
| 5 | Confirm physical eight-GPU host and approved experiment budget | Operator | Read-only until approval |
| 6 | Pin and qualify DeepSeek 1214 TP4/TP8 and Qwen3.5 DP8/EP | SUPER | Separate controlled GPU experiments |
| 7 | Compare solo vs swarm on the same bounded coding tasks | Miniature + SUPER + Studious | Measured, independently evaluated |
| 8 | Only then add production API, customer deployment or commercial claims | Miniature | Separate approval and security review |

### Stop / rollback conditions

Stop dispatch if repo SHA changes under a task, path ownership overlaps, a lease/fencing check fails, model identity changes, GPU count/topology differs from the manifest, a cost is unknown, the evaluator is unavailable, or a worker attempts an external side effect. Keep candidate patches uncommitted and preserve receipts. No implementation PR is merged without owner review.

---

## 7. Primary source register (checked 2026-12-21)

**AMD / vLLM**
- vLLM DeepSeek V4.1 Flash recipe (includes the 1214 FP8 variant and MI300X/gfx942 settings): https://github.com/vllm-project/vllm/blob/main/recipes/models/deepseek-ai/DeepSeek-V4.1-Flash.yaml
- vLLM recipe UI: https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4.1-Flash
- Qwen3.5 397B-A17B vLLM deployment guide; eight MI300X verification and DP8/EP examples: https://github.com/vllm-project/recipes/blob/main/models/Qwen/Qwen3.5.md
- AMD ROCm vLLM V1 optimization guide: https://rocm.docs.amd.com/projects/ai-ecosystem/en/latest/optimization/vllm-v1-optimization.html
- AMD Kimi K3.1 Pro article (8× MI355X evidence; not MI300X): https://www.amd.com/en/developer/resources/technical-articles/2026/kimi-k3-1-pro-on-amd-instinct-gpus.html

**Canonical project repositories**
- Miniature Inference: https://github.com/BobIvans/miniature-infrence
- SUPER: https://github.com/BobIvans/super
- Studious Pancake: https://github.com/BobIvans/studious-pancake

**Current Miniature documents to reuse**
- \`docs/roadmap/TASK_001_AGENT_SHELL_AND_MI300X_FACTORY_LEAD.md\`
- \`docs/roadmap/ACTIVE_SCOPE_MI300X_CREDIT_100.md\`
- \`docs/architecture/MVP_SHELL_DESIGN.md\`
- \`docs/integrations/REPOSITORY_BRICK_MATRIX.md\`
- \`docs/integrations/STUDIOUS_PANCAKE_GAP_MAP.md\`
- \`docs/agents/ROLE_ASSIGNMENT_PLAYBOOK.md\`
- \`docs/roadmap/MVP_WORKSTREAMS.json\`

**Bottom line:** run the read-only PowerShell handoff first. With the resulting local branch/dirty-state and GPU evidence, choose exactly one next implementation task. Do not start an eight-GPU model launch merely because eight cards are named in a plan.
