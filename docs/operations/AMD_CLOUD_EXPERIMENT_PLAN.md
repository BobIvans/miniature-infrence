# AMD Developer Cloud Experiment Plan

## 1. Credit and hardware facts to verify before launch

The current AMD Developer Cloud documentation describes:
- complimentary **$100** AMD Developer Cloud credit for eligible AMD AI Developer Program members;
- MI300X access through third-party cloud infrastructure;
- a small instance with 1× MI300X, 192 GB GPU memory, 240 GB system memory and 5 TB scratch NVMe;
- a large instance with 8× MI300X, 1,536 GB total GPU memory and 1,920 GB system memory;
- credit expiry 30 days after activation unless the confirmation email says otherwise;
- billing/credit consumption continues while an instance is powered off until it is destroyed;
- the complimentary credit is restricted to MI300X GPU instances.

The account dashboard and confirmation email are authoritative for actual region, SKU, price, storage charges and expiry. Do not assume the $100 credit gives access to MI355X.

## 2. DeepSeek-V4.1-Flash compatibility warning

The current vLLM recipe says:
- MI355X tensor-parallel baseline: TP2, with Engram CPU offload to pinned host memory;
- MI355X TP4 can keep Engram resident;
- MI300X baseline: TP4; TP2 does not leave a usable KV-cache pool in the documented recipe.

A single MI300X (192 GB) is not the documented full-model baseline for DeepSeek-V4.1-Flash 1017. Do not spend the credit attempting an unsupported single-card launch and label it a throughput failure. First inspect the actual hardware, then either:
1. use the 8× MI300X instance and the documented TP4 path if the billed rate fits the remaining credit; or
2. use the 1× MI300X instance to validate ROCm tooling, container, telemetry, memory tiers, agent control plane and a smaller compatible model, while clearly marking this as a platform smoke test rather than a 1017 benchmark.

When a single-card MI355X becomes available, test the TP1/TEP path as an explicit research lane. Do not assume it is equivalent to the TP2 reference deployment.

## 3. Spend the credit in controlled stages

### Stage A — zero-GPU preparation

- Build the pinned container and scripts locally.
- Validate task ledger, agent roles, benchmark schema and artifact upload.
- Pre-stage only required model metadata; avoid downloading the full checkpoint before SKU verification.
- Set hard budget alarms and a run timeout.

### Stage B — hardware fingerprint (first billed run)

Record:
- exact provider, region, instance SKU and hourly price;
- GPU model/count, VRAM and topology;
- rocminfo, rocm-smi, driver/ROCm versions;
- CPU model, RAM, NUMA layout, NVMe and network details;
- clock/power/thermal telemetry and container digest.

Run only a short smoke test first. Stop and destroy the instance if the SKU does not match the plan.

### Stage C — baseline inference

For a compatible model/SKU:
- use a pinned upstream image or reproducible build;
- pin model revision and tokenizer;
- run warmup separately from measured requests;
- perform one single-stream test and a small concurrency sweep;
- record output TPS, total TPS, cache-read TPS, TTFT, TPOT/ITL and quality;
- save raw benchmark output and the full launch configuration.

For full 1017 on MI300X, use the documented TP4 path only if the 8-GPU instance and its provider pricing are confirmed affordable.

### Stage D — controlled ablations

Test one change at a time:
1. baseline engine and kernels;
2. AITER/MoE/attention backend;
3. precision and KV-cache format;
4. native DSpark/MTP;
5. graph capture and monokernel;
6. batching and chunked prefill;
7. prefix caching;
8. Engram host offload and KV-tier backend.

Do not combine changes until their isolated effects are understood. Preserve a baseline branch/configuration so every change can be rolled back.

### Stage E — multi-agent replay

Use real, pinned repository tasks. Replay:
- agent arrivals and task dependencies;
- varying context lengths;
- tool-call and tool-wait intervals;
- prefix reuse across agents;
- independent reviewers and test runners.

Measure both all admitted sessions and sessions currently decoding. Score verified tasks and accepted patches, not only raw tokens.

## 4. Memory plan for the cloud experiment

| Tier | Use | First experiment |
|---|---|---|
| GPU HBM | Active weights and hot decode KV | Keep all latency-critical active state here where feasible |
| Host DRAM | Engram CPU offload, pinned buffers, warm cache | Measure CPU/UVA lookup and transfer overhead |
| Shared DRAM / RDMA | Cross-replica reusable KV | Defer until single-node baseline is stable; compare MoRI UMBP, Mooncake and LMCache |
| CXL | Local pooled memory only on a host that physically exposes a supported CXL device/fabric | Not assumed available in the AMD cloud instance |
| NVMe | Model files, checkpoints, cold agent state and benchmark artifacts | Do not use as hot decode KV without measured proof |

A remote Web3 GPU is not a CXL memory device and does not become an extension of the primary GPU's HBM. A remote GPU may be useful as an independent inference replica, or as a cache-transfer endpoint if the networking and software path are proven.

## 5. Budget formula and stop conditions

Use the provider's actual instance price, not a price copied from another marketplace or a benchmark TCO model.

**Available hours = remaining credit USD / actual billed instance USD per hour**

Before every launch, estimate:
- instance hours;
- attached storage and backup charges;
- model download/egress costs;
- warmup/autotune time;
- measured-run time;
- a reserve for cleanup and artifact upload.

Hard stop if the projected run exceeds the remaining credit. Destroy the instance after use; powering it off may continue to consume credit. Keep benchmark artifacts and configuration hashes outside the ephemeral instance.

## 6. Initial deliverables

The first $100-credit experiment should produce:
1. hardware fingerprint and provider receipt;
2. a reproducible container and pinned runtime manifest;
3. one baseline result with output/total/cache-read metrics separated;
4. a memory-capacity and latency report;
5. model/SKU compatibility result;
6. a task-queue and agent-coordination smoke test;
7. a measured cost per 1M committed output tokens and cost per verified task;
8. a list of blockers for moving from MI300X development to MI355X single-card research.

## 7. References

- [AMD Developer Cloud and credit terms](https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html)
- [DeepSeek-V4.1-Flash model card](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)
- [vLLM DeepSeek-V4.1-Flash recipe](https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4.1-Flash)
- [vLLM ROCm performance RFC](https://github.com/vllm-project/vllm/issues/56506)


## 8. Single-card MI355X is a research experiment, not the $100-credit assumption

The current AMD complimentary credit applies to MI300X instances. It does not provide an MI355X single-card test bed. The documented 1× MI300X instance has 192 GB HBM and 240 GB system RAM; the documented DeepSeek-V4.1-Flash path for MI300X is TP4. Use this instance first for diagnostics, container, telemetry, control-plane and smaller-model validation.

The 8× MI300X instance may support a TP4 1017 experiment if the provider's actual billed rate, remaining credit and storage charges fit the budget. The instance SKU and dashboard price must be checked before launch.

For a later MI355X TP1 experiment:
- First reproduce the documented MI355X TP2 path.
- Then test one-card host offload of Engram and selected routed experts, with exact ROCm/vLLM commits.
- Record host DRAM capacity/bandwidth, NUMA locality, interconnect and offload latency.
- Report output TPS, not merely loaded model status or total-token counters.
- Stop the TP1 lane if it cannot load reliably, retain enough KV for the target context, or pass the same quality and latency gates as the TP2 baseline.

Do not infer that remote Web3 RAM, another provider's GPU HBM or a CXL-capable host is available to this instance. Verify the physical topology and transport first.
