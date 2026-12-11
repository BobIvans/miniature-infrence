# Inference Factory — Autoscaling, Token Efficiency and MI300X Qualification

**Date:** 2026-12-04  
**Companion:** Miniature PR #90 — Cloud AI Command Center  
**Baseline:** Miniature main observed at `e8154a68b78229403dda95ef01f59974fa67220e`  
**Status:** Engineering policy and benchmark plan; no GPU run is claimed.

## 1. Control-plane objective

The Agent Control Center must govern the Inference Factory as a budget-aware resource controller, not merely display GPU telemetry.

Its responsibilities are:

- decide whether a task should run on API inference, CPU workers or the remote GPU;
- batch and prioritize work without violating task latency, quality or budget constraints;
- reserve inference capacity and prevent unbounded agent fan-out;
- start, monitor, drain, checkpoint, stop and (where provider APIs support it) delete remote GPU instances;
- keep all durable project intelligence outside ephemeral compute nodes;
- compare model/runtime configurations using reproducible benchmark receipts;
- optimize accepted coding work per dollar alongside raw generated-token throughput.

The GPU must be optional. Cloud agents, repository analysis, tests, media transcription and project memory remain useful when no GPU is rented.

## 2. Important token and budget semantics

The existing Miniature #88 target of 30,000,000 committed output tokens/hour equals:

`30,000,000 / 3,600 = 8,333.33` aggregate output tokens/second sustained for one hour.

This is an UNQUALIFIED target. It is not a measured result, token credit balance, guaranteed model quota or funded spend.

Track separately:
- input tokens;
- output tokens;
- cached input tokens;
- code-attributed output tokens (only after a tokenizer-bound classifier is qualified);
- accepted code/artifact tokens;
- agent/task count;
- concurrent inference requests;
- accepted tasks/hour.

A token budget is a configured spend/usage ceiling, not a balance of prepaid tokens. Each mission, agent and task receives a bounded input/output token envelope and monetary cap. Provider billing and GPU-hour billing remain separate.

At the DeepSeek API list rates observed 2026-12-04, 30M output tokens would cost approximately:
- V4.1-Flash: $18 off-peak / $36 peak;
- V4-Pro: $59.40 off-peak / $118.80 peak;
excluding input tokens, other services and taxes. These are illustrative API costs, not the cost of local MI300X generation. Re-fetch provider pricing and account-specific limits before each campaign.

## 3. Workload-aware routing

Classify requests before dispatch:

| Workload class | Default execution | Reason |
|---|---|---|
| Repository map, code search, graph traversal | CPU / RepoIntel | Avoid GPU use for deterministic retrieval |
| Small summaries, tagging, classification | Low-cost API or qualified small model | Batchable and low reasoning need |
| Independent code/test tasks | Worker pool + shared inference queue | Many workspaces need not imply one model per worker |
| High-complexity architecture and integration decisions | Strong planner model / review | Quality-sensitive |
| Large batch generation / transcript normalization | GPU or batch API | Throughput-oriented |
| Voice transcription | Qualified ASR provider/model | Separate performance and cost objective |
| Image/video frame analysis | Multimodal model only when required | Avoid sending entire video when selected frames suffice |
| Exact deterministic tests/builds | CPU sandbox | No model tokens required |

Agents are logical task workers; inference capacity is a separate shared pool. Hundreds of queued/active task records can be serviced by a much smaller number of model sessions if concurrency, batching and queue discipline are effective. Never equate agent count with model instances or GPU concurrency.

Use priority queues:
- P0: control-plane health, STOP, cancellation, budget and security;
- P1: current dependency-unblocking implementation tasks;
- P2: parallel coding and integration;
- P3: bulk indexing, transcription, summaries and low-priority experiments.

Enforce weighted fairness between missions. No project with a large backlog may monopolize every worker or the only GPU lease.

## 4. Token and data efficiency

Required optimizations:

