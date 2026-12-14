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


## 11. Complete status matrix for the previously brainstormed optimizations

This table is the operational answer to the earlier six-layer brainstorm. “Ready” means an upstream implementation exists; it does **not** mean every feature is compatible with every model or belongs in one launch command.

| Previously proposed strategy | Current reuse path | Factory disposition |
|---|---|---|
| Continuous / in-flight batching | vLLM V1, SGLang, ATOM schedulers | READY — baseline for online serving; tune from replay, do not bolt on a second scheduler. |
| Chunked prefill / decode prioritization | vLLM V1 scheduling; SGLang/ATOM equivalents | READY — built into current engines when supported; tune batched-token budget and fairness. |
| Prefix / radix caching | vLLM Automatic Prefix Caching; SGLang RadixAttention; ATOM prefix cache | READY — choose engine-native cache. Keep cache identity exact. |
| Paged KV allocation / block management | Serving engine cache manager | READY — use the selected engine's implementation. |
| FP8 KV cache | vLLM ROCm supports FP8 E4M3; AMD quantization/engine paths | CONDITIONAL — validate exact model, cache backend and quality; no automatic enable-all. |
| INT4/3-bit KV, TurboQuant, per-token scaling | Model/engine-specific codecs | EXPERIMENTAL — do not make a universal default; validate attention quality and kernel support. |
| Host KV / CPU offload | Engine- or connector-specific offload | CONDITIONAL — only when HBM/KV pressure is measured and transfer latency is acceptable. |
| LMCache / Mooncake / MoRI / NIXL | vLLM/SGLang connectors and AMD/distributed recipes | READY FOR SELECTED DISTRIBUTED TOPOLOGIES; not a single-GPU speed switch. Pick one backend per experiment. |
| AMD fused attention / GEMM / RMSNorm / MoE / RoPE+KV | ROCm AITER as integrated by vLLM/SGLang/ATOM | READY on supported gfx/model/operator combinations. Confirm actual kernel selection in logs/profiler. |
| Triton / Composable Kernel / FlyDSL / HIP / assembly | Existing AITER backends and upstream kernel projects | READY AS DEVELOPMENT BUILDING BLOCKS; use only for identified hot operators, not as five parallel backends. |
| FlashInfer | AMD ROCm port documents selected attention/prefill/decode operations on MI300X/MI325X | CONDITIONAL / ACTIVE DEVELOPMENT — evaluate only if the serving engine exposes a compatible backend; do not assume CUDA feature parity. |
| HIP graphs / graph capture / torch.compile | vLLM, SGLang and ATOM supported graph/compile paths | CONDITIONAL — enable only for model+shape+backend combinations validated by the pinned release. Graphs may consume extra HBM. |
| Warmup / Triton autotune cache | Engine and kernel-library warmup/caches | READY — make warmup part of launch and measure cold-start separately. |
| Continuous scheduler overlap / multi-step scheduling | Engine-native scheduler options | CONDITIONAL — prefer upstream controls; measure CPU scheduling vs GPU idle time before changing settings. |
| FP8 / INT8 / INT4-FP8 / MX quantization | AMD Quark + model/engine quantization loaders | READY AS OFFLINE PIPELINE; each artifact requires calibration, supported kernel proof and quality receipt. |
| MXFP4 / NVFP4 on MI300X | Depends on exact gfx942 kernel implementation; AITER/engine support matrix | CONDITIONAL — do not assume native FP4 MFMA or that NVFP4 and MXFP4 are interchangeable. Use exact supported backend. |
| Native MTP / DSpark / EAGLE / DFlash / n-gram / suffix / lookahead | Engine speculative-decoding features; ATOM and vLLM model recipes | MODEL-SPECIFIC — only the exact algorithm supported by target model+engine+ROCm build. N-gram/suffix can be lighter; draft-model methods can add memory and verification cost. |
| Dynamic/adaptive speculation / tree verification | Model and engine-specific speculative implementation | CONDITIONAL / EXPERIMENTAL — do not assume identical support on ROCm and CUDA or across draft/target combinations. |
| Cross-model draft→refiner | Custom orchestration | FUTURE CUSTOM — block/semantic-level refinement, not ordinary token-level speculation when tokenizers differ. |
| Jump-forward / grammar constrained JSON | Engine grammar backends, e.g. XGrammar integration where exposed | CONDITIONAL — useful for structured decoding, not a general speed boost for free text. |
| Token healing | Tokenizer/engine-specific | CONDITIONAL — correctness/compatibility feature; benchmark if it affects the workload. |
| NUMA pinning / CPU governor / IRQ affinity / hugepages | Linux and host tooling | READY AS HOST-TUNING EXPERIMENTS — only change one parameter at a time; retain rollback. |
| GPU SPX/DPX/QPX/CPX partitioning | AMD SMI | READY AS HARDWARE CONFIGURATION, not guaranteed inference gain. On MI300X, CPX creates eight logical GPUs from one physical GPU; probe memory partition and topology after changing mode. |
| Multi-GPU TP/EP/DP and collectives | Engine distributed runtimes + ROCm/RCCL/MoRI | CONDITIONAL — depends on exact model, physical topology, memory fit and supported collective path. |
| P/D disaggregation / cache-aware routing | llm-d, SGLang Router, vLLM connectors, NIXL/MoRI-IO/Mooncake | READY FOR QUALIFIED MULTI-POOL DEPLOYMENTS; requires actual separate pools, network and connector compatibility. |
| Semantic response cache | Application-layer cache (e.g. Redis/vector store) | CONDITIONAL — only deterministic/safely invalidated requests; not counted as generated tokens and never used to fake benchmark throughput. |
| Rust gateway / router | SGLang Router and other engine gateways | READY WHEN MULTIPLE REPLICAS EXIST; not a substitute for GPU scheduling or one-replica kernel tuning. |
| Persistent mega-kernels / single-kernel whole-model execution | No universal drop-in for these model paths | CUSTOM R&D — defer until traces show launch-bound workload and existing engines cannot solve it. |
| L2 cache pinning / loop-unrolled custom graphs | Low-level HIP/compiler/model changes | CUSTOM R&D — do not assume the weights fit in L2 or that cache hints pin them. |
| Pre-swizzled HBM layout / fused one-shot xGMI collectives | Kernel/layout-specific implementation | CUSTOM R&D — not generic flags or ready packages. |
| GPUDirect RDMA / zero-copy network I/O | Compatible NIC, driver, runtime, NIXL/MoRI and topology | CONDITIONAL INFRASTRUCTURE — does not apply to a single-card local server without the matching network path. |
| Power cap / fixed clocks / disable ACS, ECC or C-states | BIOS/firmware/host policy | NOT A UNIVERSAL FACTORY DEFAULT — do not disable reliability/security functions or raise power limits without hardware/vendor/operator validation. |
| Pure C++/Rust serving datapath | Existing runtimes plus selective native extensions | CONDITIONAL — only replace a measured Python/frontend bottleneck; avoid rewriting the engine. |

