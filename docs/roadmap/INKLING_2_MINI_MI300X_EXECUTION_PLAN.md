# Inkling-2-Mini on One MI300X — Execution and Upstream Evidence Plan

**Active target:** `thinkingmachines/Inkling-2-Mini`  
**Hardware:** one physical AMD Instinct MI300X / gfx942  
**Runtime priority (sequential, one engine per experiment):** 1. **Seekr FP8 + ROCm vLLM** (primary baseline candidate; locally UNQUALIFIED until the published recipe is reproduced — HF `seekr-org/Inkling-2-Mini-FP8-ROCm`, row-scaled E4M3FNUZ FP8, ROCm vLLM commit `391877c0f3`; external single-card reference ≈1,190.9 decode tok/s @ 32K prompt/conc-8, external evidence only). 2. **Radiance IQ4R-V4 + DFlash2** (challenger; gfx942 UNQUALIFIED; artifact identity unverified upstream; DFlash2 = `incoai/Inkling-2-Mini-DFlash2`). 3. **SGLang + ROCm/HIP** (challenger; exact Mini/gfx942 support UNQUALIFIED). 4. **llama.cpp/ROCmFPX** (sequential fallback + correctness reference; pin `396ed2cc` + #32790).  
**Stretch target:** 30,000,000 committed output tokens/hour = 8,333.33 committed output tokens/second sustained  
**Status:** model/runtime compatibility and throughput target UNQUALIFIED; this document authorizes no GPU/cloud experiment

## 1. Why the roadmap changed

The previous active plan was based on DeepSeek V4.1-Flash-1017 and a 500M committed-output/hour north star. That model/engine plan is superseded. The active model is now Inkling-2-Mini and the output target is 30M/hour. The 300M aggregate coding-token allowance in the budget playbook is unrelated to output tokens/hour.

The first implementation task remains TASK 001: build the universal local agent control plane. It must not absorb GPU kernel work, model downloads, SGLang installation, cloud operations or paid inference. TASK 002 owns the inference runtime.

## 2. Model shape and implications

The official model card describes Inkling-2-Mini as a 24-layer looped MoE: 26.4B total parameters, 3.4B base active parameters, with the three-pass loop yielding approximately 5.4B effective active parameters per token. The middle 12 layers run three times (48 layer applications per token); each layer routes to 8 of 128 experts. The checkpoint uses NVFP4 in routed expert layers 0–19 and MXFP8 in layers 20–23. A three-layer DSpark draft head is bundled. The official SGLang cookbook describes approximately 18 GB of weights and up to 1M context.

These facts imply a different runtime/kernel/memory profile from DeepSeek V4. They do not prove one-MI300X throughput. Weight size is not a complete memory fit: include temporary workspaces, loop state, graphs, allocator reserve, multimodal state and KV cache.

## 3. Critical current compatibility finding

The official [SGLang Inkling-2-Mini cookbook](https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini) lists AMD MI350X/MI355X (gfx950), but not MI300X/gfx942. It explicitly states that other ROCm GPUs refuse at launch.

Therefore, the starting status for the exact Mini + MI300X + SGLang combination is **BLOCKED_UNQUALIFIED**. The coding agent must not assume the desired recipe works on gfx942.

This is distinct from:
- merged [SGLang #51926](https://github.com/sgl-project/sglang/pull/51926), which adds the Inkling-2-Mini model architecture;
- open [SGLang #52751](https://github.com/sgl-project/sglang/pull/52751), which adds Mini AMD support for MI350X/MI355X (gfx950);
- open [SGLang #53100](https://github.com/sgl-project/sglang/pull/53100), which targets Inkling-2-Small on gfx942, not Mini.

A helper such as `is_gfx942_supported()` is not end-to-end model qualification. The complete Mini path includes architecture gating, attention, sliding-window, router/top-k, NVFP4/MXFP8 expert kernels, loop-message mixing, graph capture, KV cache and DSpark verification.

## 4. Upstream candidates — do not assume transferability

| Reference | Verified scope/status | Qualification rule |
|---|---|---|
| [SGLang #51926](https://github.com/sgl-project/sglang/pull/51926) | Merged Inkling-2-Mini model support | Foundation only; no MI300X proof |
| [SGLang #52751](https://github.com/sgl-project/sglang/pull/52751) | Open Mini support for MI350X/MI355X gfx950 | Not a gfx942 patch |
| [SGLang #53100](https://github.com/sgl-project/sglang/pull/53100) | Open Inkling-2-Small launch support on gfx942 | Wrong checkpoint for Mini |
| [SGLang #52790](https://github.com/sgl-project/sglang/pull/52790) | gfx942 prefill expert GEMM tile change; reported 8× MI300X TP8/EP8 on Inkling-2-Small-MXFP8 | Re-sweep Mini shapes and one-card workload; do not import the 6.3% end-to-end result |
| [SGLang #52789](https://github.com/sgl-project/sglang/pull/52789) | 13-bit fused MoE preprocessing; reported 1.89× at one specific gfx942 microbenchmark shape | Verify Mini's 128-expert route, correctness and end-to-end value |
| [SGLang #53875](https://github.com/sgl-project/sglang/pull/53875) | NaN router rows could select out-of-range padded expert IDs in a long ROCm run | Treat as a correctness/test candidate; verify the exact Mini code path |
| [SGLang #51746](https://github.com/sgl-project/sglang/pull/51746) | Dense block-FP8 CK bpreshuffle, with multi-GPU Qwen3.5 measurements | Only relevant if exact Mini dense-layer shapes use this compatible FP8 format |
| [AITER #5583](https://github.com/ROCm/aiter/pull/5583) | Merged MXFP4 A16W4 support for gfx942 using a FlyDSL path | MXFP4 is not NVFP4; Mini format compatibility is not established by this PR |
| [llama.cpp #32855 / commit](https://github.com/ggml-org/llama.cpp/commit/396ed2ccea7dc5e02adde8f154261b9f6d1047f0) | Reorders Inkling Mini `mix()` matmul operands; commit message reports 14–18% prefill gain on MI300X | Alternative-runtime candidate; remeasure |
| [llama.cpp #32790](https://github.com/ggml-org/llama.cpp/pull/32790) | Merged correction for double-halved NVFP4 scales on gfx942 | Any tested llama.cpp build must include this fix and pass backend op tests |
| [ATOM #890](https://github.com/ROCm/ATOM/pull/890) | Merged LMCache recipe for ATOM vLLM plugin; published results used 2× MI300X and MiniMax-M2.5 | Separate vLLM/ATOM comparison only; not SGLang, Mini or one-card evidence |

For all upstream work, record current state, base/head SHA, dependency chain, changed paths/symbols, license, test hardware, model variant, numerical checks and rollback. Re-check PR status before intake; open PRs are not merged dependencies.

## 5. Engine and speculative decoding

### SGLang primary candidate

SGLang's Mini interface uses `--speculative-algorithm DSPARK`. Do not use vLLM's JSON `--speculative-config '{...}'` syntax in an SGLang launcher. Draft-token count and other DSpark flags must come from the pinned SGLang model recipe; benchmark the supported count rather than assuming vLLM's seven-token setting transfers.

Start with one serving engine and exact pinned SGLang commit/container digest. The current AMD Mini recipe is gfx950-specific and uses Triton attention with `ROCM_QUICK_REDUCE_QUANTIZATION=NONE`; those flags are clues to investigate, not gfx942 defaults. The default prefill graph backend must be tested before opt-in breakable graph variants.

### SGLang Radix, HiCache and LMCache

Begin with the Unified Radix Cache and exact-prefix identity. Add HiCache host-DRAM L2 only if traces show HBM KV eviction or repeated prefill is a material bottleneck. Measure host RAM footprint, pinning, PCIe traffic, reload latency, eviction and output/log-probability equivalence.

A separate SGLang/LMCache path now exists: [SGLang #38652](https://github.com/sgl-project/sglang/pull/38652) integrates LMCache with Unified Radix Cache, with the connector in [LMCache #4828](https://github.com/LMCache/LMCache/pull/4828). Current LMCache docs state that SGLang integration is **multi-process only**: LMCache runs as a standalone server; in-process mode is not supported. Pin compatible commits and qualify the exact ROCm/gfx942 + Inkling path before use.

Test CPU DRAM first. Only test LMCache filesystem/NVMe persistence after DRAM reuse is proven; NVMe is a colder tier, not automatically a hot KV tier. Test cache-key consistency across processes, restart, server loss, stale/corrupt entries, partial writes and safe recomputation. The ATOM ROCm recipe explicitly sets `PYTHONHASHSEED=0` when LMCache is enabled. For any chosen backend, inspect whether Python's randomized hash is involved; set the seed before process startup where required and prove identical keys/cache hits across processes. A fixed seed alone is not proof of working cache reuse.

### Separate vLLM / ATOM / LMCache lane

ATOM #890 composes LMCache with ATOM's vLLM plugin using CPU DRAM and optionally NVMe. Its published trace workload was MiniMax-M2.5 on 2× MI300X, not Inkling-2-Mini on one card. This is separate from the SGLang MP integration; compare sequentially only if SGLang gfx942 remains blocked or a measured reason justifies it. Build LMCache with `BUILD_WITH_HIP=1` only when the pinned ROCm path requires it.

### llama.cpp / ROCmFPX

The upstream Inkling Mini `mix()` change is commit `396ed2ccea7dc5e02adde8f154261b9f6d1047f0` (#32855). The gfx942 NVFP4 scale fix is merged in #32790. Pin a commit containing both and run backend matmul tests, model quality, tool-call tests and single-card performance. ROCmFPX quantized GGUF variants are separate model/precision artifacts and cannot be compared as identical weights without naming them.

## 6. Agent scheduler and inference admission

The application-level scheduler should classify work by expected prefill cost and context length, not by agent count alone.

Initial logical workload classes to test:
- short: 8K–32K;
- medium: 32K–128K;
- heavy: 128K+.

These are starting bins, not permanent thresholds. Keep them as **logical queues inside one canonical inference scheduler**, not separate model replicas/pools on one GPU. Reserve decode capacity, cap simultaneous heavy prefill, track both context size and uncached prefill tokens, and use age/fairness so heavy work is delayed rather than starved. The actual admission policy must learn the Inkling prefill saturation point. Use chunked prefill and decode fairness; begin with a conservative chunk size after checking the exact SGLang version/flag. Do not copy a 131072-token chunk from an unrelated DeepSeek-R1 setup.

Use a hysteresis-based prefill circuit breaker: if prefill queue depth/age rises while decode TPOT worsens or output goodput falls, pause additional heavy-prefill admissions, drain the queue fairly, and resume only after the measured recovery threshold is met. Log each trip/recovery and test for oscillation and starvation.

Every request receipt should include session ID, context length, estimated uncached prefill, output budget, priority, deadline, cache identity, model/runtime profile and cancellation state. Maintain stable session/cache affinity across tool turns; switching a stateful session requires an explicit safe handoff or a measured cold-cache penalty.

Use the session-continuity concepts in [Semantic Router SAAR #1989](https://github.com/vllm-project/semantic-router/pull/1989)—tool-loop hard locks, context portability, prefix-cache switch cost and auditable decision traces—but implement the policy inside the existing canonical inference-admission authority. Do not deploy a second router/scheduler for the single local model service. [Aibrix #2765](https://github.com/vllm-project/aibrix/pull/2765) fixes an atomic Redis SET-NX claim for multi-gateway deployments; defer it unless multiple gateway replicas are introduced.

For a **vLLM-only** fallback comparison, current source has `long_prefill_token_threshold`, adaptive thresholding, `max_num_queued_reqs` and `max_num_queued_tokens`; [vLLM #49445](https://github.com/vllm-project/vllm/pull/49445) adds early queue admission caps. Current code paths include `vllm/config/scheduler.py` and `vllm/v1/core/sched/scheduler.py`. These are vLLM-specific; do not copy them into SGLang. For a vLLM-only AITER fallback, inspect `vllm/envs.py` (`VLLM_ROCM_USE_AITER`) and `vllm/platforms/rocm.py` (backend priority/validation); the environment switch alone does not prove which attention kernel is actually selected. Capture startup logs and per-op path evidence. Proposed older names such as `max_num_partial_prefills` and `max_long_partial_prefills` were not found in current main and must not be blindly prescribed.

The agent task scheduler and GPU inference scheduler are distinct. Tool/CI-waiting sessions are not active decode streams. Use queue backpressure based on prefill queue depth, decode TPOT, HBM/KV pressure, cache eviction and quality-adjusted committed output.

True physical prefill/decode disaggregation is out of scope. Same-card two-process splitting is an optional P2 experiment only after profiling; it may duplicate weights, consume HBM and add KV transfer overhead.


## 6A. Streaming output-integrity and agent-loop safety layer

Run a low-overhead guard on streaming output before the worker can execute a tool call or commit a repository change. Candidate signals include:
- repeated token n-grams and repeated spans in a sliding window;
- punctuation-only or extremely low-diversity degeneration;
- repeated reasoning phrases/loops in a separately exposed `<think>` channel;
- malformed structured tool calls and repeated identical tool+argument cycles without relevant state change;
- token entropy/logprob collapse where the serving engine exposes reliable values.

Thresholds must be task/channel-aware: code, JSON, markdown, tables and punctuation-heavy source tests legitimately repeat syntax. Evaluate false positives and false negatives on a labeled corpus; do not stop output on a single repeated bracket or common phrase.

On a confirmed trip, cancel generation, mark that attempt uncommitted, prevent tool/repo side effects, persist evidence and quarantine the exact model/runtime/backend/KV tuple. Allow at most a bounded retry through a previously qualified safe profile when session state is portable; otherwise fail closed. A watchdog is not a substitute for the independent evaluator. The REPOMIND AITER failure was measured on Qwen3-Coder-Next-FP8 with FP8 KV cache, so it motivates adversarial tests rather than a blanket AITER ban.


## 7. 30M/hour metric and evidence contract

`30,000,000 / 3,600 = 8,333.33` committed output tokens/second.

Count only committed target-model output. Report code and reasoning subsets separately. Exclude input, cached input, prefill, rejected drafts, retries that were not committed and tool payload bytes. Report both peak and sustained values, and never label a short burst as the headline.

Every result must include:
- exact model/processor/tokenizer and weight hashes;
- one physical MI300X/gfx942 identity;
- runtime, ROCm, driver, container and kernel commit pins;
- prompt/context distribution, concurrency, offered/admitted load and session-affinity policy;
- DSpark acceptance length and verifier overhead;
- output/code/reasoning, input/cache/prefill and speculative draft counters;
- TTFT, TPOT/ITL, p50/p90/p95/p99, errors, queue delay and soak duration;
- HBM, host RAM, PCIe/NUMA, KV/cache, JIT and thermal telemetry where available;
- independent model/task quality, accepted coding tasks, cost and GPU-hours.

Use deterministic open-loop and closed-loop replay. Do not confuse simulated DSpark acceptance, kernel-only performance, multi-GPU numbers or cache-read throughput with committed output.

## 8. Execution order and safety

1. Read-only source/compatibility audit and pinned support matrix.
2. Offline workload replay and request accounting.
3. Owner-approved one-card platform/model smoke only after the support gate and exact spend plan.
4. Correctness/stability qualification of the complete model path.
5. Baseline throughput/latency/quality/cost measurements.
6. DSpark, context scheduling, Radix/HiCache, then profiler-selected kernel candidates.
7. Sequential challenger/fallback comparisons (Radiance IQ4R-V4+DFlash2, SGLang, ATOM/LMCache, llama.cpp/ROCmFPX) only after the primary Seekr-FP8-vLLM lane has been attempted and remains blocked, or a benchmarked reason exists.

No cloud instance, model download, paid provider, public endpoint or GPU spend is authorized by this plan alone. Every launch requires prospective owner approval of SKU, physical GPU count, rate, credit, spend cap, duration and teardown.

## 9. Acceptance

A candidate may be called SUPPORTED only when the exact one-card Inkling-2-Mini model, quantization, engine, runtime and kernel stack passes numerical and task-quality checks, stable sustained serving, DSpark/tool tests, memory accounting and restart/soak recovery.

The 30M/hour target remains UNQUALIFIED until an exact single-MI300X sustained benchmark produces at least 8,333.33 committed output tokens/sec while maintaining the agreed quality floor. A successful model load, a kernel microbenchmark, a different Inkling variant, an MI350X run or a multi-GPU result is not sufficient.
