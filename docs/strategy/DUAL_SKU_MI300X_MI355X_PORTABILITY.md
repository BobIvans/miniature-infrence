> **ARCHIVED / NOT ACTIVE (2026-11-29).** Historical future-portability specification only. MI355X/gfx950 and multi-GPU implementation are parked. Active work is one MI300X/gfx942; preserve this file for later reactivation, but do not execute its workstreams now. See [archive index](../archive/MI355X_DUAL_SKU_AND_MULTI_GPU_ROADMAP_ARCHIVE.md).

# Dual-SKU portability: DeepSeek V4.1-Flash-1017 on MI300X and MI355X

**Review date:** 2026-11-29  
**Status:** source-backed hardware/profile contract; not a claim that both complete 1017 profiles have been rerun on FP8 (1017).

## 1. Objective

Maintain one inference-factory codebase for both:

- AMD Instinct MI300X, `gfx942`, 192 GB HBM.
- AMD Instinct MI355X, `gfx950`, 288 GB HBM / recipe-reported 288 GiB class; use actual runtime-reported bytes for capacity planning.

Target checkpoint: `deepseek-ai/DeepSeek-V4.1-Flash-1017` (FP8 1017).

The code, public inference API, benchmark receipt schema, profile schema, task/run telemetry and orchestration interfaces must be shared. Hardware-specific kernel choices, memory budget, graph policy, engine flags, TP topology and supported optimization capabilities must be selected by a deterministic hardware capability resolver.

**One codebase does not mean one launch command.** Never use a gfx950-only kernel flag on gfx942 merely because both devices run ROCm, and never force gfx942 graph workarounds on gfx950 unless the exact capability profile requires them.

## 2. Official reference-profile matrix

| Item | MI300X | MI355X |
|---|---|---|
| Architecture | gfx942 (CDNA 3) | gfx950 (CDNA 4) |
| Per-GPU HBM | 192 GB | 288 GB class |
| vLLM reference TP | TP4 | TP2 |
| Physical GPU count in reference server | 4 | 2 |
| Engram | CPU offload to pinned host RAM | CPU offload at TP2; TP4 can keep tables resident |
| MXFP4 expert execution | No FP4 MFMA; recipe uses Triton path | gfx950-specific accelerated paths; AITER/CK/Triton selection must be tested |
| Graph policy | Breakable/piecewise graph capture disabled; full decode graph only; prefill eager | Breakable graph supported by the relevant gfx950 recipe; exact SWA-tail/DSpark capture still needs qualification |
| Mono decode | Not selected by the current MI300X recipe; do not assume support | Recipe supports mono path up to 48 decode rows, larger batches fall back to regular path |
| Current single-GPU 1017 status | No supported profile in the current recipe | TP1 remains experimental/unverified |

The current vLLM recipe defines the serving profiles but states that its verified hardware badges and measured results were taken on FP8 (0909), not rerun on FP8 (1017). Treat TP4/TP2 as recipe-defined launch profiles pending direct 1017 requalification. The current vLLM recipe explicitly says MI300X TP2 cannot reserve a usable KV pool: a measured run reported -13.51 GiB available KV memory even after reducing the sparse-indexer buffer. TP4 is the documented MI300X default, leaving roughly 81 GiB resident weights per rank with Engram offload. For MI355X, TP2 is the default; TP4 is an available alternative. The two profiles are not interchangeable.

### MI300X / gfx942 profile

- Recipe-defined layout: TP4 across four physical MI300X GPUs; direct exact-1017 hardware requalification is pending.
- Pin `--engram-config '{"cpu_offload":true}'`.
- MXFP4 routed experts use the Triton path because gfx942 has no FP4 MFMA support.
- Set `VLLM_USE_BREAKABLE_CUDAGRAPH=0`.
- Use `--compilation-config '{"cudagraph_mode":"FULL_DECODE_ONLY"}'`; prefill runs eagerly.
- Verify the vLLM build includes the gfx942-compatible CPU offload fix in vLLM PR #57491; set the offload explicitly rather than relying on environment defaults.
- Do not pass MI355X-only attention/mono flags without an explicit gfx942 capability declaration.
- TP2 is unsupported by the current recipe for this checkpoint; TP1 is not an established profile.

### MI355X / gfx950 profile

