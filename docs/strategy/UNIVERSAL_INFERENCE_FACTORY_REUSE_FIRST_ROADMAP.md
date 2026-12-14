# Universal Inference Factory — Reuse-First Roadmap

**Review date:** 2026-12-14  
**Status:** PROPOSED FUTURE AIM — documentation only; not an implementation authorization, hardware reservation, model qualification, or performance claim.  
**Owner:** Miniature Inference architecture  
**Scope:** portable model/runtime capability selection, initially qualified on AMD ROCm; future targets may include multiple physical MI300X devices and other accelerator backends.

## 1. Decision

Keep the existing six-layer architecture, but change the implementation strategy from **“enable every optimization”** to **“reuse upstream components, resolve capabilities per model/hardware/workload, measure bottlenecks, then enable only compatible optimizations.”**

There is no single ready-made GitHub project that safely delivers maximum performance for every model, accelerator, quantization, attention type, and speculative decoder. The fastest production route is a thin factory around mature serving engines and kernel libraries, not a fork or a giant combination of several engines.

The factory should optimize for two separate objectives:

1. **Inference performance:** quality-qualified committed output tokens/sec, latency, throughput per physical accelerator, and cost.
2. **Useful-work goodput:** independently accepted code changes/tasks per GPU-hour and per dollar.

Raw tokens/sec is an important diagnostic, not the sole success metric. Never combine unrelated published speedups or treat theoretical peak calculations as benchmark evidence.

### Model shortlist for the future validation matrix

These are the intended reference models. No model is yet declared qualified on MI300X, two MI300X, CPX, or any particular serving-engine version merely by appearing here.

| Model | Factory role | Facts to capture before choosing a profile | Initial status |
|---|---|---|---|
| `Nanbeige/Nanbeige4.3-3B` | Small/fast worker and bring-up model | Official card lists 4B parameters, BF16, 512K context and examples for Transformers, vLLM and SGLang. Its loading examples use `trust_remote_code=True`; audit and pin that code before execution. | FIRST MODEL TO QUALIFY |
| `thinkingmachines/Inkling-2-Mini` | Higher-capability looped-MoE worker | Official card describes 26.4B total, 3.4B active base / 5.4B effective active per token, 24 stored layers with the middle 12 run three times, hybrid local/global attention, multimodal input, and NVFP4/MXFP8 numerics. Runtime support for this exact looped architecture must be proven. | SECOND MODEL TO QUALIFY |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | Large-model target / refiner | Current card lists 763B parameters and BF16/F32/F8_E4M3/I8 tensors, recommends up to 1M context, and points to a local inference folder plus the DeepSeek recipe toolkit. No MI300X or 2× MI300X profile is established by the model card. | MEMORY + ENGINE FEASIBILITY GATE FIRST |

**Explicit future shortlist exclusion:** Spark-X2.5-4B and DeepSeek-V4.1-Flash-1017 are not targets in this future model-validation matrix. Existing 1017 documents are retained as historical/current-credit-campaign records and must not be silently relabelled as evidence for 1214. Do not copy the 1017 parameter count, DSpark settings, quantization assumptions, TP layout, memory estimates, or benchmark numbers into the 1214 profile.

## 2. Scope boundary: current campaign versus future universal factory

The current `ACTIVE_SCOPE_MI300X_CREDIT_100.md`, Task 001 and Task 002 remain the active one-physical-MI300X/$100-credit campaign. This future roadmap does **not** silently change that hardware budget to two MI300X, reactivate archived multi-GPU tasks, authorize a model download, or authorize cloud spend.

The future universal target is a **profile family**, not one assumed launch command:

- hardware profiles: one or more physical accelerators, with detected architecture and topology;
- model profiles: exact model revision, architecture, modality, tokenizer, context and numerical format;
- engine profiles: a specific vLLM, SGLang, ATOM or other compatible engine build;
- workload profiles: low-latency single stream, high-throughput batch, long context, multimodal, or agent/tool workflow;
- optimization profiles: only feature combinations that passed the matching correctness, quality, and performance gates.

The same control plane and API should select among profiles. A model/engine combination with no verified capability must return **UNSUPPORTED** or **UNQUALIFIED**, not silently fall back and report a successful target-model run.

## 3. Six-layer capability map

### Layer 1 — Hardware, firmware and topology

