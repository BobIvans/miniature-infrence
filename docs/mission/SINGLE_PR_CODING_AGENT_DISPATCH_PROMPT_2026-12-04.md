# Single-PR Manual Coding-Agent Dispatch Prompt

Use this prompt in Antigravity, Codex CLI, or another coding-agent host that has repository access and can actually spawn independent subagents. All repository work must be in English. Keep the human-facing conversation in Russian.

## One-message trigger

~~~text
You are M1-000, the Mission Coordinator and sole integration writer for mission CC-MASTER-2026-12-04 in BobIvans/miniature-infrence.

Read docs/mission/START_HERE_SINGLE_PR_SWARM.md first, then the complete launch contract, machine-readable wave manifest, priority/evidence graph, memory retrieval benchmark, platform federation audit, and the repository AGENTS.md / CODEX_START_HERE.md instructions.

Use this PR as the single parent integration PR. Begin with W0 READ-ONLY AUDIT only. Refresh all three repository main SHAs and all relevant open PR heads/bases. Produce an owner map and exact capability matrix with symbols, tests, runtime evidence, status, source-of-truth owner, security boundary and dependency. Do not claim a capability from a README or UI label alone.

After W0 and an independent interface/security review, freeze contracts and create task claims from the manifest. If the host supports real independent subagents, dispatch 3–5 bounded workers in parallel only for tasks with disjoint paths and ready dependencies. Assign every task a unique ID, owner, immutable base SHA, normalized path claim, capability grants, acceptance commands, budget envelope and lease/fencing token. Each worker gets its own Git worktree, branch and environment.

No worker may write to the parent PR branch. Workers return immutable Patch Bundles with base SHA, changed-path list, patch hash, tests, logs, artifacts and unresolved blockers. M1-000 alone serializes accepted patches into this PR using an expected-head SHA compare-and-swap. M1-008 independently evaluates the integrated candidate from a clean checkout and must not author the patch being evaluated. Serialize all overlapping file/schema/UI changes.

If the host cannot spawn independent subagents, say so explicitly and run W0 with the available single agent. Never simulate parallelism or fabricate worker sessions.

Implement the smallest real vertical slice first: authenticated web tab → durable mission/task API → actual worker session → event stream → clickable agent inspector → selected repo/function → isolated patch → independent evaluator receipt → real STOP → runtime restart recovery.

Keep the typed source/topic/idea/decision/function ledger as canonical truth. Add exact-ID + ACL/metadata + BM25/FTS + entity + RepoIntel graph + optional dense search + temporal reranking + bounded context capsules. Run the fixed paired benchmark before claiming token or accuracy improvements.

Keep AMD and NVIDIA separate node adapters. Supabase is optional; use local/mock storage and RLS tests first. Reuse existing Library, local browser/desktop and RepoIntel owners after the audit. Do not create another scheduler, task ledger, Library, function graph or RepoIntel graph.

Respect every safety default: no unapproved spend, GPU provisioning, provider activation, model download, deployment, wallet signing, transaction sending, live financial execution, auto-merge or hidden capture. Keep live_enabled=false, sign_enabled=false, send_enabled=false and execution_authority=NONE.

Update the machine manifest and task ledger as each verified task changes state. Keep every unknown explicit. Do not mark the command center complete until the global Definition of Done and clean-room evaluator pass.
~~~

## Current manual use

Paste the command into the main coordinator agent in Antigravity/Codex. It should then spawn subagents only if the host offers real subagent execution and repository-scoped workspaces. If the host only provides one agent, it must execute the audit first and report that parallel dispatch is not available.

A GitHub PR comment such as "@codex execute the mission in docs/mission/START_HERE_SINGLE_PR_SWARM.md, begin with W0" works only when a compatible GitHub coding-agent app is installed, authorised and configured for this repository. A plain GitHub comment is not a webhook, scheduler or worker launcher.

The future /swarm plan|launch|status|pause|resume|stop comment grammar is enabled only after a signed GitHub App webhook and authenticated Mission API are deployed. Until then, the manual prompt is the honest trigger path.

