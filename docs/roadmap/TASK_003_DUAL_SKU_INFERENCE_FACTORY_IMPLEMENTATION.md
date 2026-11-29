> **ARCHIVED / SUPERSEDED (2026-11-29).** This was the old dual-SKU runtime assignment. It is not the first implementation task and must not be dispatched under the $100 credit campaign. Use [Task 001 — Agent Shell](TASK_001_AGENT_SHELL_AND_MI300X_FACTORY_LEAD.md) first, then [Task 002 — Single-MI300X Inference Factory](TASK_002_MI300X_SINGLE_GPU_CREDIT_INFERENCE_FACTORY.md). Keep this document only as a future MI355X/dual-SKU reference.

# TASK 003 — Implement the dual-SKU DeepSeek 1017 inference factory baseline

**Owner:** Principal AMD Inference Runtime Engineer  
**Status:** implementation assignment; start only after documentation PRs are integrated or the maintainer explicitly authorizes a branch from the current stack.  
**Target model:** `deepseek-ai/DeepSeek-V4.1-Flash-1017` (FP8 1017).  
**Hardware targets:** MI300X/gfx942 and MI355X/gfx950.  
**Primary engine:** vLLM + ROCm + AITER.

## Mission

Turn the documented strategy into a reproducible, portable inference runtime that shares one codebase across MI300X and MI355X while selecting architecture-specific launch profiles, kernels, graph modes, offload and parallelism deterministically.

This task is not to claim that one physical GPU can already serve the complete model. The current recipe-defined multi-GPU launch profiles are MI300X TP4 and MI355X TP2. The recipe's measured hardware badges were collected on FP8 (0909); direct exact-1017 hardware requalification is required. Single-card TP1 remains research-only.

Optimize for:
1. correct 1017 inference on each supported hardware profile;
2. maximum sustained committed output TPS and code-output TPS;
3. quality-adjusted reasoning/code goodput;
4. verified tasks per GPU-hour and per dollar;
5. predictable agent concurrency without saturating decode, HBM, host RAM or the evaluator.

## Repository prerequisites and branch strategy

Inspect and preserve the existing architecture from PR #1 (foundation), PR #2 (MVP assembly), PR #3 (advanced swarm controls) and PR #4 (1017 optimization plan).

All four current PRs are documentation/specification changes. They are **not** executable coding-agent tasks and have not implemented a runtime.

Recommended integration:
1. Merge PR #1 into main first.
2. Retarget/rebase PR #2, #3 and #4 onto main; verify no duplicated or conflicting content.
3. Integrate PR #2 and the dual-SKU PR #4 before runtime implementation. PR #3 may be merged in the same documentation phase, but its advanced self-improvement mechanisms are not a prerequisite for the first inference baseline.
4. Create the Task 003 implementation branch from the resulting main SHA. Do not write runtime code into a docs-only branch.
5. No merge is performed by this assignment; maintainer approval remains required.

## Hardware profiles (non-negotiable)

### MI300X / gfx942

- Recipe-defined model-serving profile: TP4 across four physical MI300X GPUs; exact FP8 (1017) must still be directly requalified because the recipe's measured badges were recorded on 0909.
- 192 GB HBM per GPU; 240 GB host RAM on the small AMD Developer Cloud SKU.
- Engram CPU offload to pinned host memory.
- gfx942 has no FP4 MFMA; MXFP4 experts use the Triton path.
- Disable breakable/piecewise CUDA graphs: `VLLM_USE_BREAKABLE_CUDAGRAPH=0`.
- Capture full decode graphs only: `cudagraph_mode=FULL_DECODE_ONLY`; prefill eager.
- Current recipe says TP2 fails to reserve usable KV cache. TP2 and TP1 must be rejected by the normal profile resolver unless a future versioned capability manifest independently qualifies them.
- No MI355X-only AITER/mono/graph flags may leak into this profile.

### MI355X / gfx950

- Recipe-defined model-serving profile: TP2 across two physical MI355X GPUs; exact FP8 (1017) must still be directly requalified because the recipe's measured badges were recorded on 0909.
- 288 GB/GiB class HBM; determine actual bytes from runtime hardware probe.
- Engram CPU offload to pinned host memory at TP2; TP4 can keep Engram resident.
- Use the exact supported sparse MLA/indexer KV/global KV/MoE configuration from the pinned vLLM recipe.
- gfx950-specific AITER paths and breakable graph mode are candidates in the reference recipe.
- Mono decode is a specialized small-row route (up to 48 rows in the current recipe); larger batches must fall back to standard decode.
- TP1 is experimental and unavailable to the default production resolver.

The model and profile manifests must pin the exact 1017 checkpoint revision, each shard hash, tokenizer/config/processor, vLLM, ROCm, AITER and container digest. FP8 (0909) is a control only; never silently substitute it for 1017.

## Workstream decomposition

Use four implementation owners only after contracts and file scopes are frozen. Each receives an isolated worktree and a ChangeIntent. Avoid shared-file edits; the integrator owns common interfaces.

### T3-A — Hardware fingerprint and capability resolver

Implement:
- actual GPU count/SKU/architecture detection from ROCm/HIP tooling;
- actual HBM byte count and CPU/NUMA/host DRAM/PCIe/NVMe fingerprint;
- runtime/driver/compiler/container version capture;
- typed `HardwareFingerprint` and `HardwareCapabilityProfile`;
- profile selection for MI300X gfx942 and MI355X gfx950;
- fail-closed rejection of TP, graph, dtype, kernel and offload combinations not supported by the exact profile.

