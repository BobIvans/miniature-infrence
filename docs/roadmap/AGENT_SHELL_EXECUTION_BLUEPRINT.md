# Agent Shell Execution Blueprint

**Status:** executable implementation plan; no runtime source code is claimed by this document.  
**Baseline reviewed:** main at e8154a68b78229403dda95ef01f59974fa67220e (2026-11-29).  
**Parent assignment:** [Task 001 — Universal Agent Shell](TASK_001_AGENT_SHELL_AND_MI300X_FACTORY_LEAD.md).  
**Current active backlog:** INF-058 through INF-089.

## 1. Current repository truth

The current main contains the strategy, architecture, safety contracts, work-package backlogs and task assignments. It does **not** yet contain src/, schemas/, tests/, a pyproject.toml, a CLI, or a running worker/ledger/evaluator. This is intentionally a specification repository at the point of this execution plan; the next implementation PRs must create the executable layer.

The factory is a generic engineering control plane. Its first deployment target is the one-MI300X $100 credit campaign, but the shell itself must not hard-code a model, chain, wallet, DEX, or business objective.

## 2. Non-negotiable ownership model

| Concern | Canonical owner | Not an authority |
|---|---|---|
| Goals, task DAG, task states, leases, fencing, budgets and approvals | One shell control-plane ledger/service | AgentSync board, worker planner, prompts, dashboard |
| Agent execution | One selected worker adapter behind the shell's WorkerPort | A second scheduler inside a runner |
| Repository code intelligence | Studious Pancake RepoIntel through a read-only, SHA-bound adapter | Nexum Graph, Neo4j, Agrama or an extra RAG graph |
| File-write admission | ChangeIntent service plus deterministic diff verifier | Advisory file claims, chat messages |
| Evaluation and acceptance | Independent evaluator and protected test manifest | Implementer, reviewer LLM, orchestrator self-report |
| Integration | One serialized merge queue and authorized maintainer | Any worker or semantic-merge suggestion |
| GPU model-generation capacity | Separate inference-admission scheduler | Agent task scheduler |

Presence, leases, file claims and sandbox capabilities are different concepts. A heartbeat says an agent is alive; it does not prove that the agent still owns a task. A file claim warns about intended overlap; it does not authorize or prohibit a Git write. A Git worktree separates checkouts; it does not provide OS/network isolation.

## 3. Donor selection before implementation

Complete INF-083 before selecting the runtime core. INF-083 is read-only. Once its single-owner ADR is accepted, the first code PR is the implementation of INF-084 (contracts/schemas and deterministic plan validation). Do not start ledger, worker or parallel agent execution PRs until that contract PR is merged and its conformance tests pass. Read [Agent Runtime Brick Qualification](../integrations/AGENT_RUNTIME_BRICK_QUALIFICATION.md).

The intended short list is:
- Control-plane alternatives: Vibey, Paperclip, and Orchestrator.inc. Compare them as **alternatives**, not layers.
- Worker adapter: BichengWang/multi-agents or a narrow native Codex CLI adapter. Do not invoke its own planner as a second canonical task DAG.
- Awareness: AgentSync as an optional status/message mirror only.
- Semantic impact: Nexum Graph as a non-authoritative experiment against Studious RepoIntel.
- Workflow patterns: metaswarm roles/rubrics where portable.
- Trace analysis: Agent TraceBench; Retrace is pre-alpha research only.

The bake-off must inspect actual source call sites, tests and security wiring. A control that exists in a class but is not called by the real dispatch path counts as **not enforced**. Do not vendor an entire product unless its adapter surface and ownership boundaries are proven smaller and safer than the alternative.

## 4. First working vertical slice

The first runtime release must demonstrate one complete, local, deterministic path:

1. Create a root GoalContract with a budget envelope, repository identity and exact base SHA.
2. Propose a small task DAG and validate unique IDs, one accountable owner per task, acyclic dependencies, valid scopes, accepted states and child-budget inheritance.
3. Persist the goal, tasks and append-only events in the selected durable store.
4. Atomically claim one task with a renewable lease and monotonically increasing fencing generation.
5. Start a mock worker in a unique Git worktree and an actual OS sandbox. The worker receives only its task packet, permitted context references and narrowly scoped capabilities.
6. Require a versioned ChangeIntent before any candidate file write. After the worker returns, verify the actual changed paths and hashes against the admitted intent.
7. Save the patch and run logs as immutable, content-addressed artifacts. The ledger stores their references, hashes and provenance.
8. Run evaluation from a clean checkout, with test ownership separate from the implementer. Bind the receipt to the exact base SHA, patch SHA, evaluator version and test-manifest SHA.
9. If evaluation fails, route typed findings through a bounded review/fix/re-review state machine. Every round has a deadline, token/tool budget and maximum iteration count; the original failure evidence remains immutable.
10. Admit only the accepted patch to the serialized integration queue. No worker writes to or merges main.
11. Restart the service during a mock run; reconstruct state from the durable ledger and prove that an expired worker with an old fencing token cannot publish or integrate.
12. Emit correlated traces and replay the deterministic mock run without live provider calls.

**The vertical slice is not complete** if it only creates a CLI, only writes schemas, runs tests in the implementer's mutable worktree, or reports a worker's self-declared success.

## 5. Target source layout

The following is a target boundary, not a requirement to create every file in the first PR.

~~~text
miniature-infrence/
├── schemas/
│   └── v1/
│       ├── goal_contract.schema.json
│       ├── task.schema.json
│       ├── change_intent.schema.json
│       ├── worker_capability.schema.json
│       ├── budget_envelope.schema.json
│       ├── lease.schema.json
│       ├── evaluation_receipt.schema.json
│       ├── worker_message.schema.json
│       └── artifact_receipt.schema.json
├── src/miniature_infrence/
│   ├── api/                 # stable facade and CLI
│   ├── control/             # goal compiler, DAG validator, state machine
│   ├── ledger/              # repository port, durable store, outbox, leases
│   ├── admission/           # ChangeIntent, path/symbol scope, diff verifier
│   ├── workers/             # worker ports and selected runner adapters
│   ├── sandbox/             # rootless OCI execution, policy and egress
│   ├── evaluation/          # clean-checkout evaluator, holdouts, mutation
│   ├── governance/          # capabilities, budgets, approvals, halt/revoke
│   ├── coordination/        # events, presence, messages, reconnect/backfill
│   ├── artifacts/           # content-addressed receipts and redaction
│   ├── observability/       # trace context, metrics and replay fixtures
│   ├── repo_intel/          # read-only Studious RepoIntel adapter
│   ├── inference/           # separate GPU inference-admission interface
│   └── evolution/           # offline-only skill and harness promotion
├── tests/
│   ├── unit/
│   ├── contracts/
│   ├── integration/
│   ├── adversarial/
│   ├── system/
│   └── fixtures/
└── formal/
    └── leases_fencing_budget_halt.tla
~~~

Python package naming should be finalized in the first contracts PR. Preserve the repository's spelling miniature-infrence externally; do not silently rename the GitHub project.

## 6. Implementation PR sequence

Create separate, reviewable implementation PRs against the latest main. Do not create a long stack of dependent feature branches from a stale SHA.

