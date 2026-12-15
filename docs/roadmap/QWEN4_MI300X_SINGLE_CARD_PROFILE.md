# Qwen4-35B-A3B — Single-MI300X Model Profile

**Reviewed:** 2026-12-15  
**Target hardware:** exactly one physical AMD Instinct MI300X (gfx942), 192 GB HBM3  
**Selection state:** SELECTED_CANDIDATE / END_TO_END_UNQUALIFIED  
**Primary serving lane:** vLLM + ROCm + AITER  
**Budget:** existing AMD Developer Cloud $100 credit only; no launch or spend without explicit owner approval

## 1. Decision

Use **Qwen4-35B-A3B** as the next model to qualify for the one-card inference campaign. It is the preferred single-model balance candidate for general reasoning, coding/tool use and Russian-language workloads. This is a model-selection decision, **not** a claim that Qwen4 is already validated on MI300X or that its speed/quality is known on this card.

The active target is the exact upstream checkpoint family:

- Reference: `Qwen/Qwen4-35B-A3B` (BF16).
- Throughput candidate: `Qwen/Qwen4-35B-A3B-FP8` (official FP8 checkpoint).

Keep the checkpoint revision, tokenizer revision, model config, generation config and hashes together in every benchmark receipt. Do not silently substitute NVFP4, an unofficial conversion, a different Qwen4 SKU, or a later checkpoint revision.

**Why this model:** the architecture combines sparse MoE routing with Gated DeltaNet (GDN) linear-attention layers, Qwen Sparse Attention (QSA), hyper-connections, an n-gram/PLE embedding table and an in-checkpoint MTP module. The model card reports 35B main parameters with roughly 3–3.8B active, plus the auxiliary PLE and MTP components. Native context is advertised up to 1,048,576 tokens. These architecture properties make it an attractive candidate, but native context is not a promise that a 1M-token session will fit or perform well on one MI300X.

## 2. Compatibility verdict — distinguish kernels from a serving recipe

| Evidence | Current finding | What it proves |
|---|---|---|
| vLLM model registry | Qwen4 model class/checkpoint support is present | Model integration exists in vLLM |
| vLLM AMD QSA implementation | AMD-specific QSA kernels include CDNA3/gfx942 paths; code comments describe QSA decode measurements on MI300X/MI325X | Some important model operations have a gfx942 implementation |
| vLLM ROCm QSA tests | Dedicated AMD/ROCm tests cover QSA preparation, cache handling and native FP8 flavor details | Kernel-level test coverage exists |
| Official vLLM Qwen4 deployment recipe | Verified AMD profiles list MI350X and MI355X, not MI300X | The complete official AMD serving recipe is not yet a qualified MI300X profile |
| Official SGLang Qwen4 cookbook | AMD image and launch profile are explicitly for MI350X/MI355X | Do not copy its hardware flags to MI300X |

**Status:** `KERNEL_PATH_PRESENT / WHOLE_MODEL_UNQUALIFIED`.

The presence of QSA kernels or passing kernel tests is not proof of complete model execution. Full-model load, GDN state path, MoE expert path, QSA attention, hyper-connections, KV cache, graphs, MTP, tool parser and long-running serving must all pass on the exact MI300X/gfx942 image before this model can be marked supported.

The high-concurrency results quoted in secondary notes (for example 2,500–2,660 output tokens/s) must not be used as MI300X estimates. The official Qwen/SGLang example numbers cited by the current materials are measured on NVIDIA H200-class configurations, not one MI300X.

## 3. Model memory and precision policy

Official deployment material reports approximate checkpoint footprints including PLE:

| Checkpoint | Approx. GPU weight memory | PLE / n-gram table | Role |
|---|---:|---:|---|
| BF16 | 72.7 GiB | 41 GiB host RAM | Quality/reference baseline |
| FP8 | 39.7 GiB | 20.5 GiB host RAM | Performance candidate |

These are upstream recipe figures, not a local MI300X measurement. Actual peak HBM must include KV cache, model/runtime workspaces, graph pools, allocator fragmentation, tokenizer/server buffers and any MTP state. Host RAM must include PLE residency, file/page cache, CPU runtime and OS headroom.

**Recommended sequence:**

