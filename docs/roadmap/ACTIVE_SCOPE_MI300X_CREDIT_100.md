# Active Execution Scope — AMD $100 MI300X / Inkling-2-Mini Campaign

**Effective:** 2026-11-29  
**State:** ACTIVE  
**Hardware budget:** exactly one physical MI300X (gfx942)  
**Cloud credit:** AMD Developer Cloud $100 MI300X credit; no spend until explicit owner approval

## Objective

First build a reliable universal agent control plane locally. Then qualify Inkling-2-Mini on one MI300X and maximize independently verified useful work and quality-adjusted committed output per dollar.

**Primary model:** `thinkingmachines/Inkling-2-Mini`  
**Runtime priority:** 1. Seekr FP8 + ROCm vLLM (primary baseline candidate, pin `391877c0f3`; locally UNQUALIFIED until reproduced), 2. Radiance IQ4R-V4+DFlash2 (challenger; artifact identity unverified upstream), 3. SGLang + ROCm/HIP (challenger; exact MI300X/gfx942 support UNQUALIFIED), 4. llama.cpp/ROCmFPX (sequential fallback + correctness reference)  
**Stretch output target:** 30,000,000 committed output tokens/hour = 8,333.33 committed output tokens/second sustained. This is a research target, not a forecast or Definition-of-Done promise.

The 300M coding-token allowance described in the budget playbook is an aggregate resource allowance; it is not a tokens/hour target. The previous DeepSeek 500M/hour and 300M code-output/hour goals are superseded and are not active campaign goals.

## Active execution sequence

1. **Task 001 — Universal Agent Shell.** Local-only. Build the goal/task authority, durable ledger, bounded DAG, worker capability registry, leases/fencing, isolated worktrees, ChangeIntent, integration gate, independent evaluator, hierarchical budgets, generic inference-admission contract, telemetry, crash recovery and mock scale harness. No GPU, cloud, model download or paid inference.
2. **Task 002 — Inkling-2-Mini Single-MI300X Inference Factory.** First establish the precise model/runtime compatibility matrix for the primary baseline candidate (Seekr FP8 + ROCm vLLM, commit `391877c0f3`). Challengers (Radiance IQ4R-V4+DFlash2, SGLang) follow sequentially; official Mini AMD instructions currently list MI350X/MI355X (gfx950), not MI300X (gfx942). Do not presume gfx942 support from an Inkling-2-Small PR. Any GPU experiment needs prospective owner approval.
3. **Evidence-first optimization.** Workload replay, SGLang Radix/HiCache, conditional SGLang LMCache multi-process host-DRAM offload, DSpark, context-aware admission, chunked prefill, session/cache affinity, streaming output-integrity safeguards and profile-qualified kernel/graph tuning. Every change is a matched ablation with correctness, quality, latency, throughput and cost receipts.
4. **Promotion.** Promote only independently reproduced improvements that meet correctness, model-quality, safety, reliability, latency and budget gates.

## Model and serving truth

Inkling-2-Mini is documented as a 26.4B-total / 3.4B base-active-parameter looped MoE; its three-pass loop yields approximately 5.4B effective active parameters per token. It has 128 routed experts, mixed NVFP4/MXFP8 expert weights, a three-layer DSpark draft head and up to 1M context. The SGLang cookbook describes an approximately 18 GB checkpoint. The full runtime footprint includes much more than weight bytes: allocator/workspace, loop caches, graphs, multimodal state and KV must be measured.

The current official SGLang Mini cookbook lists AMD MI350X/MI355X (gfx950), not MI300X/gfx942, and says other ROCm GPUs refuse at launch. SGLang #52751 is Mini on gfx950; #53100 is Inkling-2-Small on gfx942. Neither proves Mini on one MI300X. The exact target runtime profile remains **BLOCKED_UNQUALIFIED** until independently proven.

## Active optimization rules

### Prioritize after a valid one-card baseline
- One serving engine per benchmark, with exact commit and container digest; the primary lane is Seekr FP8 + ROCm vLLM (pin `391877c0f3`).
- Continuous batching and bounded inference admission.
- SGLang Unified Radix Cache / exact-prefix reuse.
- Context-length-aware admission; initial test buckets 8K–32K, 32K–128K and 128K+ are hypotheses, not fixed limits.
- Chunked prefill and decode fairness; tune chunk size from a conservative baseline using the exact runtime flag.
- Native DSpark only through the pinned SGLang interface and measured acceptance/verification overhead.
- Session/cache affinity, stable tool schemas and deterministic tool-result caching with invalidation.
- AITER/FlyDSL/CK/Triton kernel changes only for the exact Mini NVFP4/MXFP8 shapes and after numerical verification.
- Independent task quality and accepted-work goodput alongside raw committed output.

### Conditional experiments
- HiCache host-DRAM L2 only after measured KV eviction or repeated prefill is the bottleneck.
- LMCache's SGLang Unified Radix Cache integration (SGLang #38652 + LMCache #4828) may be tested in multi-process standalone-server mode only, after exact ROCm/gfx942 qualification; CPU DRAM first, filesystem/NVMe as a colder tier only if measured.
- ATOM's LMCache plugin remains a separate vLLM-only comparison lane; its published two-MI300X MiniMax result is not single-card Inkling evidence.
- `PYTHONHASHSEED=0` is set before process launch only where the pinned cache path requires it, and every cache configuration must pass cross-process key-consistency and real-hit tests.
- llama.cpp/ROCmFPX as a sequential alternative; pin the Inkling Mini `mix()` optimization and the merged gfx942 NVFP4 scale fix, then reproduce all backend-op and task-quality tests.
- Same-card process-level prefill/decode separation only if profile evidence justifies the extra process/memory/KV transfer complexity.

### Parked / prohibited by default
- MI350X/MI355X rental, multiple MI300X cards, TP/EP/DP multi-GPU or per-GPU-normalized results.
- Multi-node Mooncake, RDMA/CXL, remote HBM and hot/active NVMe KV tiers. A colder LMCache filesystem/NVMe persistence experiment remains conditional, after DRAM-only qualification and owner approval.
- Multiple serving engines sharing one GPU at once.
- Blindly applying SGLang Small-specific patches to Mini.
- Treating MXFP4 kernels as NVFP4 support.
- Unvalidated quantization, reducing loop passes, skipping reasoning or speculative-acceptance simulations as real output.
- Serving output without the streaming integrity watchdog, bounded cancellation, profile-scoped quarantine and independent quality gates.
- GPU experiments without explicit per-run budget authorization.

## Agent-scale architecture rule

The shell may coordinate thousands of logical tasks and many agent-hours through bounded queues and durable leases. This does not imply thousands of concurrent model generations. The agent task scheduler and GPU inference admission scheduler remain separate, with one control authority, one durable task ledger, one serialized integration writer and one independent evaluator.

## Release gates

No campaign advances unless:
- local schema, graph, migration and unit tests pass;
- exact source/model/runtime identity is recorded;
- exact model/gfx942 compatibility is established or explicitly BLOCKED;
- independent quality checks pass;
- actual diff matches the admitted ChangeIntent;
- budgets and safety policies are still valid;
- no unverified model/provider/kernel substitution is hidden.

Cloud and GPU operations require prospective owner authorization.