**Reuse first**
- AMD SMI / `amd-smi` capability discovery and hardware inventory; record physical GPU identity, ASIC, XCC/XCD topology, HBM capacity, firmware, clocks, power/thermal state and supported partition profiles.
- ROCm/HIP runtime probes for the actual visible devices and supported kernel architecture.

**Factory responsibilities**
- Store a versioned `HardwareFingerprint` and `HardwareCapabilityProfile`.
- Treat SPX as the initial full-device baseline. Test DPX/QPX/CPX only when the exact machine and firmware report them as supported and the workload benefits.
- On MI300X, CPX exposes each XCC as a logical GPU; AMD documents eight XCCs and up to eight logical devices per physical MI300X. This is partitioning, not eight additional physical GPUs. Do not assume fixed per-partition HBM/L2 capacities or linear throughput scaling. Re-probe topology and HBM after each partition change.
- For a two-card host, report two physical GPUs separately from the count of logical partitions.

**Do not hard-code:** 750 W power caps, disabling ECC/ACS, fixed HBM clocks, or BIOS/GRUB changes. These are host- and firmware-specific operational changes; require documented support, safe cooling, baseline measurements and operator approval.

### Layer 2 — OS, host memory, NUMA and communication

**Reuse first**
- ROCm-supported container images and pinned host dependencies.
- AMD SMI, `rocminfo`, Linux sysfs/NUMA tools and normal process affinity controls.
- `numactl`, CPU governor/IRQ affinity and huge pages only as measured host tuning options.

**Factory responsibilities**
- Capture CPU topology, NUMA layout, available RAM, PCIe topology, NICs, storage bandwidth, process affinity, host-memory use and transfer traces.
- Separate HBM, pinned host DRAM, pageable RAM, NVMe and remote memory into distinct memory tiers with explicit measured bandwidth/latency.
- Keep host memory reserve and operator processes outside the allocatable pool.
- Run CPU pinning, huge-page, IRQ and power-policy changes as controlled experiments with rollback.

**Defer:** CXL, GPUDirect RDMA, remote HBM, multi-node collectives, and active NVMe KV tiers until the deployment has that hardware and a trace proves data movement is a bottleneck.

### Layer 3 — Serving runtime, kernels and compiler

**P0 baseline**
- **vLLM + ROCm + AITER** as the first AMD reference lane. AMD's current ROCm guide provides a vLLM V1 performance path and the `VLLM_ROCM_USE_AITER=1` switch; verify selected backends in startup logs and pin the container/commit.
- **AITER** is a kernel library, not a replacement serving engine. It supplies AMD-specific fused attention, GEMM, normalization and MoE paths on supported hardware.
- **rocprofv3** / ROCprofiler-SDK system tracing for HIP APIs, kernels, memory copies, allocations and scratch behavior. Profile before custom kernel work.

**Separate comparison lanes**
- **SGLang + ROCm/AITER:** separate serving-engine benchmark for workloads where its scheduling, prefix reuse or model support is advantageous.
- **AMD ATOM:** separate AITER-oriented engine comparison. It is not an in-process plugin to vLLM.
- Keep one active serving engine per replica/benchmark. A common OpenAI-compatible facade allows backend replacement without merging runtimes.

**Kernel development ladder**
1. Verify the engine's default kernel selection.
2. Enable supported AITER paths and inspect logs.
3. Profile the actual model and production-shaped workload.
4. Tune existing AITER/Triton/Composable Kernel/FlyDSL code only for measured hot operators.
5. Write custom HIP kernels only when a repeatable end-to-end bottleneck remains and the kernel can be independently validated.

Do not assume FlashInfer, CUDA-only kernels, ThunderKittens or NVIDIA-specific implementations are AMD drop-ins. Prove the exact ROCm/gfx support before inclusion.

### Layer 4 — Weights, quantization and KV/memory

**Reuse first**
- Model-native BF16/FP8/quantized checkpoints where the exact engine and accelerator support them.
- **AMD Quark** for offline calibration/quantization/export experiments. AMD documents FP8/INT8 weights, activations and KV-cache paths plus INT4-FP8 options; this does not mean every model has a correct ready-to-run Quark recipe.
- Engine-native paged KV cache and exact prefix caching.
- GPU-accelerated safetensors loading when supplied by the pinned serving image; treat load-time and decode-time improvements separately.

