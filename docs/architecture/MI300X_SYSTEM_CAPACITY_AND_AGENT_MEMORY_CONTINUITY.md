# MI300X System Capacity and Agent Memory Continuity

**Date:** 2026-12-10  
**Status:** Proposed engineering direction linked to Task 003; not an implementation or hardware qualification.  
**Scope:** One physical MI300X (gfx942) serving Inkling 2 Mini and a bounded pool of long-running coding agents.  
**Owners:** Miniature control plane and inference factory; Studious Pancake remains the canonical RepoIntel owner.

## 1. Design objective

Maximize the useful, quality-qualified work produced by the whole system, not only GPU peak TPS or the number of open agent sessions.

The complete path is:

Client/agent → network or local IPC → API gateway → tokenizer/detokenizer → request queue/scheduler → CPU runtime threads → ROCm/HIP launch → GPU compute/HBM/cache → sampling/streaming → agent tool loop.

Measure the host-to-device and persistent-state path as well: model loading, pinned memory, offload, artifact storage, checkpoint reads and context reconstruction.

Two independent schedulers are required:
- Agent scheduler: which logical task/worker may proceed, based on dependencies, leases, budgets and capability.
- Inference admission scheduler: which model requests may enter the single GPU server, with bounded decode concurrency, deadlines, cancellation and backpressure.

Thousands of logical tasks do not mean thousands of simultaneous GPU generations. Tool-waiting, CI-waiting, research and CPU-only agents may progress without holding active GPU KV or a full model prompt.

## 2. MI300X platform qualification before kernel tuning

Before optimizing model flags, record an immutable host/GPU fingerprint:
- host SKU, CPU/socket/core/SMT topology, CPU frequency/governor, RAM size/channel population/speed and available memory bandwidth;
- BIOS/firmware, OS/kernel, IOMMU/ACS, Above-4G decoding, PCIe BDF, generation, width and negotiated link;
- ROCm/driver/PyTorch/compiler/container, GPU UUID, gfx942 identity and HBM bytes;
- GPU compute and memory partition modes (SPX/DPX/CPX and NPS1/NPS2/NPS4 as supported);
- GPU-to-CPU NUMA distance, CPU and helper-thread affinity, memory placement;
- NIC/network path, local IPC, storage, model artifact loading path;
- GPU clocks, power, temperature, throttling and error/reset counters where exposed.

Do not apply generic server BIOS or sysctl changes blindly. AMD notes that NUMA auto-balancing can help or hurt according to workload and memory placement; compare baseline and changed settings with matched runs. HIP_FORCE_DEV_KERNARG=1 is already the default in current ROCm releases from 6.2, so verify effective settings instead of assuming it is a new optimization.

### 2.1 CPU, RAM, NUMA and PCIe

Measure tokenizer/detokenizer CPU time, HTTP parsing/serialization, Python/frontend overhead, sampling, structured-output validation, stream flush cost, CPU run queue, context switches, page faults, CPU frequency and NUMA-local versus remote DRAM access.

Measure pageable and pinned host memory, transfer sizes, H2D/D2H throughput and latency, PCIe link width/speed, DMA overlap and Unified Memory/page migration. Separate cold model loading and checkpoint staging from steady-state token generation.

Use rocm-bandwidth-test or an equivalent pinned microbenchmark to capture actual CPU↔GPU bandwidth and NUMA distance. Use ROCm Systems Profiler to correlate CPU functions, process/thread memory, page faults, context switches, GPU utilization, clocks and temperature with the request timeline. Use ROCm Compute Profiler/rocprofiler for GPU counters and operator hotspots. Since hardware counters may require multiple application passes, use deterministic replay or an isolated profiling run; do not profile concurrently with the headline soak.

Host RAM is not extra HBM. Any model/KV offload must account for host DRAM → PCIe → HBM traffic, NUMA placement, pinned-memory costs, stalls and end-to-end benefit. Keep offload disabled unless a measured capacity bottleneck justifies it.

### 2.2 HBM partition modes

Use the whole-device profile as the initial Inkling baseline. AMD documents SPX + NPS1 as one logical GPU with one unified 192 GB HBM pool. CPX + NPS4 creates logical XCD slices with much smaller local HBM allocations (24 GB exposed to an individual CPX device in the documented layout), a mode intended for small models that fit within a slice.

Inkling's converted checkpoint is approximately 29 GB before runtime allocations. A single 24 GB CPX slice is therefore not a candidate for the full Inkling service plus KV/workspace memory. Keep SPX/NPS1 for the whole-model baseline. Treat CPX/NPS4 only as a separate experiment for smaller specialist models or partition-local services; it does not turn one MI300X into eight full-memory GPUs.

Profile HBM consumed by weights/scales, graph pools, workspaces, activations, temporary GEMM buffers, allocator fragmentation, KV, convolution state, prefix-cache residency, eviction/preemption, DSpark and free headroom under concurrency and long-context spikes.

## 3. Inkling-specific memory and kernel accounting

Inkling is not an ordinary 24-layer transformer for cache accounting. Its loop core runs three passes. The vLLM architecture article describes 48 KV caches and 48 convolution-state caches across the repeated core passes; later passes also read messages from preceding passes.

