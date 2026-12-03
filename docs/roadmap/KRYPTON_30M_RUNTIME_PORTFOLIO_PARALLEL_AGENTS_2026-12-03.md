# Krypton 30M Runtime Portfolio — Parallel Agent Optimization and Real-Time Coding Router

**Integration:** one aggregate Krypton / Inkling implementation PR  
**Hardware target:** one AMD Instinct MI300X, gfx942  
**Model target:** Inkling-2-Mini; every engine/weight variant must be identified separately  
**Primary baseline candidate:** Seekr FP8 + ROCm vLLM, engine commit 391877c0f3  
**Target:** 30,000,000 committed output tokens/hour = 8,333.33 sustained output tokens/sec  
**Status:** target and exact one-card runtime remain UNQUALIFIED; no live GPU experiment is launched by this specification.

## 1. Decision: parallel software work, exclusive one-card experiments

The runtime teams are allowed to optimize their own engines at the same time. They work in independent worktrees, maintain separate runtime manifests and tests, perform source audits, patch development, CPU/mock testing, benchmark-harness development and static compatibility analysis concurrently.

The one physical MI300X is a shared exclusive resource. Only one serving engine/experiment may hold its benchmark lease at a time. Never start multiple model servers on the same MI300X to compare throughput: HBM, memory bandwidth, compute and cache interference invalidate attribution and can lower both systems' throughput.

This is not serial development. It is parallel engineering with an exclusive hardware experiment queue:

- parallel: upstream audits, code changes, CPU/mock tests, exact-shape static analysis, launch-profile rendering, test corpus work, result analysis;
- serialized: model load, GPU kernel execution, live serving, concurrency sweeps, soak, profile switch and any MI300X measurement;
- shared: one durable task DAG/ledger, one inference admission authority, one hardware lease, one evaluation authority and one benchmark contract.

The experiment lease is represented through the existing canonical task/lease/fencing subsystem, not a second scheduler. A fixed resource task ID for the physical accelerator can be claimed by only one experiment owner; the current fencing generation and owner appear in every hardware receipt. Expired leases do not authorize reuse until the coordinator checks for a surviving server/process and revokes stale ownership.

## 2. Four runtime teams

| Agent lane | Runtime scope | What it optimizes | Status / rule |
|---|---|---|---|
| A — primary baseline | Seekr FP8 + ROCm vLLM + AITER | exact baseline, batching, AITER shapes, graphs, DSpark supported by that build, memory and serving profile | first benchmark candidate; locally and hardware UNQUALIFIED |
| B — challenger | SGLang + ROCm/HIP | Mini/gfx942 compatibility, native DSpark, Radix, chunked prefill, HiCache, conditional LMCache MP, expert and attention kernels | parallel code work; GPU experiment only after exact gfx942 compatibility gate |
| C — challenger | Radiance IQ4R-V4 + DFlash2 | artifact verification, precision/kernel path, draft verification, memory and latency | artifact identity and gfx942 support UNQUALIFIED |
| D — fallback/correctness reference | llama.cpp / ROCmFPX | Mini mix() path, NVFP4 scale fix, backend-op correctness, alternative format and runtime comparison | sequential fallback experiment; exact artifact/build must be pinned |

Each lane receives its own worker identity, capability declaration, base SHA, branch/worktree, path ownership, runtime manifest, test matrix, evidence folder and rollback. No two lanes edit the same shared router, scheduler, profile registry or benchmark contract. Shared interfaces have one canonical owner and serial integration.

Different checkpoint or quantization variants are not treated as identical. In particular, the Seekr E4M3FNUZ FP8 artifact is a distinct variant from the official mixed NVFP4/MXFP8 checkpoint. Every result names exact weight/shard hashes, tokenizer, processor, model revision, engine commit, container digest, ROCm/driver and kernel commits.

## 3. Experiment DAG

