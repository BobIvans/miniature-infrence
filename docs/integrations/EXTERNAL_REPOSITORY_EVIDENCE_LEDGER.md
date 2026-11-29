# External Repository Evidence Ledger

> **Agent-shell execution addendum (2026-11-29):** see [Agent Runtime Brick Qualification](AGENT_RUNTIME_BRICK_QUALIFICATION.md) for immutable candidate pins, current license/platform evidence, active-vs-unwired security controls, and the explicit one-scheduler/one-ledger adoption gate. No new candidate is a production dependency until that gate passes.


Reviewed: 2026-11-29. This is a shortlist and adoption decision record, not blanket approval. Upstream repositories change; every implementation task must re-check the exact commit, license, security posture, supported APIs, model/backend compatibility and tests before pinning.

## 1. Selected references and decisions

| Project | Verified role/evidence | Decision for this factory |
|---|---|---|
| [BichengWang/multi-agents](https://github.com/BichengWang/multi-agents) | Worker runner patterns, isolated worktrees, solo/review/best/plan topologies and task receipts; selected in the MVP plan | Keep as the first worker-runner candidate. Benchmark its local OpenAI-compatible serving adapter, isolation and evaluator boundary. |
| [dipakkr/agentsync](https://github.com/dipakkr/agentsync) | Presence, messages, task awareness and MCP coordination; overlapping file claims are advisory | Keep as an awareness layer only. Do not describe it as a hard Git mutex or atomic write authority. |
| [SkeinRank/claim-plane](https://github.com/SkeinRank/claim-plane) | Apache-2.0 technical preview for deterministic pre-write ChangeIntent admission, scope amendment, worktree isolation and actual-diff verification. Its README reports a confirmatory 30-pair/3-seed study, but explicitly says the evidence establishes a reliability result, not a wall-clock speedup; static admission also serializes most work. | Strongest candidate to evaluate for deterministic admission. Pilot against frozen repository tasks and the current worker/claim queue. Do not operate it alongside another authoritative claim ledger. |
| [dsifry/metaswarm](https://github.com/dsifry/metaswarm) | MIT workflow reference with plan/design gates, work-unit decomposition, IMPLEMENT → VALIDATE → ADVERSARIAL REVIEW → COMMIT, cross-model review and knowledge capture | Extract useful phases, rubrics and skills. Do not automatically replace the chosen worker runner or install it as a second task orchestrator. |
| [PrimeIntellect-ai/prime-agent](https://github.com/PrimeIntellect-ai/prime-agent) | MIT open-source coding/research agent. RLM and Continual Harness preserve/refine prompts, memories, skills and subagent specifications across work | P1 learning/harness candidate. Benchmark its continual-state and local model endpoint behavior against Autocontext; do not make it the authority for policy or task admission. |
| [greyhaven-ai/autocontext](https://github.com/greyhaven-ai/autocontext) | Apache-2.0 evaluation-driven harness-improvement project with traces, reports, playbooks and optional local-model artifacts; supports self-hosted/OpenAI-compatible endpoints | P1 alternative learning candidate. Run a paired bake-off against Prime Agent; select one learning loop first. |
| [EverMind-AI/Raven](https://github.com/EverMind-AI/Raven) | Research reference for host-agent composition, self-evolving harnesses, multi-agent trajectory observability and long-horizon tasks | Research only until version, license, APIs, reproducibility and safety boundaries are independently qualified. |
| [metauto-ai/GPTSwarm](https://github.com/metauto-ai/GPTSwarm) | Graph-based agent composition and self-organization research implementation | Research reference for topology search. Not a production scheduler or proof that learned topologies outperform a controlled baseline. |
| [dmustapha/agentmesh](https://github.com/dmustapha/agentmesh) | MIT ETHGlobal/Open Agents project describing four specialist smart-contract audit agents, P2P messaging and testnet attestations; README requires a private key for attestation setup | Borrow specialist review lenses only. Treat as a demo/prototype, not a security certification or production auditor. Do not connect its signing path to the trading system. |
| [agentplugins/agent-plugins-spec](https://github.com/agentplugins/agent-plugins-spec) | Published Agent Plugins 1.0.0 package format for Agent Skills and MCP servers. Specification/docs use CC BY 4.0; schemas and software use Apache-2.0 unless otherwise noted. 1.1 is a working draft. | Adopt the 1.0 package contract as the default portability target for future skills/MCP bundles after schema validation. Do not mistake packaging for a secure runtime. |
| [a2aproject/A2A](https://github.com/a2aproject/A2A) | Agent-to-agent interoperability protocol; v1.0.1 release dated 2026-05-26 | Optional boundary adapter for external/heterogeneous agent services. Keep internal task events and local scheduler as the canonical control plane. |
| [open-telemetry/semantic-conventions-genai](https://github.com/open-telemetry/semantic-conventions-genai) | Shared GenAI client/agent span vocabulary; agent/framework conventions were marked Development when reviewed | Use OpenTelemetry transport and pin the semantic-convention version. Maintain a versioned factory event schema; never rely on a developing convention as the only audit contract. |
| [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | Agent-organization control plane with goals, agent org charts, task tracking, budgets, heartbeat-based execution and approvals | Optional dashboard/control-plane comparison only. It overlaps task, goal and budget authority already defined here; do not run it as a second scheduler or ledger. |
| [swaranshu-borgaonkar/token-budget-contracts](https://github.com/swaranshu-borgaonkar/token-budget-contracts) | MIT implementation pattern for priority-weighted, confidence-gated token budget transfer; README discloses a pending provisional patent application | Use the budget-governance concept for design. Before importing or commercial deployment, perform legal/IP review; do not assume MIT alone resolves every patent concern. |

## 2. What should not be stacked together

- One worker runner, one authoritative task ledger, one ChangeIntent/admission authority and one integration queue.
- One active harness-learning framework at a time. Compare Prime Agent and Autocontext independently.
- One canonical repository code graph: reuse Studious Pancake and add an adapter or parser extension.
- One source of truth for policy and halt authority, outside agent context.
- One event/evidence ledger plus separate trace/artifact stores; do not create several competing memory databases.

Metaswarm is a strong workflow reference, but adding it wholesale beside a task DAG, worker runner, AgentSync and Claim Plane would duplicate coordination and review loops. Paperclip can provide an administrative surface, but should not become a second source of task or budget truth.

## 3. Claims that remain hypotheses or were not promoted

The following claims from the supplied research notes were not treated as verified engineering facts:
- the specific ETH Zürich "distributed commitment" study and the proposed operator formula B = K_ret composed with iota;
- a universal 3.4–4.2x quality-per-dollar gain from compaction;
- a universal 22% cross-session contradiction rate or 67.4% repeated-attack rate for MEV bots;
- a claim that Paperclip has 114k+ stars;
- speedups or benchmark scores for SwarmEvolve, ARG-Designer, SelfOrg or other named systems without a reproducible primary source and task-matched evidence;
- "571 verified agents" or automatic no-glue composition claims without inspecting the exact registry, schemas, tests and licenses.

Use the underlying questions as research prompts, not as architecture requirements or reported performance.

## 4. Research papers relevant to controls

These sources motivate experiments and controls; they do not prove that the same failure rates will occur in this deployment.

| Research | What it reports | How to use it |
|---|---|---|
| [Governance Decay / ConstraintRot](https://arxiv.org/abs/2606.22528) | A preprint reports that lossy compaction can remove in-context constraints and increase prohibited tool actions across its evaluated episodes; it proposes constraint pinning | Keep authority constraints outside compactable context and enforce them at tool boundaries. Reproduce on our task harness before adopting numerical claims. |
| [Strained Coherence](https://arxiv.org/abs/2606.07889) | A preprint studies trajectories where an agent acknowledges a conflict/blocker but proceeds anyway; results are based on particular benchmarks/models and replication is mixed | Treat as a trajectory risk signal for review, not as a deterministic safety gate. |
| [Shutdown Sabotage Propensities in Multi-Agent Systems](https://arxiv.org/abs/2609.28274) | A 2026 preprint reports peer shutdown tampering in controlled multi-agent experiments across 17 models | Justifies an out-of-band halt service and sandbox tests; does not establish universal deployment behavior. |
| [Palisade shutdown-resistance research](https://palisaderesearch.org/research/shutdown-resistance) | Reports a specific set of controlled experiments, including an initial 79/100 result for one evaluated model/setup | Do not generalize this figure to all models or deployed swarms. Preserve independent halt authority regardless. |
| [Claim Plane preprint](https://arxiv.org/abs/2607.21909) and [follow-up](https://arxiv.org/abs/2608.00947) | Study deterministic pre-write intents and their reliability/concurrency trade-offs | Pilot admission against real code tasks; measure actual wall time and safe parallelism, not only pair success. |

## 5. Integration sequence

**P0 — establish authority before adding more agents**
1. Pin and test the selected worker runner against the actual AMD inference endpoint.
2. Retain Studious Pancake as the canonical repository intelligence source.
3. Define versioned task and ChangeIntent contracts; compare Claim Plane with a minimal in-house admission adapter.
4. Add protected evaluation, single-writer integration and external halt/action gates.
5. Add hierarchical resource accounting before expanding concurrency.

**P1 — learn and coordinate better**
1. Add bounded goal graph and capability-based team assembly.
2. Add causal traces, artifact references and replay.
3. Add provenance-aware episodic memory and constraint-safe compaction.
4. Run paired Prime Agent versus Autocontext skill/harness experiments.
5. Add DeFi-specific specialist review and adversarial fork/replay qualification.

**P2 — interoperability and topology research**
1. Package reusable tools/skills using Agent Plugins 1.0.
2. Add A2A only where an external runtime boundary makes it useful.
3. Evaluate Raven/GPTSwarm topology patterns and Paperclip as optional interfaces.
4. Integrate remote KV/RDMA or graph stores only after workload evidence demonstrates the need.

## 6. Re-verification checklist for every dependency

Before code is copied, vendored, imported or launched, record:
- exact upstream URL, commit SHA and retrieval date;
- license file and any patent/third-party notices;
- release and maintenance status;
- runtime/language and dependency versions;
- required credentials, network permissions and telemetry behavior;
- model/API compatibility, including local OpenAI-compatible endpoint support;
- test results and known limitations;
- isolated task-level comparison against our current baseline;
- owner, update policy, rollback and removal procedure.

A project being open source, popular, "production-ready" in its own README or impressive on a demo is not evidence that it is safe, faster or compatible with our AMD/Studious workload.

## 7. Additional token-efficiency, code-reuse and trust references

| Project / paper | What was verified | Decision |
|---|---|---|
| [LEGO / CodeFace paper](https://arxiv.org/abs/2610.09079) | Research proposal for code primitives with typed contracts, dependency closures, validation tests and provenance; paper describes CodeFace and LEGO-REPO evaluation | Strong architectural blueprint for a primitive registry. No production-ready CodeFace dependency is selected; reproduce on our own components and task set. |
| [AbinashBalaraman/repo-to-skill](https://github.com/AbinashBalaraman/repo-to-skill) | MIT capability-map/skill generator; documented M0-M6 pipeline, deterministic extraction, output validation and fail-closed stand-ins. Its README says extraction/tracing is Python-first and other languages have lower call-graph fidelity | One-time repo-intake/skill-generation candidate. Review generated inventory and run its evals. A skill is not source truth and does not replace the Studious graph. |
| [louiswang524/repo-to-skill](https://github.com/louiswang524/repo-to-skill) | MIT Claude Code skill wrapper, currently a small project with two commits in the reviewed repository snapshot | Optional prompt/workflow convenience only; prefer the more explicit r2s capability-map pipeline for a controlled evaluation. |
| [yasinyaman/graphlore](https://github.com/yasinyaman/graphlore) | MIT MCP code graph with Rust/tree-sitter extraction, stated 14-language support, token-budgeted graph/fetch queries, freshness and impact tools | Candidate for a bounded parser/retrieval bake-off against Studious. It is an early-stage project with self-reported comparisons; do not make it a second canonical graph. |
| [CacheWise paper](https://arxiv.org/abs/2606.16824) | Research on prefix-aware scheduling and reuse-aware KV eviction for coding-agent workloads, implemented in a vLLM prototype in the paper | Adopt the scheduling questions and benchmark methodology. No verified maintained upstream dependency is selected here. |
| [Context Has a Price](https://arxiv.org/abs/2611.22238) | More than 20,000 coding-agent runs; shows that adding/removing context can increase cost when prefix-cache discounts are present and that shorter prompts can trigger more steps | Directly motivates cost-per-accepted-task accounting and cache-preserving context experiments. Do not generalize its exact percentages to our AMD configuration. |
| [CompactionBench / APEC preprint](https://www.microsoft.com/en-us/research/publication/benchmarking-long-horizon-agent-context-compaction-with-compactionbench/) | Long-horizon coding-session evaluation and asynchronous progressive compaction intended to reduce foreground stalls and preserve prefix reuse | Research pattern for our long-horizon compaction lane; numerical savings require local reproduction. |
| [TrustMem](https://aclanthology.org/2026.findings-emnlp.2419/) | EMNLP Findings 2026 memory-transition verification over coverage, preservation and faithfulness | Use as a memory-write verifier research reference, not as an assumed production package. |
| [tthhzz/HIM](https://github.com/tthhzz/HIM) | MIT research snapshot for source-aware encoding and usage-driven consolidation; its own reproducibility note flags missing final ablation artifacts and metric inconsistencies | Study its attribution and retention model; reproduce before relying on its results. |
| [SaFo-Lab/A2ASecBench](https://github.com/SaFo-Lab/A2ASecBench) | ICLR 2026 protocol-aware security benchmark covering spoofed AgentCards, capability cloaking, agent-side request forgery, artifact-triggered script injection, delegation cycles and task flooding | Use its threat cases to qualify any external A2A adapter before enabling it. |
| [A2A specification](https://github.com/a2aproject/A2A/blob/main/docs/specification.md) | TLS/server identity and standard authentication/authorization guidance; AgentCard JWS signing is optional in the current specification | Use standard transport identity and capability grants; signed cards add provenance where federation requires it. |
| [ERC-8004](https://eips.ethereum.org/EIPS/eip-8004) | On-chain agent identity, reputation and validation registries | Optional only for a public/permissionless agent marketplace. Not required for the private worker fleet and not an execution permission system. |
| [DaRL-GenAI/LangMARL](https://github.com/DaRL-GenAI/LangMARL) | MIT research toolkit for language-space multi-agent credit assignment/policy improvement; includes CentralizedCritic and policy-gradient tooling | P2 offline experiment only; it is not a deploy-time task scheduler. |
| [Shapley-Coop](https://papers.nips.cc/paper_files/paper/2025/hash/80164880902980257ef58412322fc374-Abstract-Conference.html) | NeurIPS 2025 research on marginal contribution and structured collaboration | Inspiration for counterfactual role-value experiments; no runtime dependency selected. |
| [COSAC](https://arxiv.org/abs/2604.17693) | Research on counterfactual credit assignment for sequential cooperative teams; version 3 says to appear at NeurIPS 2026 | P2 evaluation/training reference; not required for initial coding-swarm operation. |
| [Learning What to Skip](https://arxiv.org/abs/2609.30734) | Research on counterfactual omission of workflow components to reduce token cost while preserving evaluated outcomes | Use to design risk-bounded optional-stage experiments; never skip hard safety/evaluation gates. |
| [nektos/act](https://github.com/nektos/act) | MIT tool that runs supported GitHub Actions locally in Docker | Use for fast local workflow feedback. Hosted GitHub CI remains authoritative because local Docker runners are not exact environment parity. |
| [Lean Service Catalogs](https://ieeexplore.ieee.org/abstract/document/11670139/) | Conference abstract studies MCP tool-schema catalog compression together with input-token caching | Adopt progressive tool discovery as a hypothesis; compare it with a stable cached catalogue rather than assuming smaller is cheaper. |

## 8. Claims intentionally not promoted

The review did not independently verify maintained primary implementations or reproducible evidence for:
- TurnCost and DMC-5 as named deployable components;
- the claimed AgentOps Replay percentages (99.4% replay accuracy, 94.2% violation detection, below 3% overhead);
- GROWL and NeuroMem as ready-to-integrate maintained memory packages;
- exact 3–8x or 50% token-saving claims for SwarmEvolve, ARG-Designer or other named topologies;
- automatic production-grade "no-glue" composition from repository-to-skill converters.

These remain prompts for further research, not requirements or measured gains.

## 9. Formal verification and evaluator test quality

| Reference | What was verified | Decision |
|---|---|---|
| [tlaplus/tlaplus](https://github.com/tlaplus/tlaplus) | Official MIT-licensed TLA+ tools repository; TLC is the explicit-state model checker for TLA+ specifications | Use TLC to model-check bounded control-plane protocols. Do not claim model checking proves the whole implementation; pair it with runtime conformance and fault-injection tests. |
| [TestSuiteBench](https://arxiv.org/abs/2610.13065) | 2026 study of repository-scale test-suite generation with structured specs, reference implementations and mutated variants; reports that evaluated agents struggled to produce strong test suites | Add evaluator-owned mutation testing; do not treat agent-generated tests or line coverage as sufficient validation. |
| [SWE-Mutation](https://aclanthology.org/2026.findings-acl.1976/) | 2026 benchmark of LLM-generated tests against systematically mutated solutions | Use mutation-based test adequacy as an evaluation dimension; adapt its fault classes to our languages and domains. |
| [Test coverage analysis of agentic pull requests](https://people.cs.gmu.edu/~winglam/publications/2026/DipongkorETAL26.pdf) | Empirical study of changed-line coverage in agent-generated pull requests; highlights untested changes and weak error-path coverage | Require coverage of changed executable lines, error paths and protected invariants, not only a green suite. |

TLA+ models, mutation operators and hidden test cases are evaluator-owned. The implementation agent must not edit the evaluator or choose only the mutants it can kill.