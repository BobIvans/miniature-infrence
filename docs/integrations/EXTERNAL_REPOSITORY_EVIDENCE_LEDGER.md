# External Repository Evidence Ledger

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