# MI300X 100M Coding-Output / 300M Stretch — Extreme Parallelism and Shell Strategy Catalogue

**Status:** research backlog, not performance evidence. Target date: 2026-12-09. Parent: Miniature PR #94. Research-only: no model download, GPU rental, benchmark, spend, deployment or merge.

## Metric correction

100,000,000 tokens/hour = 27,777.8 tokens/s. Always separate:
- **Mixed processed tokens:** input prefill + generated output.
- **Uncached prefill:** input tokens whose prefill compute actually ran.
- **Cache-served input:** logical tokens reused from KV/prefix cache; report separately.
- **Generated output:** newly sampled tokens only.
- **Delivered coding output:** generated output attributable to completed coding TaskSpecs.
- **Accepted coding goodput:** independently accepted useful task/patch outcomes per hour.

100M delivered coding-task output tokens/hour requires 27,777.78 output tok/s; 300M/hour requires 83,333.33 output tok/s. Input/prefill, cached logical input, mixed processed tokens, raw output, delivered coding-task output, code-artifact tokens and accepted coding goodput must be separate. Never count prefill or cache-served input as generated coding output.

The supplied Inkling numbers (26.4B total / ~5.4B active, 192GB HBM3, 5.3TB/s, 60–100k prefill tok/s, 15–22k decode tok/s) are **unverified planning assertions**, not a benchmark receipt. Verify exact model card/config, recurrent/loop semantics, parameter accounting, quantized artifact size, ROCm path and exact MI300X SKU. Active MoE parameters affect per-token compute; inactive experts still occupy weight memory unless explicitly offloaded/sharded. 26.4B one-byte weights are ~26.4GB decimal before scales, padding, metadata and runtime copies—not a guarantee of 165GB free KV. Runtime, graphs, activations, fragmentation, buffers and safety margin consume HBM.

**Important correction:** 2–4 model processes on one MI300X do not create 2–4 GPUs or independent CU partitions. They duplicate weights/KV and compete for HBM bandwidth and compute; they may reduce goodput. HIP streams overlap eligible operations but do not reserve CUs. Compare replicas against one shared continuous-batching engine. Graph capture removes launch overhead only where launch-bound; it is not automatically a persistent whole-model megakernel.

## 120 strategy backlog

Multiplier labels: **local** = one operator/kernel; **system** = end-to-end. “Unknown” means no defensible generic multiplier. All gains are non-additive hypotheses until matched testing. Evidence tags: **U** = documented capability to verify for exact model/ROCm combination; **H** = model-specific hypothesis. Owners: **INF-094..100** are existing proposed work packages; **Studious** references existing RepoIntel/telemetry owners; **gap** requires proof no existing owner exists. Priorities P0–P3.

### Model/artifact/weights (01–10)
| ID | Experiment | Likely effect / multiplier | Risk, proof and owner |
|---|---|---|---|
|01|Pin model revision, config, tokenizer, template and hashes|No direct speed; removes drift|Provenance; INF-094; P0|
|02|Audit recurrent/loop execution and true FLOPs per emitted token|Unknown; fixes ceiling math|Architecture accounting; INF-094; P0|
|03|Use model-native FP8 checkpoint|Weight bytes/bandwidth; local gain only|Quality/scales; U/H; INF-095; P1|
|04|Pack weights into runtime-native contiguous layout|Load/locality; Unknown|Repack correctness; INF-095; P2|
|05|Strip unused tensors/duplicate checkpoints|Startup/storage only|Tied/shared tensor audit; INF-095; P2|
|06|Stage shards on local NVMe/page cache|Cold-start reduction|Disk/cache invalidation; U; INF-095; P2|
|07|Parallel asynchronous shard loading|Startup reduction|CPU/storage contention; U/H; INF-095; P2|
|08|Memory-map/direct-I/O loading if supported|Startup/RAM-copy reduction|Filesystem compatibility; H; INF-095; P3|
|09|Verify expert placement; avoid accidental CPU offload|Can recover major PCIe stalls|HBM headroom; U; INF-095; P1|
|10|Keep separate immutable artifacts per precision/layout|No direct speed; reproducible A/B|Storage overhead; INF-094; P1|

