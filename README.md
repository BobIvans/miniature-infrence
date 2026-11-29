# AMD Inference Factory

A portable, evidence-driven software factory for serving large models on AMD accelerators and coordinating many coding agents against a shared repository.

The intended first model target is **DeepSeek-V4.1-Flash 1017**. The first accelerator path is AMD Instinct, beginning with the MI300X access currently documented for AMD Developer Cloud and treating MI355X as a separate higher-performance target.

This repository is initially a **strategy and execution shell**, not a claim that the full runtime has already been implemented.

## North-star

Build the highest-throughput, lowest-cost, quality-preserving inference and agent workspace that can be reproduced on rented AMD hardware. Optimize for **verified useful work**, not a vanity token counter.

The research ceiling is deliberately ambitious: investigate whether a single physical accelerator can approach 500M, 1.2B or even 2B **committed output tokens per hour**. None of those figures is a current single-card production claim. Every milestone must be measured on the exact model, card, engine, workload, precision and memory configuration.

## Read this first

1. [Strategy pack](docs/strategy/INFERENCE_FACTORY_STRATEGY_PACK.md) — optimization layers, architecture options and sequencing.
2. [DeepSeek V4.1-Flash-1017 MI355X optimization plan](docs/strategy/DEEPSEEK_V4_1_FLASH_1017_MI355X_OPTIMIZATION_PLAN.md) — exact 1017/gfx950 recipe, TP1 feasibility, kernel/decode, memory, scheduler and quality workstreams.
3. [Read-only research assignments](docs/roadmap/DEEPSEEK_1017_MI355X_RESEARCH_ASSIGNMENTS.json) — four focused model/runtime, kernel/decode, memory and scheduler/quality research tracks.
4. [Benchmark contract](docs/benchmarking/BENCHMARK_CONTRACT.md) — definitions for output TPS, total TPS, active decode streams, quality and cost.
5. [Agent workspace protocol](docs/architecture/AGENT_WORKSPACE_PROTOCOL.md) — task graph, roles, coordination, ownership and independent review.
6. [AMD cloud experiment plan](docs/operations/AMD_CLOUD_EXPERIMENT_PLAN.md) — how to spend the $100 credit without confusing MI300X with MI355X.
7. [Machine-readable work-package backlog](docs/roadmap/WORK_PACKAGE_BACKLOG.json) — sequenced tasks, role owners, dependencies and acceptance gates.

## Non-negotiable measurement rule

- **Output throughput** = committed model-generated output tokens per second. It excludes prompt/input tokens.
- **Total-token throughput** = input tokens + output tokens per second. Cached/reused input must be reported separately.
- **Code output throughput** = committed code tokens, reported separately from reasoning and other generated text.
- A per-GPU-normalized result from a multi-GPU TP/EP/DP deployment is not proof that one physical GPU can run the same model or achieve that result.
- Synthetic speculative acceptance, cached prompt replay, or prefill tokens must never be reported as newly generated output.
- FP8 (0909) benchmark results are comparison-only and must never be substituted for exact FP8 (1017) results.

For scale, 1.2B committed output tokens/hour requires 333,333 output tokens/second continuously. See the benchmark contract before comparing this number with any vendor leaderboard.

## Important hardware reality

The AMD Developer Cloud page currently describes complimentary $100 credits for MI300X instances, with a 1-GPU configuration (192 GB GPU memory, 240 GB system memory) and an 8-GPU configuration. Credit terms state a 30-day expiry unless the confirmation email says otherwise; the cloud page also states charges continue while an instance is powered off until it is destroyed.

The current vLLM recipe records a 476 GiB checkpoint plus 183 GiB of Engram tables (and a DSpark draft head). Its MI355X reference path uses TP2 with Engram offloaded to pinned host memory. One MI355X has 288 GB HBM, so a TP1 design requires additional model-weight offload or another exact-model memory strategy; it is a research task, not a validated AMD deployment or a throughput claim. The TP2 reference remains mandatory until TP1 is independently demonstrated.

## Status

- [x] Repository bootstrap.
- [x] Initial strategy-pack and agent execution contract.
- [ ] Reproduce a pinned baseline on the exact AMD cloud SKU.
- [ ] Validate an end-to-end single-card model path, or record the blocker precisely.
- [ ] Add automated benchmark runners and machine-readable result receipts.
- [ ] Implement optimization candidates behind feature flags and controlled ablations.
- [ ] Qualify a multi-agent coding workload with correctness and cost gates.

## Source starting points

- [DeepSeek-V4.1-Flash-1017 model card](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- [vLLM model recipe](https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4.1-Flash)
- [vLLM MI355X/gfx950 optimization tracker](https://github.com/vllm-project/vllm/issues/66587)
- [SGLang MI355X/gfx950 optimization tracker](https://github.com/sgl-project/sglang/issues/49327)
- [vLLM repository](https://github.com/vllm-project/vllm)
- [ROCm AITER](https://github.com/ROCm/aiter)
- [ROCm MoRI](https://github.com/ROCm/mori)
- [SGLang](https://github.com/sgl-project/sglang)
- [ATOM](https://github.com/ROCm/ATOM)
- [Mooncake](https://github.com/kvcache-ai/Mooncake)
- [LMCache](https://github.com/LMCache/LMCache)
- [AMD Developer Cloud](https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html)

Every external component must be re-checked for current ROCm/gfx support, exact commit, license, model compatibility, and reproducible benchmark evidence before integration.
