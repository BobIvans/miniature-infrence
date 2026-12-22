> **ARCHIVED / NOT ACTIVE (2026-11-29).** This is the historical dual-SKU and MI355X research plan. The active execution envelope is one physical MI300X under the $100 credit. Do not dispatch these tasks or rent MI355X. See [archive index](../archive/MI355X_DUAL_SKU_AND_MULTI_GPU_ROADMAP_ARCHIVE.md) and [active MI300X scope](../roadmap/ACTIVE_SCOPE_MI300X_CREDIT_100.md).

# DeepSeek V4.1-Flash-1017: Dual-SKU MI300X/gfx942 + MI355X/gfx950 Optimization Plan

**Review date:** 2026-11-29  
**Status:** evidence-backed research plan; not an implementation, benchmark result, or one-GPU capability claim.

## 1. Mission and optimization contract

Qualify the highest-performing software stack for the exact checkpoint:

- Model: `deepseek-ai/DeepSeek-V4.1-Flash-1017` (the recommended FP8 1017 weight update).
- Hardware: AMD Instinct MI300X (`gfx942`) and MI355X (`gfx950`) through one shared codebase and separate capability profiles.
- Primary serving lane: vLLM + ROCm + AITER.
- Comparison lane: SGLang, measured as a separate server/stack. Its current V4.1 cookbook says the model has not shipped in an SGLang release; use the documented preview Docker image, pin its digest and treat the lane as preview-only.
- ATOM: investigate only after exact 1017 architecture, quantization, tokenizer, DSpark and gfx950 support is evidenced.

Optimize in this order:

1. Sustained committed output tokens/sec on the declared hardware scope.
2. Quality-adjusted reasoning and code-generation throughput.
3. Verified tasks/accepted patches per GPU-second and per dollar.
4. Useful agent session concurrency without saturating decode, HBM, host-memory bandwidth or integration/evaluation capacity.

Output TPS, code-output TPS, total-token TPS, cached-input TPS and uncached prefill TPS are separate measurements. Rejected DSpark drafts, input tokens and cache reads are never counted as committed output.

**Single-card objective:** investigate TP1 separately on one physical MI300X and one MI355X. Neither has a qualified full-1017 single-card profile. Retain the official MI300X TP4 (four-GPU) and MI355X TP2 (two-GPU) lanes as distinct reproducible references until a corresponding TP1 run independently passes load, correctness, sustained-output, quality and soak gates. TP2/TP4/TP8 or per-GPU-normalized cluster figures are not one-card results.

## 2. Current model facts to pin

The current vLLM recipe describes V4.1-Flash as a vision-language MoE with a 552B backbone, 196B Engram memory, 8B active parameters per prompt token and 16B per output token. Its architecture includes 40 transformer layers, a 32-layer ViT, 2-level sparse attention/indexer, hyper-connections and DSpark.

The recipe's 1017 checkpoint memory breakdown is approximately:

| Component | Stored size |
|---|---:|
| Routed + DSpark experts (MXFP4) | 259.5 GiB |
| Engram tables (FP8) | 183.1 GiB |
| Attention, dense projections, routers (FP8) | 6.9 GiB |
| Embedding + LM head (BF16), norms (FP32) | 3.9 GiB |
| UE8M0 block scales | 21.9 GiB |
| **Checkpoint total** | **476 GiB / about 511 GB** |

The separate DSpark drafter adds about 14B parameters and is included in the routed + DSpark expert storage line. The recipe's generic sizing estimate applies a 1.2 headroom factor and states 614 GB minimum. Do not equate 16B active decode parameters with the full resident/offloaded model footprint.

Important model-specific memory distinctions:

- Engram: two large n-gram tables, about 196.6B parameters / 183.1 GiB.
- Global compressed KV: about 890 bytes/token in the recipe's accounting, plus a fixed 128-token sliding window per layer.
- Sparse indexer KV: a separate cache with its own dtype and kernels; the MI355X recipe uses MXFP4 indexer KV.
- SWA bounded replay state: separate from global KV.
- DSpark draft/verification state: separate from target-model KV.
- Vision encoder/aligner and image-token state: unnecessary for text-only coding tasks, but required for multimodal workloads.
- Agent history, semantic memory and durable artifacts are not GPU KV.

Model config and checkpoint revision, every shard hash, tokenizer and processor hashes must be pinned in a manifest before a benchmark is accepted.

## 3. MI355X reference launch lane

The current recipe's MI355X TP reference is TP2 with Engram CPU offload. Its rendered 1017 command includes the following core settings (the exact container digest, ROCm build and vLLM/AITER commits must still be pinned by the implementation task):

```bash
export VLLM_ENGINE_READY_TIMEOUT_S=3600
export VLLM_USE_RUST_FRONTEND=1
export VLLM_USE_BREAKABLE_CUDAGRAPH=1

vllm serve deepseek-ai/DeepSeek-V4.1-Flash-1017 \
  --tokenizer-mode deepseek_v41 \
  --tensor-parallel-size 2 \
  --attention-config '{"backend":"FLASHINFER_MLA_SPARSE_DSV41","indexer_kv_dtype":"mxfp4","indexer_sparse_logits":true}' \
  --kv-cache-dtype fp8 \
  --max-num-seqs 128 \
  --engram-config '{"cpu_offload":true}' \
  --tool-call-parser deepseek_v41 \
  --enable-auto-tool-choice \
  --reasoning-parser deepseek_v41 \
  --mm-encoder-tp-mode data \
  --moe-backend aiter
```

Profile boundaries:

- **Text-only coding:** add `--language-model-only` and omit vision encoder-parallel settings. This removes the ViT/aligner from the load and frees memory, but it is not valid for image input.
- **Multimodal:** keep the vision path and test image inputs separately; text smoke tests do not qualify it.
- **DSpark experiment:** test the native 5-token DSpark block with probabilistic draft sampling and block rejection in a separate profile. On AMD, adaptive verification must remain disabled unless the exact current build starts and passes correctness/concurrency tests. The published vLLM recipe currently disables adaptive verification on ROCm because of backend capability constraints and reports known failure modes.
- **Mono decode:** current vLLM recipe describes `--monokernel` as a TP4 path only, for decode steps up to 48 rows; larger steps fall back. TP2 remains on the regular path. Do not apply this flag to TP2 as if it were the same optimization.
- **Build:** current MI355X recipe requires a recent ROCm 10 nightly for MXFP4 indexer and monokernel support; pin an exact image digest/commit, not just `nightly` or `latest`.
- **Graph:** V4.1 does not support `torch.compile`; ROCm sparse SWA has uniform-batch graph constraints. Preserve the supported breakable-graph configuration and verify SWA replay-tail correctness.
- **MoE:** on AMD, the recipe selects `--moe-backend aiter`. The unqualified AITER name may select the Composable Kernel A8W4 route; explicitly naming a Triton MXFP4 route changes the implementation. Compare them rather than assuming either wins.

This is a recipe-derived starting point, not a fully qualified benchmark command. Capture the actual command, environment, build commits, image digest, GPU fingerprint and model revision in every receipt.

## 4. Single-MI355X TP1 feasibility

The official MI355X recipe currently defaults to TP2, not TP1. AMD's hardware page specifies 288 GB HBM3E. The vLLM recipe text refers to 288 GiB per card; the capacity unit discrepancy must be resolved from the actual ROCm device-reported byte count rather than copied blindly into a sizing spreadsheet.

The checkpoint arithmetic is a strong warning:

- 476 GiB total checkpoint minus 183.1 GiB Engram = about 292.9 GiB of other checkpoint components before runtime workspaces, graph buffers, indexer buffers, KV, allocator headroom and temporary loading allocations.
- Therefore, Engram offload alone does not establish a viable TP1 load.
- Selective routed-expert offload is a plausible research path. vLLM exposes UVA CPU offload controls (`--offload-backend uva`, `--cpu-offload-gb`, `--cpu-offload-params`). Its documentation warns that model parts are accessed from CPU memory during each forward pass and require a fast CPU-GPU interconnect.
- A separate vLLM recipe for B300 + Grace uses 60 GiB selective routed-expert offload (`routed_experts.w13_weight`, `routed_experts.w2_weight`) alongside Engram offload. This is a candidate design pattern only; it is not evidence that the same configuration works or performs well on MI355X/ROCm/gfx950.
- Compare UVA zero-copy against supported asynchronous prefetch options if the exact ROCm/model path supports them. Measure host DRAM bandwidth, PCIe transfer, NUMA locality, expert reuse/hit rate, stalls and end-to-end output TPS.
- Do not claim TP1 success on model-load alone. Require sustained serving, correct text and image behaviour for the relevant profile, DSpark correctness, memory stability, output-only throughput, task quality, and independent reproduction.

TP1 outcomes must be explicitly classified as `SUPPORTED`, `LOAD_ONLY`, `CORRECT_BUT_UNUSABLY_SLOW`, `BLOCKED_MEMORY`, `BLOCKED_BACKEND` or `NOT_SUPPORTED`.

## 5. Optimization workstreams

### 5.1 Runtime, model and hardware

- Pin the exact 1017 model revision, weight shard hashes, config, tokenizer, processor, model code and license.
- Fingerprint actual HBM bytes, gfx950, CPU/NUMA topology, DRAM type/speed/capacity, PCIe topology, NICs, ROCm driver/runtime, firmware and container digest.
- Start from vLLM + AITER. Keep SGLang and ATOM in separate compatibility lanes. SGLang's V4.1 cookbook currently requires its preview Docker image because V4.1 has not shipped in a stock SGLang release; pin the image digest and do not call this stable-release support.
- Distinguish exact FP8 (1017) from the older FP8 (0909) checkpoint. A 0909 benchmark may be a historical/control comparison but cannot be reported as a 1017 result.
- Separate text-only from multimodal service profiles.

### 5.2 AITER, CK, Triton/Gluon and FlyDSL kernels

Build a kernel matrix for real 1017 shapes, batch sizes and concurrency:

- Sparse MLA attention, compressed KV gather/dequant, indexer top-k/candidate selection, indexer KV cache format, and graph metadata packing.
- MXFP4 routed expert kernels; AITER Composable Kernel A8W4 versus Triton/Gluon W4A16 routes; shared-expert fusion and MoE sorting.
- MXFP8 small-M GEMM, activation quantization fusion, fused mHC boundary/projections, SiLU/clamp and RoPE.
- AITER/FlyDSL and Triton paths; custom TileLang kernels only when a profiler identifies a real hotspot.
- RCCL/all-reduce, QuickReduce and communication overlap only for multi-GPU reference experiments.
- Correctness, NaN/race tests and exact output equivalence are gates before timing.

Do not add kernel-level speedups arithmetically. Record workload shape, TP, concurrency, context, backend, baseline, measured gain and whether that gain reproduced end-to-end.

### 5.3 DSpark and dynamic decode

- DSpark is the checkpoint's native speculative method; do not assume old MTP, EAGLE or DFlash is compatible or a drop-in replacement.
- Measure 0 vs 5 draft tokens, draft acceptance length/rate, verify cost, output TPS, TPOT and task quality.
- Keep rejected drafts and verification tokens out of committed output TPS.
- Investigate mono kernels for small decode batches and assembly/wide-batch kernels for larger rows. Dynamically choose the path using observed row count, DSpark verify rows, context and TP topology.
- Include current limitations: vLLM's MI355X tracker reports a wide decode assembly path for 17–256 rows at TP4; the official recipe describes the mono path up to 48 rows. These are multi-GPU reference results, not TP1 evidence.
- Adaptive verification is a gated experiment: the current vLLM recipe refuses/enables it off on ROCm due to sparse indexer / uniform-batch CUDA graph constraints, while an older tracker row reports ROCm adaptive-verification work. Resolve the discrepancy against the exact pinned build before testing it.