### Quantization/numerics (11–22)
| ID | Experiment | Likely effect / multiplier | Risk, proof and owner |
|---|---|---|---|
|11|FP8 weights|~half raw bytes vs BF16; speed conditional|Quality/kernel support; U/H; INF-095; P1|
|12|FP8 KV cache|~half raw KV bytes vs BF16|Scale/accuracy; U/H; INF-095; P1|
|13|INT8 KV cache|More KV capacity; speed Unknown|Dequant overhead; H; INF-095; P3|
|14|4-bit KIVI-style KV|Up to ~4x smaller raw KV than BF16 before metadata|Dequant/quality; H; gap; P3|
|15|Per-channel/per-token KV scales|Better low-bit quality|Metadata/extra ops; H; gap; P3|
|16|FP8 activations|Compute/memory if all ops support|Fallbacks; U/H; INF-095; P2|
|17|MXFP8/MXFP4 where exact MI300X support exists|Weight/compute reduction|Do not infer newer-GPU support; H; INF-095; P3|
|18|INT4/AWQ/GPTQ weight path|Weight residency/bandwidth|AMD kernels/quality; H; INF-095; P3|
|19|Layer-wise mixed precision|Compress bulk, retain sensitive layers|Calibration; H; INF-095; P3|
|20|Calibration on held-out coding/tool corpus|Reduce quality loss|Data rights/coverage; H; INF-096; P2|
|21|Outlier handling/selective high precision|Numerical stability|Branches/extra bandwidth; H; INF-095; P3|
|22|Quantized KV + prefix-cache compatibility|More usable cache capacity|Layout/tenant correctness; H; INF-095; P2|

### ROCm, engine and kernels (23–38)
| ID | Experiment | Likely effect / multiplier | Risk, proof and owner |
|---|---|---|---|
|23|Pin ROCm/PyTorch/engine/kernel version matrix|No direct speed; reproducibility|Upgrade burden; U; INF-095; P0|
|24|Matched vLLM ROCm vs SGLang ROCm|Engine-level goodput; Unknown|Feature parity; U; INF-095; P1|
|25|Verify AITER for actual model operators|Potential hot-op local gain|Coverage/fallback; U/H; INF-095; P1|
|26|Compare Triton HIP vs native HIP hot kernels|Operator efficiency|Compile/maintenance; U/H; INF-095; P2|
|27|Fuse MoE dispatch + grouped GEMM|MoE throughput|Routing/load balance; U/H; INF-095; P1|
|28|Fuse RMSNorm/residual|Less launch/memory traffic|Numerical equivalence; H; INF-095; P2|
|29|Fuse RoPE/QKV preprocessing|Attention overhead|Head/layout compatibility; H; INF-095; P2|
|30|FlashAttention/FlashInfer-compatible AMD path|Prefill/decode attention|Exact MI300X support; U/H; INF-095; P1|
|31|Tune GEMM tiles/waves|Matrix efficiency|Shape-specific regressions; H; INF-095; P2|
|32|Tune MoE expert grouping/padding|Less small-GEMM waste|Expert imbalance; H; INF-095; P1|
|33|Eliminate CPU fallback in hot ops|Remove host bottleneck|May require kernel work; U; INF-095; P0|
|34|Persistent kernel for isolated hot operator|Less launch/scheduling overhead|Occupancy/register pressure; H; gap; P3|
|35|Bounded kernel autotuning + cache|Select best shape kernels|Tuning time/provenance; U/H; INF-095; P2|
|36|Fuse dequantization with GEMM/attention|Avoid extra memory pass|Kernel/numeric support; H; INF-095; P2|
|37|Remove redundant layout conversions/transposes|Less bandwidth/launch overhead|Backend constraints; H; INF-095; P1|
|38|Remove redundant sync/device-wide barriers|More overlap|Race/correctness risk; H; INF-095; P2|

