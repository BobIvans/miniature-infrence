# MI300X Pre-Launch Capacity and Evolutionary Swarm Playbook

**Date:** 2026-12-11  
**Status:** Proposed execution strategy; no runtime qualification or throughput result is claimed.  
**Hardware:** One AMD MI300X, gfx942, 192 GB HBM3.  
**Models:** Nanbeige4.3-3B worker candidate + Inkling 2 Mini senior-review candidate.  
**Canonical parents:** PR #94 mission manifest, PR #120 observation/memory, PR #121 model and memory roadmap.  
**Safety defaults:** live_enabled=false; sign_enabled=false; send_enabled=false; execution_authority=NONE.

## SMALL-MODEL START HERE

Build a measured, quality-gated coding factory, not a 20-agent chat room.

1. Nanbeige proposes small, independent code candidates and performs bounded repair.
2. Deterministic tools retrieve exact source, run format/type/static checks, execute tests and measure benchmarks.
3. Three logical candidate roles are enough to start: correctness/minimal, performance/resource, alternative/robustness. Logical workers are not active GPU decode streams.
4. Red Team proposes counterexamples/tests. Tests are untrusted until checked against the task contract and trusted reference behavior. Run all candidate code/tests only in an isolated unprivileged sandbox.
5. Keep multiple diverse candidate parents. Revise the best two using compact diffs and failure receipts. Preserve a fresh independent exploration branch when budget permits.
6. Call Inkling only for complex, high-risk, cross-file or repeatedly failing tasks, and only after deterministic evidence exists. Send it the top one or two candidates, not every transcript.
7. An independent evaluator decides acceptance. Neither workers nor Inkling can self-approve a patch.
8. Save source hashes, diffs, tests, benchmark receipts, decisions, failures and next actions in the existing EventStore/Artifact Store/MemoryArchive. Never store hidden chain-of-thought.
9. Optimize accepted coding goodput and accepted tasks per hour, while also reporting raw output TPS, p95 latency, quality and HBM/KV pressure.
10. No guessed HBM split, speculative speed promise, automatic BIOS/partition change, model download, GPU launch, paid spend, deployment or merge without owner approval.

Read the detailed sections below only when needed. Do not copy entire histories into model prompts.

## 1. Mission and target semantics

The mission is to maximize useful, independently accepted coding work per hour on one MI300X.

Task 003 target gates:
- 30M delivered coding-task completion output tokens/hour as the first strict gate;
- 100M/hour as the primary research target;
- 300M/hour as an extreme research stretch, not a forecast.

Arithmetic:
- 30M/hour = 8,333 output tokens/second;
- 100M/hour = 27,778 output tokens/second;
- 300M/hour = 83,333 output tokens/second.

These are required rates, not expected MI300X performance. The prior 190.9 decode output tokens/s at concurrency 8 and 122.2 end-to-end output tokens/s for a 32,768-token technical-document workload must remain a separate reference until reproduced on the exact pinned workload.

Report separately:
- aggregate output tokens/s and tokens/hour;
- Nanbeige output and Inkling output;
- delivered coding-task completion output tokens;
- accepted code-output tokens from the versioned benchmark parser;
- accepted patches/tasks per hour;
- input, cached-input, uncached-prefill, output, accepted-draft and rejected-draft tokens;
- TTFT, TPOT, p50/p95 latency, queue wait and tool-wait;
- evaluator pass rate, regression rate, tool-call correctness and retries;
- HBM peak/headroom, KV allocation/blocks, host RAM, CPU, transfers, power and thermal state.

Never count cached input, prefill, rejected speculative drafts, tool payloads or discarded candidate output as accepted code output. Reuse existing accounting fields. Do not create another token ledger.

**Primary objective:** maximize independently accepted coding output and accepted tasks per hour, subject to quality, correctness, latency, resource and safety floors. Raw TPS is a diagnostic metric, not the promotion criterion.

## 2. Highest leverage before GPU availability

All of this can be built with CPU fixtures/mocks, without model downloads or GPU usage.

