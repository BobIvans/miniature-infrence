# MI300X Small-Model Agent Brief — Read First

**Mission:** maximize independently accepted coding work per hour on one MI300X using Nanbeige4.3-3B workers and selective Inkling 2 Mini review.  
**Detailed playbook:** [MI300X_PRELAUNCH_CAPACITY_AND_EVOLUTIONARY_SWARM_PLAYBOOK_2026-12-11.md](MI300X_PRELAUNCH_CAPACITY_AND_EVOLUTIONARY_SWARM_PLAYBOOK_2026-12-11.md)  
**Canonical runtime mission:** PR #94 manifest.  
**Current model/memory roadmap:** PR #121 Task 003.  
**Status:** plans only; do not imply runtime deployment or measured throughput.

## 10 rules

1. Optimize accepted coding goodput, not raw TPS alone.
2. Nanbeige is the default worker. Inkling is an expensive senior reviewer for difficult/high-risk/cross-file cases and the top 1–2 candidates only.
3. Three independent candidate roles are enough to start: correctness/minimal, performance/resource, alternative/robustness.
4. Initial candidate generation is independent. Do not make every worker read the same top-1 draft.
5. Run deterministic format/type/static/test/benchmark checks before model debate or Inkling review.
6. Red-Team tests are untrusted until checked against task requirements/reference behavior. Run all code and tests in a real unprivileged sandbox; /dev/shm is not a security sandbox.
7. Keep a diverse top-3-to-5 candidate archive. Use compact diffs and exact failure receipts for a 2nd repair round. Limit initial evolution to 2–3 rounds.
8. Preserve a fresh independent branch when budget permits. Stop if no new evidence or improvement appears.
9. Keep logical workers separate from active GPU decode streams. Sweep supported concurrency 1/2/4/8 and admit only when measured accepted goodput improves.
10. Inkling, workers and test generators cannot approve their own changes. A clean independent evaluator and authorized integrator decide.

## First execution sequence

- Read PR #94 manifest, PR #121 Task 003, this brief and the detailed playbook.
- CPU/mock-only: prepare pinned task corpus, deterministic evaluator, sandbox tests, candidate artifacts, compact evidence schemas, resource simulator and queue/admission tests.
- GPU approval gate: qualify each model alone, then measure co-residency, then run the concurrency sweep.
- Do not use guessed 110 GB / 70 GB splits, arbitrary per-process memory fractions, 20 simultaneous decode streams, or unverified SGLang flags.
- Start from SPX/NPS1. Partition changes are separate approved experiments.
- Profile measured bottlenecks before changing kernels, runtime flags, BIOS, NUMA, clocks or HBM layout.

## One task iteration

TaskSpec → ContextPack → 3 independent candidates → deterministic evaluator → top-2 diverse parents → targeted repair → optional Red Team → optional Inkling review → clean independent evaluator → accepted artifact → MemoryArchive/DecisionReceipt

Exchange only task/acceptance contract, unified diff/changed symbols, exact test/benchmark receipts, compact failure category/artifact hash, parent ID and next action.

Do not exchange full transcripts or hidden model reasoning. Do not mechanically concatenate overlapping patches.

## Capacity measurement

Report separately: total model output tokens/s, delivered coding-task output tokens/hour, accepted code-output tokens/hour, accepted patches/tasks per hour, p50/p95, queue wait, tool wait, HBM/KV and quality. Task 003 arithmetic targets: 30M/hour (8,333 tok/s), 100M/hour (27,778 tok/s), 300M/hour (83,333 tok/s). They are unqualified targets, not promised throughput.

## Routing to Inkling

Escalate for cross-subsystem architecture, security-sensitive changes, material candidate disagreement, repeated deterministic failure with new evidence, selective Vision, or final review of the best one/two candidates. Do not use Inkling for every worker output. It gives an advisory review; independent evaluation remains the acceptance gate.

## Resource and safety boundary

One physical GPU lease. One global inference admission controller. One scheduler/Task DAG/EventStore/MemoryArchive/Artifact Store/RepoIntel. One serialized integration writer. Separate worktrees per coding task. No unapproved model download, GPU launch, BIOS/kernel/partition mutation, paid provider spend, network access from candidate code, deployment, merge or external action. Preserve live_enabled=false, sign_enabled=false, send_enabled=false, execution_authority=NONE.

## Required output

Return a concise Russian operator report with exact completed tasks/tests, model/runtime compatibility, baseline and concurrency results, accepted-goodput, bottleneck, memory/queue state, Inkling escalations, regressions, blockers and next action. Never claim a mock or vendor result as a live measurement.