### Graphs, compilation, launch (39–47)
| ID | Experiment | Likely effect / multiplier | Risk, proof and owner |
|---|---|---|---|
|39|HIP Graph capture stable decode shapes|Launch-bound local gain only|Dynamic-shape limits; U/H; INF-095; P1|
|40|Capture multiple batch-size buckets|Less recapture|Graph memory; H; INF-095; P2|
|41|Torch compile/Inductor ROCm|Fusion/dispatch overhead|Compile time/graph breaks; U/H; INF-095; P3|
|42|AOT kernel compilation/warm cache|Cold-start reduction|Version pinning; U; INF-095; P2|
|43|Graph-safe allocator/buffer reuse|Avoid hot-loop allocations|Lifetime bugs; H; INF-095; P2|
|44|Static decode buckets + dynamic prefill path|Stable decode path|Padding waste; H; INF-095; P1|
|45|Batch tiny launches/fuse small ops|Launch-bound gain|May hurt occupancy; H; INF-095; P2|
|46|Warm all representative shape buckets|Remove first-request penalty|Startup cost; U; INF-095; P1|
|47|Detect graph fallback/recapture storms|Prevent silent regressions|Telemetry overhead; H; INF-097; P0|

### Scheduling, batching, queue parallelism (48–65)
| ID | Experiment | Likely effect / multiplier | Risk, proof and owner |
|---|---|---|---|
|48|One shared engine with continuous batching|Aggregate throughput vs serial; no universal factor|Tail latency/fairness; U; INF-096; P0|
|49|Sweep max active sequences|Find saturation knee|KV/p99; U; INF-096; P0|
|50|Tune max batched tokens/iteration|Aggregate goodput|Starvation; U; INF-096; P0|
|51|Chunked prefill|Protect decode under long prompts|Scheduler overhead; U; INF-096; P1|
|52|Decode-priority with bounded prefill budget|TPOT/SLO improvement|Prefill queue delay; H; INF-096; P1|
|53|Prefill-priority offline windows|Offline prefill throughput|Interactive latency; H; INF-096; P2|
|54|Token-budget admission control|Avoid OOM/overcommit|Conservative underuse; H; existing admission; P0|
|55|KV-footprint-aware admission|Safer concurrency|Prediction error; H; INF-096; P1|
|56|Length-aware batching|Less padding/stragglers|Fairness; H; INF-096; P2|
|57|Deadline/least-laxity scheduling|Fill slack with batch work|Bad forecasts miss deadlines; H; scheduler; P2|
|58|Weighted fair queueing per tenant/task|Protect interactive traffic|Lower offline peak; H; scheduler; P2|
|59|Work-conserving quota borrowing|Reduce reserved idle gaps|Starvation; H; scheduler; P1|
|60|Adaptive concurrency controller with hysteresis|Operate near saturation knee|Oscillation; H; INF-096; P1|
|61|Bounded ingress queues/backpressure|Avoid memory blowups|Rejections/queue delay; U/H; API; P0|
|62|Async multiplexing/nonblocking tool waits|GPU stays busy while agents await tools|Cancellation/state complexity; H; Mission DAG; P1|
|63|Coalesce exact-semantic duplicate requests|Avoid duplicate inference|Privacy/semantic identity; H; cache owner; P2|
|64|Microbatch across independent agents|Aggregate occupancy|Per-task latency/fairness; U/H; INF-096; P1|
|65|Adaptive batch timeout|Balance batch fullness/TTFT|Tail latency; H; INF-096; P2|

