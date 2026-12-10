# Active Execution Scope — AMD $100 MI300X Credit Campaign

**Effective:** 2026-11-29  
**State:** ACTIVE  
**Hardware budget:** one physical MI300X (gfx942) only  
**Cloud credit:** AMD Developer Cloud $100 MI300X credit; no spend until explicit owner approval

## Objective

Use the limited MI300X credit to establish a reproducible single-card inference platform while first building the control plane that can safely coordinate many long-running and parallel engineering agents.

Primary business metric: independently verified useful tasks/accepted patches per dollar.  
Primary inference metric: committed output tokens/sec, with code output and reasoning output broken out.  
500M committed output tokens/hour is an exploratory north star, not an estimate or acceptance promise.

## Active execution sequence

1. **Task 001 — Universal Agent Shell and MI300X Credit-Aware Factory Control Plane.** Local-only. Build the goal/task authority, durable ledger, bounded DAG, worker capability registry, leases/fencing, isolated worktrees, ChangeIntent, integration gate, independent evaluator, hierarchical budgets, inference-admission boundary, telemetry, crash recovery and mock scale harness.
2. **Task 002 — Single-MI300X Credit-Optimized Inference Factory.** One gfx942 card; pinned vLLM + ROCm + AITER as the primary lane; platform smoke on an explicitly identified compatible model; exact 1017 TP1 feasibility remains blocked/research-only until proven.
3. **Optimization campaigns.** Continuous batching, prefix caching, chunked prefill, inference admission, AITER/kernel selection, supported graph capture, then exact-checkpoint-compatible speculative decoding. Every experiment must be a matched ablation with quality/cost receipts.
4. **Promotion.** Promote only independently reproduced improvements that meet correctness, quality, latency, reliability and budget gates.

## Single-card truth

The current official DeepSeek V4.1 vLLM recipe records a checkpoint footprint of approximately 476 GiB and MI300X reference layout TP4. It does not establish full 1017 TP1 on one MI300X. Therefore the profile registry must reject full-model TP1 by default. A successful small-model or V4-0731 smoke qualifies platform bring-up only; it is not 1017 qualification.

Do not confuse one physical MI300X with:
- an 8× MI300X node;
- four-GPU TP4 or any per-GPU-normalized result;
- an MI355X/gfx950 TP1/TP2/TP4 profile;
- total-token throughput or cached prompt tokens;
- speculative draft tokens that were not committed.

## Active optimization rules

### Enable / prioritize
- one runtime per benchmark; vLLM + ROCm + AITER first;
- continuous batching and bounded decode admission;
- exact-prefix/automatic prefix caching;
- chunked prefill and prefill/decode fairness;
- graph capture only in the supported gfx942/model path;
- warmup, JIT-cache management and pinned dependencies;
- AITER and compatible Triton/Gluon/CK kernel ablations;
- real coding-agent trace replay and quality-adjusted goodput;
- structured tool invocation, deterministic result cache with invalidation;
- hierarchical resource governor and scheduler backpressure.

### Conditional experiments
- native 1017 DSpark only after exact AMD compatibility;
- host-memory Engram/weight offload only with byte-level accounting and measured PCIe/NUMA stalls;
- LMCache/host KV only if measurements show KV pressure is the bottleneck;
- custom persistent/monokernels only after a profiler shows launch/dispatch bottleneck and memory headroom exists;
- alternative runtime only as separate matched comparison server.

### Parked / archived
- MI355X/gfx950 implementation and cloud rental;
- MI300X TP4 full-model qualification or 8× node use;
- all multi-GPU TP/EP/DP/DeepEP/collective tuning;
- P/D disaggregation across GPUs;
- CXL, RDMA, remote HBM, MoRI/Mooncake and multi-node KV;
- NVMe active-KV tiering and remote cache orchestration;
- broad ATOM/SGLang/TileRT bake-offs before baseline;
- speculative methods not natively supported by exact 1017;
- aggressive KV compression, pruning, early exit and unvalidated quantization;
- GPU agent spawning or optimization sweeps without explicit per-run budget authorization.

Archived material is retained at docs/archive/ for later reactivation; it is not an active task queue.

## Agent-scale architecture rule

The shell may coordinate thousands of logical tasks and many agent-hours through bounded queues and durable leases. It must not equate logical agent count with simultaneous MI300X decode concurrency. The agent task scheduler and GPU inference admission scheduler are separate, with one control authority, one durable task ledger, one serialized integration writer and one independent evaluator.

## Release gates

No campaign advances unless:
- local schema, graph, migration and unit tests pass;
- exact source/model/runtime identity is recorded;
- independent quality checks pass;
- actual diff matches the admitted ChangeIntent;
- budgets and safety policies are still valid;
- no unresolved blocker is hidden by a model/provider substitution.

Cloud and GPU operations require prospective owner authorization.


## Owner-directed model-focus update — 2026-12-10

The next focused model-specific optimization lane is **Task 003: Inkling 2 Mini on one MI300X**, after Task 001 control-plane prerequisites and under the same one-card credit/approval limits. The research target is 300M committed code-output tokens/hour; it is UNQUALIFIED and is not a forecast or Definition of Done.

This is separate from Task 002's DeepSeek-V4.1-Flash-1017 feasibility lane. Do not substitute Inkling results for DeepSeek results or claim the Seekr custom ROCm branch is upstream vLLM support. Current public vLLM documentation lists the Inkling 2 Mini looped model as unsupported on ROCm; Seekr's custom converted checkpoint is the candidate path to reproduce and qualify. See docs/roadmap/TASK_003_INKLING_MI300X_300M_GOODPUT.md.

Optimization order: baseline reproduction → concurrency saturation and telemetry → profiler-led AITER/MoE/kernel tuning → DSpark evaluation → variable-loop/watchdog experiments → evidence-backed Strategy Intelligence → permissioned adapter/self-distillation and Theta research. No GPU launch, model download, cloud spend or merge is authorized by this roadmap.


## Full-stack platform and agent-memory continuity — 2026-12-10

Task 003 requires host/firmware/CPU/NUMA/PCIe/HBM topology qualification before Inkling throughput optimization and a durable agent checkpoint → handoff → release → resume path before increasing long-running logical worker count. Reuse Task 001's task ledger/leases, the existing MemoryArchive and Studious RepoIntel; do not create a second memory store, code graph or scheduler. Model KV cache remains separate from durable agent task memory. See INF-093..INF-094 and docs/architecture/MI300X_SYSTEM_CAPACITY_AND_AGENT_MEMORY_CONTINUITY.md.