1. **Progressive context retrieval:** C0 mission → C1 task context → C2 exact files/tests → C3 originals only when needed.
2. **Stable prompt prefixes:** deterministic system/tool schemas and stable project constraints to enable supported provider prefix caching.
3. **Content-addressed deduplication:** hash normalized source chunks and avoid re-indexing identical content.
4. **Task-scoped retrieval:** send only changed files, relevant call paths, test targets, dependency references and evidence; never the entire repository by default.
5. **Shared artifacts:** reuse repo maps, test discovery, build layers, embeddings, ASR outputs and model artifacts across agents where provenance and versions match.
6. **Structured outputs:** use compact JSON contracts for task plans, context handoffs, tool results and evaluation receipts.
7. **No narration tax:** record tool events and outputs in the host event ledger outside the model prompt; do not make agents repeat logging instructions.
8. **Token-aware model selection:** send easy bounded work to cheaper qualified profiles; reserve premium reasoning for tasks where evaluation shows a measurable quality gain.
9. **Batching and continuous batching:** measure throughput and tail latency under realistic request distributions. Do not maximize batch size without considering queueing delay, KV-cache exhaustion and task quality.
10. **Original-preserving transforms:** transcripts, English translations and concept cards are derived objects linked to immutable source IDs, not replacements for originals.
11. **Media-efficient indexing:** use timestamps, shot/scene boundaries and selected-frame sampling; preserve source video and retrieve only relevant segments.
12. **No blind retries:** retries must be idempotent and reason-coded; count wasted tokens and duplicate outputs against efficiency.

## 5. GPU instance lifecycle controller

Durable state must never live only on the GPU VM's ephemeral root disk.

Required lifecycle states:

`REQUESTED → PROVISIONING → HEALTH_CHECK → READY → ACTIVE → DRAINING → CHECKPOINTING → STOPPED/TERMINATED`

Error paths:
`FAILED`, `QUARANTINED`, `UNKNOWN_PROVIDER_STATE`.

Before stop or delete:

1. Stop admitting new GPU work.
2. Mark instance as DRAINING and reject new leases.
3. Wait for in-flight generation to finish up to a bounded timeout.
4. Persist model/runtime/hardware fingerprint, experiment configuration, benchmark receipt and usage counters.
5. Checkpoint eligible task state and write outputs/logs/patches/artifacts to durable storage.
6. Requeue unfinished idempotent tasks with lease fencing; never let a stale worker commit after lease expiry.
7. Verify durable upload hashes and ledger receipts.
8. Release GPU/model leases and confirm no active process holds the resource.
9. Stop or delete the instance through a documented provider API, if supported and explicitly authorized.
10. Verify the provider's final state and cost meter; if unavailable, mark the state UNKNOWN and alert rather than pretending it was deleted.

On next start, reconstruct from:
- exact model/runtime/container digests;
- object-store model artifact or provider-supported persistent volume;
- config and benchmark manifests;
- task/event ledger;
- task checkpoint and lease generation.

A local GPU root disk is a cache, not the source of truth. If keeping a persistent volume costs money, the lifecycle policy must compare storage cost against model re-download and warm-up time.

Use scale-up/scale-down hysteresis:
- scale up when queue age, expected workload and budget justify provisioning;
- scale down only after zero active leases, empty admitted queue and configured idle grace period;
- account for cold-start, model-load and warm-up time;
- enforce per-campaign max GPU-hours, max spend, max instance count and an emergency kill switch;
- default automatic spend ceiling is zero until the owner configures an exact approval envelope.

Do not assume AMD Developer Cloud exposes an API for every provisioning, stop or delete operation. Use provider-specific adapters only for documented operations. Where no supported API exists, keep lifecycle actions manual/approval-gated and report the limitation.

## 6. Inkling 2 Mini and MI300X benchmark programme

Official model card information observed 2026-12-04:
- Inkling 2 Mini release: 2026-11-20; Apache-2.0.
- 26.4B total parameters; 3.4B active parameters on a single pass and 5.4B effective active parameters per generated token when the trained three-pass core is counted.
- Up to 1M context.
- Single checkpoint approximately 20GB, mixed NVFP4 and MXFP8.
- 32GB or more VRAM recommended for other GPU platforms.
- The upstream model card lists multiple inference frameworks but does not certify stock upstream vLLM ROCm support for MI300X/gfx942. Keep the stock upstream lane blocked unless the exact published runtime compatibility matrix changes and is pinned.

MI300X has 192GB HBM3. This is a plausible capacity target, not proof of kernel compatibility, successful load, stable long-context serving or throughput.

Qualification sequence:

**Q0 — Artifact**
- Pin official model repository revision, weight hashes, config/tokenizer/renderer revisions and license.
- Verify all model files and mixed-precision metadata.
- No silent model conversion or quantization change.

**Q1 — Platform**
- Record exact MI300X SKU/identity, ROCm, kernel, OS, driver, Python, PyTorch, vLLM/SGLang/Tokenspeed/other engine, compiler and container digests.
- Run AMD GPU health and memory checks.
- Mark unsupported kernel or quantization path BLOCKED, never silently fall back.

**Q2 — Correctness**
- Load the model and run deterministic smoke prompts, tool calls, JSON output and coding tasks.
- Compare outputs against reference expectations; measure quality and tool-use success.
- Check for model-specific numerical and tokenizer/rendering correctness.

**Q3 — Throughput sweep**
Test at least:
- prompt lengths: short / medium / long / near workload context;
- output lengths: 128 / 512 / 1,024 / 4,096 tokens;
- concurrency: 1 / 2 / 4 / 8 / 16 / 32 / 64, subject to safe admission;
- batch and scheduler settings;
- KV-cache pressure and GPU memory utilization;
- cold-start and warm-start separately.

Capture aggregate output tokens/sec across all requests, per-request generation speed, request throughput, queue wait, p50/p95 time-to-first-token, inter-token latency, HBM/KV cache, failures, retries, model quality and accepted coding tasks.

**Q4 — Optimization lanes**
Compare exact pinned engine/config variants rather than mixing results:
- vLLM ROCm with AITER, supported attention backends and batch/KV tuning;
- SGLang ROCm only after exact MI300X/model support is verified;
- other supported frameworks as independent challenger profiles;
- data-parallel replicas only if the actual node has multiple GPUs; do not pretend one MI300X is an 8-GPU node.

AMD's current ROCm guide recommends evaluating AITER, attention backends, batch size, memory utilization, quantization and graph settings. Apply only options verified for the pinned model and single-GPU topology. Multi-GPU RCCL recommendations do not automatically apply to one GPU.

**Q5 — One-hour soak**
- Run one full 60-minute steady-state test after warm-up.
- Include realistic mixed requests and agent traffic.
- Report total tokens and time-weighted average output tokens/sec.
- Require stable memory, no OOM, no hidden restarts, bounded errors and complete usage reconciliation.
- Compare output throughput, accepted code output and independent quality together.

The 30M/hour target is PASS only if at least 30,000,000 output tokens are committed during the measured 60-minute steady-state window, with exact workload, model, hardware, software, concurrency and quality receipts. Report prompt/input tokens separately. No extrapolation from a short peak sample.

### 6.1 Third-party MI300X candidate — experimental, not yet qualified

A new candidate is published by Seekr: `seekr-org/Inkling-2-Mini-FP8-ROCm`. It is a converted row-scaled E4M3FNUZ FP8 checkpoint, not the upstream mixed-precision checkpoint. Its model card reports 48 expert projection tensors converted from NVFP4/MXFP8, a scan of 24.46B expert values and 2.41% relative RMS reconstruction error against upstream quantized expert weights. The package is approximately 29GB and retains upstream precision for nonexpert weights and the DSpark draft.

The model card states that a custom ROCm vLLM build with Inkling Mini + prequantized row-FP8 support was validated on one MI300X (gfx942) with a 32,768-token prompt. It names only the short runtime source commit prefix `391877c0f3`; the public card does not provide a complete reproducible source/runtime tuple in the inspected text. Treat that as a promising candidate recipe, not independently verified compatibility.

Author-reported results for technical documents:
- concurrency 1: 246.3 shared-window decode tokens/s and 88.8 end-to-end output tokens/s;
- concurrency 8: 1,190.9 shared-window aggregate decode tokens/s and 122.2 end-to-end output tokens/s.

The card defines the decode figure as completion tokens while concurrent requests are actively decoding; end-to-end output throughput includes prefill. Do not describe 1,190.9 as per-agent or end-to-end throughput. These are third-party reported measurements, not our own benchmark or a guaranteed result.

