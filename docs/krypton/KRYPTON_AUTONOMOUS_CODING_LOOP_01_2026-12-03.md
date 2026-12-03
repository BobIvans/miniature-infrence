# KRYPTON-CODE-LOOP-01 — bounded autonomous coding loop

**Status:** implementation candidate, Draft PR stacked on Krypton Control Center #87.  
**Repository:** Miniature Inference.  
**Base SHA:** `01a468d8045ad4e14782a4e5732d44b5455d01be`.  
**Canonical owners:** Miniature owns TaskGraph, AgentScheduler, EventStore, budgets, halt and evaluator contracts. Studious owns RepoIntel graph and read-only capsule production.

## What this change implements

- Adds a bounded sequential dispatcher over the existing DAG and canonical task ledger.
- Keeps plan-only as the default. Worker execution requires `execute=True` and a unique operator approval reference.
- Checks the exact scheduler/repository SHA, goal ownership, non-empty owned paths, worker capability and distinct evaluator identity.
- Executes one task at a time. Dependencies become ready only when their predecessor has an ACCEPTED evaluator verdict.
- Records run start, task dispatch and run finish in EventStore. The raw approval reference is never stored; only its SHA-256 digest is recorded.
- Stops on halt, worker interruption, failed/retryable candidate or evaluator rejection. No automatic retry is performed.
- Limits a run to 32 task attempts and uses concurrency fan-out one.
- Never commits, pushes, creates a PR, merges, deploys, signs or sends transactions.
- Labels MockWorker/MockEvaluator outcomes as SIMULATED. A non-mock adapter is not automatically labelled production-qualified.

## Lease lifecycle correction

The existing single-task runtime now:
- returns RUNNING tasks to READY and releases the lease when halt is observed after claim but before worker start;
- releases the lease after a worker returns a retryable non-accepted candidate;
- records retryable state and releases the lease if evaluator invocation fails;
- retains the lease on a worker crash so expiry/recovery can advance the fencing token;
- continues to rely on the scheduler's fenced submit and independent evaluation transitions.

## Hierarchical task-budget enforcement

- A task governor is the intersection of the requested task envelope and the parent worker/goal envelope.
- The effective child limit is the stricter value for each token, output, tool-call, model-call, runtime, fan-out, depth and cost dimension.
- Task usage propagates into the worker and goal governors. A task cannot widen a parent limit.
- Reserved goal tokens are not passed into the task child envelope.
- The Hermes adapter still records and charges its measured session after the model run; this is accounting/admission evidence, not a provider-side streaming kill switch.

## Explicit non-claims and remaining gates

This is an orchestration layer, not proof of an unattended production coding agent.

1. Hermes #18 uses a linked Git worktree, not an OS/container sandbox. Before unattended execution against private workspaces, add and qualify OS/container isolation, filesystem/network policy, resource limits and process-tree cleanup.
2. The current MockEvaluator verifies artifact presence only; it does not execute acceptance commands. A real evaluator must run allowlisted tests in a clean, isolated candidate checkout and emit a hash-bound receipt before production coding goodput can be counted.
3. Studious #723 is a separate producer PR. Miniature #16 can verify a local capsule, but a fresh capsule export from an accepted, CI-green Studious SHA must be pinned before live two-repository context is claimed.
4. Hermes requires 64K+ verified context and evidence for server-enforced output caps and qualified hardware. The current 33,280-token Inkling profile and unqualified MI300X do not satisfy those gates.
5. Budget charging in Hermes currently occurs after the measured session; it is not a provider-side hard aggregate spend kill switch.
6. This PR does not execute a real Hermes worker or provision compute. Unit/integration tests use MockWorker + MockEvaluator and must be labelled SIMULATED.

## Validation to require

- plan-only leaves READY tasks unchanged and writes no execution event;
- missing approval and reused approval references are denied;
- sequential dependent DAG executes in order in SIMULATED tests;
- halt before dispatch creates no worker dispatch;
- retryable worker failure releases the lease and pauses the run;
- duplicate evaluator/worker identities are rejected;
- lease expiry, crash recovery and stale fencing regression suite remains green;
- clean-checkout, sandboxed command evaluator and capsule producer/consumer integration are separately verified before promoting to unattended mode.

## Safety defaults

Keep `production-ready-default-off`, `live_enabled=false`, `sign_enabled=false`, `send_enabled=false`, and `execution_authority=NONE`. No merge is requested.