### Freeze the evaluation contract
- Build a hash-pinned workload corpus: short/medium/long prompts, simple edits, multi-file changes, tests, long-context debugging, tool cycles, repeated failures, code review and performance optimization.
- Include synthetic fixtures and authorized real repository tasks.
- Pin task spec, base commit SHA, tokenizer/model identity, test commands, benchmark data, environment and seeds.
- Separate visible development tests from protected holdouts.
- Measure accepted patch quality, test correctness, code-output tokens, task completion, latency and resource consumption.
- Test the evaluator parser against every output format. Parser errors invalidate throughput claims.

### Build the deterministic path first
- Exact-SHA RepoIntel retrieval and source-linked ContextPack.
- Format, lint, type checking, static analysis and test discovery.
- Patch parsing and changed-symbol/changed-file impact analysis.
- Test/build caches keyed by exact inputs and toolchain fingerprints.
- Compact failure extraction: error category, failing test, relevant stack frames, source line and artifact hash.
- Candidate diff and benchmark comparison.
- Independent evaluation receipts and rollback receipts.

Do not spend model tokens on operations deterministic tools can perform more accurately.

### Prepare model/runtime adapters
- Pin checkpoint, tokenizer, model config, serving fork, source commit, container, ROCm/PyTorch/SGLang/vLLM/AITER versions and license.
- Keep Nanbeige SGLang-on-gfx942 qualification separate from Inkling's pinned Seekr ROCm vLLM candidate.
- Prepare health, metrics, queue and cancellation adapters in mock mode.
- Record exact API/parser support. Generic model-card examples do not prove compatibility with the chosen ROCm build.
- Implement the one-card memory ledger before co-hosting: weights, graph/workspace, activations, KV pools, convolution state, draft state, vision memory, allocator fragmentation and safety headroom.
- Do not use the assumed 110 GB / 70 GB split or independent per-process memory fractions as a reservation protocol.

### Prepare isolation and recovery
- One immutable TaskSpec per run, exact base SHA and path/interface ownership.
- One isolated worktree per candidate; no shared writable source directory.
- One serialized integration writer.
- Atomic task/path leases, fencing tokens, process-tree STOP, checkpoint/release/resume and durable artifact receipts.
- CPU-only deterministic test fixtures and sandbox qualification.
- No arbitrary shell execution or network egress from candidate code.

### Prepare instrumentation
- PR #19 remains benchmark code owner.
- Implement W4-12 topology/one-second early-signal sampler and W1-17 inference usage projection.
- Prepare ROCm Systems Profiler, ROCm Compute Profiler, AMD SMI, transfer benchmark and engine metrics adapters.
- Capture model/request/worker/run identity for every metric.
- Use light telemetry continuously; enable heavier traces only in matched profiling runs.

**Pre-GPU deliverable:** reproducible CPU/mock workload, evaluator, resource simulator, routing/admission tests, sandbox tests, memory ledger and operator evidence packet.

## 3. First GPU qualification order

Do not load both models and immediately start a large swarm.

1. Read-only host/firmware/BIOS/kernel/ROCm/system fingerprint and GPU health.
2. Verify model source, license, checkpoint hashes, runtime compatibility and serving API.
3. Reproduce Nanbeige alone, then Inkling alone, with fixed prompts and a single active request.
4. Run each model's isolated concurrency sweep at 1, 2, 4 and 8, subject to actual runtime limits.
5. Record per-model throughput/quality/latency/KV/HBM and peak host-resource use.
6. Start the second model only after the first server's measured reservations are known. Serialize server startup under the shared HBM ledger.
7. Test both servers resident but idle, then one active at a time, then concurrent load and escalation load.
8. Test OOM, cancellation, process restart, context spikes, cache eviction and queue fairness.
9. Compare co-resident and model-exclusive profiles. The extra residency must improve useful work, not merely keep two processes alive.
10. Only after these gates pass, run the small evolutionary flow sweep.

If the two runtimes do not fit with safe KV/runtime headroom, do not force co-residency. Qualify an alternative serialized judge profile: pause/drain, controlled unload/load and resume from a checkpoint. Compare end-to-end cost. Never silently shrink another process's KV pool.

SPX/NPS1 remains the default whole-device baseline. DPX/NPS2 and other partition modes are separate owner-approved experiments, never automatic boot-time changes.

## 4. Model role and escalation

### Nanbeige — high-volume worker candidate

Default route for bounded patch proposals, test-failure triage, small repair loops, code explanation, structured extraction, alternative algorithms, test-case proposals and compact checkpoint drafts validated by schema/evidence.