### Critical corrections to earlier brainstorm figures

- The six layers cover the main optimization domains, but they do not prove that “99% of possible performance” is covered or that enabling all rows will increase throughput. There is no measurable universal 99% completeness metric.
- The previous claims of fixed 750 W limits, fixed 660 GB/s per CPX partition, 32 MB L2 per logical GPU, 12–15% L2 hit benefit, guaranteed 80–88% memory efficiency, 99.9% quality after a named quantization, and fixed 1,200–85,000 token/s outcomes are not universal facts. Keep them out of profiles until verified on the exact hardware/model/runtime.
- CPX accelerator partitioning and HBM memory partitioning are distinct controls. Logical GPU count is not extra physical silicon or an automatic equal-sized memory pool.
- AITER's operator-level speedups do not multiply into the same end-to-end speedup. Profile one hot path and measure the complete request.
- Quantization reduces memory/compute cost only through a supported implementation; it does not certify unchanged model capability. Compare task quality, code correctness and language/reasoning quality.
- The current upstream DeepSeek V4.1 recipe has model-specific DSpark settings and AMD-specific overrides. Do not reuse the previous 1017 assumptions for the selected 1214 checkpoint without pinning its exact model revision and passing the same startup/correctness/stress gates.
- At review time, the main vLLM recipe and the separate vLLM Recipes repository show different AMD adaptive-verification settings for DeepSeek V4.1-Flash (the former lists MI300X as enabled; the latter documents an AMD override with adaptive verification disabled). Treat this as upstream/version drift: pin the exact vLLM commit, recipe source and container, then prove the option starts and passes correctness/stress on the target device before enabling it.

