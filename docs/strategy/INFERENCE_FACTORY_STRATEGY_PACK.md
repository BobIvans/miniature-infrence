# Inference Factory Strategy Pack

Version: 1.0  
Status: research and architecture baseline; not an implementation or throughput claim.

## 1. Objective and performance language

Build a reusable AMD inference factory that maximizes **quality-adjusted committed output** and the number of useful coding tasks completed per dollar. Token throughput is an engineering metric, not the product objective.

Keep these measures distinct:

| Measure | Definition | What it answers |
|---|---|---|
| Output TPS | Committed model-generated output tokens / wall-clock seconds | How fast the model actually writes new tokens |
| Code-output TPS | Committed code tokens / wall-clock seconds | How fast it produces code, excluding reasoning/other text |
| Total TPS | (Input + output tokens) / wall-clock seconds | Total token-accounting load |
| Cache-read TPS | Reused prompt/prefix tokens / wall-clock seconds | How much repeated input was served from cache |
| Uncached prefill TPS | Newly processed input tokens / prefill seconds | How fast new context is ingested |
| Per-agent decode rate | Tokens / second experienced by one active generation stream | Interactivity |
| Active decode concurrency | Sessions currently emitting output | How many streams share compute now |
| Session concurrency | All admitted sessions, including agents waiting for tools | How many agents the control plane can manage |

Do not add prefill or cache-read tokens to output TPS. Do not count unaccepted speculative draft tokens as committed output. Report reasoning tokens separately from code tokens.

### Ambitious target ladder (research goals, not forecasts)

| Committed output target | Required output TPS | Active streams at 50 output tok/s each | Active streams at 100 output tok/s each |
|---:|---:|---:|---:|
| 20M output tokens/hour | 5,556 | 112 | 56 |
| 100M/hour | 27,778 | 556 | 278 |
| 300M/hour | 83,334 | 1,667 | 834 |
| 500M/hour | 138,889 | 2,778 | 1,389 |
| 1.2B/hour | 333,334 | 6,667 | 3,334 |
| 2B/hour | 555,556 | 11,112 | 5,556 |

These counts assume every listed stream is continuously decoding. Real coding agents spend time reading, reasoning, running tools and waiting. If their measured decode duty cycle is 30%, divide the continuously decoding stream count by 0.30 to estimate admitted sessions. This is capacity-planning arithmetic, not a prediction of GPU concurrency.

### Current evidence guardrails

- DeepSeek-V4.1-Flash is documented as a 552B-backbone MoE with up to 1M context, 196B Engram conditional memory and about 890 bytes per token of global KV cache. The full checkpoint and conditional memory are larger than the active parameter count; do not size the model as if only its 16B decode-active parameters exist.
- The current vLLM recipe uses TP2 by default for MI355X, with Engram moved to pinned host memory. For MI300X, TP4 is the default; TP2 leaves no usable KV pool in the documented recipe. AgentX presets use several GPUs and different TP/DP/DEP layouts.
- Published InferenceX values such as 252,490 tokens/s per GPU are **total-token** figures (input + output) and normalized per GPU from a multi-configuration benchmark frontier. They are not 252,490 newly generated output tokens/s from one isolated physical card.
- The public evidence reviewed for this pack does not establish 1.2B or 2B committed output tokens/hour on one MI355X. Treat those as research hypotheses. A 1.2B/h total-token counter is a different and weaker claim.

## 2. Target architecture

Logical request path:

**Agent Control Plane → Admission/Scheduler → Inference Gateway → Engine Replica(s) → AMD GPU(s)**

Supporting planes:

- **Model plane:** immutable model revision, tokenizer, precision and architecture adapter.
- **Kernel plane:** AMD-optimized attention, MoE, GEMM, routing and decode kernels.
- **Memory plane:** per-GPU HBM, host DRAM, optional shared RDMA DRAM, optional local CXL and NVMe.
- **Communication plane:** intra-node fabric and inter-node transport, with topology-aware placement.
- **Agent plane:** task DAG, leases, state, tool execution, repository intelligence and artifact exchange.
- **Evidence plane:** benchmark harness, quality evaluator, telemetry, experiment registry and reproducibility receipts.
- **Operations plane:** budget guard, image/version pinning, restart recovery, security and rollback.

Do not make one monolithic serving process responsible for agent orchestration, long-term memory and every model engine.

## 3. Optimization catalogue

