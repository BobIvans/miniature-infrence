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

17. For DeepSeek V4.1-Flash-1017, start with the native DSpark path; do not assume legacy MTP, EAGLE or DFlash compatibility.
18. The current ROCm recipe uses a five-token DSpark block and disables adaptive verification; test adaptive verification only after the exact gfx950 build passes startup, correctness and stress gates.
19. Treat alternative draft models and learned draft methods as compatibility experiments, not interchangeable drop-in switches.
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


## 9. Goal graph and bounded recursive orchestration

A task DAG answers **how to execute a known objective**. It does not decide which objective matters next. Add a separate, evidence-driven goal graph above the task DAG.

Every goal node must declare:
- desired state and measurable outcome;
- current baseline, success threshold and deadline;
- parent goal, accountable owner and dependency evidence;
- permitted tools, data scopes and action classes;
- token, runtime, monetary and accelerator budgets;
- stop, escalation and rollback conditions.

The goal controller may propose new goals when measured signals change (for example, a regression in accepted-task rate or a new reliability failure). A deterministic validator must reject duplicate, cyclic, underspecified, out-of-scope or over-budget proposals before they enter the task DAG. LLMs propose and explain; the control plane admits, schedules and records.

Recursive orchestration is useful only when bounded. The root coordinator may create an epic coordinator, which may create task workers; it must not create an unbounded hierarchy. Enforce maximum recursion depth, fan-out, total live workers, retry count, lifetime, and a shared root budget. Child coordinators inherit constraints and cannot enlarge authority, spending or concurrency. A goal is not complete because an agent says it is complete; it is complete when its acceptance evidence is recorded.

Team self-assembly must use a versioned capability registry: role, supported tools, model/runtime compatibility, measured task quality, latency, cost, resource requirements and permissions. Select the smallest sufficient team, then expand only when a measured bottleneck or missing capability justifies it.

## 10. Pre-write intent, commitment and conflict resolution

Communication and file-scope warnings are not sufficient protection against concurrent edits. Before a worker can mutate a repository, require a versioned **ChangeIntent** bound to an exact base commit. It declares the task and goal, paths and symbols in scope, expected dependencies, operation classes, allowed tools, required tests, budget, expiry and accountable owner.

A deterministic admission service returns one of: **ADMITTED_PARALLEL**, **ADMITTED_SERIAL**, **DENIED**, or **NEEDS_REPLAN**. Unknown ownership, stale base state, unresolved overlap, missing code intelligence or authority ambiguity must fail closed. Scope growth requires a new intent version and fresh admission. At integration, verify the actual staged diff against the admitted intent; never trust the worker's self-reported changed-file list.

Use isolated worktrees and a single-writer integration queue in the first version. Same-file parallelism is a later optimization: allow it only where a structural analyzer and tests provide evidence that the resource regions are independent. A dependency edge is not automatically a write conflict, but semantic independence must be demonstrated rather than assumed.

Decisions, approvals, intent amendments, rejected alternatives and invalidations belong in an append-only commitment ledger. Do not implement consensus as an LLM vote or last-writer-wins. Resolve facts by provenance tier and explicit policy; preserve losing and unresolved claims as audit rows. Suggested precedence is: human-approved policy/decision, independently reproduced test or measurement, source-verified fact, then agent assertion. Recency alone must not overrule stronger evidence.

## 11. Experience learning and harness evolution

Separate four kinds of durable state:
1. **Working context:** current task prompt, active decode state and short-lived tool results.
2. **Semantic/code knowledge:** repository symbols, dependencies, exact source ranges and strategy ownership. Reuse the canonical Studious Pancake graph; do not create a second code graph.
3. **Episodic evidence:** plans, intent decisions, patches, failures, test results, reviewer findings, telemetry and accepted outcomes, all bound to hashes and provenance.
4. **Procedural skills:** reusable, versioned workflows promoted only after repeated success and independent evaluation.

A successful trajectory is a candidate lesson, not automatically a new skill. Promotion requires a clear applicability scope, reproducible steps, input/output contract, tests, provenance, maintainer and rollback path. Failed approaches should be retained with typed failure reasons so they are not rediscovered as if they were new.

Treat harness self-improvement as an offline experiment loop: **PROPOSE → ISOLATE → PROBE → COMPARE → PROMOTE or REJECT**. Candidate changes to prompts, role definitions, tools, context policies, routing or orchestration run in a disposable branch/environment. The candidate must beat the pinned baseline on a development set, preserve all protected invariants, and pass an evaluator-owned sealed holdout. The optimizer must never read or rewrite the sealed holdout. Every promotion is versioned and reversible. Never let a worker rewrite the active safety policy, evaluator, budget governor or shutdown path.

## 12. Context integrity, containment and halt authority

Context compaction is a lossy transformation, not a policy store. Keep immutable system constraints, task intent, tool permissions, approval state and financial safety rules outside the compactable conversation history. Re-inject the relevant constraints at every tool/action boundary and have a deterministic policy gate enforce them. Summaries must retain source references and hashes; any dropped or uncertain safety constraint blocks the affected action.