## 12. Universal GitHub Function Discovery and Integration Factory

This is a companion capability of Miniature Inference, not another runtime or scheduler. It can supply upstream components to the inference factory and later be reused for arbitrary repositories/languages.

### Candidate discovery

Search in this order:
1. Official upstream docs, release notes, model/engine recipes and issue/PR discussions.
2. GitHub repository search and code search for exact capability/symbol/algorithm names.
3. Search low-star and recently active repositories; stars are weak adoption evidence, not a quality score.
4. Search the dependency ecosystem and security advisories (for example deps.dev, OSV and OpenSSF Scorecard) when the candidate adds transitive/native dependencies.
5. Search our own external-repository evidence ledger and past accepted/rejected integration receipts before repeating research.

Rank candidates by actual code-path relevance, tested behavior, maintainership, license/provenance, dependency closure, target-platform compatibility, benchmark quality and integration cost—not star count.

### Source inspection and integration route selection

For each candidate, obtain the repository tree and pinned commit, then parse only the relevant source/test/config area. Use Git history, symbols, imports, callers, dependency manifests, tests and benchmark scripts. Use the existing Studious Pancake RepoIntel for our own repositories; do not pretend its current Python parser already covers every external language or vendor a second graph database.

Choose the least complex integration method in this order:

1. Existing official SDK/package with a pinned version.
2. Official plugin/entry-point/backend interface.
3. Thin adapter/wrapper behind a local interface.
4. Isolated subprocess/container when native dependencies conflict or the component has a separate lifecycle.
5. Git submodule or carefully scoped vendoring when source ownership and updates require it.
6. Source extraction only when the transitive dependency closure, license, runtime assumptions and tests are understood.
7. Port/reimplementation only when the above routes fail or cannot meet the acceptance target.

For vLLM specifically, use its entry-point plugin architecture where available. ATOM's documented vLLM out-of-tree backend is an example of a package/plugin route: vLLM can continue owning API, scheduler and engine while ATOM supplies model/platform/backend paths. That is faster and less invasive than copying ATOM into vLLM.

### Dependency-isolation rules

- The AMD serving lane is a pinned container/image profile because ROCm driver, PyTorch, vLLM, AITER and native wheel ABI compatibility must agree.
- Use `uv` for the Python control-plane/application packages and lockfile, not as a substitute for pinning the GPU base image, kernel driver or native ROCm ABI.
- Keep GPU runtime dependencies out of the default control-plane dependency group. Use separate images/environments for vLLM, ATOM plugin, SGLang and kernel-development tooling when their wheels or framework versions conflict.
- Use native package managers for other languages (Cargo, Go modules, pnpm/npm, Maven/Gradle, CMake/Conan/vcpkg). Add Pixi, Nix or Bazel only when the specific build needs them; do not require all dependency systems in every repo.
- Generate a dependency compatibility report before changing existing lockfiles. Do not upgrade unrelated packages; keep optional extras, constraints, pinned images and clean-environment tests.
- A container isolates userspace dependencies, not host driver, GPU firmware, kernel or device topology requirements.

### Capability manifest for every external function/repository

Every candidate is stored as data with:
- source URL, immutable commit/tag, retrieval date, license and provenance;
- exact file/symbol/API and source tests;
- direct/transitive Python and native dependencies;
- runtime/ABI, compiler, OS, ROCm/GPU architecture and supported model matrix;
- integration route (package/plugin/adapter/service/extraction);
- feature flag, health check, fallback/rollback and owner;
- correctness, security and performance evidence;
- observed source benchmark conditions and our own matched benchmark receipt;
- lifecycle: candidate, compatible, tested, qualified, blocked, superseded or removed.

A repository is not “integrated” because it was cloned or a package installed. Integration is complete only after the factory adapter builds in a clean pinned environment, passes tests, runs against the target, and produces evidence.

## 13. Fastest combined implementation route (PR sequence)

This order is deliberately narrower than activating every idea at once. It gets an out-of-box baseline early, then reuses upstream blocks without mixing incompatible engines.