### Prefill/decode and KV lifecycle (66–80)
| ID | Experiment | Likely effect / multiplier | Risk, proof and owner |
|---|---|---|---|
|66|Separate prefill/decode queues within one engine|Reduce phase interference|Still shared GPU; U/H; INF-096; P1|
|67|Disaggregate prefill/decode across nodes|Independent phase scaling|KV transfer/network; multi-node only; U/H; P3|
|68|Autotune prefill chunk size|Balance fairness/GEMM|Shape sensitivity; U/H; INF-096; P1|
|69|Exact token-ID prefix cache|Avoid repeated prefill compute|Invalidation/accounting; U; engine cache; P1|
|70|Radix-tree prefix cache|Share common prefixes|Eviction/tenant isolation; U; SGLang candidate; P1|
|71|Prefix-aware routing|Preserve cache locality across replicas|Needs multiple replicas; H; router owner; P3|
|72|Stable system/tool prompt ordering|Increase exact prefix hits|Template semantics; H; prompt owner; P1|
|73|Content-addressed RepoIntel context prefixes|Reuse immutable repo context|Changed-file invalidation; H; Studious #723/#702; P1|
|74|Sweep KV block/page size|Reduce fragmentation|Internal waste vs metadata; U/H; engine config; P1|
|75|Evict KV by reuse probability/size|Keep hot prefixes|Prediction error; H; cache owner; P2|
|76|KV compaction/defragmentation|Recover fragmented memory|Copy/pause cost; H; engine; P3|
|77|Offload paused KV to host RAM|Avoid recompute after tool waits|PCIe restore latency; U/H; engine; P2|
|78|NVMe spill for cold paused sessions|Reduce HBM pressure|Slow restore; H; gap; P3|
|79|Layer/head-specific KV quant calibration|Low-bit quality|Calibration/runtime support; H; INF-095; P3|
|80|KV hit/miss/eviction/bytes telemetry|Expose real savings|Instrumentation overhead; H; INF-097; P0|

### Speculative/multi-token generation (81–89)
| ID | Experiment | Likely effect / multiplier | Risk, proof and owner |
|---|---|---|---|
|81|Small draft model speculation|Fewer target steps at low concurrency|Draft cost; U/H; INF-096; P2|
|82|Adaptive speculation by batch/concurrency|Disable when overhead exceeds savings|Control instability; H; INF-096; P2|
|83|N-gram speculation|Exploit repetitive code/text|Low acceptance on novel reasoning; U/H; INF-096; P2|
|84|Prompt-lookup speculation|Reuse likely prompt continuations|Narrow domains; U/H; INF-096; P3|
|85|Native multi-token prediction head|Multiple tokens/step if checkpoint supports|Not retrofittable generically; H; model-specific; P3|
|86|Sweep speculative tree width/depth|Improve accepted tokens/verification|Memory/verify overhead; H; INF-096; P3|
|87|Draft/target tokenizer compatibility gate|Correct speculation pairing|Reject mismatched tokenizer; H; INF-096; P0|
|88|Measure acceptance length by task class|Route only beneficial cases|Telemetry; H; INF-097; P1|
|89|Disable speculation when aggregate goodput falls|Avoid wasted compute at high batch|May hurt per-request latency; H; INF-096; P1|

### Tokenizer, prompt, context, coding workload (90–101)
| ID | Experiment | Likely effect / multiplier | Risk, proof and owner |
|---|---|---|---|
|90|Parallel CPU tokenization bounded pool|Fix CPU-bound ingress|Oversubscription; U; INF-097; P1|
|91|Tokenizer cache keyed by tokenizer/text hashes|Repeated prompts|Memory/invalidation; H; INF-097; P2|
|92|Minimise tool schemas/duplicate descriptions|Less prefill input|Tool capability loss; H; prompt owner; P1|
|93|Canonical compact prompt serialization|Fewer input tokens|Semantic preservation; H; prompt owner; P1|
|94|Precompile/cache Jinja templates|CPU request overhead|Template versioning; H; INF-097; P2|
|95|SHA-bound RepoIntel context capsules|Smaller stable context/prefix reuse|Retrieval omissions; H; Studious #702/#723; P1|
|96|AST/symbol-level context selection|Less irrelevant code|Cross-file misses; H; Studious graph; P1|
|97|Deduplicate source excerpts|Less prefill|Citation/lineage preservation; H; Studious #702; P1|
|98|Learned prompt compression (LLMLingua-style)|Less prefill tokens|Can drop crucial code; H; experiment only; P3|
|99|Parallel independent retrieval planning|Reduce context assembly wall time|Storage contention; H; Studious #702/#706; P2|
|100|Separate reasoning budget from visible output cap|Bound internal loops|Quality trade-off; H; governor; P1|
|101|Task-specific stopping/stagnation detector|Stop duplicate/runaway loops|Premature stop; H; evaluator/governor; P1|

