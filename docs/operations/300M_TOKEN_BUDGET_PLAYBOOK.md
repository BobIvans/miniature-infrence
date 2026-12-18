# Coding-Token Budget Playbook — FUTURE / HOLD

> Исторический бюджетный сценарий не является текущим лимитом, throughput goal или разрешением запускать агентов. Новый budget envelope утверждается владельцем вместе с четырёхускорительным manifest.

## 1. Treat the allowance as an aggregate resource

A stated 300M coding-token allowance is not a single 300M-token context window, guaranteed 300M generated code tokens, a guaranteed concurrent-agent count or unlimited tool/API usage. The effective account allowance and billing treatment must be checked in the actual coding service. Track input, cached input and output separately for every agent and run.

Optimize for **accepted code and verified tasks per unit of aggregate token use**, not raw token consumption.

## 2. Suggested initial allocation envelope

Use these percentages as a starting budget envelope, then adjust from measured run receipts:

| Budget envelope | Initial share | Purpose |
|---|---:|---|
| Repository understanding and upstream compatibility | 10% | Exact SHA, owner map, dependency graph, model/GPU support and source/licence checks |
| First implementation passes | 25% | Engine adapter, worker adapter, repo-intelligence bridge and minimal control plane |
| Tests, integration and repair | 35% | Deterministic tests, clean-checkout evaluation, regression, error-path tests and patch refinement |
| Paired experiments and quality evaluation | 20% | Solo vs team, vLLM vs ATOM/SGLang, context-size and concurrency tests |
| Reserve | 10% | Unexpected integration blockers, source drift and final recovery |

Do not spend the evaluation/repair envelope on more parallel coding workers. More output is not useful when no one can validate or integrate it.

## 3. Token-efficiency controls

- Start every task from a repo snapshot and targeted context pack. Never send the full repository to every worker by default.
- Use a compact shared task packet, exact source references and immutable artifact IDs.
- Reuse stable system/task prefixes only when the serving engine's cache identity matches exactly.
- Separate a worker's code task from its review task; do not ask every worker to reread the same full history.
- Use deterministic scripts for formatting, imports, type checks, unit tests, diff stats, schema validation and graph queries.
- Route simple classification/extraction to deterministic tools or smaller models; reserve the best model for architecture, implementation and hard review.
- Cancel stale/duplicate tasks early. If a parent changes an interface, invalidate only dependent context packs, not every worker's entire history.
- Do not let agents re-summarize what is already in the knowledge graph; return provenance-linked source ranges and current task state.

## 4. Agent concurrency

Start with 3–5 implementation workers, plus one coordinator and one independent evaluator. Increase only when:
- work packages are genuinely independent;
- each worker has an isolated worktree;
- API/RPC/provider quotas are respected;
- the integration queue does not become the bottleneck;
- the paired benchmark shows accepted-task lift rather than only more patches.

A reasonable soft ceiling is 4–8 concurrent focused implementation workers when the harness supports them. If the task graph has only two independent tasks, run two workers. Do not manufacture parallelism by splitting coupled changes.

## 5. Spend gates

Each work package has input/output token, wall-time and optional cloud-cost limits. Stop dispatch when a limit is reached. For model endpoints with unknown price, mark the run UNPRICED; do not claim a cost-per-task result. Budget controls must account for already-running calls, which can finish after a stop request.

Never start a GPU instance without verifying the actual SKU, hourly price, available credit, expiry, storage billing and a hard stop/teardown procedure. This playbook does not authorize cloud spend.

## 6. Required dashboard

Per task and run, retain:
- input, cached-input and output tokens;
- model/endpoint and engine commit;
- wall time, queue time and retry count;
- worker role, task ID, branch/worktree and repo SHA;
- tests executed, pass/fail, independent review and merge outcome;
- patch size, accepted/rejected status and regression count;
- GPU utilization, output TPS, total TPS, latency and quality where serving benchmarks ran;
- actual cost or explicit UNPRICED.

Primary outcomes: accepted patches per hour; accepted patches per million aggregate tokens; cost per verified task; regression/rollback rate; time from task-ready to integrated patch.