| Order | Suggested branch / PR | Scope | Must not include |
|---|---|---|---|
| 0 | docs/agent-shell-execution-readiness-v1 (this PR) | Donor qualification, implementation sequence, missing packages and acceptance gates | Runtime claims |
| 1 | feat/agent-shell-contracts-v1 | Versioned schemas, typed models, deterministic DAG/plan validator, state-machine contract tests | Database, workers, GPU |
| 2 | feat/agent-shell-ledger-leases-v1 | Selected durable store, append-only event log, transactional outbox, atomic claims, lease renewal, fencing, idempotency and recovery | LLM workers, inference |
| 3 | feat/agent-shell-worker-sandbox-v1 | Worker port, selected multi-agents/native runner adapter, isolated worktrees, actual OCI sandbox, ChangeIntent and diff verification | Direct main writes |
| 4 | feat/agent-shell-evaluator-loop-v1 | Clean-checkout evaluator, artifact receipts, independent review, bounded fix loop and regression tests | Self-approval or hidden-test edits |
| 5 | feat/agent-shell-coordination-observability-v1 | Outbox consumer, structured messages, AgentSync awareness adapter, trace/replay, CLI/operator controls | Second ledger or task scheduler |
| 6 | feat/agent-shell-repointer-v1 | Read-only Studious RepoIntel adapter and optional Nexum comparison | Second canonical graph |
| 7 | feat/agent-shell-hardening-scale-v1 | Adversarial sandbox tests, TLA+/model checks, mock scale/fault harness, operator runbook | Live provider/GPU spend |

INF-084 is the first code PR after the INF-083 donor ADR. It freezes the shared runtime interfaces. Only then should separate implementation agents take the ledger, worker/sandbox and evaluator/iteration slices; PR 2 freezes persistence/outbox semantics, and worker/evaluator PRs may then be split by disjoint file ownership. Every later PR is based on the latest main and records its exact base SHA.

## 7. Coordination design: fast notification, durable truth

Use one canonical database and a transactional outbox. Each event needs:
- stable event ID and idempotency key;
- goal/task/parent/worker/attempt identifiers;
- per-task or per-goal monotonic sequence;
- lease generation and ChangeIntent version where relevant;
- base/head SHA and artifact hashes;
- provenance and event schema version.

The outbox consumer may publish wake-up/status events through a lightweight stream. Consumers keep cursors and can reconnect/backfill from the canonical store. A message bus is a notification path, not a source of truth. Start with the simplest transport; add NATS/JetStream only if measured latency, fan-out or consumer isolation requires it.

AgentSync may mirror presence, task status and overlap warnings. Its claims do not replace the shell lease or ChangeIntent admission. Presence TTL and task lease TTL must be separate; a missed presence heartbeat must never silently reassign a live lease without fencing.

## 8. Sandbox and secret boundary

A Git worktree is necessary for concurrent edits but is not security isolation. For unattended or untrusted workers, the actual process launch path must enforce:
- rootless OCI/Podman/Docker execution where supported;
- read-only base filesystem and only the task worktree/artifact scratch mounted writable;
- no host home, SSH directory, wallet, browser profile, cloud credentials, Docker socket or unrelated repository mounts;
- no privileged mode, dropped capabilities, no-new-privileges, seccomp/AppArmor where available;
- CPU, memory, process-count, disk and wall-time limits;
- network denied by default, with narrowly scoped access to the inference gateway and approved source endpoints only;
- short-lived task capabilities and revocation checked by the service that performs the action.

Do not pass provider keys, GitHub administration credentials or wallet material into worker environments. Where a worker needs inference, it calls a separately authenticated inference gateway; provider credentials remain outside the sandbox. If the required sandbox cannot start, fail closed for untrusted work rather than silently falling back to a host process.

## 9. Review-fix loop

The loop is a deterministic state machine, not open-ended agent chat:

~~~text
IMPLEMENT
  -> INDEPENDENT_REVIEW
  -> CLEAN_CHECKOUT_EVALUATION
       -> ACCEPTED
       -> FINDINGS
            -> FIX (new attempt, same admitted scope or amended ChangeIntent)
            -> INDEPENDENT_REVIEW
            -> CLEAN_CHECKOUT_EVALUATION
            -> ACCEPTED | REJECTED | NEEDS_HUMAN
~~~