Before any model download or GPU launch:
1. Resolve the exact source repository/branch and full 40-character vLLM commit corresponding to `391877c0f3`; verify the commit's code and required patches.
2. Resolve immutable model revision and SHA-256 for every checkpoint, conversion manifest, config, tokenizer, processor and DSpark draft file.
3. Inspect the row-FP8 loader, scale representation, conversion manifest and shard fingerprints; independently reproduce the conversion checks.
4. Pin the full ROCm/driver/kernel/PyTorch/vLLM/AITER/container tuple; prove there is no hidden CPU fallback.
5. Pass load, text/image, tokenizer/template, fixed-three-pass, numerical, tool-call, memory and cancellation tests.
6. Reproduce the author-reported throughput definitions on an owner-approved MI300X and run an independent coding-quality workload.

Until then, keep:
- stock upstream Inkling 2 Mini + MI300X ROCm: `BLOCKED_PLATFORM_COMPATIBILITY`;
- Seekr row-FP8 conversion: `EXPERIMENTAL_CANDIDATE_PENDING_FULL_PIN_AND_REPRODUCTION`.

The model card's source and measurements:
- https://huggingface.co/seekr-org/Inkling-2-Mini-FP8-ROCm
- https://huggingface.co/seekr-org/Inkling-2-Mini-FP8-ROCm/blob/main/UPSTREAM_README.md

The first action can be a no-spend source/revision audit. Do not download the approximately 29GB checkpoint, create a GPU instance or incur storage/egress costs until the full compatibility and explicit owner-spend gates pass.


## 7. Benchmark acceptance and routing objective

For every profile, store an immutable scorecard:

- exact hardware/model/runtime/workload fingerprints;
- source artifact hashes and licence;
- tokens/sec input/output and total;
- code-attributed output tokens only if classification is qualified;
- request/s and concurrent streams;
- TTFT and TPOT p50/p95;
- task success and tool-call success;
- accepted patches/tasks per hour;
- evaluator quality and regression rate;
- GPU HBM, memory pressure, utilization and errors;
- energy/power when available;
- cost per million output tokens;
- cost per accepted coding task;
- startup/warm-up cost and provider billing;
- receipt hash and exact test/benchmark command.

Select profiles by a constrained objective:

1. Must pass correctness, security and quality gates.
2. Must fit the context and task class.
3. Must fit budget and resource envelope.
4. Optimize the declared workload objective explicitly: raw output throughput/latency/cost for inference serving, and accepted coding goodput/cost for coding agents. Track both in parallel; do not make either a gate for starting the other.
5. Keep experimental profiles out of production routing until separately approved.

### Early raw inference baseline and continuous optimisation (parallel workstream)

Do not wait for the first coding read/write sequence or two-worker overlap to measure the model itself. Once the candidate model/runtime pins, minimum external durable receipt path, process-tree STOP/destroy path and exact owner-approved spend envelope pass, W4-04 starts the first bounded GPU baseline and concurrency sweep. The control-plane, Agent Floor, UI and coding-worker tracks continue in parallel.

The GPU is exclusive to the isolated benchmark lease. CPU-side workers, source audits, tests, compilation and UI work can proceed concurrently; agent GPU traffic is a separately labelled workload.

After the baseline, W4-08 runs the repeatable `profile → hypothesis → one-variable change → matched benchmark → correctness/quality/cost evaluation → persist and verify → STOP/destroy → compare → promote or rollback` loop. See [CONTINUOUS_PARALLEL_INFERENCE_OPTIMIZATION_LOOP_2026-12-04.md](CONTINUOUS_PARALLEL_INFERENCE_OPTIMIZATION_LOOP_2026-12-04.md).

### First real coding qualification order (coding lane only; runs concurrently with raw inference baseline)

1. **Single-agent read:** pin one repository SHA and context capsule. Measure retrieval latency, correct file/symbol/test recall, coverage/omissions, input/prefill tokens, TTFT and wall time.
2. **Single-agent write:** give the same model a small reversible task in one isolated worktree. Require a patch, exact changed paths, test logs and immutable artifact hashes. Measure accepted patch rate, regression pass, rework, wall time and cost.
3. **Two-worker overlap:** only after read and write pass, run two independent processes/worktrees on disjoint paths. Test simultaneous execution, atomic path/interface claims, event attribution, cancellation and serialized integration.
4. **Scale carefully:** raise to 4 and 8 only when accepted coding goodput improves without worse correctness, rework, queue tail latency, memory pressure or cost. Logical agent count is not the same as active model decode concurrency.

