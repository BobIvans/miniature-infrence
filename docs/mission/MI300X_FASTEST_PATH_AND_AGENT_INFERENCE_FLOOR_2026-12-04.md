# One-MI300X Fastest Path and Agent/Inference Floor

**Mission:** CC-MASTER-2026-12-04  
**Canonical PR:** BobIvans/miniature-infrence#94  
**Status:** execution-order and acceptance contract; no GPU launch, deployment or performance result is implied  
**Repository/agent language:** English. User-facing operator conversation: Russian. Preserve original source language in source records.

## 1. Objective and metric definitions

The first hardware objective is one physical AMD Instinct MI300X (gfx942) running the exact Inkling 2 Mini model/runtime lane under a reproducible serving stack. The target is **more than 30,000,000 coding completion output tokens per hour on that one physical GPU**.

The target is equivalent to **more than 8,333.33 output tokens/second** across the full 3,600-second measurement window.

Do not combine or confuse these measures:

- input_prefill_tokens_per_second: prompt/input processing rate.
- decode_output_tokens_per_second: output generation rate while sequences are actively decoding.
- generated_output_tokens_per_second: all unique engine-generated completion tokens, including wasted, retried and partial work; useful for hardware accounting.
- delivered_coding_output_tokens_per_second: completion tokens successfully delivered to coding-agent requests, deduplicated by request/sequence identity. This is the headline 30M/hour target.
- accepted_coding_goodput: independently accepted patches/tasks per hour, evaluator pass rate, rework and cost per accepted result.

Input/prompt tokens must never be added to the 30M output-token target. Retry, duplicate, cancelled and discarded token counts remain visible as separate waste metrics. Raw token throughput is not accepted coding goodput.

A target pass requires a full sustained 3,600-second measurement window on one physical GPU UUID, with exact model/runtime/configuration pins and an owner-approved budget. A short peak, multi-GPU sum, unrelated model, synthetic-only test or third-party benchmark is not a pass. Report the maximum measured result and mark the target NOT_MET when the gate is missed; do not lower quality, change Inkling's internal loop count or silently replace hardware/model.

## 2. Current evidence and launch implications

Evidence snapshot reviewed 2026-12-04:

1. AMD lists MI300X with 192 GB HBM3 and 5.3 TB/s peak theoretical memory bandwidth. These are hardware specifications, not expected application throughput: https://www.amd.com/en/products/accelerators/instinct/mi300/mi300x.html
2. Thinking Machines describes Inkling 2 Mini as a 26.4B-parameter MoE with 3.4B active parameters per pass and 5.4B weight activations per token accounting for its trained three-pass loop. The upstream mixed NVFP4/MXFP8 checkpoint is about 20 GB. Preserve the three-pass architecture: https://thinkingmachines.ai/news/inkling-2-mini/
3. The Seekr Inkling-2-Mini-FP8-ROCm model card reports a third-party single-MI300X test at concurrency 8 with 1,190.9 shared-window decode output tokens/s and 122.2 end-to-end output tokens/s for 32,768 input tokens and 384 generated tokens per request. These are workload-specific author-reported measurements, not our measurements and not per-agent speed. The model card identifies the custom vLLM fork only by short commit prefix 391877c0f3; W4-05/W4-03 must resolve the full immutable source commit and hashes before qualification: https://huggingface.co/seekr-org/Inkling-2-Mini-FP8-ROCm
4. A separate third-party MI300X vLLM benchmark reports 6,922 output tokens/s for gpt-oss-20b at concurrency 512 using vLLM 0.11.0 and fixed 1,000-input/1,000-output requests. That is about 24.9M tokens/hour, but it is a different model, software stack and workload; it is only a stress-envelope reference, not Inkling evidence: https://aimultiple.com/gpu-benchmark
5. AMD's ROCm vLLM guide documents AITER fused kernels for MI300X, attention backend selection, graph/throughput tuning, batch budgets and memory utilization. It recommends benchmarking the model-specific workload rather than assuming one configuration wins: https://rocm.docs.amd.com/en/docs-7.2.2/how-to/rocm-for-ai/inference-optimization/vllm-optimization.html
6. The current vLLM Inkling recipe page renders a GB200/NVIDIA configuration by default. It is useful for understanding vLLM's model support and DSpark integration, but it is not proof of an AMD ROCm MI300X runtime: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
7. vLLM's chunked-prefill documentation describes batching prefill chunks with decode requests to balance compute-bound prefill and memory-bound decode. Measure it with the same workload instead of enabling changes blindly: https://docs.vllm.ai/en/latest/configuration/optimization/

