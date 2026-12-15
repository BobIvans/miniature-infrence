# TASK 002 — Build the Single-MI300X Credit-Optimized Inference Factory

**Owner:** Principal AMD Inference Runtime Engineer  
**Status:** next implementation assignment; depends on Task 001 control-plane interfaces  
**Hardware:** exactly one physical AMD Instinct MI300X (gfx942)  
**Credit:** AMD Developer Cloud $100 MI300X-only credit; owner approval required before any instance launch  
**Primary model target:** Qwen4-35B-A3B (BF16 reference; official FP8 checkpoint is the throughput candidate; gfx942 end-to-end serving remains BLOCKED_UNQUALIFIED)  
**Primary runtime lane:** vLLM + ROCm + AITER

## Mission

Build and qualify the best reproducible **single-MI300X inference service that the available memory and runtime actually support**, while integrating with the Task 001 agent shell.

Optimize for:
1. committed output tokens/sec and code-output tokens/sec;
2. quality-adjusted reasoning/code goodput;
3. verified task success per GPU-second and per dollar;
4. stable, well-controlled concurrency and latency;
5. maximum useful work from the $100 credit.

The 500M committed output tokens/hour target is a stretch research target, not a predicted or achieved baseline and not a Definition-of-Done requirement.

## 1. Hardware and model reality — fail closed

The active model candidate is Qwen4-35B-A3B. Official deployment material reports approximately 72.7 GiB of BF16 GPU weights plus a 41 GiB PLE table on host RAM, or 39.7 GiB FP8 GPU weights plus a 20.5 GiB PLE table on host RAM. These are upstream sizing figures, not a local MI300X memory measurement. Runtime workspaces, KV cache, graph pools, allocator headroom, model state and host-side buffers still need byte-accurate accounting.

The upstream vLLM model implementation includes AMD QSA operations and gfx942/CDNA3 code paths, with dedicated ROCm tests. That is evidence of kernel-level support, not proof that the complete Qwen4 model has a production-ready MI300X profile. The current official Qwen4 AMD deployment recipe lists MI350X/MI355X, not MI300X. Therefore the exact Qwen4-on-MI300X deployment status is **KERNEL_PATH_PRESENT / WHOLE_MODEL_UNQUALIFIED**.

Consequently:

- The default resolver must return BLOCKED_UNQUALIFIED for Qwen4 on one MI300X until a versioned, independently tested end-to-end profile is added.
- Use the BF16 checkpoint as the quality/reference candidate, then test the official FP8 checkpoint as a separate matched candidate. Do not silently substitute NVFP4, an unofficial conversion or another Qwen revision.
- Keep PLE/n-gram placement explicit. The upstream vLLM recipe places the PLE table in host memory by default; do not assume it must reside in HBM to preserve quality.
- Start with a bounded context (32K/64K), then grow only after KV/state memory and latency are measured. A native 1M context limit does not mean 1M context fits on one MI300X.
- Do not copy MI350X/MI355X AITER, graph, expert-quantization, MTP or SGLang launch flags to gfx942 without exact support checks.
- Do not use H200, MI350X or MI355X benchmark figures as one-MI300X results.
- Keep DeepSeek-V4.1-Flash-1017 as a separate blocked/historical target. Its TP4 / approximately 476-GiB recipe is not a Qwen4 memory or performance profile.

A failed or partial model load is not serving qualification. The first model smoke must prove full request generation, not merely import, tokenizer initialization or checkpoint deserialization.

## 2. Single-engine policy

- Primary lane: pinned vLLM + ROCm + AITER build.
- One active serving engine/replica on the card during each benchmark.
- SGLang is a separate comparison lane only after the baseline is stable; the current Qwen4 AMD cookbook targets MI350X/MI355X, so gfx942 requires its own pin and qualification. Do not combine serving engines.
- ATOM, TileRT and additional runtimes are deferred unless an exact model/hardware compatibility case is demonstrated.
- Pin container digest, driver, ROCm, PyTorch, vLLM, AITER and all kernel/toolchain commits.
- Record actual GPU architecture, HBM bytes, host RAM, NUMA, PCIe and device identity at launch.
- No latest tags or unpinned nightly dependencies in benchmark receipts.

## 3. Optimization order for one MI300X

### P0 — safe foundations

