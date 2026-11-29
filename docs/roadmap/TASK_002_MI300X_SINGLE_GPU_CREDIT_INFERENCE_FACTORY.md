# TASK 002 — Build the Single-MI300X Inkling-2-Mini Inference Factory

**Owner:** Principal AMD Inference Runtime Engineer  
**Status:** next implementation assignment; depends on Task 001 control-plane interfaces  
**Hardware:** exactly one physical AMD Instinct MI300X (gfx942)  
**Credit:** AMD Developer Cloud $100 MI300X-only credit; explicit owner approval required before any instance launch  
**Primary model target:** `thinkingmachines/Inkling-2-Mini` (exact immutable revision and mixed-precision weight hashes required)  
**Preferred engine candidate:** SGLang + ROCm/HIP; **MI300X/gfx942 Mini support is currently UNQUALIFIED**  
**Performance target:** 30,000,000 committed output tokens/hour (8,333.33 output tokens/sec sustained), UNQUALIFIED research target

## Mission

Build the fastest reproducible, quality-preserving **single-MI300X serving lane for Inkling-2-Mini that the actual hardware, runtime and kernels support**. Integrate it with Task 001's generic inference-admission boundary.

Optimize in this order:

1. independently verified useful coding/research work and accepted tasks per dollar;
2. quality-qualified committed output tokens/sec;
3. stable concurrency, TTFT/TPOT, reliability and cache reuse;
4. 30M committed output tokens/hour as a research frontier, not a forecast or Definition-of-Done promise.

## 1. Exact model identity and compute shape

The current official model/SGLang descriptions identify Inkling-2-Mini as a looped MoE model with approximately 26B total and 5.4B effective active parameters per token, 24 physical layers, a 12-layer core repeated three times (48 layer applications per token), 128 routed experts with top-8 routing, and an approximately 18 GB mixed-precision checkpoint. Its routed experts are documented as NVFP4 in layers 0–19 and MXFP8 in layers 20–23. A three-layer DSpark draft head is bundled. The public context limit is up to 1M tokens; this does not mean a 1M-token request is a reasonable default or that the full KV state fits on one MI300X.

At every run, pin:
- HF model ID, immutable revision, config, processor, tokenizer and chat-template revisions;
- every weight/shard digest and the exact NVFP4/MXFP8 variant;
- model-specific loop configuration (normally three passes; do not silently reduce loop passes);
- exact runtime commit, ROCm/driver/compiler versions, container digest, kernel commits and environment;
- physical GPU count and device identity (must be exactly one MI300X/gfx942 for a target claim).

## 2. First gate — prove SGLang Inkling-2-Mini on gfx942

**Do not assume the current SGLang recipe works on MI300X.** The current official SGLang Inkling-2-Mini cookbook lists MI350X/MI355X (gfx950) for AMD and explicitly says other ROCm GPUs refuse at launch. The merged SGLang #51926 adds the Mini architecture. The open #52751 adds Mini AMD support for MI350X/MI355X (gfx950), not gfx942. The separate open #53100 targets Inkling-2-Small on gfx942, not Mini.

First perform a read-only source audit and produce a compatibility matrix for:
- model registration and looped-core paths;
- ROCm/HIP architecture gates;
- attention and sliding-window kernels;
- router/top-k and expert GEMM paths;
- NVFP4 and MXFP8 expert execution;
- loop message mixing and residual kernels;
- graph capture, deterministic inference, cache and DSpark verification;
- test registration and actual hardware coverage.

Do not infer compatibility from an `is_gfx942_supported()` helper alone. The helper is only one capability predicate; it does not prove that the Mini model's complete kernel, quantization, attention, graph and speculative paths work.

**Gate outcome:** `SUPPORTED`, `SUPPORTED_WITH_PINNED_PATCHES`, or `BLOCKED_UNQUALIFIED`. A launch-gate patch or successful model load is not enough. Require correct text/tool output, numerical checks, sustained serving and failure recovery before promotion. No GPU or cloud experiment is authorized until the owner approves its exact instance, price, spend cap, duration and teardown.

## 3. Runtime and upstream patch intake

Use one serving engine per experiment. SGLang is the preferred candidate; vLLM and llama.cpp/ROCmFPX are sequential fallback/comparison lanes, not concurrent servers.