The Seekr card's 1,190.9 decode tokens/s is about 7x below the 8,333.33 tokens/s target; its 122.2 end-to-end figure is not directly comparable because it includes a very long prompt and short completion. The first job is to reproduce, profile and improve a pinned baseline—not to claim that the target is already feasible.

**Compatibility rule:** stock upstream vLLM ROCm for this exact Inkling 2 Mini lane remains blocked until proven. Seekr's converted row-FP8 checkpoint and custom ROCm fork remain experimental until W4-05 resolves complete provenance and W4-03 plus W4-04 independently reproduce correctness/performance. No model weight download or cloud GPU launch before those gates and explicit owner approval.

## 3. The first code to build

Build the **measurement and control path first**:

1. A deterministic benchmark harness with fixed coding prompt fixtures, exact tokenizer/renderer, input/output lengths, concurrency, warm-up, sampling and cache policy.
2. Hardware/runtime/model fingerprinting: physical GPU UUID/count, gfx942, HBM, CPU, RAM, NUMA, OS, driver, ROCm, kernel libraries, serving-engine commit, container digest, model revision and every checkpoint file hash.
3. Real counters and one-second samples from the serving engine, ROCm/AMD device telemetry and the canonical EventStore.
4. An exclusive physical-GPU lease and explicit start/drain/STOP/reap/destroy/billing-verification path.
5. A benchmark receipt containing raw logs, exact command/config, source/model/runtime hashes, metrics, errors, resource use, cost, checkpoint/artifact hashes and teardown evidence.
6. Only after a baseline exists, the matched optimization runner that changes one material variable at a time and compares the same fixture.

Do not start by implementing a large IDE, the full history importer, voice/video, Telegram or a large 3D simulation. CPU-side work on the Floor UI, scheduler, profiling harness, evaluators and optimization candidates may proceed in parallel while the isolated GPU baseline runs.

## 4. Execution waves — local gates, not global barriers

| Workstream/wave | Tasks | Required result | Must not wait for |
|---|---|---|---|
| A. No-spend truth and model audit | W0-04, W0-06, W0-07, W4-05, W4-07 | Exact runtime/model source pins, threat model, backend fingerprint contract and no-spend compatibility verdict | Hosted Command Center or agent swarm |
| B. Durable chip launch foundation | W1-02, W1-09, W1-10, W4-02, W4-03 | Private evidence storage, usage/event telemetry, host STOP and exact model launch gate | BB adoption, full editor, 2-worker proof |
| C. Early one-GPU baseline | W2-09, W4-04 | Reproducible single-server Inkling baseline and increasing concurrency sweep | W2-06, W4-09 UI completion, full Tab |
| D. Parallel coding/control-plane Floor | W1-04, W1-07, W1-11, W1-17, W2-01, W2-05, W2-11, W2-14, W3-10, W3-11, W4-09 | Real worker floor, live usage, editor/terminal/AMD panel, scoped controls and reconnectable activity | One-hour throughput target pass |
| E. Continuous serving optimization | W4-08 | Matched runtime/kernel/batching/KV/speculation/quantization experiments with quality gates | 2-worker swarm or complete web product |
| F. Real agent-load qualification | W2-06, W2-14, W4-10; then W6-10 | Ramp actual worker processes and model requests; identify the highest useful concurrency | Video/history import or multi-node deployment |
| G. Sustained target and ongoing learning | W4-10, W2-20, W6-13, W6-16, W6-18, W6-21 | One-hour target verdict, optimization backlog and controlled data/evaluation loop | Any claim based only on short peak or token count |

Tasks start as soon as their own dependencies, ownership leases, capabilities, approvals and budgets pass. W0-W6 are grouping labels, not serial phases. The GPU baseline must not wait for the full agent swarm; agent coding must not wait for the GPU baseline.

## 5. Single-GPU benchmark and optimization protocol

### 5.1 Baseline and concurrency ramp

