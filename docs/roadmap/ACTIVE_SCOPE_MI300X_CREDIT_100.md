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
2. **Task 002 — Single-MI300X Credit-Optimized Inference Factory.** One gfx942 card; pinned vLLM + ROCm + AITER as the primary lane; Qwen4-35B-A3B is the selected candidate, with full-model serving still BLOCKED_UNQUALIFIED until proven. See [Qwen4 single-card profile](QWEN4_MI300X_SINGLE_CARD_PROFILE.md).
3. **Optimization campaigns.** Continuous batching, prefix caching, chunked prefill, inference admission, AITER/kernel selection, supported graph capture, then exact-checkpoint-compatible speculative decoding. Every experiment must be a matched ablation with quality/cost receipts.
4. **Promotion.** Promote only independently reproduced improvements that meet correctness, quality, latency, reliability and budget gates.

## Single-card truth

Qwen4-35B-A3B is the selected one-card candidate. Upstream vLLM has Qwen4 model integration and AMD gfx942 QSA kernel/test paths, but its current end-to-end AMD recipe lists MI350X/MI355X rather than MI300X. The Qwen4 MI300X profile therefore remains BLOCKED_UNQUALIFIED until full model serving is independently tested. A kernel test or successful checkpoint load is not full serving qualification. DeepSeek V4.1-Flash-1017 remains a separate blocked/historical target: its approximately 476-GiB checkpoint and MI300X TP4 recipe do not establish one-card TP1.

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
- Qwen4 in-checkpoint native MTP only after exact gfx942 compatibility and matched measurement;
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
- speculative methods not natively supported by the exact selected Qwen4 checkpoint and runtime;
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