- Recipe-defined layout: TP2 across two physical MI355X GPUs, with Engram CPU offload to pinned host DRAM; direct exact-1017 hardware requalification is pending.
- TP4 is an alternative profile; the current recipe can keep Engram resident there.
- Use the exact 1017 serving command and pin the attention backend, indexer KV dtype, global KV dtype, MoE backend and graph settings.
- Verify gfx950 CPU offload support, including the is_cuda_alike fix in vLLM PR #57491.
- Mono decode is a specialized small-row path (up to 48 rows in the current recipe); larger decode batches must use the regular path.
- TP1 is an experiment requiring more than Engram offload if the non-Engram resident footprint exceeds physical HBM; selective expert weight offload is a research path, not a supported default.

## 3. Checkpoint and benchmark identity

The current vLLM recipe defaults to FP8 (1017), a 2026-10-17 weight update. It shares architecture/config/tokenizer/prompt encoding and footprint with FP8 (0909), but only the weights change.

The recipe also states that its verified hardware badges and measured hardware numbers were collected on 0909 and have not been separately rerun on 1017. Consequently:

- 0909 is allowed as a historical control.
- No 0909 throughput or quality result may be relabelled as 1017.
- Every 1017 hardware profile needs direct model-load, correctness, quality and sustained-serving qualification on both architectures.
- Every upstream kernel/optimization gain must be reproduced with its exact TP, hardware, context, concurrency and workload before being accepted for 1017.

InferenceX public pages report tokens/sec per GPU on AgentX workloads and prices per million **total** tokens. The MI355X data includes several engines and multi-GPU/disaggregated configurations; MI300X recipe reference is TP4. These are comparison frontiers, not output-only single-card measurements. The published peak must not be used as a single physical GPU's output TPS.

## 4. Shared software architecture

Implement one shared runtime with versioned profile resolution:

1. **Hardware probe:** detect ROCm/HIP, `gfx942`/`gfx950`, visible GPU count, actual HBM bytes, CPU, NUMA, host DRAM, PCIe and driver/runtime versions.
2. **Model manifest:** exact model repo/revision, checkpoint shard hashes, config, tokenizer and processor hashes; distinguish 1017 from 0909.
3. **Capability registry:** supported dtype/MFMA, kernel families, attention backend, graph modes, offload methods, TP constraints and known defects.
4. **Profile resolver:** choose a validated profile from model + hardware + GPU count + workload mode. Reject unsupported combinations; do not silently downgrade.
5. **Engine adapter:** vLLM first. SGLang and ATOM remain separate comparison engines behind the same external OpenAI-compatible interface only when exact 1017 support is proven.
6. **Benchmark/telemetry adapter:** one receipt schema across both GPUs, with hardware scope and physical GPU count mandatory.
7. **Feature gates:** each optimization has a profile-specific capability/status, pin, dependencies, tests, rollback and measured benefit.

Recommended runtime types:

- `HardwareFingerprint`
- `HardwareCapabilityProfile`
- `ModelArtifactManifest`
- `DeploymentProfile`
- `OptimizationFeature`
- `LaunchPlan`
- `BenchmarkReceipt`

The resolver must not use a model name or user-provided string as a substitute for querying the actual device.

## 5. Existing upstream repositories to reuse

Prefer consuming upstream projects as pinned dependencies and backporting narrowly scoped upstream commits over copying entire frameworks.

