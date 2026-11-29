# Inference Evidence and Coding-Goodput Workstreams

**Status:** proposed follow-up work packages for the active one-MI300X campaign  
**Parent:** active `main` documentation stack (PRs #1, #2, #3, #5 and #6 merged; PR #4 closed without merge)  
**Scope:** documentation, local harnesses and evidence contracts first; any GPU/cloud execution still requires the approval already specified in TASK 002.

## Why these additions exist

TASK 001 already defines the universal control plane and the local mock-worker vertical slice. TASK 002 already defines the single-card serving lane and its broad optimization order. These work packages do not replace either task and must not be pulled into TASK 001's first implementation slice.

They close the evidence gap between having optimization ideas and being able to prove which changes improve real coding-agent outcomes. In particular, they separate:

1. aggregate coding-token allowance;
2. total committed model output tokens/hour;
3. committed code-output tokens/hour;
4. accepted coding tasks/patches/hour.

These are different metrics and must never be substituted for one another.

## Target semantics and first-order feasibility warning

The active model target is `thinkingmachines/Inkling-2-Mini` on one physical MI300X/gfx942. The active stretch target is **30M committed output tokens/hour**, or **8,333.33 output tokens/second sustained**. It is UNQUALIFIED and is not a forecast or Definition-of-Done promise. Code output and reasoning output must be reported as subsets, never substituted for total committed output.

The 300M aggregate coding-token allowance in `docs/operations/300M_TOKEN_BUDGET_PLAYBOOK.md` is a resource budget, not a throughput rate. The former DeepSeek 500M committed-output/hour and 300M committed-code-output/hour targets are superseded for this campaign. The earlier DeepSeek feasibility note is retained only as historical material.

The model/runtime prerequisite is critical: the current official SGLang Inkling-2-Mini cookbook lists AMD MI350X/MI355X (gfx950), not MI300X/gfx942, and states that other ROCm GPUs refuse at launch. SGLang #52751 is Mini-on-gfx950, while #53100 is Inkling-2-Small-on-gfx942. Neither proves the exact Mini/gfx942 combination. The first technical gate is therefore a model-specific, read-only compatibility audit, not a performance tuning sprint.

## New active work packages

### INF-074 — Reproducible coding workload corpus and inference load/replay harness

Create a hash-pinned workload corpus covering repository understanding, code generation, tool cycles, short/medium/long prompts, cache hit/miss, prefill/decode mixes and long-horizon sessions. Provide deterministic replay with both open-loop arrival rates and closed-loop concurrency, plus cancellation, deadlines, bursts, steady-state soaks and fixed seeds.

The harness must prevent coordinated omission in open-loop tests and report offered load separately from achieved throughput. It must have an offline mock mode so request accounting and replay correctness can be qualified without a GPU, a cloud instance or model downloads.

**Required receipt:** exact model/tokenizer/runtime/hardware identity; workload manifest SHA; random seed; offered and admitted load; active sessions and decode streams; committed output/code/reasoning counters; input/prefill/cache/rejected-draft counters; TTFT/ITL and p50/p90/p95/p99; quality; cost or UNPRICED status.

### INF-075 — MI300X profile-guided bottleneck attribution, roofline and experiment control

Profile the complete serving path rather than only kernel microbenchmarks. Attribute time and bytes across queueing, tokenization, CPU scheduling, prefill, decode, MoE experts, attention/indexing, KV/cache, Engram/host offload and tool/frontend overhead. Capture HBM, host-memory, PCIe/NUMA, GPU utilization, clocks, temperature and power/energy when exposed by the provider.

Maintain a profile-specific roofline using actual model parameter activation, dtype, operator shape and transfer traffic. Every experiment changes one principal variable against a pinned baseline before combined settings are tested. Keep features behind flags and record rollback settings.

**Promotion rule:** a speedup is accepted only when the same model, workload, hardware, precision and quality floor are used; the end-to-end effect is reproduced with uncertainty reported. Never multiply expected speedups or treat a microbenchmark/peak as serving goodput.

### INF-076 — Coding-agent end-to-end goodput and accepted-work frontier

Build a pinned task suite spanning research, repository understanding, implementation, tests, debugging, review and multi-step tool workflows. Compare solo and swarm execution on identical snapshots, acceptance criteria, budgets and evaluator-owned holdouts.

Measure accepted tasks and patches per hour, accepted outcomes per million aggregate tokens, cost per accepted task, time-to-integrated-result, reviewer effort, regression/rollback rate and per-task-class quality. Raw token generation, worker self-reports and unmerged patches do not count as accepted work.

**Promotion rule:** a larger swarm or more expensive model is adopted only when its marginal accepted-work lift over the simpler baseline is reproduced without violating quality, correctness, latency, security or budget floors.

### INF-077 — Goal-conditioned strategy, tool and repository capability catalog contract

Audit the existing strategy pack, component manifests, worker capability registry and RepoIntel metadata first. Only if fields are missing, define a versioned declarative contract for strategy applicability, prerequisites, source/license/version, owner, interfaces, required tools and repository capabilities, risk, budgets, KPIs, evidence, lifecycle and rollback.

Bind these records to the existing GoalContract, task DAG, capability registry and evidence ledger. This is a selection and provenance contract, **not** a new scheduler, strategy graph, repository graph, tool authority or task ledger. Strategy records cannot grant permissions or dispatch work by themselves. Existing manifests remain canonical wherever they already cover the need.

### INF-078 — Cross-language RepoIntel coverage through the canonical parser interface

Measure structural-index coverage only for languages present in the repositories selected by an approved goal. Where a real gap blocks scope ownership or impact analysis, add one parser adapter at a time behind the existing Studious Pancake parser contract; Tree-sitter is a candidate, not a mandatory dependency.

Receipts must distinguish supported, partial, unsupported, parse-error and stale states. Preserve existing snapshot, manifest, history, coverage and graph owners. Never treat unsupported files as fully analyzed and never build a parallel graph.


### INF-079 — SUPERSEDED: prior 300M committed code-output tokens/hour target

This former proposal is retained for audit history only. It is superseded by the active 30M committed total-output tokens/hour target for Inkling-2-Mini. Do not dispatch INF-079 or use it as an active performance target. The code-output counter remains a subset metric and should still be reported separately.

### INF-080 — Adversarial security qualification for the governed agent swarm

Build a local/mock red-team corpus for prompt injection from repositories, issues, web/tool outputs, agent messages and generated artifacts. Test capability escalation, secret access/exfiltration, worktree escape, cross-task artifact confusion, worker impersonation, stale/revoked grants, A2A trust failures, lease fencing, restart and out-of-band halt. Preserve reproducible attack receipts and regression tests. No live credentials, cloud spend or financial authority is permitted.

### INF-081 — Long-horizon memory, context compaction and evidence-faithfulness qualification

Test multi-session task continuity under context pressure, compaction, handoffs, contradictions and source updates. Measure fact coverage, provenance retention, retrieval precision, stale-memory invalidation and task quality. Validate skill/memory promotion and forgetting against sealed holdouts. Security, approval, budget and halt policy must remain outside model-editable memory and compactable context.

### INF-082 — Operator control surface for long-running swarm runs and safe intervention

Deliver a local-first CLI/API, with a dashboard only if justified, to inspect goals, task DAGs, leases, budgets, traces, evidence and integration status. Provide audited, idempotent pause/resume/cancel/retry/escalation and show approval, halt, budget, evaluation and stale-lease state. The interface must be a thin adapter over the one canonical scheduler/ledger and must not bypass capability, spend, evaluation, merge or financial-action gates.

### INF-083..INF-090 — Inkling-2-Mini / MI300X-specific qualification

These are the model-specific follow-ons to the generic control-plane and evidence packages above. Their precise deliverables, owners and dependency edges are defined in the canonical [active work-package backlog](WORK_PACKAGE_BACKLOG.json) and the [Inkling-2-Mini execution plan](INKLING_2_MINI_MI300X_EXECUTION_PLAN.md):

- **INF-083:** prove or block the full Inkling-2-Mini + SGLang + gfx942 compatibility path.
- **INF-084:** qualify candidate gfx942 kernel patches against Mini's actual NVFP4/MXFP8 shapes and numerical correctness.
- **INF-085:** qualify native SGLang DSpark and acceptance-aware scheduling.
- **INF-086:** measure Unified Radix Cache, HiCache and the SGLang LMCache MP standalone-server path; keep ATOM's plugin as a separate vLLM lane; CPU DRAM before optional NVMe.
- **INF-087:** context-aware logical queues, session/cache affinity (SAAR-inspired), decode fairness and prefill-saturation circuit breaker.
- **INF-088:** optional sequential llama.cpp/ROCmFPX comparison with the gfx942 NVFP4 scale fix.
- **INF-089:** optional same-card prefill/decode process isolation, only after profiling demonstrates a useful hypothesis.
- **INF-090:** streaming output-integrity watchdog, reasoning/tool-loop detection, bounded cancellation and profile-scoped quarantine.

INF-079 remains in the backlog as a superseded historical target and must not be dispatched.
 
## Dependency and sequencing rules

- INF-074 and INF-075 are prerequisites for broad inference optimization promotion (INF-068).
- INF-076 is required before claiming that a model, tool, team topology or swarm configuration improves coding productivity; it also informs later harness evolution (INF-073).
- INF-077 is an audit-first architecture task. If the current component/capability manifests already satisfy the contract, record the reuse decision and do not add another catalog.
- INF-078 is conditional. Dispatch only for an explicitly selected repository/language where the canonical graph's coverage gap materially affects a task.
- INF-067 must remain a fail-closed exact-model/single-card feasibility verdict. A smaller control model may qualify platform bring-up only.
- No task in this addendum authorizes a cloud instance, GPU spend, model download, external paid provider, public endpoint or PR merge.

## Explicitly deferred

Do not reactivate MI355X, TP4/TP2 multi-card, EP/DP/DeepEP, remote RDMA/CXL, Mooncake, NVMe active-KV, multi-node inference or broad multi-engine bake-offs for this $100 campaign. Multi-repository atomic change coordination is also deferred until a real cross-repository goal requires it; the initial shell should record each repository's exact SHA rather than pretend that separate Git repositories can be committed atomically.

## Sources to pin and re-check at execution time

- [Thinking Machines Inkling-2-Mini model card](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [SGLang Inkling-2-Mini cookbook](https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini)
- [SGLang Inkling 2 day-0 support post](https://www.sglang.io/blog/inkling-2-small-day0-support)
- [SGLang LMCache Unified Radix Cache integration PR #38652](https://github.com/sgl-project/sglang/pull/38652)
- [LMCache UnifiedLMCacheMPConnector PR #4828](https://github.com/LMCache/LMCache/pull/4828)
- [ROCm/ATOM LMCache recipe](https://github.com/ROCm/ATOM/blob/main/recipes/Agentic-Kimi-K3.md)
- [Semantic Router SAAR PR #1989](https://github.com/vllm-project/semantic-router/pull/1989)
- [REPOMIND AITER correctness regression report](https://devcommunity.amd.com/t/repomind-open-source-repo-scale-coding-agent-on-a-single-mi300x-256k-context-fp8-31-31x-concurrency-verified/505)
- [AMD MI300X specifications](https://www.amd.com/en/products/accelerators/instinct/mi300x.html)
- [Inkling-2-Mini MI300X execution plan](INKLING_2_MINI_MI300X_EXECUTION_PLAN.md)

External source versions, hardware support claims and model/runtime compatibility must be re-fetched and pinned at implementation time.