| PR / stage | Deliverable | Reuse | Exit criterion |
|---|---|---|---|
| F0 — source/contract freeze | Model manifests, hardware/engine capability schemas, exact source and license pins | Existing schemas/registry, AMD model recipes | Offline resolver rejects unsupported combinations and produces deterministic profile explanations. |
| F1 — reference serving image | One pinned ROCm+PyTorch+vLLM+AITER image, hardware probe, OpenAI API smoke command | Official AMD/vLLM image or supported wheel set | Clean start/health/API and exact selected model identity; no hidden fallback. |
| F2 — default scheduler/cache stack | Continuous batching, chunked prefill, bounded admission, prefix cache, paged KV, warmup | Engine-native features | Same-workload baseline for latency, throughput, HBM and correctness. |
| F3 — ATOM plugin lane | Separate image/profile using vLLM+ATOM OOT plugin+AITER where exact architecture is supported | Official ATOM image/plugin guide | Same request corpus as F1; compare end-to-end quality and speed, retain one winner per workload. |
| F4 — SGLang comparison lane | Separate image/profile with SGLang+ROCm+AITER and its native router/cache | Official AMD SGLang image/docs | Matched comparison; do not colocate a second engine in the same process/replica. |
| F5 — precision/quantization profiles | Quark calibration and export, model-native quantization, FP8 KV candidate | AMD Quark and supported engine loaders | Per-model quality floor, memory fit, output TPS and cost measured. Keep reference precision. |
| F6 — speculative decoding | Add only the exact model-native method (e.g. DSpark/MTP/EAGLE/n-gram where supported) | Engine recipes and native heads/draft model | Startup, exact-output/distribution contract as applicable, acceptance/rejection counters, stress and quality receipt. |
| F7 — profiler-led kernel tuning | rocprofv3 baseline, AITER kernel selection, then one Triton/CK/FlyDSL alternative for a proven hotspot | ROCprofiler-SDK, AITER, upstream kernel PRs | Kernel + end-to-end gain repeated; no regression to quality or target SLO. |
| F8 — host/partition tuning | NUMA/CPU/hugepage sweeps; SPX first, DPX/QPX/CPX only if useful | AMD SMI and Linux tooling | Before/after receipt including memory partitions, device enumeration, tail latency, aggregate throughput and rollback. |
| F9 — distributed serving | Separate replicas, gateway, then P/D + KV connector if actual multi-pool hardware exists | SGLang Router / llm-d / NIXL / MoRI-IO / Mooncake / LMCache | Matched aggregate throughput, interconnect traffic, fault recovery and p99; separate total node and per-GPU metrics. |
| F10 — frontier R&D | Persistent kernels, custom layouts, cross-tokenizer block-refiner | Existing HIP/Triton/compiler primitives | Only start when a profiler and accepted workload establish the bottleneck and upstream lacks an adequate path. |

### Required result for every optimization PR

- Baseline and candidate use same model revision, tokenizer, precision (unless precision itself is the experiment), prompt set, output length, GPU count and concurrency.
- Record cold start/JIT separately from warmed steady state.
- Measure single-stream latency and aggregate throughput separately.
- Separate committed output, reasoning output, code output, input/prefill, cached input and rejected drafts.
- Record TTFT, TPOT/ITL, p50/p90/p95/p99, errors, HBM/host RAM/PCIe transfers, clocks/power where available, and cost.
- Run at least three measured repetitions plus a sustained soak for any promoted production claim.
- Require an independent correctness/quality evaluator and rollback.
- Do not multiply per-feature speedups. Benchmark combinations after single-feature ablations identify compatible winners.

## 14. Recommended first implementation decision

The fastest low-risk sequence is **not** “install all repos into one Python environment.” Instead:

1. Keep Task 001 / Task 002 and the existing one-MI300X credit boundary unchanged until the owner explicitly changes scope.
2. Build the capability resolver and benchmark receipt schemas offline.
3. Start one official AMD serving container for the first supported control model using vLLM+AITER.
4. In parallel prepare the separate ATOM OOT plugin image; ATOM is a particularly valuable integration candidate because it uses the formal vLLM plugin boundary.
5. Compare SGLang only as a separate server/profile.
6. Add Quark, speculative decoding, optional cache connectors and host tuning in separate experiments.
7. Only then generalize the winning profile into the universal deployment manifest.