Tests must run without a GPU using fixture fingerprints and, when hardware is available, on both architectures.

### T3-B — Model manifest and vLLM serving profiles

Implement:
- exact model manifest for `deepseek-ai/DeepSeek-V4.1-Flash-1017`;
- immutable checkpoint/tokenizer/config/processor revisions and shard hashes;
- MI300X TP4 and MI355X TP2 launch manifests;
- separate text-only and multimodal profiles;
- explicit DSpark-native configuration; no assumed legacy MTP/EAGLE/DFlash support;
- AMD adaptive verification disabled unless the exact build passes startup, correctness and stress qualification;
- exact command rendering and health/smoke tests.

A successful process start must not be recorded as task-quality or throughput qualification.

### T3-C — Upstream reuse/backport and optimization registry

Use existing GitHub repositories rather than reimplementing already available serving and kernel infrastructure:

1. vLLM: primary engine/model implementation/scheduler/serving API.
2. ROCm AITER: AMD attention, MoE and GEMM primitives where supported.
3. Triton/Gluon/CK: per-architecture kernel alternatives, including gfx942 MXFP4 expert fallback.
4. vLLM MI355X tracker #66587 and SGLang tracker #49327: candidates/dependency leads, not automatic production patches.
5. sgl-amd-mono: optional MI355X decode experiment, not a generic shared implementation.
6. MoRI/Mooncake/LMCache: deferred to a measured multi-GPU/cache requirement.
7. ATOM/SGLang/TileRT: separate comparison servers only after exact 1017 + hardware compatibility is proven.

For each upstream function or patch:
- pin repository, commit, PR and license;
- record exact file/symbol and dependency closure;
- record source attribution;
- preserve original hardware, model, TP, context, concurrency and workload;
- backport only the smallest useful change;
- run numerical, race, negative and end-to-end tests;
- expose it behind a versioned feature flag with rollback.

Do not copy an entire serving engine, build a second scheduler, or import all tracker PRs at once. Prefer upstream dependency use or narrow backports over unattributed code copying.

### T3-D — Benchmark runner, experiment receipts and scheduler interface

Implement:
- one shared benchmark client for both SKU profiles;
- single-stream, concurrency, long-context, tool-calling and sustained-soak workload manifests;
- matched 0909 control and exact 1017 target tests;
- receipt schema with hardware scope and physical GPU count;
- counters: committed output, code output, reasoning output, total tokens, cached input, uncached prefill, draft/accepted/rejected DSpark tokens;
- TTFT, TPOT/ITL, p50/p90/p99, queue delay, active decode streams, admitted sessions, HBM and host-memory pressure, cache reuse, compile stalls and cost;
- deterministic scheduler boundary: agent task scheduling is separate from GPU inference-request admission.

Never report cached input, prompt prefill or rejected speculative drafts as generated output.

## Build and integration rules

- Use the smallest implementation surface consistent with repository conventions; Python is the initial control/launcher/benchmark language because vLLM is Python-native. Use Rust frontend only through the supported runtime and only retain it if measured long-prompt/tokenizer latency improves.
- Keep one OpenAI-compatible inference facade; engine adapters remain replaceable.
- Keep model serving, worker processes, agent DAG/ledger, memory metadata and financial execution as separate authorities.
- Use feature flags and versioned DeploymentProfiles.
- Make a "safe default" the profile resolver's default; do not silently choose experimental TP1.
- No CXL/RDMA/NVMe active-KV stack in the first baseline. Use pinned host DRAM for the supported Engram offload and measure transfer cost.
- Do not add a new orchestrator, second task ledger, second code graph or second financial-data store.

## $100 AMD Developer Cloud plan

The complimentary AMD Developer Cloud credit is limited to MI300X and expires 30 days after deposit unless the confirmation email states otherwise.

Stage 1 (single MI300X): hardware probe, gfx942 capability resolver, container build, kernel smoke tests, benchmark client, frontend and a smaller compatible model. Explicitly label this as a platform smoke test; the full 1017 TP4 reference cannot be qualified on one GPU.

Stage 2 (only if the displayed remaining credit and rate permit): use an 8× MI300X node briefly and launch the TP4 1017 profile on four GPUs. One hour on an eight-GPU instance consumes eight GPU-hours under AMD's published guidance. Destroy the instance when not actively testing; power-off alone does not stop billing.

Never launch paid compute without explicit owner approval, known SKU/rate, budget ceiling and teardown check.

## Definition of Done

- One codebase detects and supports the correct profile for gfx942 and gfx950.
- Offline profile/schema/command-generation tests pass for both architectures.
- MI300X TP4 and MI355X TP2 recipe-derived launch manifests are correct and fail closed on unsupported TP sizes; direct exact-1017 benchmark qualification is clearly marked pending.
- Exact 1017 identity is pinned and 0909 remains a separate control.
- No unsupported single-GPU claim is made.
- Upstream optimizations have provenance, licenses, exact dependencies, feature flags, tests and rollback.
- Benchmark receipts separate committed output from all input/cache/speculation counters.
- No cloud infrastructure is launched or paid for by the agent.
- All GPU-dependent tests not run are clearly marked NOT RUN.