### 5.4 Prefill, graph capture, JIT and CPU front end

- Sweep `max-num-seqs`, `max-num-batched-tokens`, prefill scheduling interval, graph-capture sizes and `max-model-len` independently.
- For DSpark graph sizing, account for draft rows: 128 sequences × (1 target + 5 draft rows) = 768 rows/tokens for capture sizing; use the actual recipe/runtime semantics when selecting capture buckets.
- Warm up AITER/Triton/FlyDSL kernels and prefill row-plan paths before the measured interval.
- Detect and eliminate per-batch serving-time JIT recompilation; compile/cache known shape variants at initialization where supported.
- Test breakable prefill graphs with the exact decoder SWA tail; graph configurations that appear faster at short prompts may regress at other prompt lengths.
- Compare Rust and Python OpenAI frontends, fast tokenizers and request parsing. Measure tokenizer wall time and TTFT on very long prompts; do not confuse tokenizer throughput with GPU output throughput.
- Do not enable unsupported `torch.compile` assumptions for this model.

### 5.5 Memory and KV

Maintain separate accounting and policy for:

1. Model weights and block scales.
2. Engram tables.
3. Global compressed KV.
4. Sparse indexer KV.
5. SWA bounded replay state.
6. DSpark draft/verification state.
7. Active decode workspaces and graph buffers.
8. Prefix cache blocks.
9. Suspended session state.
10. Durable artifacts and semantic/episodic agent memory.

Experiments:

- Engram pinned-host offload, UVA lookup, NUMA placement and overlapping WKV/decoder work.
- Selective expert-weight UVA/prefetch offload for TP1 feasibility, gated on ROCm support and end-to-end performance.
- FP8 global KV and MXFP4 indexer KV as distinct formats with correctness/quality tests.
- Exact prefix sharing only when model, tokenizer, prompt, adapter and cache identity match.
- Lifecycle-aware cache retention: active decode, queued, tool-wait, suspended, resume, completed.
- Predictive prefetch only when a worker is likely to resume and the transfer cost is lower than recomputation/eviction cost.
- MoRI UMBP, Mooncake and LMCache as separate backends. Shared RDMA memory is not local HBM; do not enable multi-node memory for a one-card baseline.

### 5.6 Agent-aware inference admission

Keep agent scheduling and GPU inference scheduling separate but coordinated:

- Agent scheduler: goals, task DAG, ownership, worktrees, leases, tools, retries and evaluator capacity.
- Inference scheduler: active decode streams, waiting decode requests, prefill queue, token budget per iteration, KV pressure, batch rows, cache affinity and per-request latency class.
- A thousand logical sessions can wait on tools/tests; they do not represent a thousand simultaneous decode streams.
- Reserve inference capacity for high-value coding/review/evaluation tasks. Limit bursty low-priority requests and avoid long prefill starvation.
- Optimize admitted sessions, active decode streams, committed output TPS and accepted-task goodput as separate metrics.

### 5.7 Reasoning quality and model routing

The model recipe reports published benchmark settings at reasoning effort 100 and notes that efforts 60–80 recover most accuracy at substantially fewer tokens. That is a hypothesis to qualify on our task mix, not permission to lower reasoning quality silently.

Sweep supported reasoning efforts (including 25, 60, 80 and 100 where exposed) on the same coding/reasoning task set. Record:
- task pass rate and independent score;
- reasoning tokens, code-output tokens and total output;
- committed output TPS and latency;
- cost/time per accepted patch or verified task;
- failures, hallucinations, tool-call correctness and long-context retrieval.

