> **SUPERSEDED / HISTORICAL (2026-11-29):** This note analyzes the retired DeepSeek V4.1-Flash-1017 / 500M-output-token campaign. The active target is now Inkling-2-Mini, 30M committed output tokens/hour, on one MI300X/gfx942. Do not use this note as the active model or target specification. See [TASK 002](../roadmap/TASK_002_MI300X_SINGLE_GPU_CREDIT_INFERENCE_FACTORY.md), [active scope](../roadmap/ACTIVE_SCOPE_MI300X_CREDIT_100.md) and [Inkling-2-Mini MI300X execution plan](../roadmap/INKLING_2_MINI_MI300X_EXECUTION_PLAN.md).

# Can One MI300X Produce 500M DeepSeek V4.1-Flash-1017 Output Tokens per Hour?

**Review date:** 2026-11-29  
**Hardware scope:** exactly one AMD Instinct MI300X (gfx942)  
**Model scope:** exact DeepSeek V4.1-Flash-1017  
**Status:** UNQUALIFIED; current evidence does not support this target  
**Important:** this is an arithmetic feasibility analysis, not a measured benchmark.

## Executive verdict

For the exact 1017 model on one MI300X while preserving the original model computation and near-baseline quality, **500 million committed output tokens per hour is not a credible target under the published hardware and model specifications**.

There are two separate blockers:

1. **The complete 1017 model does not have an established one-card serving profile.** The current vLLM MI300X reference uses TP4 across four physical MI300X GPUs; the model checkpoint is approximately 476 GiB, while one MI300X has 192 GB HBM.
2. **A first-order compute roofline exceeds the single-card FP8 peak.** The target requires about 4.44 PFLOP/s under the standard two-FLOP-per-active-parameter estimate, while AMD specifies 2.61 PFLOP/s peak FP8 for one MI300X before real-world losses.

Treat 500M/hour as a research north-star for future hardware or materially different model/workload conditions—not as the expected result of software tuning on one MI300X.

## 1. Convert the target into output rate

The benchmark contract counts only model-generated tokens that were committed to the final response. It excludes prompt tokens, cached input tokens, prefill, rejected speculative drafts and total-token counters.

500,000,000 output tokens/hour divided by 3,600 seconds/hour equals:

**138,888.9 committed output tokens/second, sustained.**

A peak burst is not sufficient. A valid claim requires a sustained run with an exact model identity, one physical GPU, committed output counters, quality receipts and confidence intervals.

## 2. First-order model compute estimate

The current vLLM DeepSeek V4.1 recipe reports approximately **16 billion active parameters per generated output token**.

Using the conventional dense matrix-multiply estimate of two floating-point operations per active parameter (one multiply and one add):

- Approximate compute per generated token: 16B × 2 = 32 GFLOP/token.
- Compute required at the 500M/hour target: 32 GFLOP/token × 138,888.9 tokens/second = approximately **4.44 PFLOP/s**.

AMD's MI300X accelerator specification lists:

- **2.61 PFLOP/s peak FP8 performance** per physical MI300X.
- **5.22 PFLOP/s with structured sparsity** under the vendor's special sparse-performance figure.
- 192 GB HBM3 and 5.3 TB/s peak theoretical memory bandwidth.

The target's first-order 4.44 PFLOP/s estimate is approximately **1.70× the ordinary single-card FP8 peak**, before accounting for kernel inefficiency, scheduling, attention, memory stalls, dequantization, graph overhead, host transfer or other operations.

For scale only, dividing 2.61 PFLOP/s by 32 GFLOP/token gives an idealized arithmetic rate of about **81,563 output tokens/second**, or about **294 million output tokens/hour**. This is not a predicted or measured serving rate. It assumes 100% of the advertised peak is sustained and that the 16B active-parameter estimate maps cleanly to the standard two-FLOP count. Real serving would be below this simplified compute proxy.

Do not use the 5.22 PFLOP/s structured-sparsity number to claim that 500M/hour fits. DeepSeek's MoE top-k expert routing is not, by itself, proof that its matrix multiplications map to AMD's specific structured-sparsity mode. The exact model kernels must demonstrate that mapping before this figure can be used.

The 16B active-parameter figure is itself a model-level approximation, not an operator trace. The implementation must profile actual operator FLOPs and shapes before treating this estimate as a formal roofline.