### CPU, host, transport, storage (102–112)
| ID | Experiment | Likely effect / multiplier | Risk, proof and owner |
|---|---|---|---|
|102|Pin tokenizer/API/event-loop CPU workers|Reduce host contention|NUMA measurement; U/H; INF-097; P2|
|103|Bind CPU workers/memory to GPU-local NUMA|Reduce host/PCIe locality penalty|Wrong binding hurts; U; INF-097; P1|
|104|Separate ingress/tokenizer/scheduler processes|Isolate CPU stalls, not more GPU compute|IPC overhead; H; API owner; P2|
|105|Async HTTP/gRPC streaming bounded buffers|Hide I/O latency|Backpressure correctness; U/H; gateway; P1|
|106|Pinned host buffers/zero-copy where supported|Reduce copies|Pinned RAM pressure; U/H; INF-097; P2|
|107|Reuse request buffers/no per-token allocations|CPU overhead|Lifetime bugs; H; INF-097; P2|
|108|Batch telemetry writes/async export|Less hot-path blocking|Delayed visibility; H; Studious #706/#713; P1|
|109|Local NVMe/hot cache, no network FS hot path|Startup/cache performance|Disk capacity; U; INF-095; P1|
|110|Async durable artifact/log persistence|Avoid decode blocking|Flush/durability policy; H; EventStore/ArtifactReceipt; P1|
|111|HTTP pooling/keep-alive|Lower request setup|Fairness; U; gateway; P2|
|112|TLS/session reuse/event-stream multiplexing|Lower control overhead|Security config; U; gateway; P2|

### Shell orchestration, safety, fleet and capacity (113–120)
| ID | Experiment | Likely effect / multiplier | Risk, proof and owner |
|---|---|---|---|
|113|Admission by GPU memory + predicted KV + deadline|Stable goodput/OOM prevention|Conservative rejection; H; existing admission; P0|
|114|Work-conserving deadline-aware offline batch queue|Fill interactive slack|Tail latency/deadline misses; H; Mission scheduler; P1|
|115|Separate interactive/batch/benchmark/maintenance classes|Protect workload isolation|Reserved capacity; H; INF-096; P1|
|116|Suspend tool-wait agents; checkpoint/restore KV by policy|Free active slots|Restore latency/state; H; Mission DAG; P1|
|117|Per-task cancellation/time/token caps + process-tree STOP|Bound runaway work|Must verify real host kill; H; STOP owner; P0|
|118|Exclusive GPU lease + fencing + watchdog|No racing GPU experiments|Serialises one-card tests; H; INF-094; P0|
|119|Thermal/power/clock-aware admission/cooldown|Stable sustained throughput|May reduce peak; U/H; INF-097; P1|
|120|Cost/energy per million tokens and accepted patch|Economic goodput|Requires real meter/evaluator; H; INF-097; P1|

## Top 20 first experiments

1. Verify model architecture, exact parameter math, weights and runtime provenance.
2. Implement request → sequence → usage → TaskSpec → output → artifact attribution.
3. Establish one shared-engine baseline and coding workload.
4. Separate decode, prefill, mixed processed, cache-served and accepted-goodput counters.
5. Find saturation knee by active sequence and token-budget sweeps.
6. Verify all hot ops stay on GPU; quantify CPU fallbacks.
7. Compare vLLM ROCm and SGLang ROCm on same artifact/workload.
8. Test AITER only for operators actually in the graph.
9. Sweep FP8 weights vs quality baseline.
10. Sweep FP8 KV independently.
11. Tune chunked-prefill and max batched tokens.
12. Test graph capture on stable decode buckets.
13. Measure prefix hit rate on repeated repo/system/tool prefixes.
14. Make prompts deterministic and cache-friendly.
15. Add token/KV-aware admission and bounded ingress.
16. Parallelise tokenization/retrieval only if CPU traces prove critical path.
17. Compare one engine vs two colocated replicas; reject unless accepted goodput rises.
18. Test speculation at low and high concurrency.
19. Profile NUMA, pinned buffers and async telemetry one variable at a time.
20. Run 60-minute soak with exact GPU UUID, clocks, thermals, errors and independent quality evaluation.