The factory should expose these as independently switchable, measurable capabilities. Do not stack every flag at once or multiply speedups claimed by different papers.

### A. Model and runtime compatibility

1. Pin model repository/revision, tokenizer, config, checkpoint digest and model-specific feature set.
2. Establish one reproducible baseline engine first. Use vLLM/ROCm as the first DeepSeek-V4.1-Flash reference path because a concrete current recipe exists.
3. Benchmark SGLang, AMD ATOM and TileRT as alternative engines in separate lanes. They are alternatives, not plugins to activate simultaneously inside one serving replica.
4. Maintain a hardware/engine/model compatibility matrix, including gfx942 vs gfx950, exact ROCm build, supported attention and MoE backends, and known workarounds.
5. Record cold-start, weight-load, autotune and warmup time separately from steady-state serving.

### B. Numeric formats and model memory

6. Benchmark MXFP4/FP4 expert weights where the architecture and card support the required matrix instructions.
7. Keep mixed precision for sensitive dense, attention, normalization and routing paths; test MXFP8/FP8/BF16 where needed.
8. Compare supported FP8 and FP4/low-bit KV-cache formats, including indexer KV precision. Measure quality and cache capacity separately.
9. Test quantized collectives (for example INT4 all-reduce) only when communication is a measured bottleneck.
10. Validate accuracy, task pass rate and output stability for every quantization change; do not accept a faster but materially worse model.

### C. GPU kernels and graph execution

11. Prioritize AITER and Composable Kernel paths for supported AMD operations.
12. Compare Triton/Gluon, FlyDSL and TileLang for specialized kernels; custom kernels require microbenchmarks plus end-to-end proof.
13. Optimize the model's real hotspots: MLA/CSA sparse attention, indexer, MoE routing and expert GEMMs, mHC/hyper-connections, quantize-plus-GEMM handoffs and small elementwise launch chains.
14. Fuse operations only when the fused kernel is numerically correct and wins on the actual shape/batch distribution.
15. Capture decode execution with supported HIP graph mechanisms. Test graph capture sizes against memory use and workload shape.
16. Evaluate mono/persistent decode kernels at low concurrency; do not assume they remain best at large batches.

### D. Decode acceleration

17. Start with the model's native DSpark/MTP path.
18. Tune draft length and verification policy using measured acceptance length, acceptance rate, verification cost and task class.
19. Treat EAGLE, DFlash or learned draft models as compatibility experiments, not interchangeable drop-in switches.
20. Count only accepted/committed output tokens. Keep draft, rejected and verification tokens in separate counters.

### E. Scheduler, batching and parallelism

21. Use continuous/in-flight batching and tune maximum sequences, batch-token budget, scheduling interval, queue depth and admission control.
22. Use chunked prefill and prefill prioritization to stop long prompts from starving decode streams.
23. Compare TP, TEP, EP, attention-DP, DEP and context-parallel layouts against the model's actual requirements.
24. Evaluate prefill/decode disaggregation only when the transfer path, router and separate replica capacity are available. It is not a free speedup on one card.
25. Use cache-aware routing and load balancing; avoid sending an agent to a replica that lacks its reusable prefix unless transfer is measured to be cheaper than recomputation.
26. Overlap communication and compute (including SDMA/two-batch overlap where supported); profile RCCL/all-to-all and all-reduce before optimizing them.

### F. KV cache, context and memory hierarchy

27. Use paged KV allocation, exact prefix caching/radix-tree reuse, bounded replay and prompt deduplication where model/runtime support exists.
28. Set context tiers dynamically (for example 1M, 700K, 500K, 400K, 300K) from task needs, rather than granting 1M to every session by default.
29. Keep active decode state on HBM where possible. Treat pinned host DRAM/UVA as an offload tier with a measured latency and bandwidth penalty, not as HBM.
30. Compare MoRI UMBP, Mooncake and LMCache as separate cache-transfer/store backends. Select one backend per experiment until interoperability is proven.
31. Use local CXL memory only when the host platform and cloud provider expose a real CXL memory device/fabric. A remote Web3 GPU or generic cloud RAM is not CXL.
32. Use NVMe for checkpoints, cold/dormant state and durable artifacts; do not place latency-critical decode KV on network storage without demonstrated performance.
33. A remote GPU's HBM is not transparently added to the primary GPU's address space. Use that machine as another inference worker or a deliberate cache/transfer endpoint over a tested fabric.

