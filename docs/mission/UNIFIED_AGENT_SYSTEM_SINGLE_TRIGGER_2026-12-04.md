# Single Trigger — Unified Agent System Build

Copy this entire instruction into the Conversation of the unified integration PR. The GitHub mention must be a real `@codex` account mention (select it from autocomplete).

---

`@codex EXECUTE THE UNIFIED AGENT SYSTEM BUILD WAVE`

You are the coordinator for the one integration PR. Read these files first:
1. `AGENTS.md`
2. `README.md`
3. `docs/mission/UNIFIED_AGENT_SYSTEM_BUILD_CHARTER_2026-12-04.md`
4. `docs/mission/UNIFIED_AGENT_SYSTEM_WAVE_MANIFEST_2026-12-04.json`
5. `docs/mission/PARALLEL_LAUNCH_PLAN_2026-12-04.md`
6. `docs/mission/MEMORY_RETRIEVAL_TYPE2_BENCHMARK_PLAN_2026-12-04.md`
7. `docs/mission/INFERENCE_FACTORY_WAVE_SCHEDULER_AND_LIFECYCLE_2026-12-04.md`
8. `docs/mission/PLATFORM_FEDERATION_AND_WEB_RUNTIME_AUDIT_2026-12-04.md`
9. Existing control-plane, autonomous coding loop, worker, evaluator and UI code named by the charter.

## Dispatch

**First launch W0 read-only audits in parallel** using actual independent subagents/sessions if your runtime supports them:
- W0-01: Miniature code/runtime/entrypoint cartography.
- W0-02: Studious + Scaling Chrome Extensions canonical ownership audit.
- W0-03: PR ancestry, exact SHA, CI, changed-path and branch overlap audit.
- W0-04: security, tenant/permission, tool, sandbox, data and STOP audit.
- W0-05: shared interface freeze, baseline tests and dependency DAG.

If actual parallel subagents are available, dispatch these independent tasks concurrently with explicit task IDs and immutable source SHAs. If they are not available, state the limitation and return the exact separate session assignments needed. Do not report parallel work as running when there are no worker/session IDs and durable claims.

After W0 is accepted, freeze interfaces and exclusive path ownership, then dispatch independent W1 implementation workstreams from the manifest. Continue into memory, RepoIntel, inference/compute and cloud/browser federation only when their dependencies are accepted. Do not start all code changes before the ownership/interface audit.

## Non-negotiable one-PR concurrency protocol

- This PR is the only public integration PR for this build.
- One active implementation lease per task generation. Claims are transactional and idempotent.
- Each coding agent has its own isolated branch/worktree, exact base SHA, owned paths, budget, capability grant and fencing token.
- Same-task duplicate agents: only one gets the implementation lease; others are read-only reviewers/helpers.
- Disjoint paths may be implemented in parallel. Shared contracts and overlapping paths are serialized.
- Workers submit commits/patch artifacts plus hashes and test receipts to the shared PR/task ledger.
- Exactly one integration coordinator applies accepted commits to this PR branch, serially using expected-head SHA compare-and-swap. No force-push.
- No worker writes directly to the integration branch, creates child PRs, merges, deploys or changes evaluator policy.
- If the branch head moves, re-fetch, check path conflicts, rebase and rerun focused tests before integration.
- Stale lease/fencing tokens must be rejected.
- The PR Conversation is the notification/handoff bus; the durable task ledger is the authoritative work state.

## Implementation and proof

Build a working browser-to-worker-to-evaluator vertical slice, not a document-only update or a simulated dashboard. Start by reusing existing code and repairing/hardening its real missing paths. Preserve the typed decision/source ledger as canonical truth and add hybrid retrieval/context packing around it. Benchmark raw context, typed ledger, hybrid retrieval, hybrid plus Type-2, and adaptive evidence expansion on the same frozen corpus/query set; vendor figures are references only.

Prove:
- duplicate task dispatch cannot create duplicate active implementations;
- two real isolated workers can overlap on disjoint tasks;
- actual diff is checked against ChangeIntent and path ownership;
- one integration writer serializes accepted patches;
- the browser displays real task/agent events and can STOP workers;
- memory retrieval returns exact source references and reports token/accuracy/latency tradeoffs;
- independent clean-checkout evaluation and restart recovery pass.

Run tests in focused scope after each lane, then full repository CI after integration. Attach exact commands, outputs, test coverage, patch hashes, artifact links, base/head SHAs, limitations and a truthful status for every capability.

## Safety and authorization

Keep production/live/sign/send/transaction/deployment/auto-merge authority OFF. No wallet access, borrowing, funds movement, unapproved API/GPU/cloud spend, provider activation, private history upload or Supabase project creation. Do not expose unrestricted shell, admin privileges, credentials, cookies, hidden microphone/camera/clipboard/browser capture or personal-PC control. Local device control remains optional, explicit, visible, scoped and revocable. Fixtures and mocks remain SIMULATED.

Do not resolve old review threads or merge this PR. Keep it Draft until W0, runtime acceptance, independent review and human approval gates pass.

## Required response

Post:
1. W0 claims with agent/session IDs and lease IDs, or explicitly state why actual parallel dispatch is unavailable.
2. exact integration base SHA and refreshed source PR heads;
3. owner map, dependency graph and exclusive file ownership;
4. baseline tests and failures;
5. task IDs assigned to each real worker;
6. implementation commits/patch hashes and test receipts;
7. blockers and the next smallest verified integration step.

Do not claim the entire system is complete until the charter's global Definition of Done has passed.
