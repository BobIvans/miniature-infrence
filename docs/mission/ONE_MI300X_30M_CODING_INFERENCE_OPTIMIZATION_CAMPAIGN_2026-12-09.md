# One-MI300X 30M Coding-Output Qualification (Separate Metric)

> **Scope correction (2026-12-09):** the primary target is **100M delivered coding-task output tokens/hour**; **300M/hour** is an extreme research stretch (83,333.33 output tok/s), not a forecast. This document preserves the historic **30M delivered coding-output tokens/hour** test as the first strict output-only qualification gate. Prefill and cache-served input never count toward generated coding output. See [the 100M quality-first factory](ONE_HUNDRED_MILLION_TOKENS_PER_HOUR_AND_QUALITY_FIRST_INFERENCE_FACTORY_2026-12-09.md), [the MI300X first-second probe](MI300X_FIRST_SECOND_PROBE_AND_COMMAND_CENTER_PRIORITY_2026-12-09.md) and [the dynamic resource factory and agent work order](MI300X_100M_CODING_OUTPUT_300M_STRETCH_DYNAMIC_RESOURCE_FACTORY_AGENT_DISPATCH_2026-12-09.md). No previous result is retroactively upgraded.

**Date:** 2026-12-09  
**Owner:** Miniature Inference Factory / Command Center  
**Status:** Proposed execution charter. No new GPU run, model download, rental or 30M/hour result is claimed.  
**Parent:** Miniature PR #94. This connects existing Miniature and Studious work; it does not create a second scheduler, inference engine, event store, RepoIntel graph or benchmark framework.

## 1. Decision

Yes: future AI swarms should treat inference throughput and software optimisation as a first-class, continuously running engineering campaign, in parallel with the Command Center, LAYA tab, agent runtime and user workflows.

This does not replace the product-level objective of verified user outcomes. It defines a focused hardware/software objective inside the Inference Factory:

- **Retained output-only qualification:** at least 30,000,000 delivered coding-task completion output tokens in one 3,600-second steady-state window on exactly one physical MI300X. This is the first strict output-only qualification gate toward the 100M delivered coding-task output target.
- **Required rate:** 8,333.33 coding-task completion output tokens/second, sustained for the complete hour.
- **Separate quality objective:** improve accepted coding work per hour without violating correctness, regression, safety, latency, stability or cost limits.
- **No claim of feasibility or completion:** current published evidence is far below the target, is workload-specific and is not our own measurement.

Workstreams may analyse, implement, test offline, review traces and prepare candidate configurations concurrently. On a one-GPU campaign, actual GPU experiments must use one exclusive lease and run serially so competing model servers do not contaminate measurements.

## 2. Canonical metric contract — resolve the existing ambiguity

Existing documents use both “committed output tokens/hour” and “coding completion output tokens/hour”. Do not silently treat these as equivalent. For this campaign, record all of the following independently:

| Metric | Definition | Use |
|---|---|---|
| Raw generated output tokens | Every model completion token emitted by the serving engine, all task classes | Hardware/server capacity diagnostic |
| Delivered coding-task output tokens | Exact completion tokens delivered for TaskSpecs explicitly classified as code generation, code editing or test-fix work; counted once by request/sequence identity | The 30M/hour Stage-1 qualification gate |
| Code-artifact tokens | Tokens attributable to accepted source/diff/artifact spans, only if a verified output-to-artifact mapping exists | Strict code-only diagnostic; otherwise UNAVAILABLE |
| Accepted coding goodput | Independently evaluated accepted patches/tasks per hour, plus regression, rework and test outcomes | Product-value and quality gate |
| Input/prefill tokens | Prompt tokens processed, separately split by cache state where available | Prefill and context-efficiency diagnostic |
| Waste tokens | Retries, duplicate sequences, failed/cancelled/discarded completions and non-committed output | Must remain visible; never silently add to the delivered target |

The primary target is not met by input tokens, cached prompt tokens, repeated output, discarded retries, multiple GPUs, a short peak sample or a different model. Use exact engine usage where trustworthy; otherwise re-tokenize the recorded completion with the pinned tokenizer and mark uncertainty. Never estimate from character counts and label it exact.

A coding TaskSpec label is not proof that its output is useful code. Keep delivered coding-task tokens separate from code-artifact tokens and accepted coding goodput. A run cannot be promoted if throughput rises by producing repeated reasoning, low-quality patches, test regressions or work that the independent evaluator rejects.

