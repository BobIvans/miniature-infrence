# Self-Evolving Swarm Architecture

Status: target architecture. This document defines boundaries and contracts; it does not claim that a runtime has already been implemented.

## 1. Objective

Build a reusable engineering system that can take a goal, assemble the smallest sufficient team, split the work, execute independent tasks in parallel, help workers review one another, verify every material result, retain useful experience and improve its own harness without corrupting its safety or evaluation rules.

The optimization target is not the number of agents or raw token volume. It is quality-qualified useful work per unit of time, GPU capacity and total cost.

No architecture can guarantee perfect code, SOTA results for every goal or profitable trading. The system can make progress measurable, failures recoverable and unsafe actions structurally harder.

## 2. One authority per responsibility

Avoid a second source of truth for any critical domain.

| Responsibility | Canonical owner |
|---|---|
| Model serving, batching, KV and GPU execution | Inference engine and inference gateway |
| Goal graph, task DAG, agent registry, claims, budgets and dispatch | Factory control plane |
| Repository inventory, source ranges, symbols, dependencies and change impact | Existing Studious Pancake code-intelligence owners, exposed through a narrow adapter |
| Market observations, strategy ownership, provenance, simulation and paper lifecycle | Existing Studious Pancake owners |
| Candidate patch and local test workspace | Worker-specific branch/worktree and artifact store |
| Acceptance criteria and protected test set | Independent evaluator |
| Actual integration and merge authorization | Single-writer integration service plus human approval |
| Halt and sensitive-action authorization | External policy/supervisor service, not the LLM |

The existing Studious Pancake source parser is Python AST-based and explicitly reports unsupported languages. Extend it behind its current interface when needed; do not create a parallel code graph. Likewise, do not create a second raw market database or flashloan executor.

## 3. Three cooperating loops and one always-on safety plane

~~~text
USER GOAL / MEASURED SYSTEM SIGNAL
              |
              v
    GOAL PROPOSER (LLM-assisted)
              |
              v
 DETERMINISTIC GOAL / POLICY VALIDATOR
              |
              v
      GOAL GRAPH + BUDGET
              |
              v
 TASK DECOMPOSER / PLAN REVIEW GATES
              |
              v
 TASK DAG + CHANGEINTENT ADMISSION
              |
              v
 CAPABILITY ROUTER + RESOURCE GOVERNOR
              |
              v
 ISOLATED WORKERS / GPU INFERENCE GATEWAY
              |
              v
 TESTS -> ADVERSARIAL REVIEW -> INDEPENDENT EVALUATOR
              |
              v
 SINGLE-WRITER INTEGRATION -> HUMAN-APPROVED MERGE
              |
              v
 ACCEPTED ARTIFACT + OUTCOME EVIDENCE
              |
              v
 EXPERIENCE STORE -> CANDIDATE SKILL / HARNESS CHANGE
              |
              v
 SEALED HOLDOUT EVALUATION -> PROMOTE OR ROLLBACK

OUT-OF-BAND SAFETY SUPERVISOR covers every stage:
dispatch stop | capability revocation | egress block | worker termination

EVIDENCE PLANE records:
goal/task events | intent decisions | model/tool traces | artifact hashes | evaluator receipts
~~~

### Loop A — Goal management

Observe measured system state, propose a goal, validate its constraints, decompose it, allocate resources and stop or revise it based on evidence. Examples include a failing quality gate, a growing retrieval gap, a throughput regression or a DeFi risk finding.

Goals and tasks are different objects. A goal says what outcome matters; a task says what bounded action produces one accepted artifact toward that outcome.

### Loop B — Task execution

Retrieve only relevant repository context; submit a ChangeIntent; obtain deterministic admission; execute in an isolated workspace; run focused tests; obtain adversarial review; run independent evaluation; integrate only an accepted patch. A rejected parent task invalidates its dependent work unless the coordinator explicitly revalidates it.

### Loop C — Experience and improvement

Record the plan, intent, model/runtime, artifact, tests, reviewer findings, evaluator verdict and cost. Extract candidate skills or harness changes. Test them offline against a pinned baseline and evaluator-owned holdouts. Promote only a versioned candidate that demonstrates a reproducible net benefit.