The discovery/integration pipeline should automate source inspection and compatibility reports in parallel, but should not block the first serving baseline or introduce another task graph. Every accepted capability becomes a versioned manifest and a small adapter/PR; every failed attempt becomes a provenance-rich rejected receipt so the same dependency or compatibility problem is not rediscovered.


## 15. Final de-duplicated application stack (canonical priority list)

**This section supersedes any broader or ambiguous “install all tools” wording earlier in this research pack.** The final stack is deliberately small. A component enters the active profile only when it has a distinct owner/function and is compatible with the exact model, GPU, ROCm build and workload.

### 15.1 Core applications — use once, not as alternatives

| Priority | Application / component | Owns this responsibility | Decision |
|---|---|---|---|
| P0 | **AMD ROCm + one pinned `rocm/vllm` container image** | Driver-compatible userspace, PyTorch/ROCm/vLLM dependency closure and reproducible serving environment | One official image per qualified profile. Pin digest/tag; no `:latest` in benchmark receipts. |
| P0 | **vLLM V1** | OpenAI-compatible API, model loading, scheduler, continuous/in-flight batching, paged KV allocation, built-in prefix caching, chunked prefill and supported graph execution | The only default serving engine in the first reference lane. |
| P0 | **ROCm AITER** | AMD-specific operator/kernel implementation selected by vLLM: supported linear/GEMM, MoE, RMSNorm, MHA/MLA/attention paths | Use the vLLM-integrated library with `VLLM_ROCM_USE_AITER=1` where supported. It is not a second inference server. Verify selected backends in logs and traces; feature flags are not proof that every operator uses AITER. |
| P0 | **AMD SMI / `amd-smi` + ROCm hardware probe** | ASIC, HBM, firmware, physical/logical device enumeration, accelerator/memory partition capabilities, clocks/power and device health | Read-only discovery first; partition changes are separate, owner-approved experiments. |
| P0 | **ROCprofiler-SDK / `rocprofv3`** | End-to-end GPU trace: HIP API, kernel dispatch, memory copies, allocations and scratch | Use on the baseline and only when diagnosing; tracing is measurement infrastructure, not an inference accelerator. |
| P0 | **Docker + `uv`** | Containerized ROCm engine dependencies + locked Python control-plane dependencies | Keep GPU runtime packages inside the pinned container; use `uv` for the factory/control-plane environment, not to replace ROCm image/driver pinning. |
| P0 | **vLLM serving benchmark + factory-owned receipt/evaluator** | Matched request replay, output TPS/latency/quality/cost measurements | Reuse vLLM's benchmark client where suitable; keep a single canonical schema and replay corpus in Miniature Inference. Add a separate evaluator (for example lm-evaluation-harness) only for the task/model quality suite. |

### 15.2 Optional alternatives — do not run as one combined runtime