### G. Agent throughput and token efficiency

34. Use a central scheduler with task DAGs, priorities, per-agent budgets, leases, heartbeats, retries and cancellation.
35. Pass typed task messages and immutable artifact references between agents; avoid broadcasting full prompts or repository snapshots.
36. Reuse repository intelligence: symbol/import/dependency graph, exact source-range retrieval, change impact, test mapping and existing strategy ownership.
37. Use model routing: deterministic tools and small specialist models for classification, extraction and routine checks; larger models only for reasoning or implementation that needs them.
38. Compress/retrieve context based on relevance and provenance. Keep persistent semantic/episodic memory distinct from the inference engine's ephemeral KV cache.
39. Build a capability/tool registry so proven repeated workflows become reusable tools with typed inputs, outputs, permissions and tests.

### H. Learning, evaluation and self-improvement

40. Store successful trajectories, failures, tool results and evaluator labels with provenance. Build deduplicated datasets for routing, drafts, specialists and memory-policy improvement.
41. Evaluate GEPA/DSPy-style prompt/program search, LoRA/distillation and draft-model tuning only on held-out tasks; prevent train/evaluation leakage.
42. Use independent reviewers, deterministic tests, adversarial cases and repository replay. The evaluator should not edit the implementation it grades.
43. Track quality-adjusted goodput: verified tasks/patches per hour and per dollar, not only tokens per second.
44. Use controlled ablations and repeat runs. A speedup is accepted only with stable output correctness, acceptable tail latency, memory safety and lower cost per useful result.

### I. Reliability, security and economics

45. Pin containers by digest, ROCm/driver/compiler versions, model revisions, kernel commits and benchmark harness versions.
46. Record GPU utilization, memory pressure, cache hit/miss, transfer latency, thermal/power behavior, errors, queueing and restart/recovery.
47. Enforce per-run spend caps, runtime quotas, provider trust boundaries, isolated workers, least-privilege credentials and secret redaction.
48. Include spot interruption, provider availability, egress, storage, cold start, failed-run waste and engineering overhead in cost calculations.

## 4. Memory placement policy

| Tier | Medium | Intended contents | Policy |
|---|---|---|---|
| L1 | GPU HBM | Resident model shards, active decode KV, hot prefixes | Latency-critical; bounded by real HBM after weights and buffers |
| L2 | Local pinned host DRAM / UVA | Engram offload, warm cache, staged KV | Use only with measured transfer/lookup cost and adequate host bandwidth |
| L3 | Shared host DRAM over RDMA | Reusable prefixes/KV for other local nodes or replicas | Cache and transfer tier; test MoRI UMBP, Mooncake and LMCache separately |
| L4 | Local CXL memory | Capacity expansion when physically attached and supported | Optional hardware-specific research; not a remote network memory service |
| L5 | NVMe / object storage | Cold state, model artifacts, checkpoints, logs | Persistence, not active decode |

Memory capacity is not compute throughput. Offloading more KV can raise session capacity while decreasing per-agent token speed if hot data must repeatedly cross a slower link.

## 5. Research sequence

1. **Reproduce:** exact hardware fingerprint, model load, engine health, baseline output TPS and code-task quality.
2. **Diagnose:** separate prefill, decode, KV, Engram, kernel-launch, MoE, communication, CPU and scheduler bottlenecks.
3. **Single-variable ablations:** precision, kernel backend, DSpark, graph capture, batching, cache and offload.
4. **Combination search:** combine only independently successful changes; test interactions and regressions.
5. **Agent workload:** run real Studious Pancake tasks with varied context profiles, tools, idle time and prefix reuse.
6. **Scale:** compare one GPU, multiple GPUs in one node, and multiple nodes. Report normalized-per-GPU and whole-node metrics separately.
7. **Qualify:** sustained soak, restart/interruption, cost and quality gates; publish immutable run receipts.

## 6. Required experiment record

Every run must include: task/run ID, base code SHA, model revision, tokenizer hash, GPU SKU/count/topology, ROCm/driver/container digest, engine commit, precision and kernel flags, memory tiers, prompt/output distribution, cache reuse, active decode concurrency, session concurrency, benchmark duration, warmup policy, output/total/cache-read TPS, TPOT/TTFT/ITL/E2E, quality results, failure count, GPU/HBM/host-RAM metrics, hourly price, total spend, and artifact hashes.

## 7. External references