Do not ask it to reproduce the whole repository or every historical chat in context. Supply the task capsule, selected source ranges, current diff, relevant tests and one next action.

### Inkling — senior reviewer / architect candidate

Escalate only for cross-file/subsystem design, high-impact tradeoffs, security-sensitive changes, repeated deterministic failure with useful new evidence, material disagreement between candidates, selective Vision, or final review of the best one or two candidates.

Inkling review is advisory. It returns structured review/evidence/issues/required tests/recommendation; it cannot commit or approve its own review. Keep turns/output bounded.

### Deterministic-first routing

Before any model call:
1. retrieve relevant exact source;
2. check whether a parser/query/test/static tool can solve the subtask;
3. reuse accepted artifacts/cache only when exact fingerprints match;
4. call Nanbeige for a bounded creative/repair task only if inference adds value;
5. route to Inkling only when escalation criteria are met.

Review budget is a measured allocation. Compare no-review and selective-review variants; do not hard-code a fixed percentage before evaluation.

## 5. Evolutionary cross-iteration loop

Use the useful AlphaEvolve principle: diverse program proposals + objective evaluators + a persistent population/archive. Do not assume many agents talking to one another automatically become more intelligent.

### Round 0 — task contract

Create a compact immutable capsule: objective/acceptance, exact repo/base SHA/worktree, relevant source ranges, verified facts, tests/benchmark command, budgets, source hashes and one next action.

### Round 1 — independent divergence

Start with three candidate roles. They receive the same base task/evidence but do not see sibling candidates yet.

- **A — Correctness/minimal:** smallest maintainable change with explicit invariants.
- **B — Performance/resource:** complexity, allocations, concurrency, I/O and measured hot path; no optimization outside the evidence.
- **C — Alternative/robustness:** materially different approach or edge-case-heavy implementation.

Optional fourth role: Red Team proposes counterexamples/tests, not production code. If only three decode streams are available, do not launch a fourth model stream; Red Team can work after candidate generation or use deterministic fuzz/property testing.

Use independent prompt variants and temperature only as controlled variables. Diversity is not created by random temperature alone.

### Deterministic filtering

For every candidate: parse/validate patch, check allowed paths/symbols, run formatting/lint/types/static checks, visible/regression tests, vetted adversarial/property tests, measure performance, and verify no unauthorized file/network/process access.

A generated test is not automatically a valid oracle. Check it against the task contract and, where possible, a trusted reference implementation. Reject tests that fail known-correct reference behavior or merely encode one candidate's implementation.

### Candidate archive and selection

Keep a small Hall of Fame of 3–5 candidates with source/base/candidate hashes, strategy label, unified diff, changed symbols, test/evaluation results, benchmark/environment hash, failure categories, artifact pointers, novelty signature, parent IDs and iteration history.

Selection is multi-objective:
- hard correctness/security gate first;
- then accepted task score, performance, maintainability, patch size, risk and reproducibility;
- preserve different Pareto candidates rather than selecting only top-1;
- measure diversity by changed symbols/files, AST-level changes and behavior/test profile, not only embedding similarity;
- retain one fresh independent candidate/baseline when budget permits.

Never treat a model's self-reported fitness as ground truth.

### Round 2 — cross-pollination and targeted repair

Select the best two meaningfully different candidates. Send Nanbeige only compact descriptions, diffs, exact failure reports, benchmark comparisons and task invariants.

Ask it to preserve A's correctness while adopting B's measured optimization, repair a specific failure without broad refactoring, or propose a third solution only if both parents share a structural weakness.

The worker must cite the artifact/test evidence behind its change. Do not exchange raw transcripts or hidden reasoning. Do not mechanically concatenate patches touching the same symbols.

Keep a fresh independent branch where resources permit.

### Red Team — adversarial co-evolution

Red Team may derive edge cases, generate property-based tests, inspect concurrency/error/security/resource invariants and attempt to falsify the current leader.

Red Team may not execute arbitrary host commands, access secrets/production files, assume its tests are correct, change the objective or promote/reject production patches.

Candidate code and generated tests run only in an isolated, unprivileged sandbox with a dedicated workspace, read-only inputs, default-deny network, bounded CPU/RAM/PIDs/disk/time/output and full process-tree supervision. /dev/shm is temporary storage, not a sandbox. Running pytest in a temporary directory alone does not isolate malicious code.

