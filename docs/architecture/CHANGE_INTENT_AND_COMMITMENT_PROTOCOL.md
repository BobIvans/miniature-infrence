# ChangeIntent and Commitment Protocol

Status: proposed control-plane contract. The first implementation may be file-level and single-host; symbol-level and multi-host concurrency are later qualifications.

## 1. Why a pre-write contract is needed

A presence dashboard or advisory file claim tells agents that work may overlap. It does not provide authoritative write permission. Isolated worktrees prevent many accidental collisions, but they do not prove that the patch stayed within the task's intended scope or that its assumptions are still valid at integration.

Before repository mutation, every worker must obtain a deterministic admission decision for a versioned ChangeIntent.

## 2. ChangeIntent fields

A ChangeIntent is immutable once admitted. To change scope or assumptions, create a new version referencing the previous intent.

| Field | Required meaning |
|---|---|
| contract_version | Version of the intent schema |
| intent_id / intent_version | Stable identity and monotonic version |
| goal_id / task_id / parent_task_id | Link to validated goal and task graph |
| worker_id / accountable_owner | Runtime identity and accountable task owner |
| base_commit | Exact repository commit the worker starts from |
| scope.paths | Allowed paths or path prefixes |
| scope.symbols | Optional structural resources such as functions/classes; require parser support |
| dependencies | Resource IDs and expected versions/hashes the plan relies on |
| operations | Allowed mutation classes: create, edit, delete, generated output, tests, config |
| capabilities | Tool and filesystem/network capabilities required by this intent |
| acceptance | Required tests, evaluator and output artifacts |
| budget | Maximum tokens, runtime, tool calls and any approved spend |
| expires_at | Lease/intent expiry time |
| policy_version | Version of the deterministic policy used for admission |

Illustrative payload:

~~~json
{
  "contract_version": "change-intent/1",
  "intent_id": "intent-unique-id",
  "intent_version": 1,
  "goal_id": "goal-inference-shell",
  "task_id": "INF-021",
  "parent_task_id": "INF-012",
  "worker_id": "worker-07",
  "accountable_owner": "agent-systems",
  "base_commit": "full-git-sha",
  "scope": {
    "paths": ["src/control/admission/"],
    "symbols": [],
    "allow_new_files": true
  },
  "dependencies": [
    {"resource": "task-ledger-contract", "expected_version": "sha256:..."}
  ],
  "operations": ["create", "edit", "test"],
  "capabilities": ["repo.read", "worktree.write", "test.execute"],
  "acceptance": ["unit-tests", "scope-check", "independent-review"],
  "budget": {
    "input_tokens": 120000,
    "output_tokens": 30000,
    "runtime_seconds": 1800,
    "tool_calls": 80
  },
  "expires_at": "2026-11-29T18:00:00Z",
  "policy_version": "admission-policy/1"
}
~~~

This is an illustrative schema, not a claim that the fields are already implemented. Exact machine-readable JSON Schema belongs in the runtime implementation PR.

## 3. Admission outcomes

The admission authority returns exactly one outcome:

- **ADMITTED_PARALLEL** — scope and dependencies are demonstrably compatible with active intents.
- **ADMITTED_SERIAL** — the task may run, but only after the conflicting owner releases or completes its scope.
- **DENIED** — permission, policy, budget or scope requirements are not satisfied.
- **NEEDS_REPLAN** — base SHA or dependencies are stale, scope is incomplete, or a required upstream result changed.

Every outcome includes the decision ID, intent version, active conflict IDs, policy version, reason codes, lease/fencing token if admitted, and expiry.

Unknown scope, stale state, unavailable authority, parser uncertainty and ambiguous conflicts fail closed. A system outage must not silently turn an unadmitted worker into an authorized writer.

## 4. Deterministic admission rules

1. Validate schema, identity, goal/task status and budget.
2. Verify the base commit and expected dependency versions.
3. Check permissions for every requested operation and capability.
4. Compare path-level scope with all active intents.
5. Use symbol-level concurrency only when a pinned structural analyzer can identify the relevant symbols and the authority rules permit it.
6. If independence cannot be established, serialize rather than guess.
7. Issue a lease with a monotonic fencing token and explicit expiry.
8. Record the decision before allowing mutation.

A dependency edge is not automatically a write conflict. A changed dependency can nevertheless invalidate a worker's assumptions. Track these separately: resource overlap governs mutation admission; dependency version changes govern revalidation.

## 5. Scope amendment and lease recovery

A worker that needs more scope pauses and requests an intent amendment. The admission authority checks the enlarged scope against the current active set. It must not infer permission from a patch that already touched an undeclared file.

Leases expire, but expiry alone must not permit two concurrent writes. Use monotonic fencing tokens: an old worker with a stale token cannot commit after a newer owner is admitted. On worker loss, inspect its branch, worktree and artifacts before releasing/reassigning the task. Resume from its durable state where possible.

## 6. Integration authority

Workers do not merge directly into the protected integration branch. A single-writer integration service:
- fetches the exact admitted base and candidate patch;
- checks the actual staged diff against the current intent;
- verifies dependency versions and generated-file policy;
- runs protected tests from a clean checkout;
- confirms evaluator evidence refers to the same candidate SHA;
- integrates only after all gates pass.

If the diff exceeds scope, the evaluator set was changed, or the base/dependencies drifted, quarantine the patch and request a new plan or intent version. Never accept a green test report from a worker-controlled test suite as the only evidence.

## 7. Commitment and decision ledger

The append-only ledger records goal and task decisions, admissions, denials, lease renewals, scope amendments, invalidations, approvals, reviewer findings, evaluator results, integration and rollback. Every row includes actor, timestamp, repository SHA, intent version, policy version, input evidence hashes and result.

Corrections create a superseding row. Do not mutate historical decisions in place.

## 8. Provenance-aware conflict resolution

Use explicit evidence classes:
1. human-approved policy or decision;
2. independently reproduced test or measured result;
3. source-verified external fact with retrieval time and source hash;
4. agent assertion or inference.

The class is not a universal truth score. Freshness, scope and applicability still matter. A verified fact may expire; a human policy remains in force until explicitly revised. Conflicting claims at the same tier remain unresolved and retain both source records. High-impact actions remain blocked until a policy-defined authority adjudicates them.

Do not use last-writer-wins for safety or architecture-critical state. The system must be able to explain why it trusts a fact and what evidence would invalidate it.

## 9. Integration with candidate components

- The existing AgentSync selection can provide presence, messages and task awareness. Its overlap warning is advisory, not a transactional Git mutex.
- Claim Plane is a candidate reference/implementation for pre-write admission and actual-diff verification. Its public repository documents a Technical Preview and explicitly separates reliability from measured wall-clock speedup. Run it against our frozen tasks and current worktree/merge queue before selecting it.
- Do not let AgentSync and Claim Plane both become authoritative claim stores. Choose one admission authority; other systems may consume its events or provide a dashboard.
- The worker runner, admission authority, repository-intelligence adapter and integration queue are separate interfaces.

## 10. Required tests

Test stale base, exact-path conflict, disjoint paths, same-file symbol concurrency, unknown language, dependency invalidation, lease expiry, fencing token reuse, worker crash, duplicate submission, scope amendment, test tampering, generated files, merge retry and ledger corruption. Include concurrent tests that prove only one writer can hold a protected overlapping scope.

The first release may conservatively serialize all same-file edits. Optimize for safe, verified concurrency only after the file-level baseline is correct.