1. Continuous batching and bounded admission.
2. Prefix/Automatic Prefix Caching using exact compatible cache identity.
3. Chunked prefill and prefill fairness so large prompts do not starve decode.
4. Tune max-num-seqs, max-num-batched-tokens, scheduler interval and graph buckets with matched workload sweeps.
5. Warmup and cache supported kernels; prevent serving-time JIT recompilation where possible.
6. Use supported attention, paged KV and official model-native cache formats.
7. Use structured tool calling and stable tool schemas; cache deterministic tool results only with correct invalidation and provenance.
8. Separate GPU decode concurrency from the number of logical agent sessions waiting on tools/tests.

### P1 — measured execution acceleration

1. HIP graph / supported ROCm graph capture for the eligible decode path.
2. AITER kernel configuration/selection for the exact gfx942 dtype and tensor shapes.
3. Profile-guided Triton/Gluon/CK/FlyDSL alternatives only for identified hot operations and only when licensed, pinned and numerically qualified.
4. Scheduler and cache-affinity tuning under realistic coding-agent replay traces.
5. CPU frontend/tokenization improvements only where CPU-side time is a measured bottleneck.

### P2 — model-specific speculative decoding

For Qwen4, investigate only the in-checkpoint native MTP path supported by the exact pinned runtime. The current vLLM recipe documents a short three-token draft, but that is not proof of MI300X/gfx942 compatibility. Keep speculative decoding off for the first baseline; then compare no-MTP vs native MTP with matched prompt traces, draft acceptance, verifier overhead, quality and committed output throughput.

Do not infer MTP, EAGLE, DFlash2, DSpark or speculative-decoding results from another Qwen revision, runtime, precision or GPU.

### P3 — optional memory and experimental optimization

- Engram/weight offload only where a full byte-level profile shows it is necessary and the transfer path is measured.
- LMCache or other host KV tier only if KV/prefix-cache eviction is shown to be the limiting resource.
- INT4/3-bit KV, TurboQuant, ContextForge and similar codecs remain quarantined until exact-model correctness and quality evaluation is complete.
- Monokernels, persistent kernels and custom fused paths are benchmark candidates, not assumed multipliers.
- Do not build CXL, remote RDMA KV, MoRI/Mooncake multi-node memory, NVMe active-KV, P/D disaggregation or EP/DP multi-GPU support for the $100 single-card phase.

No expected speedups may be added or multiplied as though independent. Every improvement must be measured end-to-end against the same baseline, workload and hardware.

## 4. Upstream reuse rules

Inspect and pin upstream sources before adapting:

- vLLM for model/runtime/scheduler/API;
- ROCm AITER for AMD kernels;
- Triton/Gluon/CK/FlyDSL for architecture-compatible kernel candidates;
- optional MI300X-specific research repositories only as candidates, not production dependencies.

For every candidate record repository, license, commit, file/symbol, dependency closure, model/hardware support, test evidence, original benchmark shape, measured local delta, end-to-end delta and rollback. Never import an entire competing orchestrator or serving engine to obtain one kernel.

## 5. Quality contract

Preserve the exact checkpoint and its native precision as the reference. Do not apply unvalidated aggressive weight quantization, pruning, early exit, sparse-attention approximations or reduced reasoning effort.

Define a pinned baseline coding/agent evaluation suite with:
- task completion and test pass rate;
- patch correctness and regression rate;
- tool-call/structured-output correctness;
- long-context retrieval and multi-turn consistency;
- reasoning tokens, code-output tokens and total committed output;
- human/independent evaluator score.

A candidate optimization is promotable only if it preserves the agreed quality floor (initial target: at least 99% relative score to the pinned reference, with per-category hard floors) and yields a reproducible net performance or cost improvement. For Qwen4, compare FP8 and each serving optimisation against the exact BF16 checkpoint/tokenizer reference. Do not transfer a score from another Qwen revision, another GPU or a substituted model.

## 6. Benchmark contract

For every test, record:
- exact model ID/revision and checkpoint/tokenizer hashes;
- physical GPU count and exact SKU (1 × MI300X for this task);
- image/container digest, driver, ROCm, PyTorch, vLLM, AITER and kernel commits;
- precision, attention, expert and KV formats;
- batch rows, active decode streams, admitted agent sessions and queue depth;
- prompt length, uncached prefill tokens, cache-read tokens and output length;
- committed output tokens, code-output tokens, reasoning-output tokens and rejected speculative drafts separately;
- output TPS, total TPS, prefill TPS, TTFT, TPOT/ITL and p50/p90/p95/p99;
- HBM, host RAM, PCIe/NUMA bandwidth, cache hit/eviction and JIT compile stalls;
- quality receipt, task-success rate, cost and GPU-hours.