1. Qualify BF16 first as the reference if the exact server stack loads and serves within the one-card memory envelope.
2. Qualify the official FP8 checkpoint next; compare quality and end-to-end goodput against BF16.
3. Keep the PLE table on the supported host-memory/file-backed path initially. Do not assume it must be resident in HBM to preserve quality, and do not assume all host-memory modes have the same performance.
4. Only consider other weight formats after an exact MI300X kernel path and quality test exist.

Do not infer that the MI350X/MI355X MXFP4 expert recipe is usable on gfx942. Do not start with the NVIDIA-only NVFP4 checkpoint or NVIDIA-specific NVFP4 KV-cache recipe. For ROCm, first use the cache dtype/layout supported by the exact vLLM build and Qwen4 model path; test BF16 as the correctness baseline and an FP8 cache only if the gfx942 backend exposes and validates it.

The official AMD recipe's 39.7/72.7 GiB figures do not include a promise that a 1M context fits. Start with bounded context caps (for example 32K, then 64K, then 128K) and grow only after measuring KV/state memory and latency.

## 4. Inference runtime stack — one engine per run

### P0: primary serving path

- **vLLM + ROCm + AITER** remains the primary campaign lane because the repository already pins this as its one-card AMD baseline and current upstream has Qwen4 model integration plus ROCm QSA code.
- Resolve a Qwen4-capable vLLM release/build from the official model recipe (currently documented with a 0.36.0-or-newer/nightly requirement), then pin an exact source commit, container digest, ROCm/PyTorch versions and AITER commit. Never use a moving `nightly` or `latest` tag in a benchmark receipt.
- Keep one physical MI300X, one server process and one inference engine active per benchmark. Record the actual architecture fingerprint, HBM, host RAM, NUMA and PCIe topology.
- Use the exact Qwen4 model implementation and tokenizer. Enable the Qwen4-specific reasoning/tool-call parser only after an API smoke confirms parser compatibility in the pinned build.
- First establish no-speculation BF16 serving, then FP8; add model-native MTP only as a separate matched ablation.

### P1: SGLang comparison lane

SGLang is a valid separate engine experiment, not an additional layer to run beside vLLM. Its current Qwen4 AMD cookbook targets MI350X/MI355X and uses an AITER-based setup. Do not transplant its MI35x image, graph flags, expert tuning or EAGLE configuration onto gfx942 without explicit support. Run SGLang only after the vLLM baseline is stable and only if a pinned ROCm build can load and serve Qwen4 on the actual MI300X.

### Kernel policy

- AITER is the first AMD kernel candidate.
- Retain ROCm-native Triton paths where the exact Qwen4 operation uses them.
- Use ROCprofiler/rocprofv3 to identify the actual hot operation before trying alternate kernels.
- Do not add FlashInfer merely because it supports ROCm/MI300X generally: the Qwen4 AMD cookbook's MI35x recipe selects AITER for its AMD attention/verification paths. Add FlashInfer only for a named operation and pinned ROCm build after a matched test demonstrates compatibility and benefit.
- Do not import ATOM, TileRT or another serving engine into this baseline. Compare a separate engine only after the P0 reference is measurable.

## 5. Scheduler, cache and serving configuration order

Promote one change at a time against the same workload:

1. Warmup, compilation cache and fixed runtime/container identity.
2. Continuous batching and bounded admission; sweep active decode concurrency instead of equating agent-session count with GPU streams.
3. Prefix/radix cache with exact cache identity; report cache hits separately from uncached prefill.
4. Chunked prefill and prefill/decode fairness; tune chunk size and batched-token budget against mixed short/long prompts.
5. ROCm graph capture only for the exact Qwen4/gfx942 path that passes correctness, startup and soak tests. Keep eager fallback available.
6. AITER kernel selection and only profiler-backed shape-specific tuning.
7. CPU tokenizer/frontend optimisation only if profiling shows it is limiting GPU feeding.

LMCache or any host KV tier is **conditional**, not default. Add it only if measured KV pressure or cache eviction is the bottleneck. Do not add NVMe active-KV, RDMA, Mooncake, MoRI, multi-node routing or multi-GPU partitioning to this one-card campaign.

## 6. Native speculative decoding

Qwen4 has an in-checkpoint MTP module. Treat it as the first speculative candidate, not an assumed speed multiplier.