Tokens generated, prompt-read speed and decode throughput are not substitutes for accepted code. A patch rejected by the independent evaluator contributes zero accepted coding tasks.

### Inkling outer-loop governor

The model card warns that Inkling 2 Mini can repeat reasoning or re-check unchanged work without progress, especially in code debugging. It recommends limits on output tokens and agent turns. Use the deterministic Miniature governor, not a prompt-only instruction.

Initial pilot ceilings: 8 agent steps, 12 model calls, 20 tool calls, 2 retries, 0 recursive child tasks, 4,096 new tokens per call, 900 seconds total wall time, 120-second model/tool deadlines, repeated-action threshold 2 and a no-progress window of 2 completed steps. All values are finite and stored in each immutable TaskSpec; the model cannot increase them.

Progress requires a changed relevant patch/source/checkpoint hash, a newly passing test, resolved dependency, accepted artifact or explicit state transition. On stagnation: checkpoint, emit `STALLED`, stop new model/tool admissions, cancel in-flight calls, reap child processes and pause for evaluator/human review. Do not auto-relaunch the same model profile against unchanged hashes; a retry requires a fresh approved TaskSpec or an explicitly approved alternate profile. Retries are only automatic for idempotent tools.

Do not change Inkling's fixed internal three-pass model computation. It is not the same as the external agent/tool loop.

## 8. Provider and credit truth

The AMD Developer Cloud page advertises $100 complimentary credits for eligible AMD AI Developer Program members, with terms applying; it also lists a single-MI300X configuration with 192GB GPU memory. The actual user's credit balance, approval and instance availability must be checked in their account before provisioning.

DeepSeek's official pricing page observed 2026-12-04 lists separate input cache-miss, input cache-hit and output rates, plus concurrency limits. A published concurrency limit is not a free token quota and does not guarantee sustained throughput or account-specific availability. Recheck prices, rate limits and balance before each campaign.

## 9. Machine-readable campaign policy

Recommended first campaign policy:

- one physical MI300X lease;
- no more than one active benchmark engine per physical GPU;
- API workers and CPU repo/test workers can run concurrently subject to their own quotas;
- begin with two actual cloud coding workers and one shared inference endpoint;
- benchmark 1/2/4/8/16/32 concurrency levels as workload permits;
- preserve every result and receipt independently of instance lifetime;
- never increase spend or provision hardware without an explicit budget envelope;
- expand to more GPUs only after the one-GPU scorecard and cost model justify it.

## 10. References checked on 2026-12-04

- Thinking Machines Lab Inkling 2 Mini model card: https://thinkingmachines.ai/model-card/inkling-2-mini/
- Hugging Face model artifacts: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- AMD ROCm vLLM V1 optimization: https://rocm.docs.amd.com/projects/ai-ecosystem/en/latest/optimization/vllm-v1-optimization.html
- AMD Developer Cloud: https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html
- DeepSeek official pricing and concurrency: https://api-docs.deepseek.com/quick_start/pricing/

**Truth label:** no MI300X deployment, Inkling 2 Mini ROCm qualification, 30M/hour benchmark, automatic provider lifecycle, multi-agent production swarm or spend authorization is established by this document.


## 11. AMD Developer Cloud-specific destructive lifecycle warning

The current AMD Developer Cloud FAQ explicitly states:

- If complimentary credit expires or is exhausted without an active payment method, the GPU VM may be destroyed and access to both GPU and data on that VM is lost.
- Powering off the GPU VM does **not** stop charges: disk, CPU, RAM and IP remain reserved; charges continue until the instance is destroyed.
- Complimentary GPU credit does not cover attached volumes, object storage or backups.
- The advertised $100 credit is eligibility/approval/terms-dependent; the FAQ says the credit expires 30 days after deposit unless the confirmation states otherwise.

Therefore the AMD adapter must treat `power_off` and `destroy` as different operations and must never equate a powered-off VM with a cost-stopped VM.

Before any destroy or credit-expiry risk:
1. Drain workers and fence leases.
2. Upload source code changes, Git objects/branches, task state, manifests, model/runtime receipts, benchmark data and logs to independent durable stores.
3. Reconcile all object hashes and task/event receipts.
4. Verify that no authoritative data or unique checkpoint remains only on the VM's boot/scratch disk.
5. Confirm the exact provider action, billing consequence and current credit expiry.
6. Destroy only under an explicitly approved spend/lifecycle policy.
7. Query provider state again and retain a termination receipt.

