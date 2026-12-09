# MI300X 100M Coding-Output / 300M Stretch — Dynamic Resource Factory and Agent Dispatch

**Date:** 2026-12-09  
**Parent:** Miniature PR #94 — `CC-MASTER-2026-12-04`  
**Status:** Engineering decision and no-spend agent work order. This document does not authorize hardware repartitioning, model downloads, GPU rental, live benchmarks, deployment, merge or profile promotion.

## 1. Mission and non-negotiable metric

The primary engineering target is **100,000,000 delivered coding-task output tokens per hour** on one physical AMD MI300X. This means model-generated completion tokens attributed to eligible coding TaskSpecs and delivered exactly once. It does not include prompt, prefill, cache-reused input, rejected speculative drafts, retries, duplicated streams, tool payloads or abandoned output.

- 100M delivered coding-task output tokens/hour = **27,777.78 output tokens/s**.
- **300M delivered coding-task output tokens/hour = 83,333.33 output tokens/s**, an extreme research stretch, not a forecast and not currently supported by a reproduced MI300X Inkling result.
- The historic 30M coding-output/hour gate = 8,333.33 output tokens/s; it remains a useful qualification step, not evidence that 100M or 300M is feasible.
- Mixed processed tokens (uncached prefill + delivered output) remain a separate diagnostic. They must never be substituted for generated coding output.
- Cached logical input is reported separately from newly computed prefill. Code-artifact tokens (tokens in actual patch/file spans) are stricter than coding-task completion output and must also remain a separate scorecard.
- Accepted patches/tasks per hour, test pass rate, regressions, rework, cost per accepted task and operator interventions are quality/goodput metrics, not token counters.

**Honesty gate:** published Seekr MI300X/Inkling measurements report about 1,190.9 shared-window decode output tokens/s at concurrency 8 and 122.2 end-to-end output tokens/s for a long-prompt workload. The 100M output-only goal is about 23.3× the former and about 227× the latter; 300M is about 70× and 682× respectively. These are comparison ratios between distinct published metrics, not a forecast. Our first duty is to reproduce, profile and find the true bottleneck. A claim that 100M is already “probable” or that 300M is “achievable” is not justified by these data.

## 2. Hardware truth: MI300X is partitionable, not eight independent cards

AMD documents the following bare-metal MI300X layouts:

| Mode | Logical devices | Resources per logical device | Primary use |
|---|---:|---:|---|
| SPX + NPS1 | 1 | 304 CU, 192 GB HBM | Large unified model; initial baseline |
| DPX + NPS2 | 2 | 152 CU, 96 GB HBM | Two isolated replicas or prefill/decode experiment |
| CPX + NPS4 | 8 | 38 CU, 24 GB HBM | Fine-grained partition scheduling when each workload fits |

Sources:
- AMD MI300X partition overview: https://instinct.docs.amd.com/projects/amdgpu-docs/en/latest/gpu-partitioning/mi300x/overview.html
- AMD SMI partition concepts and API: https://rocmdocs.amd.com/projects/amdsmi/en/latest/conceptual/partition.html
- ROCm 10.2 partition support matrix: https://rocm.docs.amd.com/en/latest/about/release-notes.html

Important constraints:
1. Eight CPX logical devices share the same physical GPU package, HBM system, board power, thermal budget and PCIe bandwidth. They are not eight independent MI300X cards.
2. CPX exposes 38 CU and 24 GB per partition. The Seekr row-FP8 artifact is about 29 GB and cannot be loaded as a complete independent replica into a 24 GB CPX partition. The upstream Inkling artifact is reported at about 20 GB, but runtime, activations, KV and safety headroom still have to fit; its ROCm compatibility is not established by its size.
3. DPX offers 96 GB per logical device and is the more plausible first partitioned-replica test for the 29 GB ROCm artifact. Two replicas may still contend for total physical HBM bandwidth, power and thermal capacity; measure aggregate throughput, not per-worker peaks.
4. P2P availability between XCDs does not prove that a particular inference engine, connector or P/D serving stack supports the desired intra-card KV transfer.
5. The benchmark must group logical partitions by the **physical GPU socket/BDF**, not count partition UUIDs as separate physical cards. ROCm 7+ may expose a UUID per partition; partition ID, HIP ID and shared physical BDF/socket are required for accurate attribution.
6. Partition layout is a configuration for an experiment epoch, not a per-request dynamic knob. AMD requires the physical GPU to be idle before partition changes; memory partition changes require stopping GPU processes and reloading the amdgpu driver. The reload affects the GPU hive. The optimizer must never change partition mode itself.
7. Never compare a single SPX run with a partitioned run while counting the partition devices as extra physical GPUs. Report one physical card, its mode and all child partitions.