Before dispatch, reconcile this definition with the older generic 30M wording in the Inference Factory autoscaling document and PR #88. The campaign receipt must state which counter was used. Historical docs and receipts must not be rewritten to imply that an earlier result measured coding-only throughput.

## 3. Reuse existing project blocks — no parallel infrastructure

### Miniature owns orchestration, runtime and the GPU experiment

Reuse and qualify these existing assets rather than rebuilding them:

- PR #94: mission/task/run control plane, leases/fencing, worker isolation, evaluator, event history, STOP, restart and the browser Command Center.
- Existing mission document **INFERENCE_FACTORY_AUTOSCALING_AND_TOKEN_EFFICIENCY_2026-12-04.md**: workload routing, token accounting, GPU lifecycle, scorecards and benchmark gates.
- Existing mission document **CONTINUOUS_PARALLEL_INFERENCE_OPTIMIZATION_LOOP_2026-12-04.md**: profile → hypothesis → one-variable change → matched benchmark → evaluate → persist → promote/rollback.
- Existing mission document **MI300X_FASTEST_PATH_AND_AGENT_INFERENCE_FLOOR_2026-12-04.md**: one-card concurrency ramp, metric contract, one-hour soak, agent load and inference panel.
- Existing mission document **EDITOR_AGENT_RUNTIME_AND_GPU_PORTABILITY_DECISION_2026-12-04.md**: separate browser/editor, agent harness and AMD runtime responsibilities.
- PR #88 (open Draft): single-MI300X runtime portfolio, coding swarm and voice operator. Its INF-094..INF-097 optimisation lanes, INF-098 router, INF-099 code-output attribution and INF-100 exclusive GPU lease/runtime supervisor are proposed work packages, not dispatched or proven.
- PR #19 (open Draft, stacked): approval-gated single-MI300X benchmark path using AMD SMI attestation, OpenAI-compatible usage and bounded live measurement. Audit its stack and tests before porting missing pieces; do not duplicate its benchmark command or weaken its approval gates.

### Studious owns deterministic repository intelligence and source diagnostics

Reuse the existing owners and contracts:

- PR #702: tokenizer-aware, loss-aware RepoIntel task-context retrieval and golden-recall benchmark.
- PR #706: runtime event capture through the canonical EventEnvelope and authoritative observability store.
- PR #713: performance diagnostics, sample-aware latency/error rates, fault injection and replay-backed causality tiers.
- PR #703 and PR #723: read-only MCP/client handoff and SHA-bound RepoIntel context-capsule producer.
- PR #684/#685/#686/#700: deterministic repo graph, shared query backend, adaptive retrieval and polyglot coverage.

These Studious PRs are open and unmerged; several are stacked. Treat their functionality as candidate source until the exact producer/consumer branch, ancestry, tests and commit SHAs are verified. Miniature must consume the canonical RepoIntel result/capsule, not create another repository graph or context store.

### Dependency rule

Default to **zero new runtime dependencies**. First measure whether the existing standard-library code, current inference backend, current benchmark harness, EventStore, RepoIntel and already-pinned ROCm stack can solve the problem. A new package, framework, kernel fork or service is allowed only after a reproducible bottleneck demonstrates the gap, the candidate is isolated and pinned, its license/security/ROCm support is reviewed, and a matched benchmark proves a net improvement. No second scheduler, telemetry database, memory layer, generic router, benchmark harness or MCP server.

## 4. Parallel swarm work packages

Refresh the existing INF-094..INF-100 backlog and assign these roles to its current IDs. Do not mint a second set of overlapping work-package IDs.