Do not assume the provider offers a stable public destroy API. Discover supported operations from the selected account/provider and use an adapter only when its API is documented and independently qualified.

Official reference: https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html (FAQ: complimentary credit, expiry, lost VM data, powered-off billing and instance destruction).

## 12. One-hour throughput target: API economics are not GPU economics

At the DeepSeek API list rates observed 2026-12-04, a purely illustrative 30M output-token hour would cost $18 off-peak on V4.1-Flash or $59.40 off-peak on V4-Pro; peak pricing doubles those output-only figures. One billion output tokens would cost $600 or $1,980 respectively at those off-peak output rates, before input usage and any other service costs.

This is not a price estimate for MI300X hosting or a claim that those throughput levels are available from the API. It is included to prevent an unbounded “billions of tokens” target from being mistaken for prepaid capacity. Every campaign needs an explicit token and monetary cap, with provider pricing/rate limits refreshed against the account before execution.


## 13. Master Agent steering cadence and function-development control

The Command Center must be continuously informed, but it must not invoke a premium planner model for every heartbeat or status update.

Use four control loops:

### A. Event-driven operational loop

Trigger immediately on:
- task accepted/rejected/failed/blocked;
- agent heartbeat loss, worker crash or lease expiry;
- budget reservation or spend threshold;
- provider/GPU health or queue saturation;
- new source import/completeness receipt;
- repository SHA drift or new PR/CI result;
- STOP, revoke, permission change or security alert.

The deterministic controller updates run state and applies already-approved policy. A model is called only when interpretation, replanning or a new engineering decision is actually needed.

### B. Fast scheduler loop

Initial tunable defaults:
- worker/lease heartbeat: 15–30 seconds (provider/session capability permitting);
- stale-worker evaluation: after 3 missed heartbeats plus lease/fencing checks;
- queue/admission and budget reconciliation: every 30–60 seconds or immediately on a material event;
- UI updates: event stream first; polling only as reconnect/fallback.

These are initial configuration defaults, not measured production guarantees. The scheduler must not create a new model call for every heartbeat.

### C. Wave-level planning loop

Invoke DeepSeek Planner / Master Architect when:
- Wave 0 ownership and API contracts are frozen;
- a work package reaches an evaluator verdict;
- a dependency is unblocked or becomes blocked;
- a meaningful batch of accepted tasks changes the function map;
- budget, model quality, provider quota or GPU capacity changes the optimal plan;
- a wave ends or a major failure causes a plan revision.

Initial review point: after each wave or a configurable 2–4 hour execution window, whichever comes first. The exact window must be tuned from actual task duration and cost.

The planner receives a compact portfolio snapshot and can request deeper context only for affected functions/tasks. It does not reload the complete library or all Studious task history on every cycle.

### D. Portfolio review loop

Once per day (or configured campaign boundary), review:
- accepted tasks and accepted coding goodput;
- unresolved blockers and dependency critical path;
- regressions/rework and evaluator rejection reasons;
- function/tool usage and reliability;
- provider/GPU cost, token usage and idle waste;
- duplicated tasks and stale requirements;
- which functions should be improved, replaced, extended, retired or researched.

A human-approved mission objective remains authoritative; agent score changes do not silently rewrite the user's goals.

## 14. Scaling the Studious task universe without loading it all into prompts

A large task/strategy/function catalogue is a searchable portfolio, not a set of instructions to execute simultaneously.

Maintain compact indexed records with:
- canonical task/function ID and owner;
- repository/source SHA and evidence freshness;
- dependency graph and critical-path membership;
- current status and next missing proof;
- expected impact, reuse potential and estimated effort/cost;
- risk/approval class;
- last evaluation and confidence.

Before dispatch:
1. Deduplicate aliases and overlapping historical candidates.
2. Resolve one canonical owner per function and shared code path.
3. Filter hard blockers and tasks with stale/missing source evidence.
4. Prioritize dependency-unblocking tasks and high-reuse infrastructure.
5. Apply fair-share limits across Miniature, Studious and other workstreams.
6. Dispatch only task-scoped context capsules and reserve budget/worker capacity.
7. Re-evaluate the queue when accepted results or evidence change the dependency graph.