### Consequence for the proposal

- **Reject:** “eight CPX instances = eight full GPUs” or “eight independent full-HBM model copies”.
- **Test:** SPX baseline; then DPX two logical partitions; then CPX only where the exact model and runtime fit inside 24 GB per partition.
- **Reject:** 2–3 extra server processes in SPX as the default. Test them only as a control after proving CPU scheduler saturation. Prefer actual hardware partitioning experiments when the firmware/driver exposes the documented mode.
- **Do not:** switch SPX/DPX/CPX live during an inference session or allow an agent to run privileged `amd-smi partition --set` / driver reload commands.

## 3. Ranked technical route

The ranking below is an experiment order, not a promise that effects multiply. Each candidate must win a matched benchmark and the coding-quality gate.

### P0 — Establish the model/runtime/measurement baseline

1. Reproduce the pinned Seekr ROCm vLLM Inkling profile on SPX/NPS1.
2. Verify model revision and weight hashes, row-FP8 conversion manifest, tokenizer/template, vLLM branch/commit, ROCm/driver/PyTorch/container, gfx942 and physical GPU identity.
3. Use the existing PR #19 benchmark implementation. Add a strict one-second probe only through verified monotonic engine token counters or exact timestamped token events. The existing completion/drain trial is not a one-second sampler.
4. Sweep the established profile at concurrency 1, 4 and 8 before increasing any batch or sequence limit.
5. Retain the prior profile as rollback baseline. Missing/unknown counters are UNKNOWN, never zero.

### P0 — Use ROCm Hyperloom as the optimization researcher, not as the source of truth

AMD's Hyperloom is a real MIT-licensed agentic optimization system with MI300X compatibility and vLLM/SGLang integrations. Its published result table includes a reported +314% output tok/s result for Qwen3-32B-FP8 on MI300X at concurrency 4 against an untuned Triton default. That is a high-priority clue, not an Inkling result.

- Audit exact Hyperloom release/commit, supported ROCm/container combinations, installation footprint, tool permissions, sandboxing, session artifacts and rollback behaviour.
- Use its prelude/baseline → profile → targeted change → coordinator benchmark → correctness validation → sweep → report pattern.
- Model agents may propose candidate flags/patches/kernels. A deterministic benchmark coordinator measures gains; the model never scores its own optimization as accepted.
- Start with source audit, offline config validation and simulated receipts. A real Hyperloom run requires a compatible MI300X host, pinned dependencies and separately approved hardware/model execution.
- Keep Hyperloom partition control disabled. Its own environment documentation states it does not set the AMD partition mode because changes are privileged and disruptive.

Sources:
- https://rocm.docs.amd.com/projects/hyperloom/en/latest/
- https://github.com/AMD-AGI/Hyperloom
- https://github.com/AMD-AGI/Hyperloom/blob/main/docs/compatibility.rst
- https://github.com/AMD-AGI/Hyperloom/blob/main/docs/reference/environment-variables.md

### P1 — Test DPX multi-replica packing before CPX

Compare:
- SPX: one engine process / one unified device.
- DPX: two logical devices; one process per partition, same model artifact and request distribution.
- SPX: two processes as a negative/control comparison only, to isolate whether CPU scheduler process serialization is actually a bottleneck.

Record total physical-card output TPS, delivered coding tokens, HBM use, per-partition utilization, HBM bandwidth if available, queue wait, TTFT/TPOT, error/retry rate and evaluator quality. The experiment must not claim “2×” simply because it has two workers. Check aggregate throughput after duplicate weights and runtime buffers.

### P1 — CPX eight-partition experiment, gated by exact memory fit

Only proceed after a preflight proves each assigned workload fits the target 24 GB partition with model weights, runtime, graph buffers, activations, KV allocation and safety headroom.