| Parallel lane | Agent focus | Evidence returned |
|---|---|---|
| A. Measurement truth and attribution | Exact request/sequence IDs, tokenizer revision, delivered versus wasted tokens, coding TaskSpec attribution, code-artifact mapping status | Counter reconciliation tests; raw and coding scorecards; no double counting |
| B. Kernel/runtime profile | AITER, supported attention and MoE kernels, Triton alternatives, graph/compile settings, ROCm/PyTorch/vLLM pins | One-variable benchmark diffs and compatibility receipts |
| C. Serving scheduler and batching | Continuous batching, max sequences, batched-token budget, queue admission, async multiplexing, backpressure and fairness | Throughput/latency curves by concurrency and request mix |
| D. Prefill, KV and context | KV-cache pressure/layout, prefix-cache behaviour, chunked prefill, prompt shapes, context pack efficiency and tokenizer CPU cost | Prefill/decode split, HBM headroom, context recall and latency |
| E. Speculation and precision | Existing DSpark/speculative path, supported precision/quantization variants, numerical drift and acceptance quality | Matched quality/throughput/cost receipts for each exact model artifact |
| F. Coding workload and evaluator | Real repository tasks, isolated worktrees, task mix, independent tests/evaluator, patch acceptance, rework and stagnation | Accepted coding goodput and non-regression report |
| G. LAYA operator surface | Live profile, GPU lease, queues, active streams, metrics, experiment comparisons, alerts and STOP | UI backed by real events and receipts; no fabricated status |

Agents work in separate worktrees and return immutable Patch Bundles against pinned base SHAs. One integration writer applies accepted changes. The independent evaluator must not author the patch it evaluates. The coordinator keeps an operator decision inbox so parallel agents do not overwhelm the human with routine telemetry.

**Parallelism boundary:** A, D, F and G can make progress on CPU/offline fixtures or UI while B/C/E prepare candidates. On one physical MI300X, only one declared GPU experiment owns the GPU lease at a time. A separate labelled agent-load run is allowed only as its own experiment. Never let unrelated agents issue GPU calls during an isolated benchmark.

## 5. Optimisation sequence — profile the bottleneck, then change one variable

Do not assume the winning setting in advance. Use the existing campaign loop and compare exact, immutable model/runtime/configuration profiles.

1. **Reconcile the baseline.** Verify the exact physical GPU UUID and gfx architecture, model revision and weight hashes, conversion manifest, tokenizer/template, serving engine commit, ROCm/driver/kernel/container, request usage semantics and workload receipt. Audit the existing PR #19 harness and #88 runtime portfolio before adding code.
2. **Build the attribution floor.** Every request/sequence carries mission, TaskSpec, agent, run, profile/config hash, model revision and correlation IDs into the existing event/usage path. Reconcile streamed output chunks with final usage. Prove retries, duplicates, cancellation and partial delivery are counted exactly once in their respective counters.
3. **Run a short clean baseline.** Warm up separately; then measure concurrency 1, 2, 4, 8, 16, 32, 64 and 128. Extend to 256/512 only while host, HBM, latency and error envelopes remain safe. Use short/medium/long prompts and several completion lengths; repeat trials.
4. **Create a saturation curve.** Record decode-only throughput and end-to-end output throughput separately. A very high sequence count or GPU utilisation is not automatically optimal: queue age, p95 TTFT/TPOT, HBM/KV pressure, errors, cancellation, correctness and useful coding output must stay within the campaign envelope.
5. **Optimise one material variable at a time.** Candidate families include AITER on/off and supported subfeatures; attention/MoE backend; graph/compile mode; max batched tokens; max active sequences; continuous batching; chunked prefill; queue/admission policy; prefix-cache state; KV-cache layout/budget; tokenizer/CPU threads; speculative decoding; and precision/quantization. Use only combinations verified for the pinned Inkling artifact and ROCm build.
6. **Run a matched coding workload.** Use a fixed, held-out task set at the same repository SHA and context budget. Measure task completion, patch acceptance, tests, regressions, rework, retries and total wall time. Compare raw throughput and accepted coding goodput together.
7. **Promote or roll back.** Persist the immutable config and receipt. Keep the prior best profile. Never mutate the profile mid-run or promote an unqualified experimental profile into normal LAYA routing.
8. **Run a full soak.** After a profile is selected, run a separate 3,600-second steady-state window after warm-up. PASS the 30M Stage-1 gate only if at least 30M eligible delivered coding-task output tokens are reconciled during that exact window on one physical GPU UUID, with fixed model/runtime/workload pins, stable process, no hidden fallback/restarts/OOM and quality within the frozen non-regression gate. Otherwise record NOT_MET, the maximum verified result and the next bottleneck hypothesis.

Every experiment receipt includes hardware identity, model and tokenizer hashes, engine/runtime/container pins, workload/task mix, concurrency, prompt/output distribution, cache state, run/config hash, exact duration, input/prefill/decode/end-to-end token rates, coding-task tokens, artifact-token status, accepted tasks/patches, evaluator results, TTFT/TPOT p50/p95, queue wait, retries/waste, HBM/KV and GPU utilisation, clocks/thermal/power when available, CPU/RAM, failures, spend and teardown verification.