### Stop or escalate

Stop when acceptance criteria and independent evaluation pass; no meaningful improvement appears across two rounds; candidates converge without new evidence; budget/deadline is reached; or a security/correctness gate fails.

Escalate the top one or two candidates to Inkling when architecture, risk, disagreement or repeated failure justifies its cost. Give it task capsule, diffs, test receipts, profiler evidence and unresolved tradeoffs. Ask for review/risk findings, not an unrestricted final patch or autonomous commit.

### Final acceptance

A clean independent evaluator checks out the pinned base, applies the patch in a clean worktree, runs protected tests/benchmark, verifies hashes and quality floors, and creates an EvaluationReceipt. Only the authorized integrator may accept/apply the patch. Proposer and reviewer cannot self-approve.

## 6. Small parallelism topology and MI300X admission

Initial software topology:
- 3 Nanbeige candidate roles;
- optional Red Team test-design role as a separate bounded job;
- deterministic evaluator/static tools on CPU;
- at most one Inkling review request in the first qualification profile;
- one physical-card benchmark lease and one global inference admission controller.

Initial active sequence sweep: 1 → 2 → 4 → 8 per model, testing only supported settings. Start cross-iteration at the smallest concurrency that increases accepted goodput without violating quality, p95, KV headroom or queue fairness. Do not force 3–4 streams if 2 is faster.

The controller may increase admission one step when backlog is real, HBM/KV headroom is safe and matched measurement improves goodput; throttle workers when Inkling/evaluator waits; checkpoint tool/CI/approval-waiting agents and release their inference slots; stop admissions/drain on OOM, thermal or runtime failure; reserve evaluator/control-plane capacity.

Use queue delay, active sequences, KV blocks, HBM headroom, output rate, TTFT/TPOT, errors and accepted goodput together. GPU utilization alone is not an admission policy.

If Nanbeige and Inkling cannot co-reside, compare a controlled serialized judge profile against co-residency. Do not claim dual-model superiority before same-task measurement.

## 7. Shared prefix, context and KV efficiency

- Arrange identical task/system instructions before variable candidate content.
- Keep static system/policy/tool schemas stable; put dynamic memory/diffs after the common prefix.
- Prefix reuse requires the exact same model/tokenizer/chat template. Nanbeige and Inkling never share KV cache.
- A prefix hit reuses only a token-identical prefix within the same engine/cache; later suffixes are still processed. A change early in the prefix can invalidate downstream blocks.
- Radix/prefix caching is not zero-extra-KV, not a guaranteed 100% hit rate and not free memory. Measure hit rate, blocks, evictions, prefill saved and HBM cost.
- Ordinary worker ContextPack: start 4K–8K; expand toward 16K/32K only when cross-file evidence requires it.
- Store logs/full diffs/raw traces as external artifacts; pass compact summaries with stable source pointers.
- Checkpoint at task boundaries, accepted milestones, context pressure and handoff.
- Do not continuously mutate a pinned lessons system prefix. Version learned rules, retrieve the relevant ones per task; frequent prefix edits destroy cache reuse.

## 8. Highest-value performance optimization order

One-variable experiments only, tied to measured bottlenecks.

1. **Correct measurement/workload:** exact token accounting, fixed task corpus, warmed/cold runs, steady-state soaks, repeated trials, independent acceptance.
2. **Admission/continuous batching:** active sequence sweep, fair queueing, cancellation, priorities and no GPU slot for tool-waiting agents.
3. **Context/prefill efficiency:** exact retrieval, context budgets, chunked prefill, concise structured output, no repeated source reads.
4. **Prefix/KV management:** same-prefix reuse, measured cache policy, supported per-model KV dtype/layout, safe eviction and concurrency limits.
5. **Host feed path:** tokenizer throughput, CPU threads, affinity, NUMA locality, pinned/pageable transfer and PCIe bandwidth.
6. **Model-specific speculative decoding:** Inkling DSpark or another supported method, with accepted/rejected draft counts and matched speculation-off baseline.
7. **Kernel path:** AITER, MoE expert GEMM, attention, fused operators, layout and graph capture only when profiles identify the hotspot.
8. **Model/loop/quantization research:** loop policy, supported quantization, draft model, LoRA/self-distillation only after data rights, runtime compatibility and held-out task quality.