Expose, where the serving backend allows:
- bytes and cache blocks per attention layer and loop pass;
- KV tokens/blocks by request and context length;
- convolution-state bytes and allocation lifecycle;
- per-pass message-read/controller time;
- loop-core expert/attention/GEMM kernel time;
- prefix-cache reuse across pass-specific caches;
- actual attention backend and whether a proposed cache-layout flag applies to it.

Do not assume generic vLLM cache flags work on the custom Seekr Inkling fork. AMD's shuffled AITER KV layout guidance applies to specific high-concurrency MHA paths; verify that the exact Inkling configuration uses the compatible AITER FA implementation before testing it.

## 4. End-to-end profiling waterfall

Every profile should attribute wall time and bytes to:
1. request ingress, network/IPC and queue;
2. tokenization and context preparation;
3. scheduler/admission and batch formation;
4. CPU launch path and HIP graph dispatch;
5. prefill;
6. decode, separated by model component and loop pass;
7. MoE routing, expert gather/sort and grouped GEMM;
8. attention and cache read/write;
9. sampling, structured output, detokenization and response streaming;
10. tool execution and agent wait time.

Classify the dominant regime as compute-bound, HBM-bandwidth-bound, cache-capacity-bound, transfer-bound, kernel-launch-bound, CPU/frontend-bound, scheduler-bound or workload/quality-bound. Multiple regimes may coexist. The next optimization must target the dominant measured cause.

## 5. Agent memory: externalize task state, not the whole prompt

An agent must not depend on retaining an indefinitely large prompt. Its working context is a temporary execution cache; durable task continuity lives outside the model session.

Important: model KV cache is temporary inference state tied to a live sequence and exact model/runtime/cache identity. It is not durable agent memory. After a worker restart, reconstruct the authorized task context from stored state and artifacts. Do not claim exact hidden KV restoration unless the serving engine supports compatible KV checkpointing and the cache identity is verified.

Reuse the canonical owners:
- Task 001 durable task ledger, event log, leases, fencing and checkpoints;
- MemoryArchive and the Observation Distiller / Memory Gate direction from PR #120;
- Studious Pancake RepoIntel for symbols, dependencies, exact source ranges, tests and SHA-bound retrieval;
- content-addressed artifact/evidence store for diffs, logs, screenshots and benchmark outputs;
- one canonical scheduler and one inference-admission boundary.

Do not build another agent-memory database, task ledger, code graph or peer-to-peer full-transcript broadcast.

### 5.1 Memory tiers

| Tier | What it holds | Policy |
|---|---|---|
| M0 active inference | Live model request, KV and per-pass cache | HBM/runtime-owned, ephemeral and bounded |
| M1 working set | Task instructions, recent events, current file/symbol focus, open questions and next action | Compiled into an agent's current context only while active |
| M2 task checkpoint | Goal/task state, phase, lease generation, plan, decisions, blockers, remaining budget and resume cursor | Canonical task ledger/event store; versioned |
| M3 shared experience | Episodic history, relational facts, verified procedures, decisions, failures and source-linked memories | MemoryArchive + existing RepoIntel; progressively retrieved |
| M4 immutable evidence | Original docs, source excerpts, diffs, test logs, benchmark traces, media and raw events | Content-addressed store; fetched by ID/hash/range |

The normal agent prompt contains M1 and only relevant M2/M3 records. M4 is available through immutable references and is not copied into every worker. Keep the hot working set small, cold history external and raw evidence recoverable.

### 5.2 AgentCheckpoint contract

At a safe checkpoint or context-pressure threshold, emit a typed, versioned record with:
- goal/task/dependency IDs and schema version;
- worker role/provider/model revision and attempt;
- repository, exact base SHA, branch/worktree and ChangeIntent ID/version;
- current task phase and accepted/rejected/blocked state;
- objective and acceptance criteria;
- completed steps, artifact/evidence references, actual diff hash;
- commands/tools executed and exit/result summaries;
- tests and independent evaluator status;
- decisions, assumptions and unresolved conflicts with provenance;
- current blocker, open questions and single next action;
- dependency readiness, lease/fencing generation and resume cursor;
- remaining token/tool/time/compute budget;
- model/runtime and context-pack/source hashes;
- retention, privacy and deletion metadata.

Do not store hidden provider chain-of-thought. Store authorized action traces, visible outputs when permitted, tool results, decisions, source evidence, artifacts and evaluator outcomes.

### 5.3 Handoff → release → resume

1. Checkpoint: write an immutable snapshot and append the event to the canonical ledger. Snapshot and cursor must be transactionally linked or recoverable via an outbox/inbox protocol.
2. Verify: validate schema, artifact hashes, actual diff, tests, current ChangeIntent and lease generation.
3. Handoff: record owner transfer and next worker requirements. The old worker acknowledges release or its lease expires; the new owner receives a higher fencing generation.
4. Compact: only after checkpoint verification, remove the old session's bulky prompt from active working memory. Keep evidence and recent tail as references.
5. Recompile: deliver a role-specific ContextPack with task contract, current accepted state, relevant code/source ranges, prior decisions, failed approaches, blockers, last verified action and next action.
6. Resume: the new worker reacquires the lease, verifies base SHA/ChangeIntent/artifacts and continues. It does not replay accepted work or inherit the prior worker's permissions.
7. Evaluate: after completion, independent evaluation updates the task ledger; only then may reusable experience be promoted into shared memory.