- Establish a no-speculation baseline first.
- Then test the official model-native MTP path supported by the exact pinned runtime. The current vLLM recipe documents a short MTP draft (three speculative tokens); use that only if the matching MI300X build supports the exact path.
- Record draft acceptance length/rate, verification time, committed output tokens, rejected draft tokens and end-to-end output TPS separately.
- Test MTP at concurrency 1, then at the target concurrency. A configuration that helps one stream may hurt aggregate throughput or tail latency.
- Keep DFlash2/EAGLE and external draft models out of the default profile unless a specific official gfx942-compatible Qwen4 recipe and matched quality/throughput result justify them.

Never count rejected or proposed draft tokens as committed output.

## 7. Reasoning, language quality and tool-use policy

Use the model's own documented generation defaults as the initial baseline; do not force a global temperature of 0.1–0.2 or a repetition penalty of 1.05 based on generic advice. The current SGLang cookbook reports separate recommended settings for thinking and non-thinking modes. Record `reasoning_effort`, sampling fields and tokenizer/template revision in each run, and tune per workload only after an evaluation.

Do not globally block CJK token ranges, force English chain-of-thought, or rewrite hidden reasoning as a proxy for Russian quality. Such filters can break source code, quoted names, multilingual input and legitimate Chinese/Japanese output. Instead, add explicit Russian-output requirements to the user-facing task specification and measure:
- Russian grammar and technical terminology;
- language consistency and unintended script mixing;
- code correctness and patch acceptance;
- structured tool-call schema validity;
- multi-turn consistency and instruction-following.

If CJK leakage appears in an evaluation set, first localise it to task/template/sampling/tokenizer behavior. Consider output filtering only as an explicitly scoped product policy, with regression cases proving that code, names, quotes and requested multilingual text remain intact.

For factual and changing questions, use retrieval with provenance and citations rather than relying on model weights alone. For calculation or executable claims, use deterministic Python/tests. These are external verification capabilities, not reasons to add multiple model calls to every response.

## 8. Intelligence-per-token layer — keep outside the serving core

The goal is quality-adjusted accepted work, not the most elaborate chain of agents. Start with one Qwen4 call and deterministic verification.

| Capability | Initial decision | Reason |
|---|---|---|
| Python/code sandbox and test runner | P0 for code/math tasks | Deterministic execution verifies outputs without asking the model to calculate repeatedly |
| Repository graph/context retrieval via existing Studious Pancake | P0 | Reuse the canonical RepoIntel layer; avoid full-tree prompt dumps |
| RAG (Qdrant/BM25 + multilingual reranker) | Conditional | Enable for knowledge that needs external grounding; measure retrieval recall and answer faithfulness |
| Docling | Conditional | Add when PDF/scanned-document ingestion is an actual workload |
| LLMLingua-2 / observation compaction | Conditional | Only promote if accepted-result cost falls and prefix-cache reuse/quality are preserved |
| DSPy | Offline only | Compile prompts against a fixed Russian/code evaluation set; deploy only a measured winning prompt |
| optillm Best-of-N/MCTS/MoA | Off by default | Extra generations increase latency/token usage; evaluate only for a clearly defined hard-query slice |
| TextGrad | Deferred | Overlaps runtime critique/refine approaches; no default need |
| Letta / mem0 / Zep | Not in the model-serving baseline | Choose a single memory backend only when Task 001 demonstrates a memory requirement; reuse existing durable event/RepoIntel stores first |
| Lean 4 / Z3 / TLA+ | Workload-specific | Add only where formal properties or counterexamples are useful; not a universal inference dependency |

Do not stack Best-of-N, MCTS, MoA, TextGrad and multiple memory tools on every request. Route routine work directly; use tools, retrieval and independent evaluators when the task benefits from them.

## 9. Benchmark and qualification contract

Every Qwen4 result must identify the exact checkpoint and tokenizer hashes, engine commit, container digest, ROCm/PyTorch/AITER versions, physical GPU count/SKU, host RAM, precision, KV format, PLE placement, graph mode, MTP setting, prompt/cache state, active decode streams, and all sampling/reasoning settings.

Use matched workloads including:

- coding-agent replay against pinned repository tasks, with tests and patch acceptance;
- Russian technical writing and grammar/terminology evaluation;
- factual retrieval questions with source citations and held-out facts;
- structured tool-call correctness and malformed-call handling;
- multilingual/script-mixing regression cases;
- multimodal image/video tasks only when the exact multimodal route is enabled and separately measured.

Sweep concurrency 1, 2, 4, 8, 16, 32 and 64 where memory permits. Include short prompts and 8K/32K/64K/128K input regimes, with multiple output lengths. Report warm and cold start separately, at least three measured repetitions, median/range, p50/p95/p99 latency, TTFT, TPOT/ITL, committed output TPS, code-output TPS, prefill TPS, cache hits, rejected draft tokens, errors and sustained soak.

**Quality gate:** compare FP8 and every optimisation to the BF16 reference with task-class-specific scores. Promotion requires the repository's existing quality floor (at least 99% relative to the pinned reference, plus per-category hard floors), no hidden regression in code correctness/tool calls/Russian output, and a reproducible net improvement in committed-output goodput or cost per accepted task.

A model load is not a serving result. A short benchmark burst is not a sustained result. An H200/MI350X/MI355X number is not an MI300X result. No estimate should be inserted where a measurement is required.

## 10. Run phases and release gates

- **Q0 — static feasibility:** inspect exact checkpoint config/shards, dependencies, memory requirements and all upstream changes; confirm host RAM and disk budget. No model download or cloud launch.
- **Q1 — platform/runtime smoke:** use the pinned Qwen4-capable image/build; prove GPU visibility, model registry, tokenizer load, required kernels and a small no-speculation request.
- **Q2 — BF16 reference serving:** measure bounded context, memory, correctness and sustained stability. If BF16 does not serve safely, stop and diagnose before trying quantized alternatives.
- **Q3 — official FP8 candidate:** repeat the same workload and quality evaluation; measure actual HBM/host RAM/PCIe use.
- **Q4 — P0 scheduler/cache tuning:** matched ablations for batching, prefix cache, chunked prefill, graphs and AITER.
- **Q5 — native MTP:** compare on/off and draft settings; keep only measured improvements.
- **Q6 — separate SGLang comparison:** optional, after Qwen4 is stable on the primary lane.
- **Q7 — intelligence layer:** introduce sandbox, retrieval and offline prompt optimisation only where task traces show value.

Any failure in model load, QSA/GDN, expert execution, tokenizer, cache correctness, graphs, MTP, memory headroom or quality blocks promotion. Do not repeatedly relaunch expensive experiments to see whether an unqualified profile happens to work.

## 11. Cloud, hardware and scope constraints

- Exactly one physical MI300X (gfx942). Use the existing campaign's single-card scope.
- SPX/NPS1 is the initial hardware configuration; do not use NPS4 as four independent 48-GB GPUs. Partitioning is not the path for one single-model throughput run unless a measured profile proves otherwise.
- Do not rent MI350X/MI355X, add a second GPU, or widen the active campaign.
- No instance creation/power-on, model download with paid storage/egress, or cloud spend without explicit owner approval of SKU, rate, credit, maximum spend, duration and teardown.
- Preserve DeepSeek-V4.1-Flash-1017 as a separate historical/blocked target; its TP4/476-GiB facts must not be carried over to Qwen4 and Qwen4 results must not be labelled as DeepSeek evidence.

## 12. Sources reviewed

- Qwen4 official model: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen4 official FP8 checkpoint: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Qwen4 official technical announcement: https://qwen.ai/blog?id=qwen4
- vLLM Qwen4 deployment recipe: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- vLLM Qwen4 AMD QSA implementation: https://github.com/vllm-project/vllm/blob/main/vllm/models/qwen4_exp/amd/ops/qsa.py
- vLLM AMD QSA correctness tests: https://github.com/vllm-project/vllm/blob/main/tests/models/qwen4_exp/test_qsa_prepare_amd.py
- SGLang Qwen4 cookbook: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- AMD ROCm FlashInfer compatibility (general platform compatibility only): https://rocm.docs.amd.com/projects/install-on-linux/en/latest/reference/compatibility.html

Upstream support and version requirements change quickly. Re-check source commits, image digests, model revision, license and exact gfx942 compatibility before implementation. This document records research and qualification criteria; it does not claim that runtime installation, model loading, GPU tests, benchmarking, cloud launch or spending has occurred.