## Extreme parallelism and shell architecture

**Parallel CPU-side work:** model/source verification; ROCm compatibility research; prompt/template audit; tokenizer benchmarks; RepoIntel retrieval/capsules; offline kernel compilation; synthetic scheduler simulations; telemetry/dashboard; LAYA UI; CPU fault injection; workload manifest; independent evaluator; code review. Each worker gets a unique task ID, isolated worktree, path/symbol ownership and immutable Patch Bundle.

**Serialized on one physical MI300X:** model load/quant comparisons; kernel profiling; concurrency/batch sweeps; graph capture; KV quantization; speculation; replica-vs-single-engine; thermal/clock measurements; one-hour soak. One exclusive lease, monotonic fencing token, watchdog, exact process tree, one benchmark owner. Do not let agents launch competing model servers.

**Multi-GPU only after topology proof:** TP requires supported same-host fabric and engine topology. Separate rented hosts are not one TP group. DP replicas may run on separate nodes, but report per-node and aggregate goodput plus network costs. P/D disaggregation needs measured KV transfer and a real high-bandwidth path; do not assume separately rented instances have Infinity Fabric.

**One authoritative shell owner:**
- Ingress: authenticated API, bounded body, idempotency, quotas, dedupe, backoff and cancellation.
- Admission: predict sequence/KV/batch/deadline/task class; admit within memory/SLO budgets.
- Queue: interactive, offline batch, benchmark, maintenance; fairness and work-conserving borrowing.
- Agent: tools/tests run while inference queues independently; suspend safe tool-wait sessions.
- Routing: model/profile/precision based on measured task quality, context, cache locality, queue and cost.
- Cache: exact token-ID keys, deterministic prefixes, tenant-scoped KV, content-hash invalidation.
- Telemetry: request spans, usage reconciliation, sampled GPU metrics, async durable events.
- Governor: output/deadline/retry caps, stagnation detection, cancellation and confirmed process-tree STOP.
- Experiment: immutable config hash, benchmark manifest, one-variable diff, GPU lease, paired run, independent evaluator, receipt, human promotion/rollback.
- Operator: one Decision Inbox for exceptions, regressions, spend and promotion; no human notification flood.
- Node: Chrome/LAYA is control plane; inference node owns ROCm/GPU/model process. UI reconnect/close must not duplicate or kill jobs. Browser needs no GPU.
- Fleet: node registry stores physical UUID, runtime, artifact hash, health and capacity. TP/EP only where topology is proven.

Do not create a second scheduler, router, telemetry database, benchmark system, memory store, RepoIntel graph, MCP server or generic cache. Reuse Miniature Mission DAG/leases/EventStore/Agent Floor/STOP/Decision Inbox/Inference Factory and Studious RepoIntel/runtime telemetry.

## Multiplier ledger (do not stack)