W4-04 uses one serving engine/replica and one exclusive benchmark lease on one physical MI300X. Sweep model request/sequence concurrency progressively: 1, 2, 4, 8, 16, 32, 64, 128 and 256; continue higher (up to 512 or the runtime's actual supported limit) only while HBM, host RAM, latency, correctness and stability remain within the declared envelope. This is a measured capacity search, not a hard-coded promise that all levels fit.

Test several workload classes separately:
- short coding prompts and medium completions;
- repository-context coding prompts with moderate context;
- long-context prompts comparable to the published 32K case;
- fixed prompt/output throughput fixtures for engine comparisons;
- real accepted coding tasks once workers are qualified.

Keep context, prompt/output lengths, tokenizer, model revision, temperature/sampling, cache warmness, concurrency and run duration pinned when comparing candidates. Cold load, warm-up and steady-state are separate measurements.

### 5.2 Optimization matrix

W4-08 profiles the bottleneck and tests candidate changes independently. Candidate dimensions include:

- **ROCm kernels:** AITER master switch and compatible fused linear/MoE/RMSNorm kernels; AITER MHA versus supported Triton/split-prefill-decode alternatives.
- **Batching and scheduling:** continuous batching, max sequence count, max batched-token budget, chunked prefill, queue admission, async client multiplexing and backpressure.
- **HBM/KV:** GPU memory utilization, KV-cache dtype/layout, prefix cache, memory fragmentation and context-length profiles.
- **Speculative decoding:** DSpark enablement, draft configuration and speculative-token count; measure acceptance rate, wasted draft work, decode speed and quality separately.
- **Graph/compile:** supported ROCm graph/capture modes, compiler settings, kernel warm-up and shape-specialized kernels.
- **Quantization:** compare only hash-pinned checkpoint variants (upstream mixed NVFP4/MXFP8 versus the separately converted row-scaled E4M3FNUZ candidate). Numerical parity and coding quality are mandatory; do not relabel one quantization as another.
- **Host/runtime:** CPU thread placement, NUMA, pinned memory, process overhead, IO/model loading and serving-engine version.
- **Model/algorithm research:** distillation, separate student models, pruning/healing and variable-loop research are distinct model identities/experiments. Do not shorten Inkling Mini's trained three-pass core while keeping the same model identity.

For each candidate record hypothesis, one-variable change, exact config/hash, matched baseline, metric delta, variance, quality/non-regression, failure, cost and rollback. Promote only a Pareto-improving profile. GPU profile candidates are tested serially on the one card; CPU-side agents can research and implement separate candidates concurrently.

### 5.3 Metrics and target decision

Every receipt reports:
- input/prefill tokens/s;
- decode output tokens/s and end-to-end delivered output tokens/s;
- unique generated and delivered completion tokens/hour;
- active decode sequences, queued model requests and concurrent logical agents;
- TTFT, TPOT/ITL, p50/p95/p99 latency and queue delay;
- HBM peak, host RAM, GPU utilization, power, temperature/throttling and relevant CPU/NUMA metrics where supported;
- errors, timeouts, retries, cancelled/wasted output, request success;
- accepted patches/tasks/hour, evaluator pass rate, rework and cost per accepted task.

A target receipt is PASS only when one physical GPU sustains more than 30M delivered coding completion output tokens in the full one-hour window and the coding-quality/evaluator metrics remain within declared non-regression limits. Otherwise it is NOT_MET with the best measured envelope and the next bottleneck hypothesis.

## 6. Agent parallelism: maximize useful work, not process count

Keep these quantities separate in the Floor and benchmark reports:

- logical task/agent records in the DAG;
- actual OS/container worker processes;
- active agent sessions and worktrees;
- queued model requests;
- active model generations/decode sequences;
- physical GPU count.

A thousand logical agents in the task graph does not mean a thousand running processes or simultaneous GPU streams. Start with one real worker, then two overlapping workers in isolated worktrees, then ramp 4, 8, 16 and higher actual workers only while accepted coding goodput improves without correctness, retry/rework, queue-tail, RAM, STOP or cost regression. W6-10 qualifies large logical backlogs separately from live process and model concurrency.

**One model-serving process with continuous batching is the default starting point.** Coding agents submit work to the shared inference admission queue. Do not load a separate full copy of Inkling per agent or launch many independent GPU servers unless a matched benchmark proves that replica packing improves accepted goodput on this exact card. A high number of agent processes that merely wait for the same GPU is not useful parallelism.

During an isolated raw-throughput benchmark, unrelated agent requests do not share the GPU. During a separately labelled agent-load test, agent requests intentionally compete through the same admission queue and are measured as a coding workload.

Use isolated worktrees, one task/path/interface owner, immutable Patch Bundles, one integration writer and an independent deterministic-first evaluator. Parallel strategy agents may work on AITER, batching, KV, speculative decoding, telemetry, scheduler and UI code concurrently; only the physical-GPU experiment is serialized.

## 7. The Agent & Inference Floor tab

W4-09 adds one authenticated first-class tab to the existing Command Center, not a second application or scheduler. It is a VS Code-style workbench that may use Miniature-native Monaco/process/ACP first; BB, Cloudroom Core or code-server are adopted only according to W3-10's pinned security/UX/throughput evaluation.

Required layout:
1. **Workspace/editor:** repository tree, source editor, task-owned worktree, patch diff and tests.
2. **Terminal/run:** scoped command preview, process identity, output, timeout and STOP; execution goes through TaskSpec/Mission API and the host supervisor, never unrestricted browser-side shell access.
3. **Agent Floor:** live worker cards, task/run/session, leases, worktrees, activity, tool events, queued/active state, checkpoints, STOP and evaluator results.
4. **AMD chip panel:** physical GPU UUID/SKU, gfx942, ROCm/runtime, HBM, utilization, temperature, power and sensor freshness; launch state and verified teardown state.
5. **Inference panel:** selected model/revision, serving engine, active/queued requests, sequences, batch settings, prefill/decode/end-to-end output rates, TTFT/TPOT, errors and one-hour target progress.
6. **Optimization panel:** baseline, candidate profiles, profiler artifacts, one-variable experiments, quality checks and rollback/promotion receipts.

All data comes from canonical Mission API/EventStore and real provider/host/runtime counters. Show PLANNED, RUNNING_CONFIRMED, STALE, UNKNOWN, BLOCKED, PREFLIGHT_ONLY, RUNNING, STOPPED and DESTROY_VERIFIED distinctly. No fixture or estimated rate may be displayed as live.

Launch, GPU reset, code execution, budget changes, provider spend and teardown are authenticated, scoped operations governed by existing approvals and STOP contracts. The browser does not directly control hardware, hold secrets or bypass the node supervisor. A read-only observer cannot launch, approve, alter budgets or invoke STOP.

## 8. Acceptance and stop conditions

- The no-spend source audit resolves the custom serving-fork full commit and immutable checkpoint/file hashes before weights are downloaded.
- One physical MI300X and its UUID are proved; no second card or multi-node total is included.
- The model/runtime compatibility verdict and explicit spend approval precede launch.
- One engine reports real counters; missing counters stay UNKNOWN, never zero or estimates presented as live.
- Concurrency rises in controlled steps and records the highest stable, useful level; OOM, tail latency, error rate, quality regression or thermal constraints stop the ramp.
- Every run has external artifact hashes, task/event identity, cost and verified process/instance teardown.
- The Floor reconnects from the EventStore cursor and does not invent live processes after stale/missing heartbeat.
- STOP, owner revoke, budget deadline or critical device limits override all agents and optimization trials.
- The 30M/hour result is marked PASS only by the full one-hour, one-card, pinned-model gate; otherwise report NOT_MET and retain the evidence.
- A candidate is not promoted if raw tokens/s improve while coding acceptance, correctness, source grounding, latency SLO, reliability or privacy regresses.

## 9. Manifest ownership

- W4-02/W4-03: physical chip launch/stop, fingerprint and exact Inkling compatibility.
- W4-04: early raw baseline and progressive single-card concurrency sweep.
- W4-08: matched continuous inference optimization loop.
- W4-09: Agent & Inference Floor tab and VS Code-style chip/workbench integration.
- W4-10: agent-load ramp and sustained 30M/hour single-chip qualification.
- W2-05/W2-14/W6-10: truthful Agent Floor, admission and scalable worker counts.
- W1-02/W1-09/W1-10/W1-17: durable artifacts, process STOP and real inference metrics.

No implementation status is inferred from this plan. A green documentation validator is not a running GPU, a live serving endpoint or a completed benchmark.