1. **E0 — source and artifact identity.** Re-fetch current upstream status, exact commits, model card, license, model artifacts and supported dtype/shape evidence. Produce a per-runtime compatibility matrix.
2. **E1 — offline baseline and reproducibility.** Use the hash-pinned coding workload corpus and mock replay. Verify counters, route selection, profile rendering, failure receipts, cancellation and benchmark cost preflight without a GPU.
3. **E2 — model/runtime compatibility.** Independently test each candidate's model registration, quantization, attention, expert GEMM, router/top-k, loop path, graph capture, cache and speculative decoding. A successful import or model load is not serving qualification.
4. **E3 — first qualified one-card baseline.** The primary candidate is Seekr FP8 + ROCm vLLM. Acquire the MI300X experiment lease, verify exactly one physical gfx942 card, start only the pinned engine, run smoke/correctness checks, and publish the baseline.
5. **E4 — single-variable optimizations.** Run one-variable ablations for continuous batching, context-aware admission, session/cache affinity, prefill/decode fairness, prefix cache, chunked prefill, graph capture, supported speculative decoding, and exact-shape kernels. Preserve a safe rollback profile.
6. **E5 — challenger turns.** After a lane's compatibility and quality gates pass, drain all active requests, stop the prior engine, verify teardown, launch the challenger, warm it, and run the same workload. Continue this process for other qualified challengers.
7. **E6 — composite configuration.** Combine only individually reproduced wins; rerun the complete matched suite because gains are not additive by assumption.
8. **E7 — routing frontier.** Generate task-class scorecards and let the runtime portfolio router choose among eligible profiles. Compare routed results with fixed-profile baselines.
9. **E8 — sustained qualification.** At least three measured repetitions, percentile ranges, quality holdouts, 30-minute soak/recovery and cost receipt. Report achieved rate or explicit blocker; do not promote by extrapolation.

## 4. Real-time assignment policy

Runtime selection is task-class-specific, not one global model ranking. Suggested initial classes:

- short code edit / iteration;
- repository-wide reasoning and planning;
- long-context implementation;
- test repair / debugging;
- tool-heavy multi-step coding;
- code review / verification.

For each exact combination of model variant, hardware fingerprint, workload SHA and task class, store an immutable RuntimeScorecard with:

- independent qualification and benchmark receipt reference/hash;
- quality score and hard per-category floors;
- accepted coding tasks/patches per hour;
- exact committed output tokens/sec;
- exact code-output tokens/sec when the versioned code-token classifier exists;
- p95 latency / TPOT, queue delay and error rate;
- GPU-hour price/cost, cost per accepted task, memory headroom and health;
- measured time, expiry and runtime/model/container fingerprints.

The selector is deterministic and rejects stale, mismatched, unhealthy, unqualified or non-verifiable scorecards. Experimental profiles require an independently verified canary approval bound to the operator, task and profile. Unqualified profiles can run offline tests and shadow experiments, but cannot receive normal coding work.

The default objective is accepted coding work per dollar, subject to quality, latency, memory and health gates. A task may explicitly request code-output-per-dollar or committed-output-per-dollar, but the code-output objective is unavailable until an exact code token counter exists. Raw throughput must never replace accepted patch quality.

## 5. One-card real-time routing and safe engine switching

The router emits one of four operational outcomes:

- DISPATCH_ACTIVE — selected profile is already active and eligible;
- DISPATCH_ACTIVE_AND_DRAIN_FOR_BEST — the current engine remains eligible for in-flight work while the better profile waits;
- WAIT_FOR_DRAIN — the active engine cannot serve this task class; hold the request until streams drain;
- SWITCH_PROFILE_WHEN_IDLE — no streams remain; supervisor may perform the approved engine switch, health check and warmup before dispatch.

The router itself is pure and has no process or GPU side effects. A separate supervisor executes profile lifecycle only after the exclusive GPU lease and owner policy checks. A profile switch must not interrupt a stateful tool loop or silently transfer KV state. It either drains the session safely or records a restart/replay handoff.

On a single card, the fastest eligible runtime can be selected in real time for the next task, but cannot instantly serve requests while another engine is active. If several GPUs or endpoints are approved later, the same scorecard interface can route across endpoints; that is a separate hardware scope with separate cost and evidence.

## 6. Optimization domains agents may explore

### Serving and scheduler
Continuous batching, concurrency sweeps, queue limits, deadlines, request priority, prefill/decode fairness, chunked prefill, session affinity, context buckets, output budgets, cancellation, circuit-breaker thresholds and admission backpressure.

### Cache and memory
Exact prefix identity, Radix/prefix reuse, KV occupancy, eviction, host DRAM HiCache, SGLang multi-process LMCache, persistence only as a conditional cold tier, cache-key consistency and restart recovery. Cache reads and avoided prefill are never counted as generated output.

### Speculative decoding
Native engine-specific DSpark/DFlash paths only after exact support; matched no-speculation baselines; proposed/accepted/rejected draft counts; acceptance length and verifier overhead. No simulated acceptance or cross-engine CLI flags.

### Kernels and precision
AITER/FlyDSL/CK/Triton and engine-native kernels only for exact Mini model shapes and exact native/declared weight formats. Test numerical behavior, NaNs, invalid routes, long-stream degradation and code/tool-call correctness. An MXFP4 result is not proof of NVFP4 support. Quantization or loop-pass changes are separate quality variants.