- [DeepSeek-V4.1-Flash model card](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)
- [vLLM serving recipe](https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4.1-Flash)
- [vLLM ROCm performance RFC](https://github.com/vllm-project/vllm/issues/56506)
- [AgentX metrics reference](https://github.com/SemiAnalysisAI/agentx-harness/blob/master/docs/metrics-reference.md)
- [ROCm AITER](https://github.com/ROCm/aiter)
- [ROCm MoRI](https://github.com/ROCm/mori)
- [SGLang](https://github.com/sgl-project/sglang)
- [ATOM](https://github.com/ROCm/ATOM)
- [Mooncake](https://github.com/kvcache-ai/Mooncake)
- [LMCache](https://github.com/LMCache/LMCache)

Re-check all linked projects at implementation time. The list is a research shortlist, not blanket approval or proof of compatibility.


## 8. Single-card feasibility: explicit research lane

The project may pursue a single-accelerator MI355X path, but it must distinguish a model that can be *made to load* through host offload from a model that can sustain useful output throughput.

Current vLLM recipe facts for DeepSeek-V4.1-Flash 1017:
- The checkpoint is approximately 476 GiB; the Engram tables add approximately 183 GiB, with a further DSpark draft head.
- The recipe records a 614 GB model-memory planning figure for its default 1017 profile.
- MI355X TP2 is the documented tensor-parallel baseline. Engram is offloaded to pinned host memory because its TP2 per-rank footprint does not fit beside half the checkpoint in 288 GiB HBM. TP4 can keep Engram resident.
- MI300X defaults to TP4. TP2 has been measured with negative available KV-cache memory on its 192 GB card and is not offered by the recipe.
- A single MI355X has 288 GB HBM: the complete checkpoint is larger than that HBM, before accounting for Engram, runtime buffers or KV. There is no validated single-card MI355X TP1 deployment in the source reviewed for this strategy pack.

This does **not** prove TP1 is impossible. It defines what must be researched:
1. Test whether vLLM/ROCm supports a stable TP1 path for the exact MI355X image and 1017 checkpoint.
2. Evaluate Engram CPU offload and selective routed-expert weight offload through supported host-memory/UVA paths.
3. Measure host DRAM capacity, NUMA locality, memory bandwidth, transfer latency and PCIe/Infinity Fabric topology.
4. Quantify how often decode needs offloaded expert weights and how that affects output TPOT and aggregate output TPS.
5. Compare a TP1/offload replica against the supported TP2 baseline using the same workload, context lengths, model revision and quality gate.
6. If TP1 cannot meet the memory/quality/performance gates, keep the single-card target as a negative result and use TP2/TP4/DEP/DP scale-out.

A useful architectural precedent exists on a different platform: the vLLM recipe documents one GB300 Grace system serving this checkpoint with Engram plus 60 GiB of routed experts offloaded to host memory. That is evidence that single-GPU-plus-host-memory serving can be engineered, not evidence that the same offload path or speed transfers to MI355X.

### Recalibrating the headline target

The target ladder in this document is arithmetic. It is not a forecast. A single physical MI355X must first establish a real output-only baseline with the exact checkpoint. Treat 20M/h as an initial stretch gate, 100M/h as a stronger research gate, 500M/h as an extreme target, and 1.2B/h or 2B/h as long-range hypotheses until independently reproduced.

A public InferenceX page lists 252,490 tokens/s per MI355X at one interactivity point, but labels the metric as **total throughput (input + output)**. Its page also says the sweep spans different engines and includes prefill-disaggregated and multi-node deployments; its mirror warns that it is unofficial and data may be modified or stale. That number therefore cannot be multiplied by 3,600 and described as committed output tokens per hour on one physical GPU.

Use AgentX's explicit formulas:
- output token throughput = total output sequence length / benchmark duration;
- total token throughput = (total input sequence length + total output sequence length) / benchmark duration.

The factory must publish both metrics, plus cached-input and uncached-prefill counters, and may promote a headline only from sustained committed output.

References:
- [Official vLLM model recipe](https://github.com/vllm-project/recipes/blob/main/models/deepseek-ai/DeepSeek-V4.1-Flash.yaml)
- [AgentX metric definitions](https://github.com/SemiAnalysisAI/agentx-harness/blob/master/docs/metrics-reference.md)
- [Public InferenceX model page (unofficial mirror notice applies)](https://inferencex.semianalysis.com/zh/run/deepseek-v41-flash-on-mi355x)