| Strategy | Defensible pre-measurement statement | Required validation |
|---|---|---|
| Continuous batching | Can raise aggregate throughput over serial requests; no universal factor | Same requests, model and concurrency sweep |
| Prefix/radix cache | Avoids repeated prefill for exact shared prefixes; cached tokens reported separately | Hit rate, uncached prefill tok/s, TTFT |
| FP8 weights | About half raw weight bytes vs BF16; speed depends on kernel/bottleneck | Matched quality + decode/aggregate tps |
| FP8 KV | About half raw KV bytes vs BF16; may enable more concurrency | KV bandwidth, active seqs, quality |
| 4-bit KV | Up to ~4x smaller raw representation vs BF16 before metadata; speed unknown | End-to-end throughput and coding quality |
| Chunked prefill | Protects decode latency under mixed long/short workloads | Mixed p50/p95/p99 and total goodput |
| HIP Graphs | Helps only if launch overhead material | GPU trace, graph hit/fallback |
| AITER/fused kernels | May improve supported hot operators; local gain != model gain | Operator share and end-to-end A/B |
| Speculation | Helps when draft acceptance outweighs draft cost; can hurt high-batch throughput | Acceptance length, draft cost, total tok/s |
| 2–4 processes on one GPU | No assumed gain; often negative due to duplication/contention | Shared engine vs replicas at same HBM budget |
| DP replicas | Aggregate capacity may scale across independent nodes | Per-node + aggregate goodput and network costs |
| TP/EP/P-D | Model/topology dependent; no generic multiplier | Exact topology and communication trace |

Do not multiply speculative 1.2x gains. Most overlap on the same bottleneck. Isolate effects, then benchmark final joint configuration.

## Campaign gates and interactions

G0 provenance → G1 exact counters/workload → G2 one-engine baseline → G3 saturation curve → G4 runtime/kernel → G5 precision/KV → G6 batching/chunked prefill/cache → G7 graph/speculation → G8 shell/CPU/IO → G9 joint config → G10 60-minute soak + independent quality verdict.

Joint interactions after isolated tests: FP8 weights × AITER/GEMM; KV precision × attention backend × page size; prefix cache × deterministic prompts × cache-aware routing; chunked prefill × token budget × decode priority; HIP Graphs × static buckets × allocator; speculation × concurrency × batch; P/D × KV transfer × network; replicas × NUMA × memory contention.

## Benchmark manifest / receipt

Pin model revision and file hashes; tokenizer/template; engine commit; ROCm/driver/kernel; exact GPU SKU/UUID/VBIOS; CPU/RAM/NUMA/PCIe topology; quantization/KV dtype; flags; sequence/token limits; prompt/output distributions; task suite/evaluator; cache warm/cold; concurrency; seed; start/end; clocks/thermals/power; queue delay; TTFT/TPOT; prefill/decode/output/input tok/s; cache-served tokens; errors/retries/OOM/cancellations; GPU utilisation/HBM bandwidth; usage reconciliation; artifact hashes; accepted outcomes; cost/energy if metered. Verdict: PASS/FAIL/INCONCLUSIVE/NOT_RUN. Missing telemetry is UNKNOWN, never zero.

60-minute verdict separately reports mixed processed tokens, generated output, delivered coding output and accepted coding goodput. Require exact physical GPU UUID and continuous soak; do not extrapolate from short bursts.

## Existing project ownership map

| Existing asset | Reuse | Boundary |
|---|---|---|
| Miniature PR #94 | Parent mission, Mission DAG, leases, EventStore, Agent Floor, STOP, Decision Inbox, Inference Factory | Open Draft; docs/contracts do not mean hosted runtime deployed |
| Miniature PR #88 | MI300X runtime portfolio, INF-094..INF-100 framing | Open Draft/source candidate; re-audit exact head |
| Miniature PR #19 | Approval-gated MI300X benchmark harness | Draft; no hardware run; keep execution approval gate |
| Autoscaling/token-efficiency doc | Lifecycle, autoscaling, goodput | Extend; no second scheduler |
| Continuous parallel optimization loop | Parallel CPU work + serialized one-GPU experiments | Canonical experiment loop |
| MI300X fastest-path doc | Serving baseline and agent inference floor | Verify exact model/runtime |
| Editor runtime/portability doc | Browser vs remote GPU boundary | LAYA uses API/events; browser no GPU |
| Studious #702 | Tokenizer-aware retrieval | Reuse context reduction; evaluate quality |
| Studious #706 | Runtime event capture | Reuse event producers |
| Studious #713 | Performance diagnostics/fault injection | Reuse diagnostics |
| Studious #703/#723 | Read-only MCP handoff/SHA-bound RepoIntel capsule | Reuse provenance |
| Studious #684/#685/#686/#700 | Repo graph/query data plane | Reuse graph; no duplicate |

