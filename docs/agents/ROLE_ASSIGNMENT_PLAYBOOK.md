# Role and Assignment Playbook

## 1. The team shape

Use one coordinator, a small number of focused implementation workers and an independent evaluator. More agents are not automatically better. Begin with 3–5 active workers and expand toward 4–8 only when measured task independence, tool capacity and integration throughput justify it.

| Role | Primary responsibility | Must not own |
|---|---|---|
| Coordinator / architect | Goal intake, task DAG, component registry, interface freeze, claims, dependencies, priority and integration queue | Implementing every task or bypassing evaluation |
| Inference/runtime engineer | AMD fingerprint, engine image, model loading, serving API, runtime health and engine comparisons | Benchmark score approval |
| Kernel/performance engineer | AITER backends, graph capture, precision, batching and profiler-led bottleneck fixes | Changing quality gates to make an optimization pass |
| Repository-intelligence engineer | Adapter to Studious snapshot/AST/import/SCC/context packs; parser extension and test impact | Creating a second trading graph or evidence store |
| Agent orchestration engineer | multi-agents runner, AgentSync MCP, worktree lifecycle, claims and event bridge | Merging its own changes without independent review |
| Web3/flashloan domain reviewer | Map tasks to canonical Studious owners, strategy/runtime invariants and protocol correctness | Live provider enablement, signing, borrowing or sending |
| Security / contract reviewer | Permissions, threat model, protected paths, source/licence checks, schemas and fail-closed boundaries | Owning implementation and approving its own patch |
| Evaluation engineer (independent) | Hidden tests, clean-checkout test runs, solo-vs-team comparison, patch quality and regression receipts | Editing candidate implementation or evaluator cases |
| Integration / release engineer | Resolve patch conflicts, run full acceptance suite and prepare focused PRs | Overriding canonical owners or promoting unqualified work |

One person/agent may temporarily cover several roles. For material changes, separate implementation and evaluation.

## 2. Universal task contract

Every task packet must include:

~~~json
{
  "task_id": "GRAPH-002",
  "goal": "Add structural indexing for one unsupported language",
  "repo": "BobIvans/studious-pancake",
  "base_sha": "immutable-git-sha",
  "owner_role": "repository-intelligence",
  "owner_agent": "agent-id",
  "branch": "work/GRAPH-002",
  "worktree": "isolated-path-or-id",
  "scope": ["src/intelligence/repo_source.py", "tests/intelligence/"],
  "symbols": ["analyze_source", "build_import_graph"],
  "dependencies": ["GRAPH-001"],
  "constraints": ["read-only; no trading runtime or signer changes"],
  "hypothesis": "Tree-sitter adds correct symbol/dependency coverage for this language",
  "acceptance": ["fixture tests", "coverage receipt", "exact source refs", "independent review"],
  "budget": {"max_input_tokens": 50000, "max_output_tokens": 10000, "max_runtime_minutes": 45},
  "artifacts_in": [],
  "artifacts_out": [],
  "status": "READY"
}
~~~

Token limits above are an example task budget, not measured pricing. A real task must reserve from the active run budget. File scope is the first conflict boundary; symbol scope is more precise when the index supports it.

## 3. Planning before execution

For non-trivial work, the Coordinator must:
1. inspect the goal and exact repo SHA;
2. retrieve only the relevant code graph/context pack and current PR/claim status;
3. define the desired outcome and explicit non-goals;
4. split independent tasks and mark shared-owner dependencies;
5. specify interfaces and acceptance tests before dispatch;
6. validate that the dependency graph is acyclic and every task has one owner;
7. request a short plan review from the domain/security reviewer;
8. dispatch only when budgets, scopes and gates are valid.

An LLM may propose the plan. A deterministic validator owns whether the plan is admissible.

## 4. Implementation and cooperation loop

Plan → validate → claim → retrieve → implement in isolated worktree → focused tests → patch receipt → independent review → clean-checkout evaluation → integrate → full regression → release receipt.

Helpers may inspect another worker's patch, design a test, reproduce a failure or propose an improvement. They do not edit the implementation owner's declared files unless the coordinator transfers the claim.

## 5. Quality rules

- Every task preserves the baseline and records exact changed files/symbols.
- Reviewers check logic, missing cases, error paths, resource bounds, API semantics and upstream assumptions.
- The evaluator uses protected tests and a clean checkout. It must restore protected test/config files from the pinned base before running candidate checks if the worker can modify tests.
- LLM judgement is advisory. Deterministic tests, type checks, replay and domain invariants are required.
- Multi-agent runs are compared with a solo baseline on matched tasks. Track accepted patches per cost/time and regressions, not only workers or output tokens.
- Keep negative results, failed patches and rejected hypotheses with reason codes so they can be retrieved as anti-patterns.

## 6. Worktree and merge ownership

- One implementation worker = one branch/worktree = one task scope.
- The coordinator reserves canonical owners; multiple writers to a shared owner are serialized.
- AgentSync claims and conflict reports are awareness signals. Before integration, also compute changed-file/symbol overlap from Git diffs.
- A single merge queue verifies base SHA freshness, task claim release, tests, licence/provenance, protected-path policy and evaluator receipt.
- Workers never push directly to main. The authorized maintainer merges only after PR gates pass.

## 7. Role routing

Route by capability and evidence, not by a fixed agent-name hierarchy. A task may need multiple reviewers (for example, lending semantics plus execution/runtime), but it still has exactly one implementation owner and one accountable task owner.
