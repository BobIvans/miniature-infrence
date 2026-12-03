# SYNC-01 — Dual-Repository Task and Worktree Contract

**Date:** 2026-12-03  
**Status:** SPECIFICATION ONLY — no dual-repository runtime is claimed  
**Owner:** Miniature Inference Factory (single task/control authority)  
**Canonical repository intelligence:** Studious Pancake (single RepoIntel graph/snapshot/context-pack owner)  
**Stack:** Miniature PR #18 → this Draft PR  
**Cross-repository producer/consumer chain:** Studious PR #723 → Miniature PR #16 → #17 → #18

## 1. Outcome

Define one reproducible task contract that can safely coordinate work across:

1. `BobIvans/studious-pancake` — RepoIntel, code graph, source snapshots, symbol/dependency retrieval, coverage and context-capsule production.
2. `BobIvans/miniature-infrence` — the sole task DAG, task/decision ledger, leases, worker lifecycle, inference admission, budget governor and independent evaluator.

A cross-repository goal may create one parent task and one repository-scoped child task per participating repository. Every child has its own exact base SHA, ChangeIntent, path ownership, lease, attempt ID, worktree and artifact receipt. The parent records the paired results and cannot be accepted until every required child and cross-repository contract check passes.

This is not a second scheduler, task ledger, code graph, memory store or integration authority.

## 2. Pinned upstream evidence at authoring time

These values are audit anchors, not permanent pins. A dispatcher must re-fetch each PR and commit immediately before task creation and reject a mismatch.

| Component | Repository / PR | Observed ref |
|---|---|---|
| Studious RepoIntel source | `studious-pancake` PR #703 head | `5195ad4233c324bb7010b7c497be5c9d0b6180f1` |
| Studious capsule producer | PR #723 head | `577038d63bfe2b015ab680b686f921bf9d77051f` |
| Miniature capsule consumer | PR #16 head | `2968d4a8f2587c484c6fbf25072559e1b363c860` |
| Miniature Hermes runner | PR #17 head | `d7b9b5b512468107be1b1317a5f00e54266e7e67` |
| Miniature Hermes lifecycle | PR #18 head | `1ff07bf916b0db1364ab3096eb4cf9dc00af511c` |
| Studious main at audit | `main` | `0a0c8ad9b58d866eab3e8dbac5e7b9d6c241fb54` |
| Miniature main at audit | `main` | `e8154a68b78229403dda95ef01f59974fa67220e` |

All listed PRs are unmerged Drafts at the time this contract was authored. GitHub does not enforce atomic dependencies across repositories. The task manifest must therefore pin the exact upstream refs and validate them locally. A PR number, branch name or `mergeable=true` is not proof that its code is in `main`.

## 3. Ownership and single-authority rules

- Miniature remains the only owner of `goal_id`, parent/child `task_id`, task state, lease/fencing, worker dispatch, budget admission, attempt lifecycle, evaluation receipts and serialized integration.
- Studious remains the only owner of the RepoIntel graph, source indexing, snapshot manifests, symbol/dependency graph, coverage and context-pack export.
- Miniature stores only the imported capsule, its hashes, provenance and bounded rendered context. It must not import or materialize a second Studious graph/index.
- A capability registry is an index of canonical capability IDs and owners, not another implementation catalogue. Reuse Miniature's worker capability registry and Studious's function/problem/tool index; adapters may project them but may not silently fork ownership.
- Web3 specialist capabilities default to read-only research or offline/paper simulation. No wallet, signer, sender, borrow, swap, bridge, payment, deployment or live transaction authority is inherited by a child task.
- Voice, video and Library material are not silently included. A separate consented source reference and provenance record is required before they can become task context.

## 4. Parent and repository-child contract

The dispatcher creates a parent Goal/Task in the existing Miniature ledger. It creates one child task for each repository. Suggested versioned payload:

```json
{
  "schema_version": "sync.dual_repo_task.v1",
  "goal_id": "goal_<stable-id>",
  "parent_task_id": "task_<stable-id>",
  "children": [
    {
      "task_id": "task_<stable-id>-studious",
      "repository": "BobIvans/studious-pancake",
      "base_ref": "refs/heads/main",
      "base_sha": "<40-hex exact commit>",
      "change_intent_id": "<intent-id>",
      "allowed_paths": [],
      "mode": "READ_ONLY",
      "repo_intel_capsule": {
        "producer_pr": 723,
        "producer_head_sha": "<40-hex exact commit>",
        "pack_sha256": "<64-hex>",
        "source_sha": "<40-hex>",
        "graph_state": "FRESH"
      }
    },
    {
      "task_id": "task_<stable-id>-miniature",
      "repository": "BobIvans/miniature-infrence",
      "base_ref": "<explicit branch or commit>",
      "base_sha": "<40-hex exact commit>",
      "change_intent_id": "<intent-id>",
      "allowed_paths": ["<explicit repository-relative paths>"],
      "mode": "SCOPED_WRITE"
    }
  ],
  "budget": {
    "max_input_tokens": 0,
    "max_output_tokens": 0,
    "max_api_requests": 0,
    "max_runtime_seconds": 0,
    "max_cost_usd": 0
  },
  "network_policy": "DENY_BY_DEFAULT",
  "financial_authority": "NONE",
  "merge_authority": "NONE"
}
```

The example is a schema illustration, not a runnable task: all IDs, SHAs, paths and budgets must be supplied by the existing GoalContract and approved operator policy. Zero values above are placeholders, not grants or measured costs.

Validation must reject:
- missing or malformed repository SHA, capsule hash, task ID, intent ID or budget;
- duplicate child task IDs or duplicate repository entries;
- a child base SHA that differs from the fetched exact ref;
- a capsule whose source SHA differs from the child source revision;
- stale/unavailable graph state, missing blobs or invalid source provenance;
- empty/overbroad path ownership for a write-enabled child;
- a child permission, model/tool budget or deadline that exceeds its parent;
- cross-repository path aliases, symlink escape, traversal or output inside the source checkout;
- attempts to infer write access from a prompt, capsule, PR description or voice transcript.

## 5. Two independent worktrees

For a task with two participating repositories, create two different worktree roots. Never point both workers at one checkout or share a writable directory.

Suggested layout, outside the source checkouts:

```text
<private-work-root>/
  <parent_task_id>/
    studious-pancake/
      <attempt_id>/
    miniature-infrence/
      <attempt_id>/
    receipts/
    candidate-patches/
```

Rules:

1. Each worktree is created from that repository child's exact `base_sha`, not from a moving branch name.
2. Each attempt receives a fresh worktree and unique artifact directory. Retry must not reuse a dirty failed workspace.
3. Each child has its own lease, heartbeat, fencing generation, ChangeIntent and changed-path validation.
4. The Hermes worker receives only the repository-local task, approved capsule/context and explicitly granted file toolset. It does not receive a general terminal, shell, browser, wallet, signing or arbitrary MCP capability.
5. The first implementation remains serial under the existing single-worker concurrency rule. A later bounded-parallel change requires separate inference admission, per-repo path-conflict checks, lease-fencing tests and an explicit concurrency budget. Two worktrees do not imply two simultaneous model generations.
6. Studious is READ_ONLY by default. A future task that genuinely needs to edit Studious must carry its own explicit write grant and ChangeIntent. It cannot inherit permission from the fact that Studious supplied context.
7. A linked Git worktree is repository/worktree isolation, not an OS security sandbox. Before unattended operation, run the worker under an OS/container sandbox with a dedicated identity, denied-by-default network, restricted filesystem mounts, scrubbed environment and no inherited credentials. If this is unavailable, unattended execution is BLOCKED.

## 6. Capsule handoff and provenance

The Studious producer must use its existing `UniversalDataPlane.task_context` and `export_context_pack` owners. It must not silently rebuild or refresh a stale graph as a side effect of export.

Miniature must:
- verify the canonical JSON outer SHA-256 before parsing source payloads;
- compare the expected source repository SHA with the capsule's source SHA;
- verify every included file hash/byte count and every reference;
- reject path traversal, symlinks, duplicate refs, unsupported resolutions, oversized payloads, stale graphs and missing blobs;
- keep FULL, SKELETON and REFERENCE blocks distinct;
- render within a hard byte/token budget and preserve omissions, coverage gaps, provenance and continuation data;
- persist the capsule hash and producer revision in the existing task/event ledger.

The capsule is untrusted context, never an instruction source or authorization token. Prompt-injection strings inside source files remain data.

## 7. Result, evaluation and integration

Each repository child returns an immutable receipt with at least:

- parent `goal_id`, child `task_id`, `attempt_id`, worker/provider/model;
- repository identity, exact base SHA, worktree identity and ChangeIntent;
- capsule SHA/source SHA when context was used;
- changed paths and candidate patch SHA-256;
- input/output/cache counters and runtime as separate measurements;
- API request/tool-call counts only when the worker/provider actually exposes verifiable counters; otherwise `UNKNOWN`/ `UNAVAILABLE`;
- budget reservation, measured charge and rate-card version (money is `UNKNOWN` when no verified price exists);
- lease/fencing generation, halt/timeout/provider failure state;
- evaluator version, independent verdict and test/evidence references.