### Agent/coding workflow
Context-pack reuse, prompt/context minimization, deterministic tool-result caching with invalidation, structured tool schemas, worker topology, solo-vs-swarm comparison, review/test backpressure and retry/stagnation limits. Optimize accepted patches/hour and cost per accepted task, not agent count or raw output alone.

## 7. Required benchmark and routing metrics

The canonical 30M campaign target is total committed output from the target model: 8,333.33 output tokens/sec sustained. Code-output and reasoning-output are subsets and must be reported separately. A 30M total-output result is not a 30M code-only result.

Every scorecard must distinguish:

- input / cached input / uncached prefill;
- committed output / code-output / reasoning-output;
- draft / accepted draft / rejected draft;
- total accepted coding tasks and patches;
- test and holdout quality, code correctness, tool correctness, regressions and rollbacks;
- offered vs admitted requests, queued vs active model requests, active decode streams;
- TTFT, TPOT/ITL, p50/p90/p95/p99, queue delay, errors and cancellation;
- HBM/KV use, free memory, host RAM, cache hits/evictions, utilization and thermals where exposed;
- cost per GPU hour, cost per million committed output tokens, cost per accepted task and GPU time.

The live benchmark currently reports exact committed output usage while code_output_tokens may remain unavailable. Until that is fixed by a tokenizer-bound, versioned classifier, code_output_per_dollar routing must refuse to rank profiles rather than infer code tokens from characters or prompt intent.

## 8. Promotion, canary, rollback and halt

- A profile is eligible only with an independently verified receipt for the exact task class, model variant, hardware, runtime and workload.
- Quality floor and safety invariants are hard gates, not weights that can be traded for speed.
- New candidates first run in offline replay, then isolated experiment, then approved canary only after qualification.
- Promotion requires repeated matched results and an independent evaluator; implementers cannot change holdouts.
- Profile quarantine is immediate on integrity, correctness or health failure.
- Fallback is allowed only to another independently qualified profile with compatible model/session state.
- A single out-of-band halt stops new dispatch, revokes the experiment lease and terminates owned workers/servers. Agents cannot clear the halt.
- Model downloads, GPU rental, external spend, driver changes, public exposure and serving deployment require prospective owner approval and explicit spend limits.

## 9.1 Dispatchable runtime work packages

The canonical work-package DAG now declares:

| ID | Lane | Owner role |
|---|---|---|
| INF-094 | Seekr FP8 + ROCm vLLM / AITER | runtime-vllm-aiter |
| INF-095 | SGLang + ROCm/HIP | runtime-sglang-rocm |
| INF-096 | Radiance + DFlash2 | runtime-radiance-dflash |
| INF-097 | llama.cpp / ROCmFPX | runtime-llamacpp-rocmfpx |
| INF-098 | Verified scorecards and task-aware dispatch integration | inference-routing-integration |
| INF-099 | Tokenizer-bound code-output attribution | coding-token-accounting |
| INF-100 | Exclusive MI300X lease and runtime activation supervisor | mi300x-experiment-supervisor |

All seven packages are PROPOSED and require coordinator dispatch with one owner/worktree each. This document and the DAG define work; they do not represent agents as already running or optimizations as already measured.

## 9. Implementation status in this aggregate PR

Existing ancestor stack contributes the durable control plane, worker/worktree harness, repo-intelligence adapter, inference admission scheduler, prefill circuit breaker, KV accounting, streaming integrity watchdog, offline replay, live MI300X benchmark gate, voice UI and Krypton control center.

This PR adds a pure evidence-gated runtime portfolio selector and focused tests, corrects the optimization DAG to allow parallel runtime software work, and records the exclusive one-card experiment rule.

Still required before claiming a live real-time routing product:
- wire the selector and verified scorecard store into request ingress;
- implement the supervisor's exclusive engine drain/stop/start/health/warmup lifecycle;
- provide a trusted receipt verifier and operator approval verifier;
- add exact code-output token attribution;
- independently run CI and the hardware qualification campaign on the owner-approved MI300X.

No software test, live GPU result or 30M/hour achievement is claimed by this document. The target remains UNQUALIFIED.

## 10. Release and safety invariants

Keep production-ready-default-off, live_enabled=false, sign_enabled=false, send_enabled=false and execution_authority=NONE. No auto-merge, transaction authority, arbitrary shell or uncontrolled machine-level operation is added by the runtime portfolio router.
