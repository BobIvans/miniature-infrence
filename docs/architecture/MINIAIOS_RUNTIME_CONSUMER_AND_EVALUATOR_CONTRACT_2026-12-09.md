# MiniAIOS runtime consumer and Universal Goal Evaluator contract

**Date:** 9 December 2026  
**Repository owner:** Miniature Inference Factory  
**Producer dependency:** BobIvans/studious-pancake RepoIntel / SHA-bound context capsule contract (proposed in Studious PR #732).  
**Status:** architecture and acceptance contract only. Not a claim that runtime functionality is implemented.

## 1. Product definition

MiniAIOS is Miniature's agentic application shell: a persistent, governed workspace that accepts user intent, compiles task-conditioned context, decomposes a goal, runs approved tools/models/workers and independently verifies the resulting artifacts.

It is not a new kernel, a new general-purpose agent framework, a second RepoIntel graph or another canonical memory database.

Primary product promise:
**one workspace to move from intent to verified outcome, with provenance, permission, budgets and economics visible.**

## 2. Producer/consumer contract

### Studious Pancake produces
- immutable repository snapshot identity and exact commit SHA;
- graph generation and indexed SHA;
- path/symbol/dependency references and source spans;
- coverage and parser support, unsupported/excluded paths;
- task-conditioned context capsule with hashes, omissions and unknowns;
- read-only domain intelligence such as Web3 strategy/provider traces, where the corresponding MCP/branch is merged, current and usable.

### Miniature consumes
- verifies capsule hash and repository/index SHA;
- validates source policy and task budget;
- compiles a minimal working ContextBundle;
- links approved source refs to GoalSpec and task DAG;
- executes only user-authorized work;
- records run/test/review receipts;
- returns a compact reconciliation delta to the source-of-truth owner.

**No repository graph or source/topic/idea identity is rebuilt in Miniature.** If the Studious graph is unavailable, Miniature may retrieve directly from authorized GitHub/source APIs, but it must label the result as fallback and state its coverage limitations.

The producer contract is proposed in:
https://github.com/BobIvans/studious-pancake/pull/732

As of this document date that PR is open/Draft. RepoIntel graph/MCP implementation is in unmerged Studious PRs #684/#700/#703/#723; no current-main SHA-bound graph build or ChatGPT MCP connection has been verified. This consumer contract must not treat a proposal as a live dependency.

## 3. MiniAIOS runtime layers

1. **User surface:** ChatGPT-like workspace, browser companion, desktop shell, mobile app, voice and share target.
2. **Consent / policy broker:** source permission, purpose, scope, expiry, retention, revocation and human approvals.
3. **Context compiler:** source-linked context capsules, source filtering, deduplication views, token budget and context cache.
4. **Intent Delta consumer:** structured intent frames and novelty deltas from approved sources; suggests existing task updates rather than duplicate tasks.
5. **Goal / task planner:** GoalSpec, StepSpec DAG, dependencies, critical path, estimates and re-planning.
6. **Execution runtime:** durable workers, checkpoints, idempotent tool executor, cancellation, recursion guards and isolation.
7. **Cognitive router:** deterministic code first; one model where sufficient; multi-model or multi-agent only where expected value exceeds coordination cost.
8. **Evaluation / observability:** independent verification, benchmarks, cost and latency receipts, run lineage, failure attribution.
9. **Supply and product economics:** provider capability registry, compute entitlement, usage accounting, user credits and creator payouts.

These are logical boundaries, not a requirement to split the codebase into nine services. Keep canonical owners and deploy modularly until evidence supports separation.

## 4. ContextBundle contract

Minimum context manifest fields:
- task_id, goal_id, run_id, context_schema_version;
- repository/source identities and exact SHAs;
- source refs with blob hash and line/span or stable locator;
- approved/denied/omitted refs and reasons;
- source permissions, purpose, retention and expiry;
- known facts, constraints, prohibitions, decision receipts;
- novelty deltas and links to canonical idea/task IDs;
- unresolved questions and uncertainty;
- input-token estimate, hard budget and retrieval method;
- manifest hash.

Rules:
- Preserve originals outside the working context; include source pointers rather than repeatedly copying entire chats.
- Retrieval can use exact hash, normalized text, BM25/FTS, entity/symbol matching and semantic candidates. Semantic similarity only proposes candidate matches; it does not prove identity.
- Context compression is task-conditioned and loss-aware. Compare quality, relevant-source recall, omissions, rework and cost per accepted task.
- Cache keys include source version, model/provider, schema and policy hash. Invalidate on any change to these inputs.
- A stale, unverifiable or unauthorized source is rejected or marked unavailable, not silently trusted.

## 5. GoalSpec and StepSpec

Every substantial user objective becomes a versioned GoalSpec:
- objective, scope and exclusions;
- measurable definition of done and acceptance criteria;
- constraints, permissions and safety invariants;
- baseline and target state;
- required evidence and independent verifier;
- quality thresholds;
- cash/token/compute/time/tool/human-attention budgets;
- deadline and external dependencies, if known;
- uncertainty and source references.

A GoalPlan is a DAG of work steps. Each StepSpec has:
- action and expected artifact;
- prerequisites and dependency edges;
- owner/capability;
- estimated active duration and external wait distribution;
- expected tokens/compute/cash/human minutes;
- verification command or evidence requirement;
- recovery/rollback path;
- status, blocker and evidence receipt.

A conversation message or agent call is not a work step unless it creates an input/output artifact and a verifiable exit condition.

## 6. Estimation and universal progress

Report:
- minimum and expected step count;
- step counts by category;
- sequential/parallel fractions;
- critical-path step count and time;
- p50/p80/p95 completion estimates when historical calibration exists;
- external waiting and human approval time separately;
- expected cost distribution and confidence;
- biggest unknowns and sensitivity drivers.

Do not turn an unknown duration into zero. Do not equate step count with elapsed time or progress. Re-estimate only when a new verified receipt, dependency or scope change is recorded.

The planner must use historical Miniature task/run episodes for calibration. Initial estimates may be heuristic, but must be labelled uncalibrated. Amdahl's law bounds parallel speedup; observed queueing, retries, coordination, context duplication and review costs lower the actual value of extra agents.

## 7. Execution control

Every run must have:
- hard token, spend, time, tool-call and recursion limits;
- durable checkpoints and idempotency keys;
- scoped credentials/capabilities and expiry;
- cancellation and human escalation;
- per-action receipts and side-effect reconciliation;
- no tool execution from untrusted context without policy checks;
- no silent promotion from proposal to authorization.

Suggested run states:
PLANNED → READY → RUNNING → WAITING_EXTERNAL / NEEDS_APPROVAL → VERIFYING → VERIFIED / PARTIAL / FAILED / BLOCKED / CANCELLED.

State transitions must be recorded with timestamps and evidence. A task may have several partial artifacts and still not be complete.

## 8. Universal Goal Evaluator

Use a shared evaluation envelope with domain-specific validators. Do not create a single arbitrary score for every type of goal.

Measure as appropriate:
- outcome quality and correctness;
- completeness and hard-constraint satisfaction;
- safety findings;
- source/provenance completeness;
- reproducibility;
- run reliability and failure rate;
- p50/p90 latency and critical path;
- cash, tokens, compute and human cost per accepted result;
- rework and reopen rate;
- context tokens per accepted task;
- user adoption/retention where relevant;
- domain-specific economic or scientific utility.

For model/agent SOTA comparisons, pin exact model ID, API/runtime version, prompt/config hashes, tools, permissions, context generation, hardware/compute budget, benchmark version and split, judge, date and cost. Use held-out cohorts, repeated stochastic runs, blinded/independent judging, confidence intervals and published negative results.

A coding benchmark does not prove general intelligence. A model that uses fewer tokens is not better unless it retains quality, safety and provenance.

## 9. Reuse existing Studious specialist work

- PR #709 proposes evidence-backed test selection and verification gates.
- PR #713 proposes sample-aware diagnostics, causal evidence tiers and replay/fault-injection.
- PR #717 proposes read-only strategy research and Web3 data trace.
- PR #684/#700/#703/#723 are the RepoIntel producer chain.

These PRs are not merged into Studious main at this audit. Their content may guide interface design but cannot be treated as available runtime dependencies until reviewed, merged, indexed at the exact current SHA and verified.

## 10. MiniAI Pocket product integration

MiniAI Pocket is a mobile Miniature surface, not a second runtime:
- login and project/context continuity;
- coding/research assistant with explicit model/provider and cost display;
- task queue and completion evidence;
- optional learning/benchmark tasks;
- funded, clearly labelled usage credits;
- usage limits and privacy controls.

Residential IP/proxy sharing is excluded from the MVP. Cash-earnings claims require an actual funded and legally reviewed programme. The product policy and safe advertising boundary are defined in the Studious PR #732 package.

## 11. Implementation sequence

### Phase A — contract and evidence
- pin schema for ContextBundle and GoalSpec;
- verify exact producer contract, capsule hash and stale-SHA rejection;
- import a small authorized corpus, preserving raw evidence;
- build bilingual goldens and task plan examples.

### Phase B — intent and retrieval
- consume approved intent frames and novelty delta candidates;
- link deltas to existing task IDs;
- track retrieval recall, false merges, false splits and source-span fidelity;
- enforce context budget and policy propagation.

### Phase C — GoalPlan and evaluator
- decompose to StepSpec DAG;
- record estimates and uncertainty;
- calculate critical path and parallelizable work;
- compare forecasts to actual episodes;
- add independent acceptance adapters and benchmark receipts.

### Phase D — durable MiniAIOS loop
- checkpoints, retry/idempotency and loop governor;
- provider/model routing under budgets;
- human approval and revocation;
- structured run and artifact telemetry.

### Phase E — mobile product
- connect MiniAI Pocket to the same runtime and user memory contract;
- enable user-approved share/import, never hidden browser or clipboard capture;
- launch credits/reward pilots only after funding and policy gates.

## 12. Acceptance criteria

- Consumer recomputes context capsule hash and rejects stale/unbound sources.
- Every context statement can be traced to a source ref or is marked inference/unknown.
- A GoalSpec can be compiled into a DAG with expected artifacts and verifiers.
- Step count, critical path, duration and cost estimates expose calibration and uncertainty.
- Run budget/loop/cancellation controls are enforced by runtime code.
- Evaluation uses pinned tasks, held-out data, repeats and independent verification.
- Cost, latency, quality, safety and provenance remain separately visible.
- No second RepoIntel graph, memory store, task ledger or strategy catalogue is introduced.
- No residential proxy or unsubstantiated earnings claim ships under MiniAI Pocket.
- Runtime implementation must provide exact commit, tests, CI and evidence receipts before claiming completion.

## 13. Non-claims

- No claim this contract is implemented.
- No claim the Studious RepoIntel MCP is connected to this ChatGPT session.
- No claim the graph is current until its indexed SHA equals the repository SHA.
- No claim Miniature exceeds Claude Sonnet 5.5 or any other model without a reproducible comparative benchmark.
- No claim MiniAI Pocket has government compute, student earnings, mobile network permissions or platform approval.
