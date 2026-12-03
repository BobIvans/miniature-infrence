# Runtime Optimization Swarm and Real-Time Coding Dispatcher

**Status:** implementation contract for the consolidated Krypton / Inkling inference PR  
**Scope:** one model target, one MI300X, multiple parallel runtime-specialist agents, one evidence-ranked dispatcher  
**Canonical owners:** existing Task DAG, EventStore, BudgetGovernor, InferenceAdmissionScheduler, ProfileRegistry and independent evaluator  
**No new scheduler, ledger, router gateway or model-serving engine is introduced by this design.**

## 1. Objective

Run runtime research and coding-agent optimization in parallel, then use measured evidence to select the best qualified coding-inference profile for each workload class.

The target remains Inkling-2-Mini on exactly one physical MI300X/gfx942. The 30,000,000 target is **committed total output tokens/hour** (8,333.33 output tokens/s), not 30M code-only tokens/hour. Code-output and reasoning-output are measured as subsets. Accepted patches/tasks per hour and cost per accepted task remain separate engineering-goodput metrics.

The system must maximize, in order:

1. independently accepted engineering work per dollar and per wall-clock hour;
2. task-class quality and correctness;
3. committed output goodput;
4. TTFT, TPOT/ITL, p95/p99 queue delay and reliability;
5. cost and resource efficiency.

Raw tokens/second is not the winner criterion on its own.

## 2. Runtime portfolio and evidence state

The exact candidate profile IDs are registered in the existing profile registry:

| Profile | Engine / model path | Role | Current decision |
|---|---|---|---|
| `seekr_fp8_rocm_v1` | Seekr Inkling-2-Mini FP8 + ROCm vLLM, commit `391877c0f3` | First baseline candidate | External model-card report describes one MI300X/gfx942 validation at a 32K prompt; repository status remains UNQUALIFIED until its own pinned receipt passes |
| `sglang_mini_rocm_v1` | SGLang + ROCm, exact Inkling-2-Mini path | Independent challenger | Separate source audit and hardware qualification; do not borrow flags or evidence from vLLM |
| `llamacpp_rocmfpx_v1` | llama.cpp / ROCmFPX | Correctness reference / fallback candidate | Exact build and weight variant must be pinned; include Mini mix optimization and gfx942 NVFP4 scale correction where applicable |
| `radiance_iq4r_dflash2_v1` | Radiance IQ4R-V4 + DFlash2 | Research candidate | No promotion until exact artifact, license, hashes and engine identity are verifiable |

The external Seekr report is a candidate lead, not a local qualification receipt. The official vLLM recipe is useful for engine-specific flags and benchmarking protocol, but its displayed default configuration and verified hardware matrix must not be silently treated as MI300X qualification for the Seekr FP8 variant. Record source URLs, capture date, model revision, weights, runtime commit and the precise hardware/shape that was actually measured.

A profile is eligible for normal live traffic only after its exact model/weight/tokenizer, engine build, ROCm/driver, container, GPU identity, workload, correctness and quality gates are independently verified and its hardware status is `SUPPORTED`. `MOCK_TESTED`, `EXPERIMENTAL`, `UNQUALIFIED` and `BLOCKED` profiles may be researched but must not receive production coding traffic.

## 3. Parallel specialist assignment

Start with up to five logical workers under the existing hierarchical task and budget limits. Work is concurrent at the research/implementation layer, not by sharing an unbounded prompt or writing the same files.