## 6. Important optimisation distinctions

- **Context compression is not decode acceleration by definition.** RepoIntel and smaller task-context packs reduce prompt size, retrieval overhead and often prefill/cost. They increase generated output tokens/second only when profiling proves prefill, host processing or context pressure is limiting the measured workload. Do not report fewer input tokens as faster decode.
- **Stable prefixes and prefix caching** primarily affect prefill/cache reuse. Benchmark warm/cold cache states separately; never compare a warm cached profile against a cold baseline.
- **Batching and continuous batching** can increase aggregate throughput but may worsen per-user latency. Keep a max-throughput saturation profile separate from an interactive LAYA profile with explicit queue/TTFT/TPOT objectives.
- **More logical agents do not mean more GPU capacity.** Many TaskSpecs can share a smaller number of model sessions. Start with one shared serving engine and a bounded inference queue; only add model replicas after measured evidence.
- **Speculation and quantization** may increase throughput but must pass tokenizer/template, numerical, tool-use and coding-quality checks. Do not change the model's trained reasoning/pass count merely to inflate tokens/hour.
- **CPU/host and data movement matter.** Instrument tokenizer threads, request serialization, IPC/network, model-load time, NUMA placement, storage reads, batching delays and event/receipt overhead. High GPU utilisation alone does not identify the bottleneck.

AMD's current ROCm guidance identifies AITER, attention backend, batch/memory/graph tuning and model-specific profiling as relevant MI300X/vLLM optimisation surfaces. Apply only options verified for the pinned runtime and model; do not copy a setting from a different architecture or engine.

## 7. LAYA / Chrome tab versus the GPU node

The Chrome tab is the **control plane and operator surface**, not the MI300X compute engine:

- LAYA submits approved missions/tasks to the authenticated Miniature control API and displays the actual run/event stream, GPU lease, profile, queue, throughput, errors, evaluator and receipts.
- The remote (or separately connected local) inference service owns model weights, ROCm/vLLM processes, GPU scheduling and GPU telemetry.
- The tab uses an authenticated HTTPS/WebSocket or supported event-stream connection. Closing or refreshing the tab must not silently kill or duplicate a durable run.
- Durable mission, task, event, config and artifact metadata live outside the ephemeral GPU process/VM. The GPU node is a replaceable execution resource.
- Browser WebGPU or local browser inference, if ever added, is a separate optional client-device capability; it does not control or increase the remote MI300X throughput. Do not build a second GPU runtime inside Chrome.

Therefore, the LAYA tab does **not** make this a two-GPU problem. The same browser UI can control one MI300X or a later multi-node pool through the ComputeNode adapter.

## 8. One MI300X or rent a second?

**Start with one physical MI300X.** It is both the acceptance target and the cleanest way to establish a trustworthy bottleneck profile. One card is sufficient to develop the benchmark, telemetry, runtime adapters, UI, retrieval, scheduler, evaluator and optimisation software. No second card is required to write or test most of that code.

Consider a second card only after the first-card baseline and exclusive-lease workflow are reliable, and only for a named experiment:
- parallel A/B testing of two independent candidate profiles to shorten research time;
- a later multi-replica/data-parallel throughput test after the exact model fits on each card;
- a separate reliability or multi-user capacity experiment.

A two-card result never proves the one-card 30M target. Verify whether the provider offers two GPUs in one host with the required interconnect; two separately rented machines are not equivalent to a local multi-GPU node. AMD's current guidance notes that 2- or 4-GPU collective configurations can use only a fraction of the bandwidth in its fully connected 8-GPU topology, while vLLM describes data-parallel replicas as a way to increase request throughput when a model fits on one GPU. Therefore do not assume tensor-parallel size 2 is the best or even valid next step; compare the exact platform topology, data-parallel and independent-run designs.

Second-card approval must include an exact dated quote, GPU SKU/topology, separate spend/time cap, intended experiment, teardown method and expected information gain. No provider launch, model download or paid storage is authorised by this document.

## 9. Dispatch and acceptance gates