| Upstream reference | What it actually covers | How Task 002 must treat it |
|---|---|---|
| [SGLang #51926](https://github.com/sgl-project/sglang/pull/51926) | Merged Inkling-2-Mini architecture/model support | Base model support only; it does not establish MI300X support |
| [SGLang #52751](https://github.com/sgl-project/sglang/pull/52751) | Open Mini AMD support for MI350X/MI355X (gfx950) | Not a gfx942 patch; inspect exact source and current status before use |
| [SGLang #53100](https://github.com/sgl-project/sglang/pull/53100) | Open Inkling-2-Small gfx942 launch compatibility | Different checkpoint; never label it Mini support |
| [SGLang #52790](https://github.com/sgl-project/sglang/pull/52790) | gfx942 prefill expert-GEMM retile; reported on 8× MI300X, TP8/EP8, Inkling-2-Small-MXFP8 | Candidate only; verify Mini's 128-expert/NVFP4/MXFP8 shapes and remeasure on one card |
| [SGLang #52789](https://github.com/sgl-project/sglang/pull/52789) | 13-bit fused MoE preprocess position pack; reported 1.89× kernel microbenchmark at a particular gfx942 shape | Candidate only; verify Mini's routing shapes, correctness and end-to-end effect |
| [SGLang #53875](https://github.com/sgl-project/sglang/pull/53875) | Prevents out-of-range router top-k IDs on NaN rows; fault was observed in a long 8× MI300X Inkling-2 ROCm run | Correctness candidate; test the exact Mini route/graph path and crash reproduction |
| [SGLang #51746](https://github.com/sgl-project/sglang/pull/51746) | Dense block-FP8 CK bpreshuffle path; reported on Qwen3.5 multi-GPU MI300X workloads | Not an Inkling Mini result; only evaluate if Mini has matching dense FP8 shapes |
| [AITER #5583](https://github.com/ROCm/aiter/pull/5583) | Merged gfx942 MXFP4 A16W4 decode support through a FlyDSL path | MXFP4 is not NVFP4; do not assume this directly accelerates Mini's native expert weights |
| [llama.cpp #32855 / commit](https://github.com/ggml-org/llama.cpp/commit/396ed2ccea7dc5e02adde8f154261b9f6d1047f0) | Reorders Inkling Mini `mix()` matmul operands; commit reports 14–18% prefill improvement on MI300X | Alternative-runtime candidate; pin and reproduce on exact model/workload |
| [llama.cpp #32790](https://github.com/ggml-org/llama.cpp/pull/32790) | Merged fix for double-halved NVFP4 scales on gfx942/CDNA3 | Required in any llama.cpp revision used for NVFP4 Mini; run backend-op and perplexity/correctness tests |
| [ATOM #890](https://github.com/ROCm/ATOM/pull/890) | Merged LMCache recipe for ATOM's vLLM plugin; the reported trace benchmark used 2× MI300X and MiniMax-M2.5 | Conditional vLLM/ATOM lane, not evidence for SGLang, Inkling Mini or one MI300X |

For every patch candidate, record exact base/head SHA, merged/open state, dependencies, license, changed files/symbols, checkpoint compatibility, test hardware, correctness result, benchmark shape, single-card result and rollback. Never apply a patch because its PR title contains “Inkling” or “gfx942”.

### Primary engine details

- Start from the exact SGLang model support commit and ROCm image digest, not `latest` or an unpinned nightly.
- The official SGLang Mini AMD recipe currently uses MI350X/MI355X and a Triton attention backend with `ROCM_QUICK_REDUCE_QUANTIZATION=NONE`; treat its gfx950-specific flags as clues to investigate, not as gfx942 defaults.
- Determine the real source locations and gates from the pinned tree. Do not assume file paths or function names copied from an older PR remain current after refactors.
- Test default and opt-in graph modes separately. In particular, test long prefill, decode, tool cycles, NaN/error rows and restart under sustained load.
- If SGLang cannot pass the gfx942 compatibility gate without an unsafe or unbounded port, stop that lane and present the exact blocker plus a pinned vLLM or llama.cpp alternative for owner approval.

## 4. DSpark speculative decoding

Inkling-2-Mini bundles a three-layer DSpark draft head. In SGLang, the documented algorithm selector is `--speculative-algorithm DSPARK`; the vLLM JSON argument `--speculative-config '{"method":"dspark",...}'` is a different engine's interface and must not be copied into SGLang.

- Derive all other DSpark flags, default draft count and graph requirements from the exact pinned SGLang recipe. Do not assume the vLLM setting of seven drafts transfers.
- Compare no speculation against the supported DSpark configuration; where the pinned SGLang version permits, sweep draft counts (including 7 and 8) under fixed workload and quality.
- Measure proposed, accepted and rejected drafts, mean accepted length, verification overhead, committed output TPS and per-user TPOT at concurrency 1, 2, 4, 8, 16 and higher only where memory permits.
- Re-test acceptance at the intended concurrency; do not use simulated acceptance as a measured result.
- Keep the model's default three loop passes for the reference. Reduced loop passes or shared loop KV are separate quality-changing experiments and cannot be enabled by default without task-class quality evidence.

## 5. Memory, cache and prefill/decode scheduling

### Cache hierarchy

1. Start with SGLang's Unified Radix Cache / prefix caching and exact cache identity.
2. Add HiCache host-DRAM L2 only if traces show HBM KV eviction or repeated prefill is a material bottleneck. Measure host RAM footprint, pinning, PCIe traffic, reload latency and correctness.
3. Defer Mooncake/network L3 and NVMe L3 for the single-$100 campaign unless a specific experiment is approved and the simpler L1/L2 result justifies it.
4. LMCache plus ATOM is a separate vLLM-plugin comparison path. Do not treat it as an SGLang plugin. Build LMCache with `BUILD_WITH_HIP=1` only if that path is selected; apply `PYTHONHASHSEED=0` only where the pinned LMCache version's ROCm recipe requires it. Verify real cache hits and exact-prefix equivalence.

Cache hit rate is not output throughput. Report cache reads, avoided prefill, capacity, evictions, HBM/host bytes and committed output separately.

### Context-aware scheduling

- Add request classes using estimated context length and prefill work. Initial experiment buckets: 8K–32K short, 32K–128K medium, and 128K+ heavy; tune from actual coding traces rather than hard-coding these as permanent thresholds.
- Protect decode streams from long-prefill head-of-line blocking with chunked prefill and prefill/decode fairness. Start with a conservative chunk candidate such as 8K only after confirming the exact SGLang flag and profile; sweep under quality and latency gates.
- Maintain stable session affinity and cache locality across agent turns. Use a session ID and cache/backend identity in the request receipt. A routing policy must respect tool-loop continuity and may not move a live stateful session to a backend without a safe handoff. Implement this as part of the one canonical inference-admission scheduler; do not install a competing session router/SAAR scheduler that bypasses the agent shell's budgets, leases or observability.
- Implement admission/backpressure using prefill queue depth, decode TPOT, HBM/KV pressure, cache hit/eviction and output goodput. When prefill saturation is detected, stop admitting additional heavy-prefill requests and drain fairly. Use a hysteresis-based prefill-saturation circuit breaker: when the prefill queue grows while decode TPOT/output goodput degrades, pause admission of new heavy-prefill work, drain the queue, then resume only after the measured recovery threshold is met. Record every trip, duration and admission decision.
- Keep agent-task scheduling distinct from GPU request admission. Many logical agents may wait on tools/tests; only a measured bounded set of requests may decode on the one GPU.

### Process-level prefill/decode split

True physical prefill/decode disaggregation is out of scope on one physical GPU. A same-card two-process split is only a P2 experiment: it can duplicate model residency, compete for HBM and require KV transfer. Do not implement or claim a benefit unless profiling demonstrates a bottleneck and a safe shared-memory/KV handoff with lower end-to-end cost.

## 6. Kernel and serving optimization order

**P0 — establish a valid baseline**
- One physical MI300X; exact model and image hashes; supported ROCm/driver/toolchain; startup, health and unload.
- Text-only coding tasks first; multimodal requests are a separate workload and must be recorded independently.
- Continuous batching, bounded sequence/decode admission, stable prefix cache and chunked prefill.
- Numerically correct attention, router, expert GEMM, loop mixing and deterministic outputs.
- Warm kernels and prevent serving-time JIT recompilation where supported.

**P1 — evidence-backed accelerations**
- DSpark and acceptance-aware scheduling.
- AITER/FlyDSL/CK/Triton candidates for the exact NVFP4/MXFP8/Mini shapes. Do not enable a faster attention backend solely from a throughput result: run long-soak and task-level quality checks for output degeneration, repeated-token/punctuation collapse, NaNs, invalid expert IDs and tool-call corruption at every intended concurrency.
- The gfx942 upstream candidates in Section 3, only after matching shape and test-path analysis.
- Supported ROCm graph capture and graph bucket tuning.
- Radix/HiCache and session affinity when cache-pressure evidence supports them.

**P2 — optional comparisons**
- vLLM + ATOM/LMCache, if exact Inkling Mini ROCm support and a one-card recipe can be established.
- llama.cpp/ROCmFPX using a pinned version with #32790 and Inkling-2-Mini #32855; compare exact model quality, format, prompt rendering, tool calling and throughput.
- Same-card process-level prefill/decode experiment, only after the P1 baseline and a profile-backed hypothesis.

Do not multiply published speedups or expected gains. Every change is an isolated ablation first and a combined configuration only after each individual effect is understood.

## 7. Benchmark contract and 30M/hour target

30,000,000 committed output tokens/hour equals **8,333.33 committed output tokens/second** sustained. It is a research target, not a predicted or achieved result. Count only committed target-model output. Report code-output and reasoning-output as subsets; exclude input, cache-read, prefill and rejected speculative tokens.

For each run, capture:
- exact model revision, weight/tokenizer/processor hashes and quantization mix;
- exactly one physical MI300X/gfx942, device telemetry and host CPU/RAM/NUMA/PCIe/NVMe;
- container digest, ROCm, driver, PyTorch, SGLang/vLLM/llama.cpp revision and kernel/toolchain commits;
- text-only vs multimodal, actual context-length distribution, prompt/output limits and workload-manifest SHA;
- concurrency, offered and achieved load, active decode streams, session queue and cache affinity;
- DSpark draft count, acceptance distribution and verification overhead;
- input, cached-input, uncached-prefill, committed output, code output, reasoning output, proposed/accepted/rejected draft tokens separately;
- output TPS, TTFT, TPOT/ITL, p50/p90/p95/p99, queue delay, errors, retries and cancellation;
- HBM, host RAM, PCIe/NUMA bytes, KV pool, cache hit/eviction, JIT stalls, clocks/power/thermal events where exposed;
- independent quality result, accepted coding-task rate, cost and GPU-hours.

Use deterministic workload manifests and both open-loop and closed-loop load. Report offered load separately from achieved throughput and avoid coordinated omission. Include short/medium/long contexts, realistic tool cycles, cache hit/miss, bursts and sustained soaks. Test concurrency 1, 2, 4, 8, 16, 32 and 64 only where safe; the target may require concurrency but no concurrency value is presumed optimal.

The minimum quality rule is the existing pinned-reference floor (at least 99% relative score with per-category hard floors), plus no critical tool-call, syntax, patch correctness or safety regression. Use independent evaluation and sealed holdouts. If SGLang gfx942 cannot preserve quality, performance is irrelevant.

## 8. Credit and cloud safety

Before any cloud launch, the owner must explicitly approve:
- the instance SKU and exact physical GPU count (one MI300X);
- displayed hourly rate and actual remaining credit;
- maximum spend and planned runtime;
- storage/network charges, shutdown and teardown method.

No GPU launch, model download, public endpoint, paid provider or external spend is authorized merely by this task document. Begin with local source audit, static compatibility analysis and offline replay. Stop if exact MI300X support is absent or the estimated experiment cannot fit the approved budget.

## 9. Definition of Done

- Exact Inkling-2-Mini model, tokenizer, processor, weight and quantization identities are pinned.
- The SGLang-on-gfx942 compatibility verdict is explicit: SUPPORTED, SUPPORTED_WITH_PINNED_PATCHES or BLOCKED_UNQUALIFIED.
- If supported, a reproducible one-MI300X SGLang image/launcher and capability-gated profile are validated; if not, an owner-reviewed alternative-engine recommendation is delivered.
- Numerical and task-level quality tests cover the exact Mini loop, router, attention, NVFP4/MXFP8 experts, tool calling and DSpark paths.
- Continuous batching, context-aware admission, Radix caching and prefill fairness have reproducible measurements.
- DSpark is enabled only with the pinned SGLang CLI and measured acceptance/verification overhead.
- Any HiCache, LMCache, AITER, FlyDSL, CK, Triton or llama.cpp optimization has exact compatibility evidence, rollback and independent quality/performance receipts.
- The best sustained one-card committed output result and the quality/cost frontier are reported honestly. 30M/hour remains UNQUALIFIED unless sustained exact-model one-card measurements prove it.
- No multi-GPU normalized results are represented as single-card results.
- No cloud spend, model download, public serving endpoint or deployment occurs without prospective owner approval.

## 10. Handoff

Return exact branch/commit, changed files, reproducible commands, pinned versions, test receipts, hardware/model compatibility matrix, achieved sustained throughput, quality/cost frontier, unresolved blockers, rollback instructions and next highest-value experiment. Do not merge.