| Upstream | Reuse strategy | Hardware scope / caution |
|---|---|---|
| [vLLM](https://github.com/vllm-project/vllm) | Primary serving/runtime, scheduler, model implementation, launch recipes, graph and KV integration | Maintain separate gfx942/gfx950 profiles; exact 1017 validation required |
| [ROCm AITER](https://github.com/ROCm/aiter) | AMD kernel/operator library; use supported attention, MoE and GEMM implementations | Select per-architecture backend; not every kernel works on both |
| [Triton](https://github.com/triton-lang/triton) and ROCm Triton/Gluon paths | gfx942 MXFP4 expert fallback and selected gfx950 kernels | Preserve upstream kernel source, exact compile flags and numerical tests |
| [Composable Kernel](https://github.com/ROCm/composable_kernel) | Candidate optimized operators where exact shape/backend wins | Benchmark against AITER/Triton; avoid duplicate kernel authorities |
| [SGLang](https://github.com/sgl-project/sglang) | Separate comparison engine and possible model-specific kernels | MI355X tracker is gfx950-centric; current V4.1 recipe path is preview-only, not an automatic production replacement |
| [sgl-amd-mono](https://github.com/sgl-project/sgl-amd-mono) | Candidate mono/wide-batch decode plugin | Treat MI355X TP4 results as MI355X/multi-GPU evidence only |
| [ROCm MoRI](https://github.com/ROCm/mori) | RDMA/UMBP/collective and KV movement for multi-GPU/multi-node paths | Not needed for a one-GPU baseline; remote DRAM is not HBM |
| [Mooncake](https://github.com/kvcache-ai/Mooncake) / [LMCache](https://github.com/LMCache/LMCache) | Separate external KV/cache backend experiments | Defer until traces prove prefix/KV movement is a bottleneck |
| [AMD ATOM](https://github.com/ROCm/ATOM) | Candidate alternative serving lane | Require exact 1017, gfx942 and gfx950 support evidence before selection |
| TileRT | Research candidate | Keep isolated until compatibility, license and task-matched gains are independently verified |

### Upstream patch intake policy

For every copied or backported function/patch, record:

- upstream repository, exact commit and PR;
- exact source files/symbols and minimal dependency closure;
- license and attribution;
- model version, GPU architecture, TP, context, batch and workload measured;
- feature flags and startup constraints;
- positive, negative, numerical, race and performance tests;
- rollback commit/profile.

Do not copy an entire serving engine, fork a second task orchestrator, or vendor a kernel solely because an upstream tracker reports a percentage improvement. Preserve source provenance and keep each candidate behind a feature flag until the exact local profile passes.

## 6. Memory strategy under the $100 AMD credit

AMD Developer Cloud's complimentary credit applies to MI300X, not MI355X, and expires 30 days after deposit unless the confirmation email says otherwise. It offers 1× MI300X (192 GB HBM, 240 GB system RAM) and 8× MI300X configurations. A powered-off VM remains billable until destroyed; confirm actual SKU, hourly rate and credit consumption in the account before launching.

Recommended staged use:

1. Use 1× MI300X first for ROCm/gfx942 hardware probing, container build, profile resolver, kernel smoke tests, benchmark client and smaller-model endpoint tests. This is not a full 1017 benchmark.
2. If a full 1017 run is required and the remaining credit/rate supports it, use an 8× node briefly and launch the documented TP4 server on four GPUs; record actual billing. One hour on eight visible GPUs consumes eight GPU-hours under the published AMD guidance.
3. Keep the instance running only during measured work; destroy it when finished.
4. Do not spend the credit on CXL, remote GPU memory, RDMA KV infrastructure or multi-tier cache experiments before the baseline identifies an actual memory bottleneck.

Pinned host DRAM for Engram is a baseline requirement of these profiles, not an optional advanced cache. Selective expert-weight offload for TP1 is experimental. CXL, MoRI UMBP, Mooncake, LMCache and NVMe KV tiers are later-stage options and may reduce throughput through transfer costs.

## 7. Single-card research policy

No current official AMD recipe establishes a complete one-physical-GPU serving profile for the full DeepSeek V4.1-Flash-1017 checkpoint on either MI300X or MI355X. MI300X TP1 is unsupported by the current recipe; MI355X TP1 is experimental/unverified. Any future one-card result must be directly measured on the exact 1017 weights.

- MI300X TP1: not supported by the current recipe; any experiment requires an explicit full weight/Engram offload budget, enough host memory/bandwidth, correct kernels and independent sustained serving qualification.
- MI355X TP1: experimental; Engram offload alone does not establish that the remaining model, graph, workspaces and KV fit.
- A successful process start or model load is not serving qualification.
- No single-card output-TPS claim without a sustained run on exactly one physical GPU using exact 1017 weights and committed output counters.

## 8. Acceptance

A portable factory is accepted when the same repository commit:

- detects MI300X/gfx942 and MI355X/gfx950 correctly;
- resolves the correct distinct launch profile;
- rejects unsupported TP, dtype, graph and kernel combinations;
- generates reproducible vLLM launch plans for MI300X TP4 and MI355X TP2;
- runs offline schema/resolver tests without a GPU;
- runs hardware smoke/negative tests on each architecture when access is available;
- records exact model identity, physical GPU count and benchmark provenance;
- never conflates 0909 with 1017, single GPU with multi-GPU, or total tokens with output tokens.

No runtime, throughput or one-card claim is implied by this design document.