| Worker | Ownership | Parallel deliverable | Restrictions |
|---|---|---|---|
| Runtime coordinator / dispatcher | Experiment registry, run leases, candidate queue, scorecards | Assigns disjoint tasks, enforces hardware lease, compares receipts and proposes the current winner | No engine patch ownership, no self-approval, no live promotion |
| vLLM / Seekr specialist | `seekr_fp8_rocm_v1` and vLLM-specific adapter/config | Validate launch renderer, ROCm path, DSpark, AITER and vLLM scheduler knobs against the exact artifact | Does not edit SGLang/llama.cpp files; no GPU launch without lease |
| SGLang specialist | `sglang_mini_rocm_v1` | Model/kernel compatibility matrix, SGLang-native DSpark, Radix/HiCache/LMCache and scheduler experiments | Never copy vLLM CLI flags, JSON or scheduler code |
| Alternative-runtime specialist | llama.cpp/ROCmFPX and conditional Radiance artifact audit | Correctness reference, quantization/weight identity audit, backend-op tests and fallback report | Different weight formats are separate variants; unverified artifact is not routable |
| Independent performance + coding evaluator | Sealed coding tasks, benchmark corpus, profiler analysis and scorecard verification | Runs matched workload evaluations, calculates uncertainty, quality, accepted-work goodput and cost | Read-only against candidate implementation; owns holdouts and final verdict |

The coordinator may dispatch several research, static-analysis, documentation, CPU, compile, mock and unit-test tasks simultaneously. Each implementation worker has a separate worktree, exact base SHA, ChangeIntent, path ownership, deadline and inherited budget. Shared-file conflicts are resolved by the existing serialized integration authority.

## 4. GPU lease: parallelize work, serialize one-card measurement

The campaign has one physical MI300X. Therefore:

- Several runtime-specialist agents can optimize different engine branches at the same time.
- CPU-only source inspection, static compatibility checks, code generation, test authoring, mock replay and compilation may run concurrently.
- Only one process/engine may hold the MI300X benchmark lease at a time. No concurrent vLLM + SGLang + llama.cpp server experiments on the same card.
- A GPU candidate run acquires an exclusive lease with a pinned image/model/runtime digest, maximum duration, spend cap and teardown plan. Expiry or halt terminates the job and releases the lease.
- The measured sequence is warmed control → one candidate → warmed control on the same workload and hardware. Repeated trials and a sustained soak are required before promotion.
- A separate GPU could run a genuinely parallel benchmark only as a separate, explicitly owner-approved resource with its own price, identity and cost receipt. This single-MI300X campaign does not silently rent a second card.

This avoids memory-bandwidth, HBM, queue and kernel contention that would make concurrent same-card results incomparable. It also avoids orphaned servers or stale GPU allocations contaminating the next candidate run.

## 5. Real-time coding dispatcher

Use the existing inference admission boundary and profile registry. The dispatcher consumes a typed request:

- task class: short edit, repository exploration, multi-file implementation, test/debug, long-context review or tool-heavy workflow;
- exact task/repository SHA, context length, required tools and acceptance criteria;
- deadline, priority and inherited token/runtime/USD budget;
- session identity, prefix/cache identity and active tool-loop state;
- eligible profile IDs and their verified scorecard fingerprints.

The dispatcher must rank only profiles with a current, independently verified scorecard for the matching model/weights, GPU, runtime, precision and workload class. A scorecard from a different GPU, quantization, checkpoint or engine version is not transferable.

### Selection policy

1. Filter out `UNQUALIFIED`, `BLOCKED`, stale, expired or fingerprint-mismatched profiles.
2. Enforce hard correctness, coding-quality, tool-call, security, reliability, deadline and per-class latency floors.
3. Rank remaining profiles by accepted patches/tasks per dollar and per hour; use committed output goodput, p95/p99 latency, retries and cost as additional dimensions.
4. Use code-output TPS only when the exact code-token classifier and its receipt are available. Otherwise mark that objective UNAVAILABLE and do not infer it from total output TPS.
5. Keep the existing session pinned to its runtime while stateful tool loops or active decode streams exist. A switch requires zero active streams, a drain, safe state handoff or a new session, and a recorded reason.
6. Apply hysteresis and a minimum evidence window so noisy one-run wins do not cause route flapping.
7. If no profile qualifies, use the existing safe behavior: queue, return a clear unavailable/blocker state, or route only to a separately qualified approved profile. Never silently fall back to an unqualified engine.

### One-card routing limitation

