# Adaptive Agent Autonomy, Budget Escalation and Permission Policy

**Mission:** \`CC-MASTER-2026-12-04\`  
**Owner:** M1-000 control plane; M1-008 independent evaluator/security  
**Status:** implementation contract for W2-09; not a deployed governor

## 1. Primary rule

**Bound execution authority, not intelligence.** Do not impose one tiny global step/token/tool ceiling on every model or task. The Inkling 2 Mini three-pass core is trained model computation and remains unchanged. The outer control plane governs model requests, tools, retries, child tasks, wall time, cost and resource use.

The initial Inkling numbers in the mission manifest are a \`QUICK/SMOKE_PILOT\` profile, not a universal maximum. A difficult or novel task may use a much larger finite envelope, provided the TaskSpec pins it and the responsible user/mission policy approves it.

## 2. Task profiles

| Profile | Example work | Budget behaviour |
|---|---|---|
| QUICK | exact lookup, small formatting, narrow edit | small default limits; low-risk auto-continuation inside envelope |
| STANDARD | multi-file implementation, ordinary debugging | wider model/tool/time envelope; independent tests |
| DEEP | architecture, root-cause analysis, conflicting evidence, cross-repo integration | large context and multiple model/reviewer calls; staged checkpoints and evidence review |
| LONG_HORIZON | migrations, end-to-end products, multi-wave work | milestone budgets, resumable attempts, explicit extensions at milestone boundaries |
| EXPERIMENTAL | new models, unfamiliar dependencies, scientific/engineering unknowns | exploratory sub-budgets with separate evaluation and risk controls |

The coordinator selects a profile using objective complexity, source coverage, uncertainty, dependency depth, reversibility and expected resource requirements. Model brand alone does not determine the profile.

## 3. Immutable TaskSpec budget envelope

Each attempt pins maximum agent steps and model calls; maximum tool calls and retry count; maximum new tokens per generation and total input/output token budgets; queue, model-request, tool and whole-task deadlines; child-task count and recursion depth; CPU/GPU/RAM/storage/network limits; monetary ceiling and provider approval ID; risk tier, permission scope and allowed tools; no-progress window, repeated-action threshold and progress evidence types; and checkpoint/resume/cancellation policy.

Limits must be finite and validated, but the schema can permit large finite values. A worker cannot alter its own TaskSpec, grant, budget reservation, recursion depth or permission.

## 4. Budget extension request

When the remaining budget is insufficient, the agent can submit an \`ExecutionBudgetExtensionRequest\` with:
- task/run/attempt IDs and current TaskSpec hash;
- consumed versus remaining input/output tokens, model calls, tool calls, time, compute and cost;
- progress evidence: changed source/patch hashes, newly passing tests, resolved dependencies, verified discoveries or accepted artifacts;
- current checkpoint and exact source/artifact IDs;
- repeated-action/no-progress evidence and strategies already attempted;
- why more work is needed and expected outcome of the requested increment;
- proposed additional token/model/tool/time/compute/cost limits;
- risk, data exposure, side effects, reversibility and rollback;
- recommended next model/provider profile and evaluator plan.

The user or an already approved policy may grant the increment. Approval creates a new immutable TaskSpec/attempt generation and budget approval receipt; it does not edit the previous run's history. A model cannot raise its own limits or approve its own request.

The response is \`APPROVED\` with signed approval/new TaskSpec, \`DENIED\` with reason/checkpoint preserved, \`NEEDS_REVIEW\` where evidence or risk is unclear, or \`BUDGET_UNAVAILABLE\` where resources are exhausted. The example request schema and UI card are owned by W2-09.

## 5. Progress-aware stagnation

Research and debugging may show progress without a code diff. Valid progress evidence includes a new source fact or reproducible citation; a hypothesis eliminated by an actual experiment; narrowed/changed error fingerprint; resolved dependency/blocker; new passing test or changed coverage; changed relevant source/patch/checkpoint hash; independently accepted artifact; or explicit valid state transition.

Stagnation signals include exact repeated action signatures, unchanged output/patch/checkpoint hashes, identical test failures, circular dependencies, unproductive repeated model/tool sequences and elapsed deadlines.

A small pilot may begin with repeated-action limit 2 and a two-step no-progress window. Those are profile defaults only. Deep and experimental tasks can use wider windows with intermediate reviewers and mandatory checkpoints. A repeated destructive/non-idempotent action is denied irrespective of the no-progress window.

Use strategy diversity: after a verified repeated failure, the planner may switch a permitted model, change the approach, ask a specialist/reviewer or request an extension. Never blindly repeat the same model/profile/action against identical source state.

## 6. Stop and recovery state machine

\`RUNNING → APPROACHING_BUDGET → EXTENSION_REQUESTED → APPROVED/PAUSED/DENIED → RESUMED_WITH_NEW_TASK_SPEC → COMPLETED/FAILED/STALLED\`

- Save a checkpoint before pausing when safe.
- STOP and user revoke override every profile, retry and extension.
- On actual exhaustion, stop further admissions and cancel/reap processes; do not claim a task is stopped until process-tree termination is confirmed.
- A paused task retains source refs, checkpoint, test evidence, patch, budget receipt and denial/review reason.
- An extension begins a new attempt generation with fresh leases and limits. Stale workers are fenced.

## 7. Permission authority is separate from budget

A budget extension does not grant new permissions. A PC-command grant does not add money/tokens. A model route does not confer access to unrelated sources. Each plane needs its own authority receipt.

For a new PC/browser/file command, show the exact operation, target, command/argv, cwd, files, network scope, requested duration, data exposure, side effects, reversibility, risk category and rollback. The user may grant a precise supported command once, for a task/session, or through a named reusable policy. High/critical actions get step-up confirmation. No grant silently expands when a command or target changes.

## 8. Required W2-09 tests

- QUICK pilot exhausts and requests a valid extension without losing checkpoint state.
- LONG_HORIZON task uses a larger approved TaskSpec and reaches acceptance without tripping QUICK defaults.
- User approves/denies one extension; approval changes TaskSpec hash and attempt generation.
- Agent cannot increase its own budget or approve its own extension.
- Insufficient mission budget denies safely without corrupting task state.
- Research progress is recognised even with no source-code diff.
- Identical repeated action and unchanged failure fingerprint eventually trigger STALLED.
- Strategy change is possible after failure, while blind same-state retry is rejected.
- STOP/revoke preempts all extensions and model/tool calls.
- Model internal passes are recorded separately from outer model requests/tool iterations.

## 9. Definition of done

W2-09 is not complete because an LLM prompt says “avoid loops”. It is complete only when deterministic control-plane tests prove finite immutable budgets, progress evidence, extension approval, anti-self-escalation, process cleanup, recovery and truthful receipts.