Do not combine a new kernel, KV dtype, concurrency and prompt change in one experiment.

### Dynamic re-optimization triggers

| Measured condition | Next experiment family |
|---|---|
| GPU waiting between decode steps | tokenizer, CPU scheduler, request queue, launch overhead |
| High prefill/TTFT | context compiler, exact prefix reuse, chunked prefill |
| High KV pressure / evictions | context budget, concurrency, KV dtype/layout, cache retention |
| High HBM bandwidth but poor output rate | weight/KV movement, batch shape, attention/expert kernels |
| CPU/page faults dominate | thread affinity, NUMA locality, host memory, tokenizer |
| Inkling queue dominates task completion | stricter escalation, rank shortlist, asynchronous review |
| Many passing candidates but few accepted patches | test quality, code integration, independent evaluation |
| Repeated failed iterations | loop watchdog, failure taxonomy, fresh independent branch |
| Raw TPS rises but quality falls | reject candidate; restore last-known-good profile |

## 9. Memory flywheel and idle work

Use existing Task Ledger, EventStore, MemoryArchive, RepoIntel and Artifact Store:
- record every candidate as an experiment episode;
- preserve successful and failed outcomes with model/runtime/config/workload fingerprints;
- promote general rules only after repeated independent evidence;
- scope negative lessons to exact model/runtime/workload and version;
- retain raw traces as immutable artifacts and summaries as derived pointers.

Idle maintenance should be CPU-first: deduplicate events, rebuild stale indexes, compress cold artifacts after verified durable copy, prepare ContextPacks/manifests, analyze benchmark receipts.

GPU-assisted compaction is optional and low priority. Admit it only when model queues are empty, there is no benchmark lease, an idle window offsets startup/cache costs, and the global governor grants a bounded budget. GPU utilization below 20% alone is insufficient. Never delete the only raw copy after summarization.

Self-distillation/EAGLE/LoRA is a later research lane (INF-089/090), not a first-launch requirement. It requires permissioned data, held-out tasks, exact ROCm support, independent quality evaluation and rollback. Do not claim 85% draft acceptance or 30K+ tokens/s uplift in advance.

## 10. Experimental topology comparison

Compare on the same pinned tasks, base commits, seeds, token budget and total GPU request budget:

| Arm | Topology | Question |
|---|---|---|
| A | One Nanbeige worker | Single-worker baseline |
| B | 2–4 independent Nanbeige candidates, no exchange | Does independent diversity improve yield? |
| C | Same candidates + private self-revision | Does targeted self-repair improve yield? |
| D | Top-2 diversity-aware cross-pollination | Does exchanging patches/failure receipts improve accepted output? |
| E | D + Red Team generated tests | Do adversarial tests find real additional defects? |
| F | E + selective Inkling review | Does expensive review justify latency/HBM? |
| G | E/F with a fresh exploration branch | Does preserved diversity reduce mode collapse? |

For each arm report equal total model-call/output-token budget, raw output tokens/hour, accepted coding output tokens/hour, accepted tasks/patches per hour, task-class success, p50/p95, time-to-first-valid-patch, HBM/KV peak/evictions, retries/rework, Inkling review cost/share and independent verdict.

Run at least three matched repetitions and a held-out task set before promotion. Debate/consensus alone is not an acceptance signal.

## 11. Failure modes to prevent

- **20-way oversubscription:** logical workers are not decode streams; enforce global admission.
- **Mode collapse:** do not broadcast top-1 to every worker; preserve diverse parents and one independent branch.
- **Echo chamber:** share diffs/test evidence, not persuasive prose or hidden reasoning.
- **Invalid Red-Team tests:** verify against task contract/reference behavior before using as oracle.
- **Unsafe test execution:** temporary RAM directories are not sandboxing; use actual OS/container isolation and default-deny network.
- **False fitness:** test pass ratio alone is insufficient; enforce correctness, coverage, performance, maintainability and security.
- **Inkling overuse:** send only the best small shortlist and bound turns/output.
- **Stale transposition cache:** state keys include base SHA, source/config/runtime/test fingerprints and tool/environment identity. Bare AST hash/reward is insufficient.
- **Cache myth:** shared prefix is exact and engine-local; no universal cross-model KV sharing.
- **Unbounded debate:** limit rounds to 2–3 initially and stop on stagnation/no new evidence.
- **Unsafe self-commit:** candidate generation, review and independent acceptance are separate roles.
- **Premature model training:** no live base-weight mutation and no training on unlicensed/private/hidden data.

