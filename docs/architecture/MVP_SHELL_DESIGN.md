# MVP Shell Design

## 1. Product boundary

miniature-infrence is a developer-side inference and agent-workspace service that can be cloned beside or inside studious-pancake. It generates and verifies code changes. It does not become part of the trading execution authority.

The first MVP has three outcomes:

1. **Inference:** serve a compatible coding model on AMD hardware where the exact model/GPU recipe permits it; compare MI300X and MI355X configurations honestly.
2. **Repository awareness:** give agents a low-token, exact-SHA view of code structure, ownership, active claims, tests, blockers and recent changes.
3. **Reliable swarm:** plan before execution, isolate workers, exchange evidence, review changes independently, run deterministic tests and integrate through one merge queue.

Do not build an all-in-one agent platform. Assemble the smallest set of existing components behind stable interfaces.

## 2. Three planes

### A. Inference plane

Coding harnesses → OpenAI-compatible model gateway → selected engine adapter → one serving engine per replica → AMD GPU.

The first reference path is Seekr FP8 + ROCm vLLM (primary baseline candidate, pin `391877c0f3`; locally UNQUALIFIED until reproduced), with AITER as the kernel layer. Radiance IQ4R-V4+DFlash2 and SGLang are sequential challenger lanes and llama.cpp/ROCmFPX the fallback — never extra servers that all receive the same request.

Rules:
- Start with the upstream-supported model/GPU recipe. Record actual GPU count, TP/EP/DP, ROCm, container digest, model revision, quantization, KV format and host-memory topology.
- Use an OpenAI-compatible endpoint so the coding swarm can change backend without changing its orchestration layer.
- Keep prefix caching, quantization, speculative decoding, batching and custom kernels as separately measured features.
- Keep an explicit smaller-model smoke-test profile for one-GPU hardware that cannot host the full target checkpoint.
- Do not claim one-GPU DeepSeek-V4.1-Flash serving merely because a multi-GPU or TP2/TP4 recipe is available.

### B. Agent control plane

Goal → Coordinator and deterministic plan validator → task DAG and durable status → AgentSync MCP presence/claims/messages → multi-agents worker runner → isolated worktrees → candidate patches and run records → independent evaluator → single merge queue.

The planner may use an LLM to propose a task graph, but deterministic code must validate:
- every task has one accountable owner, one base SHA and a declared path/symbol scope;
- dependencies are acyclic and satisfied before a dependent task starts;
- overlapping canonical files/symbols are serialized or explicitly handed off;
- each task has an acceptance command, independent reviewer and resource budget;
- protected files and invariants cannot be overridden by a worker prompt;
- all outputs are branch/worktree patches, never direct edits to the canonical branch.

AgentSync's claims and overlap warnings are an awareness layer, not a hard Git lock. Isolated worktrees, pre-push conflict scanning, CI and the merge queue provide integration protection.

### C. Repository knowledge and evidence plane

The factory calls the existing Studious Pancake src/intelligence owner through a thin adapter:

Pinned Git SHA → exact snapshot/manifest/coverage → symbols/imports/reverse imports/SCC groups → context pack (goal/runtime path/test impact/delta) → task owner/tests/dependency impact → agent claim/review/receipt.

Studious already has exact repository snapshots, deterministic manifests, Python AST symbols/imports, reverse imports, SCC grouping, budgeted context packs, snapshot history/deltas, dependent invalidation, coverage gaps and retrieval checks.

Do not create a second graph database or copy the trade graph into this service. The new adapter should query/reuse those existing functions and return compact, hash-bound context. Add Tree-sitter-backed language support behind the same parser interface when the audit confirms a real gap (Rust, TypeScript/JavaScript, Solidity and Move are the first candidates).

## 3. Small public facade

| Operation | Contract |
|---|---|
| inspect_goal(goal, constraints, budget) | Return goal class, repo SHA, relevant context refs, risks and unknowns |
| plan_work(goal, repo_sha) | Return a validated DAG with owners, scopes, dependencies and acceptance tests |
| claim_scope(task_id, agent_id) | Request task/file/symbol ownership and report any overlap |
| publish_progress(task_id, status, artifact_refs) | Publish typed status and immutable evidence references |
| evaluate_patch(task_id, patch_ref) | Run independent static, deterministic and task-specific verification |
| propose_component_change(component_id, action, evidence) | Propose activate/tune/dormant/archive/restore; cannot override protected gates |
| observe_run(run_id) | Return token, latency, task, test, error and cost telemetry |

The facade calls existing tools/adapters. It is not a new database or an LLM-driven arbitrary shell.

## 4. Universal task lifecycle

REQUESTED → INSPECTED → PLANNED → PLAN_VALIDATED → READY → CLAIMED → IMPLEMENTING → SELF_TESTED → INDEPENDENT_REVIEW → INDEPENDENT_EVALUATION → INTEGRATION_READY → MERGED_BY_AUTHORIZED_OWNER.

Terminal states include BLOCKED, REJECTED, SUPERSEDED and CANCELLED. Failed work keeps its evidence and reason code; it is not erased or silently retried forever.

The plan stage is mandatory for multi-file, cross-module, financial, schema, runtime or dependency changes. A trivial isolated edit may use the same flow with a one-node plan.

## 5. Component registry and self-improvement

Each runtime/agent/knowledge layer gets a declarative manifest with component ID, capability, upstream repo, exact version/commit and licence, owner, input/output contract, dependencies, activation signals, resource budget, quality evidence, lifecycle and rollback version.

An agent may propose registry/configuration changes. A deterministic policy engine and independent evaluator decide whether evidence is sufficient. The system can archive optional optimizers and duplicate tools, but **cannot archive protected security, financial, evidence-integrity, test or merge gates**.

Evaluate components using task-class-matched evidence:
- incremental accepted-patch rate versus the solo baseline;
- regression and escaped-defect rates;
- exact retrieval relevance and source coverage;
- context tokens saved, not merely files indexed;
- output TPS, total TPS and latency where relevant;
- cost per accepted patch and per verified task;
- failure, timeout, conflict and maintenance rates.

Do not auto-archive a component on a small sample, during an active dependent task, or because it has low usage in one unrelated workload. Prefer dormant to deletion; preserve descriptors, artifacts, provenance and resurrection signals.

## 6. Isolation and security boundary

- Agent containers/worktrees are unprivileged and scoped to their task.
- Read-only research and evaluation roles cannot modify source or protected tests.
- No production credentials, private keys, wallet state, signer, sender or chain-submission tools are mounted into coding workers.
- The inference service has no trading authority.
- Provider adapters and cloud spending remain disabled until explicitly authorized.
- Every accepted patch is tested from a clean checkout at the exact base SHA; evaluator output is bound to the exact patch hash.

## 7. MVP acceptance

The shell is useful when it can:
1. connect a coding harness to a locally served OpenAI-compatible model;
2. retrieve a small, exact-SHA context pack from Studious without sending the whole repo;
3. assign two non-overlapping tasks to isolated workers and show their live claims/status;
4. reject or serialize an overlapping claim;
5. collect worker patches, run immutable tests independently and produce one reviewable integration result;
6. compare solo versus team performance on the same real Studious tasks with cost/token/time and correctness recorded;
7. deactivate an optional component only through evidence-backed lifecycle policy, while preserving rollback and protected invariants.