All PRs/source branches must be rechecked at exact SHA and are not assumed merged/deployed. Reuse existing INF-094..100: measurement/attribution, runtime/kernel, scheduler/batching, prefill/KV/context, speculation/precision, coding workload/evaluator, LAYA UI. Do not create a second work-package family.

## 100M/hour objective

100M/h is a qualification target, not a capability claim. Maintain three scorecards: (1) mixed processed tokens; (2) generated output tokens; (3) delivered coding output and accepted task/patch goodput. The 75/25 arithmetic implies 6,944 output tok/s plus 20,833 input tok/s. That mixed target is an experiment hypothesis, not established by peak FLOPs, HBM capacity or a generic prefill claim. If 15–22k decode tok/s is ever independently measured, it is 54–79.2M output tokens/hour, not 100M output/hour. More agents help only until saturation; beyond that they add queueing, KV pressure and waste.

## English execution charter for PR #94

> **Mission:** qualify 100M delivered coding-task output tokens/hour on one physical AMD MI300X for Inkling 2 Mini; research 300M/hour as an extreme stretch. Maintain separate prefill, cache, mixed-processed, generated-output, code-artifact and accepted-coding-goodput scorecards.
>
> **Method:** reuse INF-094..INF-100, the existing Inference Factory, Mission DAG, leases/fencing, EventStore, Agent Floor, STOP, Studious RepoIntel and runtime telemetry. First establish exact model/hardware/runtime provenance and request-to-task token attribution. Benchmark one shared serving engine, sweep concurrency and token budgets, find the saturation knee, then run controlled one-variable experiments across runtime/kernels, precision/KV, batching, prefill/cache, graphs, speculation, CPU/NUMA and shell scheduling. Maintain immutable manifests and an independent coding evaluator.
>
> **Parallelism:** parallelise research, code, offline tests, retrieval, UI and synthetic simulations in isolated worktrees. Serialize actual MI300X experiments behind one exclusive GPU lease and fencing token. Multiple processes on one GPU are not independent compute resources. Multi-GPU TP/EP/P-D requires verified same-host topology and measured communication.
>
> **Promotion:** assume no multiplier and never stack speculative gains. Promote only after matched baseline/candidate runs, task-quality non-inferiority, cost/energy accounting, 60-minute soak, exact GPU UUID, immutable receipts and independent review. Human approval required for spend, deployment and promotion. STOP must terminate the real process tree and prevent redispatch.
>
> **Non-goals:** no duplicate scheduler/router/cache/telemetry database/benchmark/RepoIntel/MCP; no fabricated numbers; no model download, GPU rental, spend, deployment or merge without explicit approval.

## Immediate next steps

1. Reconcile this catalogue with latest #94/#88/#19 heads and exact INF-094..100 ownership before dispatch.
2. Amend the old 30M/hour objective to 100M/h while preserving historical context.
3. Verify code-output attribution and usage reconciliation before claiming coding-token performance.
4. Build benchmark manifest and exclusive GPU lease gate before any live run.
5. Keep PR #94 Draft until implementation evidence and independent review pass.


## 2026-12-09 dynamic chip allocation addendum

Use the direct [MI300X dynamic resource factory and agent work order](MI300X_100M_CODING_OUTPUT_300M_STRETCH_DYNAMIC_RESOURCE_FACTORY_AGENT_DISPATCH_2026-12-09.md). It establishes the verified SPX/DPX/CPX resource sizes, the physical-GPU versus logical-partition accounting rule, DPX-first/CPX-fit gates, AMD Hyperloom optimization loop, Octave KV on gfx942, and a dynamic allocator for GPU compute, HBM/KV, prefill/decode, CPU, storage/network, queue and agent budgets. Hardware partition-mode changes are maintenance operations, not live per-request scheduling actions.