## 12. Exact repository task map

Use the existing PR #94 mission manifest as canonical runtime task graph:
- W0-01..W0-10: truth, interface, security, provider and tool audits.
- W1-02/W1-07..W1-17: durable artifacts, event replay, worker instrumentation, inference telemetry and checkpoint continuity.
- W2-01: atomic claims/leases/fencing/budgets.
- W2-06: two-real-worker overlap and patch conflict testing.
- W2-07: independent artifact/evaluation/decision receipts.
- W2-09: finite task-level loop governance.
- W2-11: deterministic evaluation without mandatory second LLM.
- W2-14: lazy hierarchical admission.
- W2-15: complementary collective problem solving.
- W2-20: event-driven platform optimization council.
- W2-23: adaptive cognitive depth T1/T2/T3.
- W2-25: independent AgentScorecards.
- **W2-27 (new):** diversity-aware evolutionary coding and evidence-based cross-iteration.
- W4-02..W4-04: early MI300X node/runtime qualification and raw Inkling baseline, without waiting for the entire swarm.
- W4-08: continuous profiler-led inference optimization.
- W4-10: maximum useful MI300X coding throughput under controlled multi-agent load.
- W4-12/W4-13: topology sampler and multi-resource admission adapter.
- W4-15: KV/cache/prefill/decode/MoE serving candidates.
- W4-16: human-approved Capacity Gate / Aim Steering.

PR #121 work packages INF-083..INF-108 cover model-specific qualification, dual-model portfolio, Local Google, context/KV admission and this evolutionary loop. Do not create another scheduler, graph, memory database, evaluator or GPU controller.

## 13. Operator trigger for the small English coding model

Read this playbook and linked Task 003/manifest. Implement documentation-backed tasks in dependency order using CPU fixtures/mocks first. Before running any model or GPU task, report exact model/runtime pins, approved resource envelope, baseline workload, sandbox proof, evaluator readiness and required owner approval.

Start with:
1. W0 read-only audit and exact TaskSpec generation.
2. W2-27 evolutionary-loop contracts and mock tests.
3. W2-11/W2-25 independent evaluator and scorecard contracts.
4. W4 model provenance, runtime/host qualification and benchmark adapters.
5. Reproduce each model alone before dual-model co-residency.
6. Run measured concurrency and topology ablations.
7. Promote only the best quality-preserving accepted-goodput profile.

Return a compact Russian operator report, but keep code, task files, schemas, commit messages and PR descriptions in English. No model download, GPU launch, BIOS/kernel mutation, partition change, provider spend, deployment or merge without explicit owner approval.

## 14. Research references

- Google DeepMind, AlphaEvolve (2025): evolutionary generation + automated evaluators + program archive; https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/
- Mixture-of-Agents (ICLR 2025): layered peer-output conditioning; useful candidate topology, not proof it is optimal for small same-model agents; https://proceedings.iclr.cc/paper_files/paper/2025/hash/5434be94e82c54327bb9dcaf7fca52b6-Abstract-Conference.html
- Smit et al., Should we be going MAD? (ICML 2024): debate does not reliably beat sampling/ensembling without tuned protocol; https://proceedings.mlr.press/v235/smit24a.html
- Lian (2026-12-02), Does Multi-Agent Debate Beat Sampling?: equal-call comparisons show convergence and interaction can erode independent-sample value; findings are recent/preprint and require task-specific replication; https://arxiv.org/abs/2612.04570
- AMD ROCm workload optimization (gfx942/MI300X): measure baseline and profile system/kernel bottlenecks before tuning; https://rocm.docs.amd.com/en/docs-7.2.4/how-to/rocm-for-ai/inference-optimization/workload.html
- AMD vLLM V1 optimization: AITER, workload-specific attention, quantization and engine tuning; https://rocm.docs.amd.com/projects/ai-ecosystem/en/latest/optimization/vllm-v1-optimization.html
- vLLM Automatic Prefix Caching: only the longest identical prefix block sequence is reused; https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/