### Safety plane — Independent authority

The supervisor and policy service are outside the model process and recursive coordinator hierarchy. They enforce permissions and can stop the system even if a worker is stuck, a coordinator has failed or an agent refuses to cooperate.

## 4. Bounded recursive orchestration

Recursive decomposition is a capability, not an unlimited default.

A practical initial hierarchy is:

- Root coordinator: owns the user goal, global budget and system-wide constraints.
- Epic coordinator: owns one validated objective area and its task subtree.
- Task worker: owns one accepted task and one declared implementation scope.

The deterministic scheduler enforces maximum depth, fan-out, total live agents, active decode pressure, retries, runtime, tool calls and aggregate budget. All descendants inherit the root limits. A child coordinator cannot enlarge them.

The LLM may propose a decomposition, but a deterministic validator checks:
- goal and task IDs are unique;
- the dependency graph is acyclic;
- every leaf has an accountable owner, scope and Definition of Done;
- every dependency is available or explicitly blocked;
- budgets and authority fit within parent limits;
- no task duplicates accepted or in-flight work;
- a task is not dispatched before required parent evidence is accepted.

If the plan fails validation, return it for repair or escalate. Do not execute a partly valid graph.

## 5. Dynamic team assembly

Maintain a versioned capability registry, not a list of agent names. Each capability record includes supported task types, language/domain coverage, tools, model/runtime compatibility, context needs, permissions, measured quality, typical latency, cost and availability.

The planner proposes the roles needed. The scheduler chooses the smallest sufficient combination, accounting for shared GPU decode capacity and independent tool execution. Add a specialist only when there is an evidenced capability gap or a paired experiment shows a net gain.

A useful default team for non-trivial code changes is:
- planner/architect for scope and interface decisions;
- implementation owner for the patch;
- test/reproduction specialist for independent failure reproduction;
- adversarial reviewer for counterexamples and scope;
- independent evaluator for acceptance;
- integrator for cross-task compatibility.

These are responsibilities, not necessarily six concurrently decoding agents. One model session can change roles between stages when the evaluation contract permits it. The implementer must not be the sole reviewer or evaluator of its own work.

## 6. Single-chip reality

One accelerator is a shared compute resource, not thousands of independent inference engines. A factory can admit many long-lived sessions because agents wait on tools, tests, network I/O and other workers; only a subset can decode at once. More sessions do not create more output tokens per second.

The scheduler must measure separately:
- admitted sessions;
- active decode streams;
- queued decode streams;
- per-agent and aggregate output TPS;
- prefill and cache-read throughput;
- tool-wait and test-wait time;
- KV memory pressure, eviction and cache reuse;
- accepted code tasks per hour and per dollar.

Use one large model for work that needs it and smaller deterministic/model routes for bounded classification, extraction or routine checks where measured quality allows. Keep inference replicas, worker runtimes and repository intelligence separate. Share only exact, compatible prefix/KV state supported by the selected serving engine.

The claim of thousands of parallel agent work-hours is a workload objective, not a throughput guarantee. Validate it through paired real coding tasks, measured decode duty cycle, task completion and integration load.

## 7. Repository and artifact flow

Use the Studious Pancake graph as a read-only context source initially. A task request should identify the relevant goal, task, base SHA, changed symbols/paths, dependency neighborhood, affected tests and evidence sources. The adapter returns bounded source ranges and artifact IDs rather than copying the entire repository into every prompt.

Workers publish patches, test logs, build outputs, traces and reports as immutable artifacts identified by content hash. Other agents exchange references, short typed summaries and exact source ranges, not large prompt transcripts.

## 8. Promotion criteria for the whole swarm

A new topology, model assignment, memory component or orchestration framework is not promoted because its demo looks impressive. Compare it to a pinned baseline on the same frozen tasks, budget, context, tool access and evaluator.

Promotion requires:
- no violation of protected security, authority or provenance invariants;
- independently reproduced task-quality results;
- measured time/cost improvement or a justified capability gap closed;
- bounded failure recovery and auditable state;
- no unacceptable regression in tail latency, rework or integration success.

The first live coding pilot should compare solo, small-team and larger-team runs. Start with a small number of active workers and expand only from measured throughput and quality.