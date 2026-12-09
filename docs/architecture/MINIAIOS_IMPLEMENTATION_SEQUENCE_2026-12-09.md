# MiniAIOS implementation sequence — dependency and verification gates

**Date:** 9 December 2026  
**Status:** planning only; not a claim of runtime implementation or delivery time.

## Existing work that is the baseline

- Miniature PR #99: Context Flightdeck, Creator Studio, Funding Navigator and OpenAI pitch foundations.
- Miniature PR #100: Everything Agent and related product roadmap.
- Miniature PR #101: Capital Market / Universal Compute architecture.
- Miniature PR #104: Western AI capital flow and OpenAI/U.S./EU strategy.
- Miniature PR #106: $12B two-year acceleration and partner presentation package.
- Studious PR #684/#700/#703: RepoIntel graph/query/MCP chain; open/unmerged at this review.
- Studious PR #723: SHA-bound context capsule CLI; open/Draft and stacked on #703.
- Studious PR #709/#713: verification selection and performance diagnostics; open/unmerged.
- Studious PR #732: proposed MiniAIOS/Intent Delta/evaluator contract and MiniAI Pocket policy.

The two repositories have independent merge queues. A PR in one repo does not imply a commit or runtime integration in the other.

## Build order

| Order | Work package | Owner | Entry gate | Completion evidence |
|---|---|---|---|---|
| 0 | Freeze ContextBundle and GoalSpec schemas | Cross-repo contract owners | Review of Studious #732 and Miniature consumer contract | versioned schema, compatibility fixtures |
| 1 | Merge/reconcile RepoIntel graph stack | Studious | review #684 → #685 → #686 → #700 → #702 → #703 | current-main SHA, clean/incremental parity, coverage, parser report, current build receipt |
| 2 | Expose fresh capsule producer | Studious | graph build passes for exact current SHA | #723 rebase, export CLI smoke, hash/stale-SHA tests |
| 3 | Verify consumer and context budget | Miniature | capsule producer has current SHA-bound outputs | hash recompute, permissions, stale index rejection, token/recall benchmarks |
| 4 | Intent Delta consumption | Cross-repo | canonical intent/source IDs available; no duplicate identity owner | RU/EN goldens, lineage, false-merge/false-split metrics |
| 5 | GoalPlan estimator | Miniature | GoalSpec + task/run event history | calibrated step/ETA forecasts, critical-path tests |
| 6 | Independent evaluator | Miniature + Studious evidence adapters | frozen benchmark/acceptance protocol | held-out runs, human adjudication, independent receipts |
| 7 | Durable orchestration integration | Miniature | scheduler/runtime owner map and frozen interfaces | checkpoint/retry/cancel/loop/budget tests, restart replay |
| 8 | MiniAI Pocket mobile surface | Miniature | same runtime contract; app/privacy review | mobile UI, share-import, funded credit ledger, platform review |
| 9 | Reward programme or network supply | Separate specialist workstream | funding, legal, platform and abuse approvals | audited rewards or approved workload marketplace; no proxy by default |

## Dependency rules

- Step 3 does not begin by pretending #723 is already a live backend.
- Step 4 does not reimplement Studious source/topic/idea identity.
- Step 5 does not count prompts or agent messages as work steps.
- Step 6 reuses Studious #709/#713 evidence selection and diagnostics where they become available; no second diagnostics engine.
- Step 7 uses the canonical Miniature scheduler and durable worker owners; no duplicate execution runtime.
- Step 8 uses the same account, permission, credit and evidence ledger; no separate mobile memory.
- Step 9 cannot be enabled by UI configuration alone and does not inherit approval from the AI assistant feature.

## Required quality dashboard

- source occurrence recall;
- novelty delta recall;
- false-merge / false-split rates;
- provenance completeness;
- capsule freshness and stale-rejection rate;
- context tokens per accepted task;
- GoalSpec completeness;
- predicted vs actual step count and p50/p80 duration error;
- critical-path reduction vs single-worker baseline;
- cost per accepted outcome;
- task quality / safety / reproducibility;
- retries, rework, cancellations and external-wait share.

Report denominator, test split, code SHA, config SHA and sample count for every metric. Unknown remains UNKNOWN.

## Stop conditions

Stop or downgrade to PARTIAL if:
- source coverage is incomplete or ambiguous;
- graph/index SHA is stale;
- permission or retention cannot be established;
- source-to-delta lineage is broken;
- model/tool access is unavailable;
- goal acceptance criteria are underspecified;
- calibration sample size is inadequate;
- safety, privacy or app-store requirements are unresolved;
- cost/latency claims cannot be reproduced.

## Delivery rule

One owner per canonical module, one bounded implementation PR per task, no mass merge. Documentation completion, source pinning, unit tests, runtime qualification and product release remain different statuses. 
