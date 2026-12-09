# Inkling-2-Mini Inference Factory — $100 MI300X Campaign

A portable, evidence-driven inference factory and universal agent shell. The active inference target is **Thinking Machines Inkling-2-Mini on one physical AMD Instinct MI300X (gfx942)** under AMD Developer Cloud's $100 MI300X credit. Exact model/runtime/gfx942 compatibility is not yet qualified for ANY engine; MI350X/MI355X and multi-GPU work are not active.

The first objective is not to maximize raw token counts or agent count. It is to maximize independently verified useful work and quality-adjusted committed output per dollar.

**Runtime priority (one engine per experiment, sequential comparisons only):**

1. **Seekr FP8 + ROCm vLLM** — primary baseline candidate. Locally UNQUALIFIED until the published recipe is reproduced on the one card (HF `seekr-org/Inkling-2-Mini-FP8-ROCm`, row-scaled E4M3FNUZ FP8, ROCm vLLM commit `391877c0f3`; external single-card reference ≈1,190.9 decode tok/s at 32K prompt/concurrency 8 — external evidence, never a local claim).
2. **Radiance IQ4R-V4 + DFlash2** — challenger. gfx942 UNQUALIFIED; artifact identity unverified upstream (DFlash2 exists: `incoai/Inkling-2-Mini-DFlash2`).
3. **SGLang + ROCm/HIP** — challenger. Exact Mini/gfx942 support UNQUALIFIED (official cookbook lists gfx950; #53100 is Inkling-2-Small, not Mini).
4. **llama.cpp/ROCmFPX** — sequential fallback and correctness reference (pin `396ed2cc` + issue #32790).

## Current execution order

1. **[Task 001 — Universal Agent Shell and MI300X Credit-Aware Factory Control Plane](docs/roadmap/TASK_001_AGENT_SHELL_AND_MI300X_FACTORY_LEAD.md)** — first coding-agent assignment. Build one durable control plane for bounded long-running parallel work: goal/task graph, task ledger, leases/fencing, isolated worktrees, ChangeIntent, evaluator, budget governor, inference admission, telemetry, recovery and local scale simulation. No GPU/cloud spend.
2. **[Task 002 — Single-MI300X Inkling-2-Mini Inference Factory](docs/roadmap/TASK_002_MI300X_SINGLE_GPU_CREDIT_INFERENCE_FACTORY.md)** — next assignment after Task 001. First qualify the primary baseline candidate (Seekr FP8 + ROCm vLLM, commit `391877c0f3`) for the exact Mini model on gfx942; challengers (Radiance IQ4R-V4+DFlash2, SGLang) and the llama.cpp/ROCmFPX fallback follow sequentially; do not assume MI350X/MI355X or Small-model support transfers.
3. **[INF-094 — Portable Context Capsule and External Coding-Agent CLI Bridge](docs/roadmap/INF_094_PORTABLE_CONTEXT_AND_AGENT_CLI_BRIDGE.md)** — after contract/sandbox/context prerequisites, connect the shell to the canonical Studious Pancake CLI and installed Gemini/Codex CLI workers; generate portable cross-chat handoffs. Local-first; no GPU spend is required for offline tests. Hermes is an optional adapter candidate, not a second orchestrator.
4. **[Task 003 — Real Worker Runtime and Evidence Completion Pack](docs/roadmap/TASK_003_AGENT_RUNTIME_COMPLETION.md)** — implementation strategy for INF-095..INF-099: real Git worktrees and patch lifecycle, durable ChangeIntent recovery/fencing, clean-checkout independent evaluation, OS-level process supervision, and real cache-aware backend usage/cost accounting. Local-first; no GPU or paid-provider calls are required for offline acceptance.
5. **[Active $100 scope](docs/roadmap/ACTIVE_SCOPE_MI300X_CREDIT_100.md)** — active hardware, prioritization and archive rules.
6. **[Active MI300X deployment profile](docs/roadmap/MI300X_CREDIT_DEPLOYMENT_PROFILE.json)** — machine-readable one-card profile. Inkling-2-Mini is UNQUALIFIED on gfx942 for every candidate engine until the exact model/runtime path is tested.
7. **[Active work-package backlog](docs/roadmap/WORK_PACKAGE_BACKLOG.json)** — INF-058..INF-099 (INF-079 superseded); the dependency DAG is validated.
8. **[Benchmark contract](docs/benchmarking/BENCHMARK_CONTRACT.md)** — output/input/cache/speculation and single-card measurement definitions.
9. **[Agent workspace protocol](docs/architecture/AGENT_WORKSPACE_PROTOCOL.md)** — existing task, ownership, ChangeIntent, safety and evaluation architecture.

## Architecture and integration references

- [MVP shell design](docs/architecture/MVP_SHELL_DESIGN.md) — inference, agent control and repository-knowledge planes.
- [MVP workstreams](docs/roadmap/MVP_WORKSTREAMS.json) and [MVP build playbook](docs/operations/MVP_BUILD_PLAYBOOK.md) — first assembly sequence and acceptance gates.
- [Repository brick matrix](docs/integrations/REPOSITORY_BRICK_MATRIX.md) — upstream choices, provenance and deferred alternatives.
- [Studious Pancake gap map](docs/integrations/STUDIOUS_PANCAKE_GAP_MAP.md) — existing RepoIntel owners to reuse rather than duplicate.
- [Agent roles and workflow](docs/agents/ROLE_ASSIGNMENT_PLAYBOOK.md) — worker roles, task packet, review and evaluator separation.
- [300M aggregate coding-token budget](docs/operations/300M_TOKEN_BUDGET_PLAYBOOK.md) — budget allocation and token-efficiency rules.
- [Agent-shell tooling decision matrix](docs/architecture/AGENT_SHELL_TOOLING_DECISION_MATRIX.md) — durable execution, MCP, A2A and observability boundaries.
- [Advanced swarm architecture index](docs/architecture/ADVANCED_SWARM_INDEX.md) — recursive goals, ChangeIntent, reusable primitives, cache-aware execution, evidence and security.
- [Inference evidence and coding-goodput workstreams](docs/roadmap/INFERENCE_EVIDENCE_AND_GOODPUT_WORKSTREAMS.md) — INF-074..INF-090 for replay, profiling, accepted coding work, security, memory fidelity, operator control, Inkling-specific serving qualification and the streaming integrity watchdog. INF-079 is superseded and non-dispatchable.
- [Inkling-2-Mini MI300X execution plan](docs/roadmap/INKLING_2_MINI_MI300X_EXECUTION_PLAN.md) — compatibility gate, upstream patch evidence, DSpark, caching, scheduling and the 30M/hour target. It includes SGLang LMCache multi-process qualification, session continuity, and runtime output-degeneration/loop safeguards.


## Hardware and model reality

Inkling-2-Mini is documented as a 26.4B-total / 3.4B base-active-parameter looped MoE with 128 routed experts, a three-pass loop core, mixed NVFP4/MXFP8 experts, bundled DSpark draft and up to 1M context. The SGLang cookbook describes an approximately 18 GB checkpoint. The exact model/quantization and working memory must be measured.

The current official SGLang Mini cookbook lists AMD MI350X/MI355X (gfx950), not MI300X/gfx942, and says other ROCm GPUs refuse at launch. SGLang #52751 is Mini on gfx950; #53100 is Inkling-2-Small on gfx942. Neither proves Mini on one MI300X. The exact target runtime profile remains BLOCKED_UNQUALIFIED until proven.

The active stretch goal is **30M committed output tokens/hour**, requiring 8,333.33 sustained committed output tokens/second. It is an unqualified research target, not a forecast or Definition-of-Done promise. Report code and reasoning output as subsets. The 300M aggregate coding-token allowance is a separate resource budget; the old DeepSeek 500M/hour and 300M code-output/hour goals are historical/superseded.

## Agent-scale architecture

The shell may coordinate thousands of logical tasks and many thousands of agent-hours over time. That does not imply thousands of concurrent model generations. The agent task scheduler and GPU inference admission scheduler are separate. One control authority, one durable task/decision ledger, one serialized integration writer and one independent evaluator remain authoritative.

Use bounded worker fan-out, capability-aware placement, durable leases, fencing tokens, isolated worktrees, actual-diff verification, hierarchical budgets, evaluator backpressure and an out-of-band halt. Reuse the existing RepoIntel/Studious Pancake graph; do not build a competing repository intelligence system.

MCP is a tool adapter, A2A is a possible external-agent interoperability adapter, OpenTelemetry is for correlated traces, and Temporal is only a durable-execution candidate behind an ADR. None may become a competing scheduler or ledger.

- [Historical DeepSeek 500M/hour feasibility note](docs/benchmarking/MI300X_500M_OUTPUT_TOKENS_HOUR_FEASIBILITY.md) — retained for audit only; superseded by the Inkling-2-Mini 30M/hour plan.

## Performance language

The active target is **30M committed output tokens/hour**, or **8,333.33 committed output tokens/second** sustained on one physical MI300X. It is UNQUALIFIED and is not a forecast or Definition-of-Done promise. Code and reasoning are reported as output subsets. The 300M aggregate coding-token allowance in the budget playbook is a separate token resource budget. The previous DeepSeek 500M/hour and 300M code-output/hour goals are superseded. See [the Inkling-2-Mini MI300X execution plan](docs/roadmap/INKLING_2_MINI_MI300X_EXECUTION_PLAN.md) and [inference evidence/goodput workstreams](docs/roadmap/INFERENCE_EVIDENCE_AND_GOODPUT_WORKSTREAMS.md).

## 300M metrics: keep the units separate

The 300M aggregate coding-token allowance is a cumulative resource envelope. It is not a 300M/hour generation target. The active 30M/hour figure is committed output from the target model; report code-output and reasoning-output subsets separately. The former 300M code-output/hour and DeepSeek 500M total-output/hour goals are superseded.

## Archived — do not dispatch

The previous dual-SKU / MI355X / multi-GPU plan and its 57-package backlog are retained under docs/archive. They are not active work:
- [MI355X and multi-GPU roadmap archive](docs/archive/MI355X_DUAL_SKU_AND_MULTI_GPU_ROADMAP_ARCHIVE.md)
- [Legacy dual-SKU work-package backlog](docs/archive/WORK_PACKAGE_BACKLOG_DUAL_SKU_ARCHIVE.json)

Historical dual-SKU files remain for source preservation but have archive banners. Reactivation requires a separate owner-approved hardware budget and a new versioned task.

## Source starting points

- [Inkling-2-Mini model card](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [SGLang Inkling-2-Mini cookbook](https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini)
- [SGLang Inkling 2 day-0 support notes](https://www.sglang.io/blog/inkling-2-small-day0-support)
- [AMD MI300X specifications](https://www.amd.com/en/products/accelerators/instinct/mi300x.html)
- [SGLang](https://github.com/sgl-project/sglang)
- [ROCm AITER](https://github.com/ROCm/aiter)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
- [SGLang LMCache Unified Radix Cache integration](https://github.com/sgl-project/sglang/pull/38652)
- [LMCache](https://github.com/LMCache/LMCache)
- [Semantic Router session-aware routing](https://github.com/vllm-project/semantic-router/pull/1989)
- [REPOMIND AITER output-integrity regression evidence](https://devcommunity.amd.com/t/repomind-open-source-repo-scale-coding-agent-on-a-single-mi300x-256k-context-fp8-31-31x-concurrency-verified/505)
- [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28)
- [A2A protocol 1.0](https://a2a-protocol.org/v1.0.0/)
- [OpenTelemetry GenAI agent conventions](https://github.com/open-telemetry/semantic-conventions-genai)
- [Temporal durable execution](https://docs.temporal.io/durable-execution)

Every external component must be re-checked for current support, exact commit, license, dependency closure and reproducible evidence before integration.

## Repository status

These documents define architecture, research and execution assignments; they do not imply that runtime implementation, model download, GPU launch, cloud spend or benchmark qualification has occurred. Start implementation from the current `main` SHA and Task 001 only after reviewing `AGENTS.md`, the open PR state and exact upstream revisions. Any GPU/cloud launch or provider spend requires explicit owner approval.