A trajectory-level coherence monitor may flag contradictions such as an agent identifying a blocker and proceeding anyway. Treat this as a risk signal for review or escalation, not as the security boundary and not as an autonomous override.

Halt authority must live outside worker processes and outside the recursive agent hierarchy. An external supervisor must be able to stop new dispatch, revoke worker/tool credentials, block egress and terminate isolated workers without asking agents to cooperate. High-impact actions require prospective authorization before the side effect, not a check after it. A worker cannot edit, disable or broaden the authority of the supervisor.

Keep workers least-privileged and isolated. Never place production signing keys or unrestricted financial credentials in model context, worker containers or ordinary tool environments. A human-in-the-loop checkbox is not a control: approval must be enforced at the service that performs the sensitive action.

## 13. Budget, observability and useful-work economics

Budget is a hierarchy: root objective → epic → task → agent → model/tool call. Reserve capacity for independent evaluation, integration, incident recovery and final verification before allocating the rest to implementation. A deterministic governor enforces hard limits for tokens, wall time, concurrency, GPU time, API spend and tool calls. It may reallocate genuinely unused budget using measured priority and marginal accepted-task yield, but never by trusting an agent's self-reported confidence alone.

Track input, cached-input, output, reasoning, code-output and tool tokens separately. Record per-task and per-agent compute time, queue time, retries, cost and accepted outcome. Stop dispatch when a hard limit is reached; do not rely on agents voluntarily stopping.

Use correlated traces and durable events. At minimum, connect run_id, goal_id, task_id, parent_task_id, agent_id, intent_version, model_id, tool-call ID, repository base/head SHA, artifact hashes and evaluator receipt. Capture causal parent/child relationships across coordinator, worker, model, retrieval, tool, reviewer and integration spans. Redact secrets and avoid exporting raw prompts/tool payloads by default.

OpenTelemetry GenAI agent conventions are a useful evolving vocabulary, not yet a substitute for our versioned event schema. Deterministic replay means replaying recorded tool/environment outputs and decisions. Re-running a stochastic hosted model is not guaranteed to reproduce the same completion; label recorded-response replay separately from model re-execution.

Do not optimize for the number of spawned agents. One GPU is a shared decode bottleneck: admitted sessions, active decode streams, queue time and useful-task completion are different measures. Report quality-qualified tasks/patches per hour and per dollar alongside output TPS, code-output TPS, accepted-task rate, regression rate and p90/p99 latency. More agents are beneficial only while their additional accepted work exceeds contention, context duplication and integration cost.

## 14. Web3 and flashloan-specific qualification

The general coding swarm and the financial execution system are separate trust domains. The swarm may inspect, test, simulate and propose changes. The canonical Studious Pancake strategy, evidence, simulation and lifecycle owners remain authoritative; do not create a second market database, strategy graph, execution engine or signer.

For every DeFi strategy, the evaluation plan must cover at least:
- protocol and token semantics, decimals, fee-on-transfer/rebasing behavior and rounding;
- flashloan callback/authentication, repayment and reentrancy invariants;
- oracle manipulation, stale data, liquidity and lender/venue availability;
- quote-to-inclusion drift, slippage, gas, priority fees, revert cost and nonce contention;
- adversarial ordering/MEV competition, private/public order-flow assumptions and block inclusion latency;
- chain reorgs, stale RPC state, provider disagreement and replay/duplicate submission;
- bridge, upgrade, pause, access-control and dependency failure modes where applicable.

Test against pinned local forks, deterministic offline replay and adversarial execution scenarios before any paper qualification. Profitability must be net of gas, lender fees, tips, failures and realistic execution latency; a successful simulation is not proof of executable profit. The current safety boundary remains read-only research and simulation: no autonomous signing, sending, borrowing, deployment, withdrawal, spending or live-trading authority.

## 15. Acceptance objective: useful work, not swarm size

The factory's product metric is **verified useful work under a measured resource budget**. Report separately:
- sustained committed output TPS and committed code-output TPS;
- active decode concurrency and total admitted sessions;
- accepted tasks and accepted patches per hour;
- first-pass acceptance, regression and rework rates;
- independent-evaluator pass rate and reproducibility;
- cost and GPU seconds per accepted task/patch;
- median and tail latency from task admission to accepted result.

Run paired solo-versus-swarm trials on the same frozen tasks, model/runtime, context, tools, budget and evaluation set. A swarm configuration is promoted only when its quality/cost or throughput advantage is reproduced without weakening safety, correctness or integration gates. No agent count or token-volume figure is a substitute for this evidence.


## 16. Token economy, cache-aware execution and reusable code

The objective is **lowest measured cost per independently accepted result**, not the shortest prompt or fewest visible tokens in one request. Input tokens, cached input, uncached prefill, output, tool work, GPU residency and the number of subsequent agent steps all contribute to end-to-end cost.