| Gate | Work | Exit evidence |
|---|---|---|
| G0 — owner/SHA audit | Reconcile #94, #88, #19 and Studious #702/#706/#713/#723 ancestry, exact code, tests and current CI | One owner map; no duplicate implementation; blocked/unmerged work labelled honestly |
| G1 — offline measurement contract | Counter semantics, correlation, tokenizer attribution, deterministic fixtures and scorecard schema | Reconciliation tests pass; missing usage is UNAVAILABLE, never zero |
| G2 — baseline preflight | Exact model/runtime compatibility, one-GPU identity, process STOP/reap, durable receipts and owner-approved cost envelope | Explicit GO/NO-GO receipt; no hidden GPU or provider side effect |
| G3 — one-card sweep | Concurrency and request-shape matrix; identify the dominant bottleneck | Reproducible profile curve and next hypotheses |
| G4 — optimisation campaign | Parallel software work, exclusive one-card matched experiments, quality gates | Immutable before/after receipts for each accepted change |
| G5 — one-hour verdict | Full steady-state soak with exact attribution | PASS or NOT_MET, never extrapolated from short peak |
| G6 — LAYA integration | Show the real profile, queue, run, trace, metrics, quality and STOP state | Reconnect/restart test and operator can inspect evidence |

No GPU/provider spend, model download, driver/firmware change, deployment, merge or promotion is implied. Preserve the existing safety defaults and obtain prospective explicit approval for each paid hardware campaign.

## 10. Decision for future swarms

Every future swarm planning cycle should:
1. include an inference-efficiency workstream when its task touches model serving, agent throughput, RepoIntel/context, routing or compute;
2. reuse the existing INF-094..INF-100 work-package owners and current runtime/observability/retrieval blocks;
3. keep measurement truth, code attribution and quality evaluation ahead of optimisation claims;
4. run CPU-side engineering and independent analysis in parallel while serialising the one-GPU experiment lease;
5. optimise for both the 30M one-card coding-task output target and accepted coding goodput, with different metrics and receipts;
6. leave browser UI, control plane, model serving and GPU count as separate layers.

**Highest-leverage immediate gap:** exact, end-to-end attribution from TaskSpec → request/sequence → model completion usage → delivered coding-task output → artifact/patch → independent evaluator. Until that lineage is trustworthy, a “maximum tokens/hour” result can be numerically impressive but cannot substantiate the coding target.


## 2026-12-09 target revision — 100M primary / 300M stretch and dynamic resource factory

The historic 30M/hour objective is preserved as the first strict coding-output qualification gate. The primary target is **100M delivered coding-task output tokens/hour** (27,777.78 output tok/s); the 300M/hour value (83,333.33 output tok/s) is an extreme research stretch. Mixed processed tokens, uncached prefill, cache-served input, generated output across all workloads, delivered coding-task output, code-artifact tokens and accepted coding goodput remain separate scorecards. Do not add input or cache hits to generated coding output.

The 120-item software and shell strategy catalogue remains in [MI300X_100M_TOKENS_PER_HOUR_EXTREME_PARALLELISM_CATALOGUE_2026-12-09.md](MI300X_100M_TOKENS_PER_HOUR_EXTREME_PARALLELISM_CATALOGUE_2026-12-09.md). The implementation priority and direct agent work order are in [MI300X_100M_CODING_OUTPUT_300M_STRETCH_DYNAMIC_RESOURCE_FACTORY_AGENT_DISPATCH_2026-12-09.md](MI300X_100M_CODING_OUTPUT_300M_STRETCH_DYNAMIC_RESOURCE_FACTORY_AGENT_DISPATCH_2026-12-09.md).

Important corrections: active MoE parameters do not remove inactive experts from weight residency; FP8 weight size is not the same as free KV capacity; 2–4 processes on one MI300X do not create independent compute devices and may reduce throughput; HIP streams do not reserve CUs; graph capture is not automatically a whole-model persistent megakernel. All supplied throughput and hardware figures remain unverified until exact model/runtime/GPU receipts exist.

Future swarms must parallelise research, CPU-side code, retrieval, offline tests, UI and simulation in isolated worktrees, but serialize all live experiments on one physical MI300X behind the existing exclusive lease/fencing gate. Do not create a second scheduler, router, cache, telemetry store, benchmark system, RepoIntel graph or MCP server. Reuse INF-094..INF-100 and the existing Miniature/Studious owners. PR #94 remains Draft; no model download, GPU spend, benchmark, deployment, merge or profile promotion is authorised by this documentation change.