A candidate priority score may consider expected user value, downstream tasks unlocked, reuse, evidence readiness and confidence, divided by estimated effort, risk and compute cost. Hard safety/quality gates override any score.

Do not claim that a catalogue row, candidate ID or historical work package is a runnable task. Preserve states such as `DOCUMENTED_ONLY`, `PLANNED`, `READY`, `RUNNING`, `BLOCKED`, `ACCEPTED`, `RETIRED` and `UNKNOWN`.

The UI should show:
- total indexed tasks/functions;
- currently eligible tasks;
- blocked tasks with reason;
- ready queue and dependency critical path;
- active workers and active model requests separately;
- accepted tasks per hour and cost per accepted task.

This is how the Control Center continuously steers function development without spending tokens to repeatedly reread an enormous task archive.


## 15. External hosted Inkling 2 Mini benchmark reference (not MI300X evidence)

The Hugging Face Inference Endpoints catalogue currently exposes a preconfigured Inkling 2 Mini **Maximum throughput** recipe using one NVIDIA RTX PRO 6000 Blackwell 96GB GPU and an SGLang engine. The displayed measured result is 1,781.34 output tokens/sec at 64 concurrent requests, measured 2026-11-21 with approximately 512 input and 1,024 output tokens per request. This corresponds to about 6.41M output tokens/hour if sustained at that rate.

The 30M/hour objective is about 4.68× this published reference throughput. This comparison is only a scale reference:
- hardware is NVIDIA RTX PRO 6000, not AMD MI300X;
- workload, serving recipe, provider and measurement conditions differ;
- a one-hour steady-state run is still required;
- no inference endpoint catalogue result proves the MI300X deployment's performance.

The same endpoint page describes scale-to-zero (zero replicas not billed) and automatic replica scaling. This is a useful product behaviour to study for the Control Center's lifecycle UI, but it does not replace the required AMD-provider-specific destroy/checkpoint rules.

Reference: https://endpoints.huggingface.co/new/thinkingmachines/Inkling-2-Mini


## 9. Upstream serving-stack verification addendum (2026-12-04)

Separate platform compatibility from model compatibility. The current upstream vLLM stable installation matrix lists AMD MI300 (gfx942) as supported hardware and ROCm 6.3 or later as the baseline. This updates the generic platform statement: an upstream vLLM + ROCm + MI300 lane is a valid candidate and should not be blocked solely because the accelerator is AMD.

That statement does NOT qualify Inkling 2 Mini. Its architecture, renderer, mixed NVFP4/MXFP8 checkpoint, quantization metadata, kernels, attention path and tool-call correctness must still pass the exact pinned model/runtime qualification in Q0-Q5. A generic GPU row in a support matrix is not evidence that a specific model loads or runs correctly.

The serving plane should benchmark, rather than automatically adopt, these capabilities:

- vLLM continuous/chunked prefill, prefix caching and batch/KV admission, measured against realistic interactive and batch workloads.
- Ray Serve LLM as an optional control/deployment layer for autoscaling, multi-model/multi-node placement, load balancing and prefix-aware or KV-aware routing, with an OpenAI-compatible API and vLLM/SGLang backends.
- KV-cache-aware routing is version- and maturity-sensitive; pin the precise Ray version and treat alpha/preview features as experiments until reliability and quality are independently qualified.
- Prefill/decode disaggregation is a separate experimental lane, not a default optimization or a prerequisite for the first working serving runtime. Measure TTFT, inter-token latency, queue wait, throughput, cache movement and total cost before adoption.

The first production-shaped milestone remains a single model replica with exact hardware/runtime/model fingerprints, correct streaming/tool use, bounded request admission, reproducible load tests and durable usage receipts. Add distributed routing only when a measured bottleneck justifies its extra control-plane and failure modes.

Official references checked 2026-12-04:
- vLLM GPU installation matrix: https://docs.vllm.ai/en/stable/getting_started/installation/gpu/index.html
- Ray Serve LLM capabilities and backends: https://docs.ray.io/en/latest/serve/llm/index.html
- Ray Serve LLM routing policies, including prefix-aware and KV-aware routing: https://github.com/ray-project/ray/blob/master/doc/source/serve/llm/architecture/routing-policies.md