**Factory responsibilities**
- Maintain a `PrecisionProfile` per model+engine+GPU: native dtype, weight dtype, activation dtype, KV dtype, per-layer exceptions, calibration dataset hash, quantizer version and quality receipt.
- Estimate memory from actual checkpoint shard bytes plus scales, embeddings, non-expert layers, runtime workspace, graph pools, KV, multimodal modules and offload buffers. Validate against device-reported free and allocated bytes.
- Compare BF16/FP8/INT8/INT4/MX formats only when supported by the exact CDNA generation and backend. Keep the highest-quality native baseline.
- Treat KV quantization, prefix cache, host offload and remote cache as separate experiments. Confirm that cache identity includes model/tokenizer/revision/precision and that reuse is correct.

**Do not assume:** MXFP4 is a native high-throughput path on every AMD generation; NVFP4 weights automatically run optimally on AMD; quantization preserves 99%+ model quality; or moving a memory table to host RAM is free. The exact support path and quality must be measured.

### Layer 5 — Decode algorithms, batching and scheduling

**Universal baseline candidates**
- Continuous/in-flight batching and bounded admission.
- Chunked prefill and fair scheduling between long prompts and active decode.
- Prefix/radix caching when cache identity is exact.
- Workload sweeps for maximum sequences, batched-token budget, queue depth, scheduler interval, context limits and graph buckets.
- Warmup and JIT/autotune-cache reuse, measured separately from steady-state serving.

**Model-specific candidates**
- MTP, DSpark, EAGLE, Medusa, DFlash, n-gram lookup, Jacobi/lookahead and other speculative methods only when the exact model architecture, tokenizer, engine version and ROCm backend support the method.
- Measure draft length, acceptance rate, verification cost, rejected work and committed output separately.
- For the DeepSeek 1214 profile, treat the model card's inference recipe and `deepseek-recipe` prompt/response toolkit as separate pieces. The toolkit handles protocol/prompt conversion and output parsing; it does not supply GPU inference or tool execution. Do not infer DSpark support from the 1017 checkpoint.
- For Inkling, the looped-layer execution path and attention/experts must be profiled as model-specific work; do not assume static transformer graph tricks or loop early-exit preserve its quality.

**Never accept a speedup that changes reasoning effort, decoding correctness, or quality without reporting it as a different quality/performance point.**

### Layer 6 — Gateway, routing, cache topology and factory control

**Reuse first**
- One OpenAI-compatible gateway and a small set of versioned engine adapters.
- Existing SGLang router or a minimal router only when there are multiple actual replicas and routing measurements justify it.
- **llm-d** for a future Kubernetes/disaggregated prefill/decode deployment. It supports explicit KV transfer connector patterns, including AMD MoRI-IO paths; that is a cluster architecture, not a free single-card optimizer.
- Choose one shared-KV/transfer backend for a given deployment after measuring need: e.g. LMCache, Mooncake or MoRI/NIXL. Do not stack them by default.
- Existing Miniature Inference agent shell for task DAG, worker capability routing, leases, budgets and controlled integration.
- Existing Studious Pancake RepoIntel as the read-only canonical source of repository snapshots, manifests, symbols/imports, SCCs, history, coverage and context packs.

**Factory responsibilities**
- Keep task scheduling distinct from GPU inference admission. A backlog of logical agents does not imply the GPU can serve all their requests concurrently.
- Route by exact model/hardware/profile capability, workload SLO, cache locality, current queue, memory headroom and quality requirement.
- Add semantic response caching only for deterministic, safely invalidated requests with provenance; never treat it as model generation throughput.
- Use cross-model draft/refine only as an asynchronous block-level pipeline experiment. Different tokenizers make ordinary token-level speculative decoding non-interchangeable; semantic block refinement is custom orchestration and must be benchmarked for net latency/cost.

## 4. Recommended upstream components: adopt as bricks, not as one mega-fork