## 3. Why the optimization stack does not erase this bound

- **Continuous batching** amortizes weight reads and improves utilization, but it does not remove the arithmetic needed to compute every committed target-model token.
- **Prefix caching and KV reuse** reduce repeated prefill. They do not eliminate per-output-token decoder computation.
- **Chunked prefill** improves fairness and latency under mixed workloads; it is not a several-fold reduction in decode FLOPs.
- **Speculative decoding** can improve utilization and amortize launch/scheduling overhead when draft acceptance is high. The target model still verifies proposed tokens, and the draft model adds computation. It cannot be treated as free multiplication of committed output throughput.
- **Host offload** can make more weights addressable but does not add GPU compute. PCIe/NUMA transfers can reduce throughput.
- **KV compression** can improve memory capacity or bandwidth pressure, but it does not solve the model's active-weight compute requirement by itself.
- **Custom kernels and graphs** can reduce avoidable implementation overhead and approach hardware limits. They cannot make sustained work exceed the hardware's peak arithmetic capability without changing the amount or precision of computation.

No separate optimization percentages may be multiplied together. Each change must be measured as a matched end-to-end ablation.

## 4. Model-fit blocker is independent of throughput

The vLLM recipe records approximately 476 GiB for the 1017 checkpoint. The MI300X reference layout is TP4. The one-card profile must therefore return BLOCKED_UNQUALIFIED until a separate selective-offload or other profile demonstrates all of the following:

- exact 1017 shard hashes and runtime compatibility;
- stable load with runtime/graph/workspace/KV headroom;
- correct sustained serving, not merely successful loading;
- committed output throughput measured on exactly one physical MI300X;
- independent coding/reasoning quality and regression evaluation;
- sustained soak, recovery and memory stability.

Do not silently replace 1017 with 0909, 0731, a smaller model or a third-party derivative and report that as 1017.

## 5. What can be optimized realistically on the $100 credit

Use the single MI300X to build a repeatable platform and discover the best measured frontier for an explicitly identified model that fits. Prioritize:

1. Correct ROCm/container/runtime/device fingerprint and pinned serving image.
2. One active inference engine, bounded admission and continuous batching.
3. Exact-prefix/automatic prefix caching and chunked prefill.
4. Supported gfx942 graph execution, warmup and JIT-cache control.
5. AITER and profile-guided gfx942 kernel ablations.
6. Real coding-agent replay with output-only counters, latency, quality and useful-task cost.
7. Native 1017 DSpark only if exact 1017 on the chosen AMD path is first qualified.

The full 1017 one-card feasibility work is a separately labelled investigation. If it is blocked, that is a valid result; do not burn the credit on repeated unstructured loading attempts.

## 6. Decision table

| Claim | Current assessment |
|---|---|
| 500M committed output tokens/hour on one MI300X for exact 1017 | **Not supported; first-order compute estimate exceeds ordinary FP8 peak** |
| Full exact 1017 TP1 on one MI300X | **BLOCKED_UNQUALIFIED; no official profile established** |
| 500M/hour on a different, much smaller model | Not assessed by this DeepSeek-specific estimate; requires its own model/workload roofline and benchmark |
| Single-card MI300X platform bring-up with a smaller control model | Feasible as a scoped engineering task; model and results must be named accurately |
| Best achievable output rate while preserving quality | Unknown until measured on a named model and workload |

## Sources and assumptions

- AMD MI300X accelerator specifications: https://www.amd.com/en/products/accelerators/instinct/mi300/mi300x.html
- AMD Instinct MI300X platform specification: https://www.amd.com/en/products/accelerators/instinct/mi300/platform.html
- Current vLLM DeepSeek V4.1 recipe: https://github.com/vllm-project/recipes/blob/main/models/deepseek-ai/DeepSeek-V4.1-Flash.yaml
- Current model recipe identifies 16B active parameters per output token and mixed MXFP4/MXFP8 checkpoint execution. It also documents gfx942's architecture-specific kernel constraints.
- AMD performance values are theoretical peaks, not delivered serving results.
- The 32 GFLOP/token estimate uses 2 FLOPs per active parameter. Exact operator profiling can refine the estimate but cannot be assumed to provide a 1.70× or greater reduction without evidence.
