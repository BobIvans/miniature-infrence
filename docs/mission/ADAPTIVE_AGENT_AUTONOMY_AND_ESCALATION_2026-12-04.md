# Adaptive Agent Autonomy and Execution-Budget Extension

**Mission:** \`CC-MASTER-2026-12-04\`  
**Status:** contract only; runtime not yet implemented

## Principle

**Bound execution authority, not intelligence.** Do not apply a tiny global token/step/tool ceiling to every agent. Inkling 2 Mini's trained three-pass core remains unchanged. The control plane limits external model requests, tokens, tools, retries, child tasks, time, cost and device privileges.

The current Inkling values (8 steps, 12 model calls, 20 tool calls, two retries, zero child agents, 4,096 new tokens per call and 900 seconds) are a QUICK/SMOKE_PILOT profile only.

## Complexity profiles

- QUICK — short lookup, formatting and one-file correction.
- STANDARD — multi-file implementation and ordinary debugging.
- DEEP — root-cause analysis, architecture, complex research, cross-repository work and Type-2 review.
- LONG_HORIZON — multi-stage migrations, full product work and extended multi-agent tasks.
- EXPERIMENTAL — unfamiliar systems, new model/runtime, unusual requirements and uncertain feasibility.

Each profile must carry a finite TaskSpec envelope. The coordinator can request large but finite limits for complex tasks; 24-hour attempts or lower schema caps can be implemented as resumable milestones. Limits are not model intelligence caps.

## Extension workflow

Before exhaustion, an agent can emit an \`ExecutionBudgetExtensionRequest\` with task/run/attempt IDs, current TaskSpec hash, consumed and remaining budget, progress/evidence refs, checkpoint artifact, strategies attempted, why more work is needed, requested extra tokens/model/tool/time/compute/cost, risk and rollback.

Only the user or an already approved narrow policy may grant the extension. A grant creates a new immutable TaskSpec hash and attempt generation. The agent cannot approve or change its own limits. If no useful progress, budget or safe route remains, pause and preserve the checkpoint.

## Stagnation

Progress can be a new source fact, eliminated hypothesis, successful reproduction, narrowed failure, dependency resolved, improved test or accepted artifact—not only a code diff. Repeated action signatures, unchanged hashes, repeated identical failure and circular dependencies identify true loops. A task-specific no-progress window is used; complex research/engineering gets a wider window and intermediate review.

At stall: checkpoint, stop new admissions, cancel/reap children if needed, request a strategy/profile change or user extension. Do not blindly retry the same profile/strategy on identical state. STOP/revoke always overrides. No agent can self-escalate.

## Required tests

QUICK exhaustion and extension; DEEP/LONG_HORIZON task completion under wider approved bounds; approval/denial; new TaskSpec/attempt generation; no self-escalation; research progress without a source diff; strategy change after repeated failure; process-tree STOP; immutable budget receipts.