| Component | Role | Decision | Fastest safe integration |
|---|---|---|---|
| [vLLM](https://github.com/vllm-project/vllm) | Main serving engine/API, batching, scheduler and model adapters | P0 AMD reference | Pin image/commit; use its OpenAI-compatible server and model support matrix. |
| [ROCm AITER](https://github.com/ROCm/aiter) | AMD GPU kernels | P0 with vLLM | Use the engine integration and supported flags first; do not embed a second kernel dispatcher. |
| [SGLang](https://github.com/sgl-project/sglang) | Alternative serving engine/router and cache-aware scheduling | P1 separate comparison | Benchmark as its own backend. Check current ROCm model/quantization coverage. |
| [ROCm ATOM](https://github.com/ROCm/ATOM) | Lightweight AITER-oriented serving alternative | P1 separate comparison | Only run a paired benchmark after the vLLM baseline and exact model compatibility exist. |
| [AMD Quark](https://github.com/amd/Quark) | Calibration, quantization and export | P1 precision pipeline | Integrate as an offline, versioned job; write a model-specific quality receipt before serving its artifacts. |
| [Triton](https://github.com/triton-lang/triton), [Composable Kernel](https://github.com/ROCm/composable_kernel), [FlyDSL](https://github.com/ROCm/FlyDSL) | Custom/specialized kernel building blocks | P2 profiler-led | Reuse a narrow operator or upstream patch, not a whole alternative runtime. |
| [ROCprofiler-SDK](https://github.com/ROCm/rocprofiler-sdk) | Kernel/API/memory profiling | P0 | Capture baseline traces and correlate with end-to-end request IDs. |
| [ROCm Compute Profiler](https://github.com/ROCm/rocprofiler-compute) | Hardware counter, roofline and kernel analysis | P1 | Use after a baseline trace identifies GPU-side hotspots. |
| [deepseek-recipe](https://github.com/deepseek-ai/deepseek-recipe) | DeepSeek V4/V4.1 API conversion, prompt encoding and response parsing | P1 for 1214 | Add a model-protocol adapter; keep inference, tools and HTTP serving in the factory. |
| [llm-d](https://github.com/llm-d/llm-d) + NIXL/MoRI-IO | Cluster routing and prefill/decode disaggregation with KV transfer | P2 multi-node | Adopt only with real multi-pool hardware/network and measured P/D benefit. |
| [LMCache](https://github.com/LMCache/LMCache), [Mooncake](https://github.com/kvcache-ai/Mooncake), [MoRI](https://github.com/ROCm/mori) | KV cache/storage/transport options | P2 conditional | Compare one backend at a time after a profiler proves KV movement/eviction is limiting. |
| [AMD SMI](https://github.com/ROCm/rocm-systems/tree/develop/projects/amdsmi) | Hardware inventory and partition management | P0 | Probe supported profiles before changing partitions; re-enumerate devices afterward. |

For every adopted component, record exact URL, immutable commit/tag, license, dependency closure, supported GPU/model/engine matrix, security notes, owner, tests, benchmark scope and rollback. Re-check the upstream revision at implementation time; this table is a shortlist, not blanket approval.

## 5. Universal factory architecture to implement

Keep the factory small and layered:

1. **Hardware probe** → immutable `HardwareFingerprint` (GPU, ASIC, HBM, topology, CPU, NUMA, RAM, network, ROCm/driver).
2. **Model manifest loader** → immutable `ModelManifest` (HF repo + revision + shard hashes, config, architecture, modalities, tokenizer, context, license, trusted-code requirement, native dtypes, known speculation).
3. **Capability resolver** → matches `ModelManifest × HardwareFingerprint × EngineBuild × WorkloadProfile`; returns supported features, forbidden features, candidate launch profiles and confidence/evidence.
4. **Profile selector** → chooses only a previously qualified profile; fail closed on unsupported combinations.
5. **Engine adapter** → vLLM/SGLang/ATOM behind one OpenAI-compatible interface; each replica runs one engine.
6. **Optimization registry** → independent feature records with prerequisites, evidence, benchmark hypothesis, quality floor, resource cost, flags, rollback and lifecycle.
7. **Benchmark + profiler + evaluator** → reproducible traces, load replay, output/latency counters, model-quality evaluation and cost.
8. **Factory orchestrator** → maps workload to a profile and manages replica pools; it does not replace the existing agent task scheduler or Studious Pancake graph.

A capability record should minimally include:

```yaml
component_id: rocm.aiter.attention
version: pinned-by-lockfile
scope:
  gpu_arch: [gfx942]
  engine: [vllm]
  model_architecture: [declared-supported-architectures]
  dtype: [declared-supported-dtypes]
prerequisites: []
status: candidate # candidate | qualified | blocked | deprecated
evidence:
  source_commit: required
  benchmark_receipt: required-before-qualified
  quality_receipt: required-before-qualified
rollback: disable-feature-flag
```

This registry is a compatibility/evidence index, **not** another task ledger, scheduler, policy authority, or graph database.

## 6. Fastest implementation sequence

### Phase 0 — reconcile, freeze scope, and pin sources

- Keep active Task 001 then Task 002 order for the current one-card credit campaign.
- For the future universal scope, add this roadmap as the canonical model/profile direction; do not reactivate archived multi-GPU work.
- Re-fetch upstream releases, commit SHAs, licenses and compatibility docs when each implementation task starts.
- Build a short exact model inventory for the three selected checkpoints. Record model revisions, shard hashes, config/tokenizer hashes, trust-remote-code review and modality.

### Phase 1 — hardware/model capability foundation (offline first)

- Implement `HardwareFingerprint`, `ModelManifest`, `EngineCapability` and `DeploymentProfile` schemas plus deterministic validation.
- Build the resolver with fixture-based tests for unsupported dtype, unsupported attention/looped architecture, unavailable memory, unqualified speculative method and wrong GPU count.
- Use the existing Goal/Task DAG and capability registry; do not create a second orchestration system.
- Implement a hardware discovery CLI that can run read-only before any serving workload.

### Phase 2 — get the first real model running

1. Start with **Nanbeige4.3-3B** as the smallest platform bring-up target; try vLLM + ROCm/AITER first because the model card has a vLLM launch example. Audit its remote model code; verify exact ROCm build/model support before serving.
2. Benchmark **Inkling-2-Mini** next, first establishing that the chosen engine correctly supports looped MoE execution, its hybrid attention and any multimodal components actually used. Do not select NVFP4/MXFP8 merely because the model card lists those numerics.
3. Evaluate **DeepSeek-V4.1-Flash-1214** only after reading its exact inference folder and calculating shard, workspace, KV, graph and offload memory. Its 763B model-card count makes memory feasibility a first-order gate; never infer it from the older 1017 recipe or a small-model smoke test.

### Phase 3 — benchmark before tuning

- Use fixed, hash-pinned short/medium/long prompts and real coding-agent traces.
- Measure cold load, warmup/JIT, TTFT, TPOT/ITL, p50/p90/p95/p99, committed output TPS, code-output TPS, prefill TPS, cache-read tokens, rejected drafts, active decode streams, HBM/host RAM, utilization, power, errors and cost.
- Run single-stream latency and concurrency/throughput experiments separately, plus a sustained soak.
- Use the same model revision, tokenizer, prompt set, precision, hardware and quality tests for every comparison.

### Phase 4 — apply the highest-yield built-in optimizations in order

1. Continuous batching + bounded inference admission.
2. Exact prefix caching + chunked prefill/fair scheduling.
3. Supported attention/MoE backends (AITER first on eligible AMD profiles).
4. Graph capture and warmup/autotune only where exact engine/model supports them.
5. Scheduler/batch sweeps from the benchmark corpus.
6. Quark or model-native quantization, with a calibration and quality report.
7. Native model-specific speculative decoding only after support is explicitly demonstrated.
8. SGLang and ATOM comparison lanes, each with a separate run and receipt.
9. KV transfer/offload or P/D disaggregation only after traces demonstrate a real bottleneck.

Do not enable all options simultaneously; use single-variable ablations first, then a small number of interaction tests for proven winners.

### Phase 5 — scale to two MI300X and beyond

- First compare one physical GPU per replica (data parallel) against model-parallel layouts supported by the exact model/engine. Keep per-GPU and aggregate throughput distinct.
- For small models, test two independent full replicas before experimenting with AMD SMI CPX partitioning. Compare throughput, latency, tail latency, memory fragmentation, power and operational stability.
- Treat CPX placement as a topology experiment, not an assumption of 16 full GPUs on two cards. Verify device count, HBM visibility and actual performance after partition changes.
- For large models, calculate actual checkpoint + runtime memory and interconnect requirements before selecting TP/EP/DP. Two cards do not automatically fit a large checkpoint.
- Only when several GPU pools exist should the factory test llm-d/NIXL/MoRI-IO P/D disaggregation and a shared-KV backend.

### Phase 6 — research-only frontier

- Persistent/custom HIP mega-kernels, pre-swizzled weight layouts, hand-tuned cache placement, loop-unrolled graph capture and architecture-specific fusion.
- Cross-tokenizer block-level generator→refiner orchestration between Inkling/Nanbeige and DeepSeek; not token-level speculative decoding by default.
- Dynamic placement of decode/prefill replicas, remote cache and multi-node scheduling.

These tasks are later experiments, not required MVP dependencies. Promote only when the profiler identifies a bottleneck that the candidate can address.

## 7. Repository boundary: Miniature Inference vs Studious Pancake

**Miniature Inference owns:** factory manifests, hardware/model capability profiles, serving-engine adapters, optimization selection, GPU admission, benchmark orchestration, inference telemetry, worker shell and PR/evaluation flow.

**Studious Pancake owns:** its existing canonical repository snapshots, manifests, parser/import graph, SCC grouping, history, coverage, task context packs and its separate DeFi/trading domain. The factory uses a read-only RepoIntel provider/CLI/MCP adapter and passes the exact repo SHA/task ID/context budget. It does not create another repository graph, evidence journal, financial database, transaction runtime or signing authority.

Do not implement an inference serving server inside Studious Pancake. Reuse its RepoIntel capability from Miniature Inference; keep its trading runtime boundary intact.

## 8. Acceptance gates and truthful performance language

Every candidate profile needs:

- exact model revision, tokenizer/config/code hashes and license;
- hardware/firmware/ROCm/driver/container and engine/kernel version pins;
- launch arguments and all environment variables;
- model-load and stable-serving evidence;
- committed output/code/reasoning counters separated from input, cached input, prefill and rejected speculative work;
- single-stream, concurrency, long-context and sustained-soak results;
- TTFT/ITL and p50/p90/p95/p99;
- device HBM and host memory accounting, power/thermal and transfer traces;
- model quality/correctness and coding-task acceptance receipts;
- reproducible before/after baseline, cost and rollback.

A speedup is promoted only if it is reproduced end-to-end for the same model, workload, hardware and quality floor. Never multiply unrelated paper/marketing speedups. The 1,200–2,900 tokens/s per-stream and 24k–85k aggregate estimates from earlier brainstorming are **not qualified results** and must not be used as planning baselines.

## 9. Corrections to previous brainstorm assumptions

| Earlier assumption | Correct factory rule |
|---|---|
| One configuration can optimize any model | Select a compatible profile by model architecture, GPU, engine, dtype and workload. |
| CPX creates 16 independent 24-GB GPUs with fixed 32-MB L2 on two MI300X | CPX maps each reported XCC to a logical device; probe actual topology and HBM. Logical devices are not additional physical GPUs. |
| MXFP4 is automatically the fastest native format on MI300X | Verify the exact gfx942 kernel path; AITER/engine documentation and actual backend selection take precedence. |
| MTP/EAGLE/DSpark applies to every model | Speculative decoding is model- and engine-specific; verify exact checkpoint and backend. |
| Engram/host offload or remote KV increases usable HBM without trade-offs | Account for transfer cost, pinned RAM, PCIe/NUMA stalls and memory copies. |
| All six layers should be enabled at once | Start from baseline, profile, change one major dimension, then test a small number of interactions. |
| The model is “99% intelligent” after a given quantization | Use named datasets, quality dimensions, confidence intervals and hard regressions; no universal intelligence percentage. |
| More agents or more logical replicas always increase useful throughput | Increase concurrency only when accepted tasks/hour improves without saturating decode, evaluator, RAM or integration. |

## 10. Current primary sources to re-check at implementation

- AMD vLLM V1 optimization: https://rocm.docs.amd.com/projects/ai-ecosystem/en/latest/optimization/vllm-v1-optimization.html
- AMD model quantization / Quark: https://rocm.docs.amd.com/projects/ai-ecosystem/en/latest/optimization/model-quantization.html
- ROCm AITER: https://github.com/ROCm/aiter
- AMD SMI partition documentation: https://rocm.docs.amd.com/projects/amdsmi/en/develop/conceptual/partition.html
- ROCprofiler-SDK `rocprofv3`: https://rocm.docs.amd.com/projects/rocprofiler-sdk/en/develop/how-to/using-rocprofv3.html
- SGLang AMD GPU guide: https://github.com/sgl-project/sglang/blob/main/docs/docs/hardware-platforms/amd_gpu.mdx
- ATOM: https://github.com/ROCm/ATOM
- Nanbeige4.3-3B: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- DeepSeek-V4.1-Flash-1214: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek recipe protocol toolkit: https://github.com/deepseek-ai/deepseek-recipe
- llm-d P/D and KV transfer: https://github.com/llm-d/llm-d

External versions, model files, supported hardware, licenses and integration instructions are time-sensitive. Re-fetch and pin exact revisions for every implementation PR.
