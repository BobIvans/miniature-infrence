# AMD Inference Factory — $100 MI300X Campaign

A portable, evidence-driven inference factory and universal agent shell. The active execution target is **one physical AMD Instinct MI300X (gfx942)** under AMD Developer Cloud's $100 MI300X credit. Work for MI355X, multi-GPU and remote-memory systems is preserved in the archive and is not active.

The first objective is not to maximize raw token counts or agent count. It is to maximize independently verified useful work and quality-adjusted committed output per dollar.

## Current execution order

1. **[Task 001 — Universal Agent Shell and MI300X Credit-Aware Factory Control Plane](docs/roadmap/TASK_001_AGENT_SHELL_AND_MI300X_FACTORY_LEAD.md)** — first coding-agent assignment. Build one durable control plane for bounded long-running parallel work: goal/task graph, task ledger, leases/fencing, isolated worktrees, ChangeIntent, evaluator, budget governor, inference admission, telemetry, recovery and local scale simulation. No GPU/cloud spend.
2. **[Task 003 — Inkling 2 Mini / one-MI300X 300M/hour optimization campaign](docs/roadmap/TASK_003_INKLING_MI300X_300M_GOODPUT.md)** — owner-directed candidate lane after Task 001 prerequisites. Qualifies the Seekr ROCm FP8 path, adds whole-system profiling and durable agent memory handoff, and extends into a proposed Nanbeige worker + Inkling senior-review portfolio. The dual-model path and all throughput targets remain unqualified.
3. **[Task 002 — Single-MI300X Credit-Optimized Inference Factory](docs/roadmap/TASK_002_MI300X_SINGLE_GPU_CREDIT_INFERENCE_FACTORY.md)** — separate DeepSeek-1017 feasibility lane; do not substitute its model or results for Task 003.
4. **[Active $100 scope](docs/roadmap/ACTIVE_SCOPE_MI300X_CREDIT_100.md)** — active hardware, prioritization and archive rules.
5. **[Active MI300X deployment profile](docs/roadmap/MI300X_CREDIT_DEPLOYMENT_PROFILE.json)** — machine-readable one-card profile. Full 1017 TP1 is BLOCKED_UNQUALIFIED by default.
6. **[Active work-package backlog](docs/roadmap/WORK_PACKAGE_BACKLOG.json)** — INF-058..INF-100; the dependency DAG is validated.
7. **[Benchmark contract](docs/benchmarking/BENCHMARK_CONTRACT.md)** — output/input/cache/speculation and single-card measurement definitions.
8. **[Agent workspace protocol](docs/architecture/AGENT_WORKSPACE_PROTOCOL.md)** — existing task, ownership, ChangeIntent, safety and evaluation architecture.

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
- [Inkling 2 Mini / 300M-hour campaign](docs/roadmap/TASK_003_INKLING_MI300X_300M_GOODPUT.md) — INF-083..INF-100 for exact model qualification, batch saturation, MoE kernels, DSpark, adaptive loops, Strategy Intelligence and permissioned model learning.
- [MI300X system capacity and agent memory continuity](docs/architecture/MI300X_SYSTEM_CAPACITY_AND_AGENT_MEMORY_CONTINUITY.md) — full hardware data-path qualification, per-pass Inkling memory, and checkpoint/handoff/resume architecture.
- [MI300X dual-model dynamic inference portfolio](docs/roadmap/MI300X_DUAL_MODEL_DYNAMIC_INFERENCE_PORTFOLIO.md) — Nanbeige worker + Inkling senior-review routing, KV payload estimates, co-resident memory qualification, dynamic contexts, and voice/PC capture.
- [Local Google memory fabric, retrieval and decision engine](docs/architecture/LOCAL_GOOGLE_MEMORY_FABRIC_RETRIEVAL_AND_DECISION_ENGINE_2026-12-11.md) — resumable ingestion, typed provenance, hybrid multilingual search, graph ranking, RU/EN translation, and bounded decision planning.
- [MI300X pre-launch capacity and evolutionary swarm playbook](docs/roadmap/MI300X_PRELAUNCH_CAPACITY_AND_EVOLUTIONARY_SWARM_PLAYBOOK_2026-12-11.md) — measured preflight, Nanbeige/Inkling routing, diversity-aware candidate iteration, Red-Team verification and selective expert review.
- [MI300X small-model agent brief](docs/roadmap/MI300X_SMALL_MODEL_AGENT_BRIEF_2026-12-11.md) — compact execution contract for limited-context English coding agents.


## Hardware and model reality

AMD documents MI300X with 192 GB HBM3 and peak theoretical memory bandwidth of 5.3 TB/s. The current vLLM DeepSeek V4.1 recipe records approximately 476 GiB of checkpoint data and uses TP4 across four physical MI300X cards. It does not establish a full-model TP1 deployment on one card. Engram offload alone does not prove that the remaining model, runtime buffers, graph memory and KV can be served.

Therefore:
- Exact DeepSeek V4.1-Flash-1017 remains the target checkpoint.
- Full 1017 on one MI300X is BLOCKED_UNQUALIFIED until a versioned, independently tested profile proves it.
- A smaller model or V4-0731 can be used only as a clearly named platform control; it is not 1017 evidence.
- Do not silently substitute FP8 (0909), V4-0731, a derivative quantization or a multi-GPU/per-GPU-normalized result.
- One physical GPU is the active budget envelope. No MI355X rental or 8× MI300X node is part of this campaign.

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