A stale worker must be unable to commit after lease expiry/handoff. No two workers may write the same task/worktree concurrently without serialized ownership. Agent replacement is safe work transfer, not unbounded duplicate spawning.

### 5.4 Context retrieval and consolidation

Retrieve progressively: exact task/goal IDs, hashes, paths and symbols first; recent task events and dependencies second; lexical/temporal/entity/graph relations third; semantic retrieval and reranking as needed; full source/log expansion only when required.

Support dynamic memory reconstruction: when an agent discovers a new entity, file, contradiction or requirement, it may request linked memory and prune irrelevant paths. Episodic memory (what happened and when) and relational/semantic memory (facts/entities and their relations) should complement one another. Preserve source lineage and versions. Do not discard raw evidence because a summary exists. Supersede stale facts with time/version/provenance, never silent overwrite.

### 5.5 Memory continuity evaluation

Extend INF-081 with:
- cold-start task resume by a different worker;
- checkpoint correctness after worker crash, host restart, lease expiry and task-owner transfer;
- multi-session recall of goals, decisions, code changes, failures and constraints;
- contradiction/fact-update handling;
- source/hash provenance and evidence recovery;
- irrelevant-memory injection and retrieval precision;
- context tokens, external retrieval latency, storage bytes and model calls per resumed task;
- task completion/regression after handoff and repeated-work rate.

Use LongMemEval-V2, LoCoMo and representative real repository histories as external/controlled evaluation sets, subject to licence and data policy. Add project-specific sealed holdouts. Measure downstream task quality and retrieval cost, not recall accuracy alone.

## 6. Operating model when the MI300X is online

### Before GPU launch

Agents can work in parallel on upstream/fork audits, deterministic workload corpus, load generator, checkpoint/handoff schema, mock crash-recovery tests, telemetry adapters, reproducible container builds, source/license audits, RepoIntel retrieval and evaluator holdouts. These tasks should use CPU/local fixtures or existing approved resources; they do not require a GPU launch or model download.

### After explicit MI300X launch approval

1. Runtime owner fingerprints host/GPU and saves the machine/topology receipt.
2. Benchmark owner acquires the exclusive MI300X experiment lease and runs the pinned baseline.
3. Other agents may prepare independent patches, analyze traces, write tests or work on CPU-side code. They must not launch competing inference servers or benchmark jobs on the same GPU.
4. Inference admission controls all GPU model requests. Agent count does not determine decode concurrency.
5. Strategy Agent ranks the next experiment only after profiler and independent evaluator receipts exist.
6. Promotion gate accepts, rejects or requests a narrower experiment.
7. Store each experiment result and restore the known-good profile before the next experiment.

Reserve GPU/agent budget for control, health, evaluator, integration and recovery. If GPU queueing or KV pressure rises, apply backpressure and keep CPU/research/I/O tasks progressing rather than flooding the single card.

A large logical agent pool is useful for independent reading, static analysis, tests and tool waits. It does not increase one MI300X's compute capacity. Optimize the whole system's maximum quality-qualified useful throughput, not the number of simultaneous chat sessions.

## 7. Research references

- vLLM Inkling 2 Mini day-0 architecture and loop serving (NVIDIA platforms explicitly listed): https://vllm-project.github.io/2026/11/20/inkling2-mini.html
- AMD ROCm vLLM V1 performance optimization: https://rocm.docs.amd.com/projects/ai-ecosystem/en/latest/optimization/vllm-v1-optimization.html
- AMD ROCm workload optimization and profiling tools: https://rocm.docs.amd.com/en/docs-7.0.2/how-to/rocm-for-ai/inference-optimization/workload.html
- AMD MI300X system optimization, NUMA and platform qualification: https://instinct.docs.amd.com/projects/amdgpu-docs/en/docs-30.30.0/system-optimization/mi300x.html
- AMD MI300X GPU partitioning / SPX, CPX and NPS: https://instinct.docs.amd.com/projects/amdgpu-docs/en/docs-30.20.1/gpu-partitioning/mi300x/overview.html
- Long-Term Agent Memory through Complementary Curation and Consolidation (2026): https://arxiv.org/abs/2610.39790
- Memory is Reconstructed, Not Retrieved: Graph Memory for LLM Agents (ICML 2026): https://proceedings.mlr.press/v306/ji26d.html
- LongMemEval-V2 (2026): https://arxiv.org/abs/2605.12493
- Existing worker memory protocol: docs/architecture/AGENT_WORKSPACE_PROTOCOL.md
- Existing long-horizon memory workstream: INF-081 in docs/roadmap/INFERENCE_EVIDENCE_AND_GOODPUT_WORKSTREAMS.md