The loop must define a maximum round count, deadlines, root/child budget, cancellation semantics and explicit terminal states. Every finding has a stable ID, category, severity, evidence reference and required test. The implementer cannot own or edit the evaluator's protected test oracle. A model review may add findings but cannot replace deterministic acceptance checks.

## 10. Repository navigation and DeFi boundary

For each task, call Studious RepoIntel using a pinned repository SHA and return source ranges, symbol IDs, dependency/test impact, coverage state and unresolved ownership. Do not clone the full knowledge graph into this repository.

The generic shell may provide a DeFi specialist role pack with lenses for protocol logic, callback/reentrancy, economic/oracle risk, access control, chain/provider reliability, execution/MEV and integration. The adapter is read-only and cites the canonical Studious evidence.

The following belong to Studious Pancake's domain owners, not a duplicate financial system in miniature-infrence:
- fork/replay fixtures and pinned chain state;
- flash-borrow callback, repayment and protocol invariants;
- economic Monte Carlo and net-profit models;
- liquidity drift, reorg, revert-after-gas and MEV-to-inclusion simulation;
- Jupiter/Kamino/DEX/chain protocol adapters and strategy execution.

The shell may dispatch and independently review those tasks. It must not add a signer, wallet, trading graph, market database, borrow/send/deploy authority, or live execution path.

## 11. First team and ownership

Start with at most four read-only specialist reviews, then one integration owner freezes contracts:

| Role | Owns | First deliverable |
|---|---|---|
| Principal coordinator / architect | task graph, donor selection, schemas and integration order | one-owner ADR and ChangeIntent |
| Control-plane / persistence engineer | contracts, state machine, DB ledger, outbox, lease/fencing | PR 1–2 |
| Worker-runtime / sandbox engineer | runner adapter, worktrees, OCI sandbox, artifact handling | PR 3 |
| Independent evaluation / security engineer | sealed test boundary, replay, adversarial checks, review-fix caps | independent test plan and PR 4–7 verdicts |
| Repo-intelligence specialist | Studious adapter and optional Nexum comparison | read-only RepoIntel contract |
| AMD inference specialist | later Task 002 only | no GPU/cloud action during Task 001 |
| Web3 domain reviewer | DeFi role pack and Studious owner mapping | read-only risk-lens contract |

Do not have multiple agents edit the same schema, ledger repository, state machine, merge queue or canonical file. Use file/symbol ownership and serialized integration.

## 12. Acceptance for the first runtime milestone

A local-only mock run must prove:
- plan validation catches duplicate IDs, missing dependencies, cycles, owner/scope omissions and child-budget escalation;
- two mock workers cannot obtain incompatible active write leases;
- lease expiry and stale fencing generations prevent late commits;
- process restart reconstructs goals, tasks, event sequence and outbox state;
- worker filesystem/network scope is enforced by the actual launcher, not only tested in a standalone helper;
- an out-of-scope diff is rejected before integration;
- the evaluator runs from a clean checkout and its receipt is bound to exact SHAs;
- a failing task gets a bounded fix/re-review cycle and terminates predictably;
- integration is serialized and workers cannot merge main;
- operator pause, cancel, revoke and out-of-band halt survive restart;
- replay/trace artifacts are redacted and provenance-bound;
- a deterministic mock simulation scales to 1,000 logical tasks and 1/10/50/100 workers without using paid model calls or a GPU.

These are control-plane correctness targets. They do not prove that a thousand real LLM agents can run simultaneously on one MI300X.

## 13. Explicit non-goals for Task 001

- No model download, AMD cloud launch, GPU spend, paid inference, or public serving endpoint.
- No production claim for 300M, 500M, 1.2B or 2B output tokens/hour.
- No unbounded agent spawning, self-modifying policy, autonomous capability grants or agent-owned merges.
- No second task ledger, repository graph, DeFi execution authority, signer or market database.
- No vendor-specific agent transcript as canonical task state.