Test at minimum concurrency 1, 2, 4, 8, 16, 32 and 64 where memory permits, with single-stream and throughput-oriented modes. Include short, medium and long prompts and actual repository/task traces. Report peak bursts separately from sustained soak.

## 7. 500M output tokens/hour — honest qualification

500,000,000 committed output tokens/hour equals approximately **138,889 committed output tokens/second** sustained. AMD's published 5.3 TB/s is a theoretical hardware bandwidth figure, not an application throughput promise. No current evidence in this repository qualifies 138,889 output TPS on one MI300X for Qwen4. The earlier compute-bound estimate based on 16B active parameters belonged to the former DeepSeek V4.1 target and must not be carried over. Qwen4 has a hybrid GDN/QSA/MoE architecture plus PLE and MTP components; use the exact implementation's operation mix, memory traffic, measured kernel throughput and sustained committed output rate for a model-specific roofline. See [the feasibility note](../benchmarking/MI300X_500M_OUTPUT_TOKENS_HOUR_FEASIBILITY.md) for the general campaign boundary, not a Qwen4 speed estimate.

The task must:
- retain 500M/hour as a north-star experiment;
- compute the required measured TPS exactly;
- produce roofline and bottleneck calculations using actual active-weight, KV and transfer traffic;
- show the best achieved single-card result and confidence interval;
- classify the target as NOT_MEASURED, NOT_FEASIBLE_UNDER_PROFILE, EXPERIMENTAL, or QUALIFIED;
- never market it as likely or realistic without exact one-card measurements.



### Research-only coding-output stretch target: 300M/hour

Track this separately from the existing 500M committed-output/hour north star and from the 300M aggregate coding-token allowance defined in the [budget playbook](../operations/300M_TOKEN_BUDGET_PLAYBOOK.md), now present on `main`.

The requested target is **300,000,000 committed code-output tokens/hour** on exactly one physical MI300X, or **83,333.33 code-output tokens/second sustained**. Code-output tokens are a classified subset of committed model output; reasoning output must be reported separately. Input, cached input, prefill and rejected speculative drafts do not count.

The previous 16B-active-parameter arithmetic was specific to DeepSeek V4.1 and is not applicable to Qwen4. Recalculate any compute/roofline estimate from Qwen4's exact pinned architecture and kernels; include GDN, QSA, expert routing, PLE and MTP costs rather than treating active expert parameters as the whole model. Classify the code-output target as UNQUALIFIED until a sustained, quality-preserving, single-card measurement proves it. Do not use it as Definition of Done or a forecast.

The benchmark must publish three separate counters: committed output tokens/hour, committed code-output tokens/hour and committed reasoning-output tokens/hour. Never relabel one as another.

See [the inference evidence and goodput workstreams](INFERENCE_EVIDENCE_AND_GOODPUT_WORKSTREAMS.md), especially INF-074 through INF-076 and the separate INF-079 code-output qualification package.

## 8. Credit and cloud safety

Before any cloud launch, the owner must explicitly approve:
- the instance SKU and exact GPU count;
- displayed hourly rate and credit balance;
- maximum permitted spend and planned runtime;
- storage/network charges and teardown method.

The agent must not create, power on, or modify cloud instances without this approval. A powered-off instance may remain billable; destroy it when the approved experiment ends. No GPU work is authorized merely by this task document.

## 9. Definition of Done

- Single-MI300X capability fingerprint and fail-closed profile resolver.
- Reproducible, pinned ROCm serving image and one-engine launcher.
- Successful platform smoke with an explicitly named compatible control model.
- Exact Qwen4 MI300X memory, kernel and full-serving qualification verdict with full accounting; no MI35x/H200 result is called MI300X evidence. DeepSeek 1017 remains a separate blocked/historical target.
- P0 batching, prefix cache, chunked prefill and inference-admission controls implemented and independently tested.
- Kernel/speculative candidates versioned behind feature flags and accepted only through quality/performance gates.
- Benchmark receipts separate committed output, cached input, prefill and speculative work.
- 500M committed output/hour and the separate 300M code-output/hour stretch target remain unqualified unless exact one-card evidence proves otherwise.
- Reproducible workload replay, profiler-backed bottleneck attribution and end-to-end coding goodput evidence exist before broad optimization promotion (INF-074..INF-076).
- No cloud spend, model download, serving endpoint or deployment without owner approval.

## 10. Handoff

Return the exact branch/commit, changed files, reproducible local commands, pinned versions, test receipts, remaining blockers, exact one-card feasibility verdict and the next highest-value experiment. Do not merge.