- Start with 1, then 2, then 4, then 8 logical partitions; do not jump directly to eight.
- Prefer smaller helper/coder models or a verified artifact that actually fits. Do not try to place the 29 GB Seekr row-FP8 artifact independently in each 24 GB partition.
- Test a compact Inkling artifact only after ROCm kernel and numerical correctness are independently verified.
- Keep the physical-GPU lease and shared power/HBM constraints at the parent level; child partitions are sub-leases, not separate cards.
- Measure total physical-card throughput and accepted coding goodput. Partition count is not the numerator.

### P1 — KV capacity and prefix reuse

**Octave KV is a strong MI300X candidate.** The vLLM RFC documents native gfx942 MFMA prefill/decode kernels and a one-MI300X Qwen3.8-27B experiment: `octave_k3v3` held about 7.0M KV tokens vs 3.6M for AITER FP8; the 128K capacity comparison was about 53 vs 27 requests. The same report says one-request decode matched AITER FP8. This demonstrates capacity potential on MI300X, not guaranteed Inkling speedup.

- Test `--kv-cache-dtype octave_k3v3` only with a pinned vLLM build containing the gfx942 kernels.
- Verify Inkling head sizes, local/global attention paths, looped-layer KV semantics and numerical behavior.
- Compare task quality, tool-call correctness, long-context recall and cache eviction—not GSM8K alone.
- Run prefix caching cold/warm A/B with fixed prefixes and a changed-prefix control. It primarily reduces repeated prefill; it is not free HBM lookup and is not an output decode multiplier.
- Audit LMCache's current ROCm wheel/runtime compatibility before enabling CPU/NVMe KV offload. Offload is for inactive/reused sessions and must be measured against transfer overhead.

Sources:
- https://github.com/vllm-project/vllm/issues/59773
- https://github.com/vllm-project/vllm/pull/59774
- https://docs.lmcache.ai/getting_started/installation.html

### P2 — P/D disaggregation and DP/EP alternatives

- P/D separation is a **candidate topology**, not an assumed 2.5× single-card win. Published gains on 8-GPU nodes cannot be transferred to one MI300X.
- First model prefill/decode interference using traces and an offline discrete-event simulator.
- Then test a real DPX partitioned prefill/decode arrangement only if the serving engine and KV connector support the exact intra-card path. Include KV transfer bytes, latency, bandwidth, memory copies and duplicated weights.
- ATOM + Mooncake/MORI-IO is a relevant ROCm P/D ecosystem path, but the exact Inkling/MI300X recipe must be verified before selecting it over the pinned vLLM baseline.
- DP+EP versus TP is a separate architecture experiment. Multi-MI300X DP8+EP8 results are not one-card evidence; measure all-to-all, duplicated weights, KV and aggregate physical-card goodput.

Sources:
- https://github.com/ROCm/ATOM
- https://github.com/kvcache-ai/Mooncake
- https://github.com/ROCm/ATOM/tree/main/docs

### P2 — Adaptive scheduling and additional kernel work

Build deterministic telemetry-driven policies before RL:
- queue class/deadline admission (interactive vs background coding batch);
- prefix-aware routing to preserve cache locality;
- token-budget and max-active-sequence adaptation;
- KV headroom admission and eviction;
- tokenizer/CPU thread allocation;
- prefill/decode queue balancing;
- thermal/power/clock backpressure;
- GPU lease handoff and STOP/reap.

Use simulation and shadow mode to calibrate thresholds. Consider RL/bandit optimization only after a labelled dataset of workload states and measured action outcomes exists. ViSched-style multi-GPU RL routing is a research reference, not a direct one-chip implementation. Do not make live partition changes part of the controller.

AITER, HIP graphs, compile levels, MonoKernel and model-specific kernels are profile candidates selected from traces. Weave, speculative-speculative decoding, DFlash, TurboQuant, KIVI and unverified “megakernel” switches remain research-only until the exact gfx942 + Inkling code path, tests, license and end-to-end gain are established.

## 4. Dynamic Resource Allocator — required contract

The system must allocate **resource budgets**, not merely count agents. Reuse Miniature's existing Mission DAG, scheduler, lease/fencing, EventStore, Agent Floor, Decision Inbox and STOP. Do not add a second scheduler or telemetry database.

### Topology model

