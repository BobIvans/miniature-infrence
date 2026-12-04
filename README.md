# AMD Inference Factory — $100 MI300X Campaign

A portable, evidence-driven inference factory and universal agent shell. The active execution target is **one physical AMD Instinct MI300X (gfx942)** under AMD Developer Cloud's $100 MI300X credit. Work for MI355X, multi-GPU and remote-memory systems is preserved in the archive and is not active.

The first objective is not to maximize raw token counts or agent count. It is to maximize independently verified useful work and quality-adjusted committed output per dollar.

## Canonical one-PR Command Center campaign

The current coordinated browser Command Center and agent-swarm build is tracked by the [single parent mission PR #94](https://github.com/BobIvans/miniature-infrence/pull/94). Start at [START_HERE_SINGLE_PR_SWARM.md](docs/mission/START_HERE_SINGLE_PR_SWARM.md). Repository engineering, agent contracts, schemas and logs are in English; user-facing conversation is in Russian.

The mission starts with a read-only W0 audit. A copy-ready coordinator prompt is available in [SINGLE_PR_CODING_AGENT_DISPATCH_PROMPT_2026-12-04.md](docs/mission/SINGLE_PR_CODING_AGENT_DISPATCH_PROMPT_2026-12-04.md). It can be pasted into Antigravity/Codex only where the host actually supports independent subagents and isolated worktrees. A GitHub comment is not an executable trigger until the authenticated webhook and Cloud Mission API are implemented and deployed. The current ChatGPT conversation tab is not the deployed Command Center.

For this campaign, workers use separate branches/worktrees and path leases, but only one integration writer updates the parent PR. Do not create one child PR per Miniature task. Cross-repository source changes remain in the canonical owner repository and are referenced by exact commit/PR receipts here.

## Current execution order

1. **[Task 001 — Universal Agent Shell and MI300X Credit-Aware Factory Control Plane](docs/roadmap/TASK_001_AGENT_SHELL_AND_MI300X_FACTORY_LEAD.md)** — first coding-agent assignment. Build one durable control plane for bounded long-running parallel work: goal/task graph, task ledger, leases/fencing, isolated worktrees, ChangeIntent, evaluator, budget governor, inference admission, telemetry, recovery and local scale simulation. No GPU/cloud spend.
2. **[Task 002 — Single-MI300X Credit-Optimized Inference Factory](docs/roadmap/TASK_002_MI300X_SINGLE_GPU_CREDIT_INFERENCE_FACTORY.md)** — next assignment after Task 001. Establish a pinned one-card ROCm serving lane and a truthful exact-1017 feasibility verdict.
3. **[Active $100 scope](docs/roadmap/ACTIVE_SCOPE_MI300X_CREDIT_100.md)** — active hardware, prioritization and archive rules.
4. **[Active MI300X deployment profile](docs/roadmap/MI300X_CREDIT_DEPLOYMENT_PROFILE.json)** — machine-readable one-card profile. Full 1017 TP1 is BLOCKED_UNQUALIFIED by default.
5. **[Active work-package backlog](docs/roadmap/WORK_PACKAGE_BACKLOG.json)** — INF-058..INF-082; the dependency DAG is validated.
6. **[Benchmark contract](docs/benchmarking/BENCHMARK_CONTRACT.md)** — output/input/cache/speculation and single-card measurement definitions.
7. **[Agent workspace protocol](docs/architecture/AGENT_WORKSPACE_PROTOCOL.md)** — existing task, ownership, ChangeIntent, safety and evaluation architecture.

## Architecture and integration references

- [MVP shell design](docs/architecture/MVP_SHELL_DESIGN.md) — inference, agent control and repository-knowledge planes.
- [MVP workstreams](docs/roadmap/MVP_WORKSTREAMS.json) and [MVP build playbook](docs/operations/MVP_BUILD_PLAYBOOK.md) — first assembly sequence and acceptance gates.
- [Repository brick matrix](docs/integrations/REPOSITORY_BRICK_MATRIX.md) — upstream choices, provenance and deferred alternatives.
- [Studious Pancake gap map](docs/integrations/STUDIOUS_PANCAKE_GAP_MAP.md) — existing RepoIntel owners to reuse rather than duplicate.
- [Agent roles and workflow](docs/agents/ROLE_ASSIGNMENT_PLAYBOOK.md) — worker roles, task packet, review and evaluator separation.
- [300M aggregate coding-token budget](docs/operations/300M_TOKEN_BUDGET_PLAYBOOK.md) — budget allocation and token-efficiency rules.
- [Agent-shell tooling decision matrix](docs/architecture/AGENT_SHELL_TOOLING_DECISION_MATRIX.md) — durable execution, MCP, A2A and observability boundaries.
- [Advanced swarm architecture index](docs/architecture/ADVANCED_SWARM_INDEX.md) — recursive goals, ChangeIntent, reusable primitives, cache-aware execution, evidence and security.
- [Inference evidence and coding-goodput workstreams](docs/roadmap/INFERENCE_EVIDENCE_AND_GOODPUT_WORKSTREAMS.md) — INF-074..INF-082 for replay, profiling, accepted coding work, capability governance, security, memory fidelity and operator control.


## Hardware and model reality

AMD documents MI300X with 192 GB HBM3 and peak theoretical memory bandwidth of 5.3 TB/s. The current vLLM DeepSeek V4.1 recipe records approximately 476 GiB of checkpoint data and uses TP4 across four physical MI300X cards. It does not establish a full-model TP1 deployment on one card. Engram offload alone does not prove that the remaining model, runtime buffers, graph memory and KV can be served.

Therefore:
- Exact DeepSeek V4.1-Flash-1017 remains the target checkpoint.
- Full 1017 on one MI300X is BLOCKED_UNQUALIFIED until a versioned, independently tested profile proves it.
- A smaller model or V4-0731 can be used only as a clearly named platform control; it is not 1017 evidence.
- Do not silently substitute FP8 (0909), V4-0731, a derivative quantization or a multi-GPU/per-GPU-normalized result.
- One physical GPU is the active budget envelope. No MI355X rental or 8× MI300X node is part of this campaign.

### Inkling 2 Mini compatibility note

The upstream Inkling 2 Mini checkpoint is about 20GB, 26.4B parameters and has a fixed three-pass looped core. Stock upstream ROCm serving remains **BLOCKED_PLATFORM_COMPATIBILITY** for the exact Mini/MI300X lane in the current vLLM support note.

A separate third-party candidate, `seekr-org/Inkling-2-Mini-FP8-ROCm`, reports a 29GB row-scaled E4M3FNUZ conversion and a custom ROCm vLLM build on one MI300X. Its published model card reports 122.2 end-to-end output tokens/s at concurrency 8; these are author-reported results, not our measurements. The fork's source repository/full commit and all immutable model file hashes are not yet pinned. Mission task W4-05 performs a no-spend provenance audit before model download or GPU launch; until it passes independent reproduction, the candidate remains **EXPERIMENTAL** and the default compatibility resolver remains blocked.

At 122.2 end-to-end output tokens/s, the reported rate is about 439,920 tokens/hour; the 30M/hour target requires about 8,333 output tokens/s, roughly 68 times higher. It is not currently qualified. See [the launch gate and benchmark sequence](docs/mission/INKLING_2_MINI_MI300X_COMPATIBILITY_AND_LAUNCH_GATE_2026-12-04.md).

## Agent-scale architecture

The shell may coordinate thousands of logical tasks and many thousands of agent-hours over time. That does not imply thousands of concurrent model generations. The agent task scheduler and GPU inference admission scheduler are separate. One control authority, one durable task/decision ledger, one serialized integration writer and one independent evaluator remain authoritative.

Use bounded worker fan-out, capability-aware placement, durable leases, fencing tokens, isolated worktrees, actual-diff verification, hierarchical budgets, evaluator backpressure and an out-of-band halt. Reuse the existing RepoIntel/Studious Pancake graph; do not build a competing repository intelligence system.

MCP is a tool adapter, A2A is a possible external-agent interoperability adapter, OpenTelemetry is for correlated traces, and Temporal is only a durable-execution candidate behind an ADR. None may become a competing scheduler or ledger.

- [500M/hour feasibility note](docs/benchmarking/MI300X_500M_OUTPUT_TOKENS_HOUR_FEASIBILITY.md) — first-order MI300X compute bound and model-fit blockers.

## Performance language

The stretch goal of **500M committed output tokens/hour** requires approximately **138,889 committed output tokens/second** sustained. It is an unqualified research north star, not an expectation or Definition-of-Done promise. Every result must specify exact model, physical GPU count, runtime, precision, workload, concurrency, quality and sustained duration. Cached prompt tokens, prefill tokens, rejected drafts and total-token counts are not committed output.


## 300M metrics: keep the units separate

The 300M aggregate coding-token allowance in the budget playbook is a cumulative resource envelope. The 300M committed **code-output tokens/hour** target is a separate single-MI300X research metric and remains UNQUALIFIED. The 500M committed **total output tokens/hour** north star is a third, distinct metric. None is a forecast or an automatic acceptance target.

## Archived — do not dispatch

The previous dual-SKU / MI355X / multi-GPU plan and its 57-package backlog are retained under docs/archive. They are not active work:
- [MI355X and multi-GPU roadmap archive](docs/archive/MI355X_DUAL_SKU_AND_MULTI_GPU_ROADMAP_ARCHIVE.md)
- [Legacy dual-SKU work-package backlog](docs/archive/WORK_PACKAGE_BACKLOG_DUAL_SKU_ARCHIVE.json)

Historical dual-SKU files remain for source preservation but have archive banners. Reactivation requires a separate owner-approved hardware budget and a new versioned task.

## Source starting points

- [AMD MI300X specifications](https://www.amd.com/en/products/accelerators/instinct/mi300x.html)
- [AMD ROCm workload optimization](https://rocm.docs.amd.com/projects/ai-ecosystem/en/latest/optimization/workload-optimization.html)
- [DeepSeek V4.1-Flash-1017 model card](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- [vLLM DeepSeek V4.1 recipe](https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4.1-Flash)
- [vLLM](https://github.com/vllm-project/vllm)
- [ROCm AITER](https://github.com/ROCm/aiter)
- [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28)
- [A2A protocol 1.0](https://a2a-protocol.org/v1.0.0/)
- [OpenTelemetry GenAI agent conventions](https://github.com/open-telemetry/semantic-conventions-genai)
- [Temporal durable execution](https://docs.temporal.io/durable-execution)

Every external component must be re-checked for current support, exact commit, license, dependency closure and reproducible evidence before integration.

## Repository status

These documents define architecture, research and execution assignments; they do not imply that runtime implementation, model download, GPU launch, cloud spend or benchmark qualification has occurred. Start implementation from the current `main` SHA and Task 001 only after reviewing `AGENTS.md`, the open PR state and exact upstream revisions. Any GPU/cloud launch or provider spend requires explicit owner approval.