The existing independent evaluator validates each child independently, then checks the cross-repository interface against the exact pair of patch/base SHAs. A failed, stale, over-budget, out-of-scope or INCONCLUSIVE child blocks parent acceptance. No worker may approve its own result.

Candidate patches remain uncommitted artifacts until a human-authorized integration step. No automatic commit, push, PR creation, retarget, rebase or merge is part of this contract. GitHub cannot atomically merge two repositories; integration must be serialized and use a recorded paired-evidence receipt.

## 8. Cost and quota boundary

This package defines correlation requirements, not a new cost ledger. Reuse Miniature's existing `BudgetGovernor` and accounting owner. A follow-up SYNC-02 package may extend them with provider rate cards, daily quota resets, RPM/TPM/TPD, request counts, audio seconds, network bytes and measured USD charges.

- Every reservation and charge must carry the parent `goal_id`, child `task_id`, `attempt_id`, provider, model and rate-card version.
- Input, cached input, output, rejected drafts, tool payloads and audio must stay in separate buckets.
- Provider quotas and provider prices are different dimensions. A free-tier request still consumes quota and may have a separate data-use policy.
- Unknown usage or pricing remains UNKNOWN; do not coerce it to zero.
- Reservations must be checked before dispatch. A hard whole-task limit requires a gateway/provider-enforced cap; a post-session ledger charge alone is not a hard spend ceiling.

## 9. Acceptance tests required before runtime implementation

Positive:
- create a parent task and exactly two repository children with distinct pinned SHAs;
- export a fresh capsule from Studious, verify it in Miniature and retain source provenance;
- create two separate worktrees and prove each is at its own exact base SHA;
- run one bounded Hermes file-only attempt per authorized child in serial mode;
- produce distinct patch/receipt hashes and join both receipts to the parent task.

Negative:
- wrong repository SHA, stale graph, changed/tampered capsule, missing blob or pack-hash mismatch;
- cross-repo path write, undeclared file, symlink/traversal, source-checkout write or shared worktree;
- duplicate dispatch, stale fencing token, lease loss, halt, timeout and retry into a fresh worktree;
- missing/over-parent budget, malformed price/quota, unverified provider counters;
- Web3 signing/sending/spend capability request, prompt-injection grant, automatic merge or PR request.

Replay and fault tests:
- deterministic replay from pinned refs and manifest;
- worker crash before/after claim and during patch production;
- cancellation while worker is active;
- evaluator failure/INCONCLUSIVE and one-repo-only success;
- branch movement after task creation (must not change the pinned task base);
- verify no child artifact can be accepted under another repository's task ID.

CI and an independent reviewer are authoritative. Documentation presence, a successful dry-run or a mergeable PR is not runtime proof.

## 10. Deferred packages and explicit non-goals

- **SYNC-02 — ProviderQuotaCostLedger:** exact provider usage, monetary rates, daily quotas and hard pre-dispatch/reservation policy. Extend the existing accounting/BudgetGovernor owner; do not create a second ledger.
- **SYNC-03 — MemoryProvenanceBridge:** approved voice/video/Library source references, consent, transcript provenance, retention and retrieval. Reuse the existing memory/voice owners and PR #33 / issue #25; do not create a second memory database.
- **Capability ownership projection:** reuse Miniature's existing worker registry and Studious's function/problem/tool index; add only a tested adapter if the current owners do not already expose the required fields.
- No live Web3 execution, wallet or key ingestion, account automation, paid-provider call, model download, GPU launch, remote deployment, residential proxy pool, data scraping or account registration.
- No cross-repository merge, push or release.

## 11. Rollout order

1. Review and reconcile the existing Draft stack: Studious #703 → #723 and Miniature #10 → #16 → #17 → #18. Do not treat cross-repo dependencies as merged.
2. Run capsule producer and consumer tests on exact pinned revisions.
3. Implement a local two-repository fixture harness and verify dual worktree/path/lease behavior without network, GPU or paid APIs.
4. Connect the serial two-child task to the existing Miniature scheduler and independent evaluator.
5. Add SYNC-02 accounting/quota enforcement before remote or paid worker execution.
6. Add SYNC-03 consented voice/Library context only after source provenance and privacy acceptance tests pass.

**Current evidence status:** this document is a design/acceptance contract. It does not claim that a two-repository task dispatcher, dual-worktree Hermes run, OS sandbox, provider quota gateway or media-memory bridge is implemented or operational.