On this one-MI300X deployment, the dispatcher may select the best *currently active qualified profile* for a request, but it cannot route simultaneously to independent vLLM and SGLang servers on the same card. Changing the active engine is a controlled service-level operation: drain, verify zero streams, stop the old server, attest memory/port release, start the next pinned profile, health-check, then admit traffic. Per-request cross-engine routing becomes possible only with separately qualified independent hardware lanes or a future safe multi-engine architecture backed by measurements.

## 6. Required experiment and scorecard receipt

Every candidate run records:

- run ID, worker ID, task/worktree SHA, exact profile ID and canonical profile hash;
- model revision, tokenizer/processor hashes, weight fingerprints and quantization;
- engine commit, build/container digest, ROCm/driver/compiler and kernel versions;
- physical GPU UUID/count, HBM, host RAM/NUMA/PCIe and available telemetry;
- workload manifest SHA, seed, task class, prompt/context distribution, concurrency and offered load;
- warmup, control/candidate/control order, repetition count, soak duration and lease;
- input, cached input, uncached prefill, committed total output, code subset, reasoning subset, proposed/accepted/rejected drafts and tool-wait counters;
- output TPS/hour, TTFT, TPOT/ITL, queue delay and p50/p90/p95/p99, errors, retries, cancellation and uptime;
- independent task acceptance, hidden-test results, tool-call correctness, regressions, security findings, accepted patches/tasks per hour and per dollar;
- actual cost or explicit `UNPRICED`, raw evidence artifact hashes, confidence intervals, limitations and rollback profile.

A benchmark that lacks exact engine usage counters, exact GPU identity or matching workload evidence is INCONCLUSIVE. Unknown values remain unknown; simulated/mock results are always labelled SIMULATED.

## 7. Promotion, canary and rollback

- Candidate agents can submit patches and experiment proposals; only the integration authority may integrate owned changes.
- The independent evaluator checks the same fixed tasks, repository snapshot, budget and acceptance criteria for each runtime candidate.
- Promotion requires repeatable improvement beyond measurement noise and all correctness/quality/security/latency/cost floors. A microbenchmark or one lucky run is insufficient.
- Experimental traffic is not served to ordinary coding tasks. Any canary requires an explicit operator approval, a named task cohort, a traffic cap, a time/cost ceiling and immediate rollback.
- Runtime switching requires a recorded scorecard and a zero-stream/drain check. A regression restores the last qualified pinned profile.
- No worker can change the evidence evaluator, widen the workload permissions, increase the budget, grant itself GPU access or merge its own patch.

## 8. Resource and safety boundary

This document does not start agents, launch a GPU, download weights, rent compute, create a public endpoint, change drivers/firmware, spend credits or merge a PR. GPU work requires prospective owner approval of the exact instance, price, remaining credit, maximum spend, duration and teardown. Keep the existing `production-ready-default-off`, `live_enabled=false`, `sign_enabled=false`, `send_enabled=false` and `execution_authority=NONE` invariants.

## 9. Definition of complete

- Runtime agents have separate tasks, worktrees, capability scopes and reproducible manifests.
- vLLM/Seekr, SGLang and alternative runtimes can be optimized in parallel without shared-file collisions.
- One physical MI300X has one exclusive benchmark lease and one active serving engine at a time.
- The experiment registry records every attempt, including regressions and dead ends.
- The dispatcher never routes to an unqualified or stale scorecard.
- Task-class selection optimizes accepted engineering goodput under quality, latency, reliability and budget floors.
- Session affinity, drain, switch and rollback are tested.
- All hardware qualification and the 30M committed-output/hour target remain unqualified until exact, sustained, independently verified receipts pass.

## References

- Seekr Inkling-2-Mini FP8 ROCm profile: https://huggingface.co/seekr-org/Inkling-2-Mini-FP8-ROCm
- vLLM Inkling-2-Mini recipe: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Hugging Face runtime hill-climb methodology (separate RTX PRO 6000 experiments): https://huggingface.co/blog/inkling-2-mini-inference-hillclimb
- AMD ROCm MI300 workload optimization: https://rocm.docs.amd.com/en/docs-7.2.4/how-to/rocm-for-ai/inference-optimization/workload.html