`PhysicalGpu → Partition[] → EngineReplica[] → Queue[] → Request/TaskSpec[]`

Every logical partition references one physical GPU identity and contains:
- partition ID, logical GPU UUID/HIP ID, XCD/XCC set, accelerator mode, memory mode;
- partition CU count and visible HBM range/capacity;
- device and partition metrics with source and timestamp;
- parent physical GPU BDF/socket identity;
- lease ID/fencing token and engine process identity.

Physical-board power, thermal, PCIe and HBM limits are parent constraints, not independently multiplied by the number of logical partitions. AMD SMI may report device-wide metrics only on the primary partition; collect per-partition XCP metrics and physical-device metrics separately.

### Allocator state and actuators

| Resource dimension | Observable state | Allowed software actuator |
|---|---|---|
| GPU compute | per-partition utilization, clocks, stalls where supported | choose partition/engine, cap active sequences, change queue shares |
| HBM / KV | used/free bytes, KV tokens, block pressure, eviction, OOM | admission, KV budget, max context, cache/offload policy |
| Prefill/decode | phase-specific queue and service rates, TTFT/TPOT | queue weighting, chunk budget, candidate P/D placement |
| CPU | scheduler/tokenizer/serialization time, cores, RAM | worker/thread quotas, batching, serialization and tokenizer policy |
| Storage | model/cache IO, artifact persistence and latency | prefetch, cache tier, checkpoint/log budget |
| Network | NIC/RDMA state and transfer rates when present | route only over verified transport; rate-limit transfer |
| Agent slots | ready/busy/blocked workers, task DAG and path locks | bounded worker admission and work stealing |
| Budget/attention | provider spend envelope, review queue, operator pending decisions | budget caps, notification coalescing, decision escalation |

### Control loop

1. **Observe:** ingest timestamped physical and partition topology/telemetry, exact engine usage, queue state, model/config hashes and agent/task events.
2. **Estimate:** calculate per-profile saturation, queue service rate, HBM/KV headroom, latency risk, model fit and accepted-goodput prediction with confidence intervals.
3. **Plan:** generate a small set of bounded candidate allocations; use deterministic heuristics first. Enforce physical-card power/HBM caps and per-task budgets.
4. **Admit:** assign a physical-GPU parent lease and partition child lease; reject stale fencing tokens and overlapping exclusive experiments.
5. **Execute:** apply only allowlisted serving controls (queue priority, concurrency, batched-token budget, engine replica selection, CPU/thread limits). Hardware mode changes are not a normal runtime action.
6. **Evaluate:** use a matched workload, one-variable comparisons, independent coding evaluator and durable receipt.
7. **Promote/rollback:** retain immutable prior profile; promote only after correctness, quality, latency, capacity and cost gates pass.

Unknown telemetry remains UNKNOWN. No dynamic controller may trade safety, coding quality, STOP or a fixed spend cap for headline throughput.

## 5. Direct agent work order for the current PR stack

Use the existing mission and role IDs. Do not invent a second swarm manager, task ledger, scheduler or benchmark. M1-000 is the sole integration writer; M1-008 is the independent evaluator. Start with **up to five bounded workers** on disjoint worktrees and path claims. If the host cannot spawn actual subagents, report this and run the audit sequentially—never fabricate sessions.

| Worker lane | Immediate no-GPU task | Existing owner / target | Evidence returned |
|---|---|---|---|
| A — Benchmark and GPU identity | Audit PR #19; add physical-socket vs logical-partition topology; make AMD SMI evidence CPX-aware; retain one physical GPU as acceptance unit | Existing MI300X benchmark PR #19; INF-094/INF-100 ownership after audit | Unit tests for SPX, DPX, CPX; exact physical identity; one-second metrics semantics; receipt schema |
| B — Dynamic allocator | Audit existing scheduler/lease/GPU node code; design resource vector and partition sub-lease contract; implement offline simulator and deterministic admission policies | Miniature PR #94; existing INF-098/INF-100 and scheduler owners | Schema/contract, event flow, trace simulator, fairness/backpressure tests |
| C — Hyperloom and runtime research | Audit Hyperloom repo/compatibility, vLLM, ATOM, SGLang, Mooncake, LMCache and Octave KV; pin exact capabilities by model/GPU/runtime | Inference Factory owners; do not fork or add deps before evidence | Capability matrix: MI300X verified / other GPU only / model-specific / unverified; proposed profile diffs |
| D — Chrome/Node Agent | Extend GPU node panel and typed Node Agent contract to show physical card, partition topology, per-partition queues/resources, lease, alerts and STOP | Existing Command Center UI and Node Agent owners | UI backed by fixture/event contracts; reconnect and partition aggregation tests |
| E — Coding metric / evaluator | Verify delivered coding TaskSpec output attribution, exactly-once token accounting, code artifact extraction and independent task quality | Existing accounting/evaluator/RepoIntel owners | Counter reconciliation tests, held-out coding suite and accepted-goodput report |

