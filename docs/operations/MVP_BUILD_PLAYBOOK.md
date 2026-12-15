# MVP Build and Integration Playbook

> **FUTURE / HOLD.** Последовательность ниже — исторический planning template, не активное поручение. Любой запуск требует нового owner-approved GoalContract.

## MVP definition

Build only the minimum system that proves the three outcomes: AMD code-generation endpoint, repository-aware coordination, and independently verified multi-agent development. Do not integrate every researched layer in the first campaign.

## Work-package order

The machine-readable authority is MVP_WORKSTREAMS.json.

### Wave 0 — baseline and source pins

- MVP-001: exact upstream repo/commit/licence matrix and compatibility dossier.
- MVP-002: AMD hardware fingerprint and serving result schema.
- MVP-003: vLLM/AITER baseline profile for the exact GPU/model combination.

### Wave 1 — agent and repository plumbing

- MVP-004: expose Studious repo-intelligence functions through a read-only adapter.
- MVP-005: integrate multi-agents as the worktree runner and collect run records.
- MVP-006: integrate AgentSync MCP for presence, claims, messages and overlap warnings.
- MVP-007: build a protected clean-checkout evaluator and one merge queue.

These workstreams may progress in parallel once their interfaces are frozen.

### Wave 2 — measured alternatives and universal shell

- MVP-008: compare ATOM with the vLLM baseline as a separate backend.
- MVP-009: compare SGLang on its current AMD preview path, with deterministic-quality checks.
- MVP-010: add Tree-sitter support for one missing source language at a time.
- MVP-011: add a goal-to-task planner, capability registry and deterministic plan validator.
- MVP-012: add component effectiveness scoring and reversible active/dormant/archived lifecycle.

### Wave 3 — Studious pilot and hardening

- MVP-013: run paired solo-vs-swarm work on bounded, real Studious tasks.
- MVP-014: qualify end-to-end clone/install, recovery, security and performance.
- MVP-015: only if evidence shows a real need, research temporal memory/Graphiti or multi-node MoRI/Mooncake.

## Definition of done

The MVP is accepted only when:
- actual AMD GPU, ROCm, engine and model revisions are recorded;
- one compatible model can be served through an OpenAI-compatible endpoint;
- a real worker can use that endpoint without a provider-specific orchestration change;
- Studious repo context is returned with exact SHA/range/hash and coverage gaps;
- two non-overlapping tasks can run in isolated worktrees and status/claims are visible;
- overlap warnings cause a serialized handoff before editing shared owners;
- an independent evaluator reproduces tests from a clean base and exact patch;
- paired solo/team evaluation reports accepted-task rate, regressions, tokens and time;
- optional layers can be put dormant or archived without deleting evidence or weakening protected invariants.

No financial/on-chain action is part of this acceptance.
