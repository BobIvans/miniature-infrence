# AMD Inference Factory

A portable, evidence-driven software factory for serving large models on AMD accelerators and coordinating many coding agents against a shared repository.

The intended first model target is **DeepSeek-V4.1-Flash 1017**. The first accelerator path is AMD Instinct, beginning with the MI300X access currently documented for AMD Developer Cloud and treating MI355X as a separate higher-performance target.

This repository is initially a **strategy and execution shell**, not a claim that the full runtime has already been implemented.

## North-star

Build the highest-throughput, lowest-cost, quality-preserving inference and agent workspace that can be reproduced on rented AMD hardware. Optimize for **verified useful work**, not a vanity token counter.

The research ceiling is deliberately ambitious: investigate whether a single physical accelerator can approach 500M, 1.2B or even 2B **committed output tokens per hour**. None of those figures is a current single-card production claim. Every milestone must be measured on the exact model, card, engine, workload, precision and memory configuration.

## Read this first

1. [Strategy pack](docs/strategy/INFERENCE_FACTORY_STRATEGY_PACK.md) — optimization layers, architecture options and sequencing.
2. [Benchmark contract](docs/benchmarking/BENCHMARK_CONTRACT.md) — definitions for output TPS, total TPS, active decode streams, quality and cost.
3. [Agent workspace protocol](docs/architecture/AGENT_WORKSPACE_PROTOCOL.md) — task graph, roles, coordination, ownership and independent review.
4. [AMD cloud experiment plan](docs/operations/AMD_CLOUD_EXPERIMENT_PLAN.md) — how to spend the $100 credit without confusing MI300X with MI355X.
5. [Machine-readable work-package backlog](docs/roadmap/WORK_PACKAGE_BACKLOG.json) — sequenced tasks, role owners, dependencies and acceptance gates.
6. [Repository brick matrix](docs/integrations/REPOSITORY_BRICK_MATRIX.md) — selected upstream projects, exact review pins, licences and deferred alternatives.
7. [MVP shell design](docs/architecture/MVP_SHELL_DESIGN.md) — the three-plane design: inference, agent control and repository knowledge.
8. [Studious Pancake gap map](docs/integrations/STUDIOUS_PANCAKE_GAP_MAP.md) — what already exists and what the factory must add without duplicating owners.
9. [Agent roles and workflow](docs/agents/ROLE_ASSIGNMENT_PLAYBOOK.md) — accountable roles, task contract, planning and independent evaluation.
10. [300M token budget playbook](docs/operations/300M_TOKEN_BUDGET_PLAYBOOK.md) — aggregate-token efficiency and evaluation reserve.
11. [MVP build playbook](docs/operations/MVP_BUILD_PLAYBOOK.md) and [machine-readable MVP workstreams](docs/roadmap/MVP_WORKSTREAMS.json) — implementation sequence and acceptance gates.
12. [Advanced swarm architecture index](docs/architecture/ADVANCED_SWARM_INDEX.md) — recursive goals, ChangeIntent, reusable primitives, cache-aware agent execution, self-improvement and security contracts.

## Non-negotiable measurement rule

- **Output throughput** = committed model-generated output tokens per second. It excludes prompt/input tokens.
- **Total-token throughput** = input tokens + output tokens per second. Cached/reused input must be reported separately.
- **Code output throughput** = committed code tokens, reported separately from reasoning and other generated text.
- A per-GPU-normalized result from a multi-GPU TP/EP/DP deployment is not proof that one physical GPU can run the same model or achieve that result.
- Synthetic speculative acceptance, cached prompt replay, or prefill tokens must never be reported as newly generated output.

For scale, 1.2B committed output tokens/hour requires 333,333 output tokens/second continuously. See the benchmark contract before comparing this number with any vendor leaderboard.

## Important hardware reality

The AMD Developer Cloud page currently describes complimentary $100 credits for MI300X instances, with a 1-GPU configuration (192 GB GPU memory, 240 GB system memory) and an 8-GPU configuration. Credit terms state a 30-day expiry unless the confirmation email says otherwise; the cloud page also states charges continue while an instance is powered off until it is destroyed.

The current vLLM recipe records a 476 GiB checkpoint plus 183 GiB of Engram tables (and a DSpark draft head). Its MI355X reference path uses TP2 with Engram offloaded to pinned host memory; its MI300X path uses TP4 because TP2 leaves no usable KV-cache pool. One MI355X has 288 GB HBM, so the complete 1017 checkpoint cannot be kept resident on one card. A TP1 design using host offload is a research task, not a validated AMD deployment or a throughput claim.

## Status

- [x] Repository bootstrap.
- [x] Initial strategy-pack and agent execution contract.
- [ ] Reproduce a pinned baseline on the exact AMD cloud SKU.
- [ ] Validate an end-to-end single-card model path, or record the blocker precisely.
- [ ] Add automated benchmark runners and machine-readable result receipts.
- [ ] Implement optimization candidates behind feature flags and controlled ablations.
- [ ] Qualify a multi-agent coding workload with correctness and cost gates.
- [x] Define the first MVP repository assembly and Studious integration map.
- [ ] Implement the vLLM/AITER baseline and AMD hardware fingerprint.
- [ ] Implement the Studious repo-intelligence adapter and AgentSync/multi-agents bridges.
- [ ] Qualify independent evaluation, single-queue integration and component lifecycle.
- [ ] Integrate the advanced swarm architecture index and its security, evidence, replay and efficiency contracts.

## Source starting points

- [DeepSeek-V4.1-Flash model card](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)
- [vLLM model recipe](https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4.1-Flash)
- [vLLM repository](https://github.com/vllm-project/vllm)
- [ROCm AITER](https://github.com/ROCm/aiter)
- [ROCm MoRI](https://github.com/ROCm/mori)
- [SGLang](https://github.com/sgl-project/sglang)
- [ATOM](https://github.com/ROCm/ATOM)
- [Mooncake](https://github.com/kvcache-ai/Mooncake)
- [LMCache](https://github.com/LMCache/LMCache)
- [AMD Developer Cloud](https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html)

Every external component must be re-checked for current ROCm/gfx support, exact commit, license, model compatibility, and reproducible benchmark evidence before integration.