Use dynamic reasoning only when the task class/evaluator supports it. Keep a high-reasoning route for architecture, difficult debugging and security-critical work.

## 6. Upstream trackers to ingest

### Checkpoint-identity caveat for both trackers

The tracker issue names link to `deepseek-ai/DeepSeek-V4.1-Flash`, the FP8 (0909) launch checkpoint. The current vLLM recipe identifies `deepseek-ai/DeepSeek-V4.1-Flash-1017` as the FP8 (1017) default and says its config/tokenizer/prompt encoding and footprint are unchanged, but also explicitly says the verified hardware badges and measured numbers below were taken on 0909 and have not been separately rerun on 1017. Therefore, tracker PRs are valuable code/dependency candidates, not 1017 performance evidence. Every candidate patch set must be rebuilt and remeasured on exact 1017 before any gain is attributed to the target checkpoint.

These are living trackers; re-check the issue and every linked PR's current state before pinning or cherry-picking. Tracker entries may be multi-GPU and shape-specific.

### vLLM / ROCm tracker

The currently reviewed trackers below are gfx950/MI355X-specific. They are not a gfx942/MI300X optimization ledger; every candidate must be checked independently for MI300X compatibility.

- [vLLM MI355X/gfx950 DeepSeek V4.1 tracker #66587](https://github.com/vllm-project/vllm/issues/66587), last updated in the captured issue body on 2026-11-16.
- Notable rows in the tracker include:
  - #65421: assembly decode layers for 17–256 rows, 1.14–1.45× lower median TPOT than mono alone in the reported TP4 8k/200k context c32–c128 sweep.
  - #66036: tensor-scale FP8 sparse-MLA KV cache, marked merged in the tracker.
  - #63326: overlap Engram WKV chain with decoder layers, draft at tracker review time; reported mean TPOT -2.3% over 12 TP4 points.
  - AITER #7656: tuned TP4 FP8 fused-MoE prefill rows, marked merged; reported MoE time -10 to -16% for 4k–16k prefill rows.
  - AITER #7657: FlyDSL fused-MoE tuner, open in the captured tracker.
  - AITER #7349: LDS race fix for FlyDSL MoE sorting under DSpark, open in the captured tracker; correctness takes precedence over performance.
  - #63182: DSpark draft-prepare fast paths, reported decode ITL -5.0% at TP4.
  - #60076: DSpark context-KV insert optimization, reported 163–602 μs to 19 μs per 16k-token prefill chunk.
  - #58151: adaptive verification work; its reported gains conflict with current recipe guidance that disables adaptive verification on ROCm. Treat as unresolved until validated on the exact build.

### SGLang / ROCm tracker

- [SGLang MI355X/gfx950 DeepSeek V4.1 tracker #49327](https://github.com/sgl-project/sglang/issues/49327), last updated in the captured issue body on 2026-11-18.
- Notable rows:
  - #48152: HIP prefill indexer row sharding, reported TTFT reductions at 128k/512k/1M on TP4.
  - #44265: Mega-mHC prefill on gfx950, reported TTFT/throughput improvements at stated shapes.
  - #48641: exact decoder SWA tail inside HIP breakable prefill graphs; reports differing gains by prompt length and DSpark mode.
  - #42502: Engram all-gather optimization; lookup gain did not translate clearly to end-to-end gain in the reported sweep.
  - #44353 / sgl-amd-mono: small-batch mono decode, reported +11.4% output throughput and -12.0% TPOT geomean on a 22-point TP4 sweep.
  - sgl-amd-mono #117: wide assembly decode rows 49–256; reported TPOT improvements at TP4.
  - #47923: fastokens integration; reported TTFT -26 to -29% and throughput +2.2 to +2.6% on ~92k-token prompts, TP4.
  - DSpark verify, sharded verify and QuickReduce rows are opt-in and must be applied with their recorded dependencies.

All tracker gains above are leads for reproduction, not guaranteed factory speedups. Keep the exact TP, context, prompt/output distribution, concurrency, DSpark setting and baseline attached to each row. Never multiply gains from different rows.

## 7. Benchmark and acceptance matrix

At minimum, test the exact 1017 checkpoint across both supported reference families, MI300X/gfx942 TP4 and MI355X/gfx950 TP2, plus approved alternatives:

- Context lengths: 1k, 8k, 64k, 128k, 256k, 512k and 1M where the selected profile supports them.
- Modalities: text-only coding/reasoning and multimodal image prompts as a separate lane.
- Concurrency: 1, 2, 4, 8, 16, 32, 64 and 128 admitted sequences where memory permits.
- Workloads: code generation, repository analysis, debugging, test writing, tool calling, adversarial review and multi-step coding tasks.
- DSpark: disabled vs native 5-token configuration; adaptive verification only if explicitly qualified.
- Serving layouts: MI300X TP4 reference; MI355X TP2 reference; MI355X TP4 alternative; TP1 experimental on either SKU; never represent DP/DEP or per-GPU-normalized cluster results as single-card.

Each run must record model revision and all shard hashes, tokenizer/processor, engine commit, AITER commit, ROCm/driver/container digest, GPU count/topology, exact command/env, precision, KV formats, DSpark settings, batch/graph settings, host memory/NUMA, cache state, warmup and repetitions.

Report:
- committed output TPS;
- code-output TPS and reasoning tokens separately;
- total-token TPS, cached-input TPS and uncached prefill TPS separately;
- TTFT, TPOT/ITL, p50/p90/p99 and end-to-end latency;
- active decode streams, admitted sessions, queued requests, tool-wait and test-wait;
- KV blocks reused/evicted/transferred/recomputed;
- HBM/host DRAM bandwidth and capacity, GPU utilization/clocks/power, kernel compile events and transfer time;
- task quality, accepted patch rate, regression rate and cost per verified task.

A headline throughput result requires at least three measured repetitions after warmup and a sustained soak, independent result validation and exact artifact receipts. Each result must identify MI300X/gfx942 or MI355X/gfx950 and physical GPU count. Peak and total-token figures remain exploratory metrics, not production output goodput.

Target arithmetic: 500,000,000 committed output tokens/hour requires about 138,889 committed output tokens/sec. At 100 output tokens/sec per continuously decoding stream, that requires about 1,389 streams decoding concurrently. If agent sessions decode 30% of wall time, about 4,630 admitted sessions would be needed before queueing/headroom. This is arithmetic only; no current public evidence reviewed here establishes that output rate on one physical MI300X or MI355X running the exact 1017 checkpoint.


## 8. Dual-SKU MI300X / gfx942 and MI355X / gfx950 reference profiles and portability

The same exact 1017 checkpoint must be supported by the same inference-factory codebase on MI300X/gfx942 and MI355X/gfx950. Do not share incompatible launch flags or assume ROCm implies identical kernel capabilities.

### MI300X / gfx942

- HBM: 192 GB per GPU.
- Reference serving layout: TP4 across four physical MI300X GPUs.
- Engram is offloaded to pinned host memory.
- gfx942 has no FP4 MFMA; the MXFP4 expert path uses Triton.
- Disable breakable/piecewise CUDA graphs with `VLLM_USE_BREAKABLE_CUDAGRAPH=0`.
- Use full decode capture only: `--compilation-config '{"cudagraph_mode":"FULL_DECODE_ONLY"}'`; prefill eager.
- The current recipe explicitly says TP2 does not fit: a measured run reported -13.51 GiB available KV cache. TP1 is not supported by the current complete-model recipe.
- Verify the vLLM offload fix in PR #57491 and set CPU offload explicitly.

### MI355X / gfx950

- HBM: 288 GB/GiB class; probe actual device-reported bytes.
- Reference serving layout: TP2 across two physical MI355X GPUs with Engram CPU offload.
- TP4 is an alternative; the recipe can keep Engram resident.
- Use gfx950-validated AITER/CK/Triton and sparse MLA/indexer kernels.
- Breakable graph profile is available on the pinned supported build.
- Monokernel handles decode steps up to 48 rows in the current recipe; larger batches fall back to regular decode.
- TP1 remains experimental/unverified.

### Portability rule

Implement a deterministic `HardwareCapabilityProfile` resolver using the actual ROCm/HIP device architecture, physical GPU count, HBM bytes, runtime build and verified feature set. It must choose the correct DeploymentProfile or fail closed. Common serving API, model manifest, task scheduler interface, benchmark schema and telemetry stay shared; kernels, graph mode, dtype support, host offload and TP constraints are per-profile.

Do not describe InferenceX per-GPU-normalized AgentX throughput as one-card performance. MI300X public frontier numbers are also per-GPU values from a multi-GPU model-serving deployment, with the current official recipe using TP4.

## 9. Four read-only research workstreams

The machine-readable briefs are in [DEEPSEEK_1017_DUAL_SKU_RESEARCH_ASSIGNMENTS.json](../roadmap/DEEPSEEK_1017_DUAL_SKU_RESEARCH_ASSIGNMENTS.json). They cover both MI300X/gfx942 and MI355X/gfx950, with four independent read-only tracks: model/runtime compatibility, kernels/decode, memory/KV and scheduler/quality. They do not authorize runtime changes, paid infrastructure or upstream merges.

## 10. Related factory contracts

- [Dual-SKU portability contract](DUAL_SKU_MI300X_MI355X_PORTABILITY.md)
- [Task 003 implementation assignment](../roadmap/TASK_003_DUAL_SKU_INFERENCE_FACTORY_IMPLEMENTATION.md)
- [Deployment profile matrix](../roadmap/DUAL_SKU_1017_DEPLOYMENT_PROFILES.json)
- [Strategy pack](INFERENCE_FACTORY_STRATEGY_PACK.md)
- [Benchmark contract](../benchmarking/BENCHMARK_CONTRACT.md)
- [Agent workspace protocol](../architecture/AGENT_WORKSPACE_PROTOCOL.md)
- [Resource and context governor](../operations/RESOURCE_AND_CONTEXT_GOVERNOR.md) (in the self-evolving swarm PR)
- [ChangeIntent protocol](../architecture/CHANGE_INTENT_AND_COMMITMENT_PROTOCOL.md) (in the self-evolving swarm PR)

## 11. Automated experiment search

Create a versioned DeploymentProfile for each exact combination of checkpoint, GPU count, TP, engine, ROCm/vLLM/AITER revision, quantization, KV dtype, Engram/offload, DSpark, graph mode and modality. Validate each profile against a compatibility registry before starting any experiment. Reject unsupported flag/backend/model combinations. Keep last-known-good profiles immutable and rollbackable.

The experiment planner begins with one-factor-at-a-time tests to establish each variable's direction and variance. Only then run bounded interaction or fractional-factorial studies; Bayesian or other adaptive search may be used for follow-up, but it must operate only over the validated configuration space. Deduplicate identical configurations and stop early on correctness, memory or safety failures. Choose candidates from a Pareto frontier across committed output TPS, code/task quality, p99 latency, HBM/host pressure, reliability and cost. Never multiply unrelated kernel or benchmark speedups. The evaluator's hidden tasks and gates remain sealed from the optimizer.

## 12. Decision rule

Do not optimize a component because it appears in a benchmark tracker or has an impressive isolated kernel number. Promote only when the exact 1017/gfx942 or 1017/gfx950 lane demonstrates reproducible end-to-end improvement with no quality, correctness, memory-stability or reliability regression. Maintain the last known-good per-SKU profile and reversible feature flags. The goal is maximal useful intelligence generation, not maximal raw token counter.