| Priority | Component | What it duplicates / how it differs | Decision |
|---|---|---|---|
| P1 | **ATOM, preferably via its official vLLM out-of-tree plugin for a vLLM-owned serving process** | Alternative AMD model/backend execution path. Its plugin can reuse vLLM's API, engine and scheduler, but may bring a different AITER/build dependency and override model execution. | Make a separate pinned profile and benchmark it against the P0 vLLM+AITER baseline. Do not activate vLLM AITER and ATOM overrides blindly in one profile; inspect actual backend ownership and package compatibility. ATOM also has a native server, but that is a separate serving-engine lane—not an extra server to stack on the same replica. |
| P2 | **SGLang** | Alternative serving engine with RadixAttention/cache-aware scheduling and its own router | Separate A/B lane only if vLLM/ATOM leave a measured gap or a target model has better SGLang support. Never combine vLLM and SGLang schedulers in one replica. |
| P2 | **PyTorch TunableOp** | Narrow GEMM/batched-GEMM algorithm tuning across rocBLAS/hipBLASLt; not a universal model or scheduler auto-tuner | Optional one-time tuning experiment for identified GEMM bottlenecks. Save results and benchmark warmed runtime; don't leave broad tuning enabled in production without proving benefit. |
| P2 | **AMD Quark** | Offline weight/activation/KV quantization and export; not a serving engine | Use only when model memory or measured math throughput justifies a precision experiment. Keep original checkpoint and calibration/evaluation records. |
| P2 | **FlashInfer ROCm** | Alternative attention/decode kernel library; overlaps AITER attention functionality | Not in the default MI300X stack. Test only a specific supported operation through a compatible engine integration, against AITER on the same model/workload. |
| P2 | **XGrammar (or the engine's built-in structured-output backend)** | Grammar-constrained JSON/regex/CFG generation, not general token throughput | Use only for structured-output tasks. Do not install a second grammar stack if the chosen engine already exposes a compatible implementation. |
| P2 | **RouteLLM OR optillm, not both initially** | Application/model selection or reasoning strategy proxy; not GPU scheduling, KV or kernel acceleration | Exclude from the raw-throughput core. Evaluate later for quality-adjusted work/cost. Best-of-N, MCTS and MoA can multiply generated tokens and latency, so count them as extra compute rather than a free speedup. |

### 15.3 Conditional distributed/memory components — choose one architecture

| Component | Distinct purpose | Activation condition | Non-duplication rule |
|---|---|---|---|
| **LMCache** | KV cache offload/reuse connector, with HIP/ROCm build path | HBM KV pressure, repeated prefill or a supported cross-replica transfer use case is measured | First candidate for a vLLM-compatible KV tier. It is not needed just because the model has a long context. |
| **Mooncake** | Distributed KV/object store and transfer architecture | Multiple serving pools/nodes and meaningful cross-pool KV reuse/transfer | Alternative distributed cache design; do not deploy alongside LMCache as a second general KV source without a measured multi-tier design. |
| **MoRI / NIXL** | AMD-oriented GPU memory/transport and connector layer for transfers/collectives | Matching RDMA/network and multi-GPU/multi-node topology exists | Transport primitive, not a KV cache policy. Use only if the selected serving connector (for example llm-d) explicitly supports the exact transport. |
| **llm-d** | Kubernetes/distributed gateway and prefill/decode pool orchestration | Multiple prefill/decode worker pools and operational need for disaggregation | One distributed control/router plane. It is not a local single-card speed optimization. |
| **SGLang Router** | SGLang worker routing and cache-aware selection | SGLang replicas are deployed and need a router | Do not put it in front of llm-d or another router unless the topology explicitly calls for layered routing and the extra hop is measured. |

### 15.4 Explicitly do not add as separate dependencies

- **fastsafetensors:** AMD's official vLLM ROCm Docker guidance already sets `SAFETENSORS_FAST_GPU=1` in the image. Keep the upstream path; do not add a competing loader unless profiling shows the image's loader is insufficient.
- **A separate chunked-prefill package, prefix-cache package, PagedAttention package or continuous-batching scheduler:** these are serving-engine responsibilities already supplied by vLLM V1 (or the chosen alternative engine). Do not build a parallel scheduler/cache.
- **mini-infer:** useful reference/demo, but overlaps the server/scheduler/cache baseline; do not add beside vLLM.
- **Nix + Pixi + Bazel in addition to Docker + uv:** not a universal dependency fix. Add a second build system only for a demonstrated native/toolchain closure problem.
- **A second repository graph or agent/task ledger:** Studious Pancake remains RepoIntel owner; Miniature Inference's existing task and evidence architecture remains canonical.
- **One “universal autotuner” from ATOM:** ATOM has serving benchmarks, scripts, result schemas and tuning patches for particular models/operations, but the reviewed tree does not establish a general framework-agnostic `atom.autotuner` that automatically discovers the Pareto frontier for arbitrary vLLM/SGLang/ATOM profiles. Build the small experiment controller around existing benchmark APIs; do not depend on an unverified generic autotuner claim.

### 15.5 Default feature policy for the MI300X P0 lane

| Feature | Default policy | Reason |
|---|---|---|
| AITER master switch | ON only in the pinned AITER-enabled profile, then verify actual selected kernels | AITER is an operator library; not every model/operator/backend is eligible. |
| Continuous batching | Engine default | Native serving responsibility. |
| Chunked prefill | Engine default when supported; tune `max_num_batched_tokens` | V1 enables chunked prefill where possible; scheduler already arbitrates prefill/decode. |
| Prefix caching | Engine default when supported | vLLM V1 already enables it by default; don't add RadixAttention as a second cache. |
| Paged KV | Engine default | Built-in memory management. |
| FP8 KV cache | Candidate, not universal default | Current vLLM docs specify ROCm support for FP8 E4M3. Verify model scale handling, quality and concurrency on the exact build. |
| INT4 / UltraQuant / TurboQuant KV | OFF by default | A generic CLI enum or another accelerator's result does not establish the MI300X backend path. Require exact ROCm backend + model correctness tests. |
| `--num-scheduler-steps 8` or similar | Do not hard-code | Sweep only if the selected vLLM build exposes the option and a CPU scheduling bottleneck is measured. |
| HIP graph capture | Engine/model/hardware profile only | Graph compatibility and capture mode differ by backend/model; capture can also consume memory. |
| DSpark/MTP/EAGLE/lookahead | Only exact model-native supported path | No cross-model assumption; count accepted/rejected drafts and net committed output. |
| Quark quantization | Offline experiment only | Requires calibration, model-format support and independent quality measurement. |
| CPX/NPS4 | Optional topology experiment, not baseline | Compute and HBM memory partitioning are separate; probe actual topology and HBM after partitioning. |

## 16. Model-specific deployment routes and the 2× MI300X decision

The following matrix is the model-specific target policy. It is a qualification plan, not a claim that the listed profile has already been run by this repository.

### 16.1 Nanbeige4.3-3B

**Recommended first bring-up model.**

1. Start with one physical MI300X in SPX/NPS1 and a pinned ROCm vLLM image.
2. Run the official model-card vLLM loading/serving path with the exact model revision. The model card provides generic vLLM/SGLang examples, but these do not by themselves prove ROCm/gfx942 qualification.
3. Enable AITER only after confirming that the looped architecture is recognized and the intended ops select supported AITER kernels; compare AITER on/off using the same fixed workload.
4. Retain engine-native continuous batching, chunked prefill and prefix cache. Test FP8 E4M3 KV only if long context/concurrency is an actual bottleneck and quality passes.
5. Do not add Engram offload, LMCache, Mooncake, P/D, INT4 KV or speculative decoding without model-specific evidence. No draft head is assumed merely because another model supports MTP/DSpark.
6. On **two physical MI300X**, test **DP=2 (one full replica per physical card)** as the first aggregate-throughput candidate. Compare against one replica and against any model-parallel layout; keep per-replica latency and aggregate output TPS separate.
7. CPX/NPS4 is a later comparison against SPX, not a default. The official AMD partition docs describe CPX as eight logical XCP devices from one eight-XCC MI300X, while NPS4 creates four HBM NUMA domains. They do not guarantee eight independent 24-GB memory pools. Query the actual firmware's supported accelerator/memory combinations and device memory after switching.

### 16.2 Inkling 2 Mini (not Inkling 2 Small)

**Second model to qualify; use the exact Mini checkpoint and architecture.**

1. Current vLLM supported-model documentation lists `Inkling2LoopForConditionalGeneration` as Inkling 2 Mini and describes a ROCm path for CDNA3 (MI300 series), CDNA4 and RDNA4 with supported NVFP4/MXFP8 routed-expert formats. This establishes current documented software support, not a dedicated two-card MI300X throughput benchmark.
2. Do not transfer the Inkling 2 Small TP8 MI300X recipe or its DSpark/throughput measurements to Inkling 2 Mini. Small and Mini are different model implementations.
3. Begin with the current pinned vLLM ROCm build, the exact Mini checkpoint and a no-speculation smoke test. Inspect actual attention/MoE dispatch, precision path, local/global attention, loop passes, image path if required, and KV residency.
4. Evaluate model-native DSpark only if the exact Mini checkpoint/build accepts it on gfx942, then compare with no speculation. Do not add generic EAGLE/MTP flags.
5. AITER should be treated as an operator-level candidate; it may not own every loop/attention/MoE path. Compare actual backend traces rather than assuming the master switch accelerates the entire loop.
6. On two physical MI300X, test DP=2 if the chosen checkpoint, maximum context and runtime workspace fit independently on each card. TP=2 is a separate experiment, not the default for a model that can be replicated.

### 16.3 DeepSeek-V4.1-Flash-1214

**Large model feasibility gate; not the two-card throughput baseline.**

1. Pin the exact 1214 model revision, tokenizer, config, weight shard hashes and the exact `deepseek-recipe` protocol version. The 1214 checkpoint is a distinct weight update; older 1017 benchmark and configuration claims are not 1214 evidence.
2. Use the current official vLLM V4.1 recipe as the launch starting point. The MI300X gfx942 recipe specifies TP4, Engram CPU offload to pinned host memory and the gfx942 Triton MXFP4 expert fallback (no FP4 MFMA). It reports TP2 has negative available KV-cache memory and is not offered.
3. On gfx942 the recipe sets `VLLM_USE_BREAKABLE_CUDAGRAPH=0` and `FULL_DECODE_ONLY` capture with eager prefill because piecewise capture segfaults in the documented recipe. Pin the exact recipe revision and re-check this field before each future vLLM upgrade; do not combine this with an older generic HIP graph profile.
4. The V4.1 recipe uses model-native **DSpark** (five drafted tokens per round in the current recipe). It does not imply generic MTP/EAGLE support. Test the exact AMD adaptive-verification setting at launch: current upstream recipe variants/forks have shown version drift, so require a successful startup, acceptance counters, correctness and stress run before enabling adaptive verification.
5. The official MI300X recipe is TP4 across four physical cards; the documented TP2 path is not available on MI300X. **Two physical MI300X do not currently have an official supported MI300X V4.1 TP profile.** Keep the two-card deployment status BLOCKED_UNQUALIFIED rather than forcing TP2 or assuming four logical partitions solve the HBM/collective constraints.
6. LMCache/Mooncake/NIXL/P/D should not be added to make the two-card profile look supported. Use these only after a real multi-pool/network topology and a measured cache-transfer bottleneck exist.

### 16.4 Final model priority for two physical MI300X

| Rank | Model | First two-card route to test | Production status before direct test |
|---:|---|---|---|
| 1 | Nanbeige4.3-3B | DP=2, one replica per physical MI300X | CANDIDATE; exact ROCm looped-model smoke and sustained tests required |
| 2 | Inkling 2 Mini | DP=2 if each full replica fits; otherwise separately study model parallelism | DOCUMENTED ROCm CDNA3 path; exact MI300X Mini profile and quality/throughput remain to qualify |
| 3 | DeepSeek V4.1 Flash 1214 | No supported two-card MI300X recipe; official MI300X recipe starts at TP4 | BLOCKED_UNQUALIFIED for two cards |

Do not sum two independent single-stream rates to predict saturated batch throughput. Benchmark both single-stream latency and a fixed aggregate concurrency sweep with the same model revision, precision, context and quality gate.

## 17. Final recommended sequence

The fastest non-duplicative route is:

1. **F0:** Finish the model/hardware/engine/precision capability manifest and fail-closed resolver (offline).
2. **F1:** Bring up one pinned `rocm/vllm` + AITER profile and a single-model smoke test. Use Nanbeige first as a small control model; no cloud spend or two-card launch without explicit owner approval.
3. **F2:** Capture the baseline with vLLM benchmark + `rocprofv3`. Preserve engine-native batching, chunked prefill, prefix cache and paged KV; tune only `max_num_batched_tokens`, concurrency and context.
4. **F3:** Test FP8 KV and model-native graph settings one at a time; retain BF16/native cache fallback.
5. **F4:** Qualify Inkling 2 Mini on the current vLLM ROCm CDNA3 path; test model-specific attention, quantization and DSpark independently.
6. **F5:** Build a separate ATOM OOT/native-engine profile and compare it to vLLM+AITER. Add SGLang only if there is a measured engine-level reason.
7. **F6:** Add Quark only after memory/compute measurements show that offline quantization is worthwhile; add TunableOp only for identified GEMM bottlenecks.
8. **F7:** Consider LMCache only for measured KV pressure. For distributed serving, select a single router/control plane and a compatible KV transport/store, not every project in the table.
9. **F8:** Test CPX/NPS4, CPU/NUMA pinning and other host settings as reversible hardware experiments.
10. **F9+:** Only then consider cross-model routing, P/D disaggregation, custom kernels and persistent/loop-specific optimizations.

No component is “production qualified” because a package installed or a server started. Qualification requires exact model+hardware+runtime identity, correctness/quality, benchmark receipt, sustained behavior and rollback.