### 16.1 Preserve cache value before compressing context

- Keep stable, versioned policy, role instructions and common tool metadata in a stable prefix when the serving/provider cache supports exact-prefix reuse.
- Put per-task and per-turn data in a variable suffix. Avoid needlessly reordering or regenerating the common prefix on every turn.
- Route a long-lived session to a replica with reusable KV state when the measured transfer/recomputation trade-off justifies affinity.
- Treat prompt caching, in-process KV reuse and remote/shared KV transfer as different mechanisms with different security and accounting.
- Never assume that shorter prompts are cheaper. Measure cached and uncached input separately and count all extra tool/model turns caused by compression.
- Tool discovery should use progressive disclosure: a small stable capability index, then the selected tool's full schema only when required. Keep high-frequency schemas stable when prefix reuse wins; do not rewrite the catalog every turn merely to reduce its nominal size.

### 16.2 Asynchronous progressive compaction

Synchronous whole-history replacement can stall the agent and invalidate reusable prefix state. Evaluate a background compactor that:
1. selects completed trajectory segments, not the live in-progress tail;
2. writes indexed summaries with exact source/artifact references;
3. verifies coverage, preservation and faithfulness;
4. appends a versioned summary segment without rewriting protected policy;
5. leaves the active tail and authoritative task/intent/budget state intact.

The CompactionBench/APEC work is a research pattern to reproduce, not a dependency or a universal guaranteed saving. Compare no compaction, synchronous compaction and asynchronous progressive compaction on persistent repository-evolution tasks. Measure task quality, output and cached/uncached input, KV reuse/evictions, foreground latency and total accepted-task cost.

### 16.3 Agent-native code primitives, not just repository summaries

A repo skill explains how to use a tool or codebase. A reusable code primitive is stronger: executable implementation plus a typed interface, dependency closure, licence/provenance, supported versions, tests, permissions and known failure modes.

Build a searchable primitive catalogue from the components we actually qualify. Retrieval should return a small capability record first; fetch the code and dependency closure only for a task that needs it. Adapt a primitive to the target repository and resolve interface conflicts under tests. Do not copy or vendor a component just because it was retrieved.

The LEGO/CodeFace paper is a research blueprint for this pipeline; the numerical improvements in its paper are not assumed to transfer to this repository. No production-ready CodeFace dependency is selected by this strategy.

### 16.4 Counterfactual role and stage value

Measure the incremental value of a role or workflow stage using matched task replay, leave-one-role-out trials or carefully selected counterfactual skips. This identifies redundant agents and expensive steps that do not improve acceptance.

Use the evidence to optimize role composition and optional low-risk stages. Do not skip required tests, security reviews, independent evaluation, protected policy checks or integration gates based on an LLM's confidence. Contribution scores inform routing and staffing; they do not grant permissions or create a token/reward economy.

### 16.5 Memory and toolchain integrity

Before memory consolidation, verify coverage, preservation and faithfulness against source-backed records. Preserve speaker/source attribution, timestamps, hashes and unresolved conflicts. A candidate memory update that adds unsupported content or loses protected facts is rejected.

For local integration feedback, nektos/act may replay supported GitHub Actions workflows in Docker. It is an acceleration for developer feedback, not proof of equivalence to every hosted GitHub runner. Canonical CI and clean-checkout evaluator results remain required.

### 16.6 Model routing without single-GPU thrashing

Route deterministic or mechanical operations to scripts and static analysis first. Choose model strength by measured task class, expected quality uplift, remaining budget and latency. Escalate after concrete triggers such as failed tests, unresolved reviewer disagreement or missing evidence.

On a single accelerator, do not load/swap several large models per task without measuring weight residency, cold-start, lost KV cache and throughput. Start with one pinned serving lane; add model tiers only when a controlled experiment shows a lower cost per accepted result.

### 16.7 External-agent trust

Internal worker identity is issued by the factory control plane. External A2A agents require authenticated transport, verified server identity, signed AgentCard where used, capability-bound short-lived grants, endpoint validation, revocation and adversarial protocol tests. Blockchain identity/reputation is optional for an open external agent marketplace, not a requirement for a private worker fleet.


## 17. Formal control verification and evaluator test strength

A large agent fleet multiplies the number of possible event orderings. Model-check critical state machines before scaling: ChangeIntent admission, leases/fencing, budget inheritance, worker restart, cancellation, out-of-band halt and single-writer integration. Use TLA+/TLC to explore bounded state spaces and record assumptions, invariants, liveness properties and counterexample traces.

A model-checking result is evidence about the model, not an automatic proof that runtime code conforms. Convert important model transitions and counterexample classes into concurrent runtime tests and fault-injection cases.

Do not trust test count or line coverage alone. The evaluator should use mutation testing, property-based tests, metamorphic relations and differential oracles to determine whether tests catch meaningful defects. Implementation agents do not own protected mutation operators or hidden evaluator cases. Report surviving/equivalent mutants and test gaps; do not quietly discard them.