### Integration boundaries

- PR #19 remains the owner of the actual MI300X benchmark implementation. PR #94 owns the master orchestration/UI/allocator contracts and tracks the linked benchmark changes.
- The coordinator must inspect the current branch heads and path ownership before delegating; open PR code is not merged or deployable evidence.
- Build offline fixtures and simulator now. A real GPU, Hyperloom optimization run, model download, driver/partition change, provider rental or spend requires separate explicit owner approval.
- All worker patches return immutable Patch Bundles to M1-000. No worker writes directly to the parent PR head.
- The GPU lease protects the entire physical MI300X. Partition child leases do not authorize overlapping whole-card benchmark runs.

## 6. Gate order and definition of done

| Gate | Exit condition |
|---|---|
| G0 — Evidence and ownership | Source provenance, model artifact, engine/ROCm matrix, PR ancestry and paths pinned; every claim marked verified/third-party/unverified |
| G1 — Topology truth | SPX/DPX/CPX discovery correctly reports one physical GPU plus logical partitions; no partition-count inflation |
| G2 — Offline shell/allocator | Typed node contract, parent/child leases, fencing, STOP, EventStore and deterministic resource simulator pass |
| G3 — Strict one-second probe | Trustworthy engine counters or timestamped token events; post-window drain excluded; repeated EARLY_SIGNAL receipts |
| G4 — Baseline and engine profile | Exact Inkling artifact loads and passes coding/tool correctness on MI300X; sustained trials and resource telemetry reproducible |
| G5 — Optimization sweep | Hyperloom/AITER/Octave/cache/DPX/CPX/P-D candidates compared one variable at a time; each accepted change has an immutable matched receipt |
| G6 — Coding-output target | 30M then 100M eligible delivered coding-task output tokens over exact 3,600-second windows on one physical MI300X UUID, with frozen held-out quality and no hidden fallback/restarts |
| G7 — 300M stretch review | Only after a validated 100M result: assess whether 300M output TPS is physically/operationally credible; otherwise record the measured ceiling and stop extrapolating |

**The current first job is not “start eight workers.” It is: make the runtime topology measurable, make the benchmark honest, make the allocator controllable, then let agents search and test the best configuration.** This makes CPX/DPX, P/D, KV compression and Hyperloom candidates available without prematurely hard-coding them as the winning answer.

## 7. Primary references

- AMD MI300X partition overview: https://instinct.docs.amd.com/projects/amdgpu-docs/en/latest/gpu-partitioning/mi300x/overview.html
- AMD SMI partition API, socket/partition identity and operational requirements: https://rocmdocs.amd.com/projects/amdsmi/en/latest/conceptual/partition.html
- AMD ROCm 10.2 supported partition configurations: https://rocm.docs.amd.com/en/latest/about/release-notes.html
- AMD ROCm Hyperloom docs: https://rocm.docs.amd.com/projects/hyperloom/en/latest/
- AMD-AGI Hyperloom source and measured workload table: https://github.com/AMD-AGI/Hyperloom
- vLLM Octave KV RFC/MI300X measurements: https://github.com/vllm-project/vllm/issues/59773
- ROCm/ATOM P/D serving: https://github.com/ROCm/ATOM
- LMCache ROCm installation matrix: https://docs.lmcache.ai/getting_started/installation.html

**Safety:** preserve `production-ready-default-off`, `live_enabled=false`, `sign_enabled=false`, `send_enabled=false`, `execution_authority=NONE`. No keys, signing, transactions, borrowing, spending or deployment. No GPU partition changes or provider operations without a separate explicit approval.
