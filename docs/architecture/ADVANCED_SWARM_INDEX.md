# Advanced Swarm Architecture — Index

Status: design specification and research shortlist, not a deployed runtime.

This document set deepens the strategy pack into operational contracts. It deliberately keeps one authority for each responsibility and avoids installing several overlapping agent operating systems.

| Document | Responsibility |
|---|---|
| [Self-Evolving Swarm Architecture](SELF_EVOLVING_SWARM_ARCHITECTURE.md) | Goal graph, bounded recursive orchestration, control loops and system boundaries |
| [ChangeIntent and Commitment Protocol](CHANGE_INTENT_AND_COMMITMENT_PROTOCOL.md) | Pre-write authority, scope admission, leases, evidence and conflict resolution |
| [Experience and Harness Evolution](EXPERIENCE_AND_HARNESS_EVOLUTION.md) | Episodic learning, skill crystallization, sealed evaluation and reversible harness releases |
| [Agent Containment and DeFi Safety](../security/AGENT_CONTAINMENT_AND_DEFISAFETY.md) | External halt authority, action gates, isolation and flashloan-specific safety |
| [Resource and Context Governor](../operations/RESOURCE_AND_CONTEXT_GOVERNOR.md) | Hierarchical token/runtime budgets, GPU admission, context retention and compaction |
| [Causal Tracing and Replay](../observability/CAUSAL_TRACING_AND_REPLAY.md) | Agent causality, audit events, telemetry privacy and reproducible replay |
| [External Repository Evidence Ledger](../integrations/EXTERNAL_REPOSITORY_EVIDENCE_LEDGER.md) | What to reuse, what to benchmark, what to defer and what not to trust as evidence |

| [Reusable Code Primitive Registry](CODE_PRIMITIVE_REGISTRY.md) | Tested executable building blocks with contracts, dependency closures and provenance |
| [Cache-Aware Agent Execution](../operations/CACHE_AWARE_AGENT_EXECUTION.md) | Prefix/KV-aware scheduling, progressive tool disclosure and asynchronous compaction |
| [Counterfactual Agent Contribution](../evaluation/COUNTERFACTUAL_AGENT_CONTRIBUTION.md) | Measure marginal role value and safely gate optional stages |
| [External Agent Interoperability Security](../security/AGENT_INTEROPERABILITY_THREAT_MODEL.md) | Internal identity, A2A capabilities, grants, revocation and protocol attacks |
| [Hermetic Testing and Supply Chain](../operations/HERMETIC_TEST_AND_SUPPLY_CHAIN.md) | Isolated test sandboxes, local CI replay and artifact/plugin provenance |

| [Formal Control Verification and Test Adequacy](../evaluation/FORMAL_CONTROL_AND_TEST_ADEQUACY.md) | TLA+/TLC model checking, mutation testing and independent test-oracle quality |

## Architectural rule

The model may propose goals, plans, skills and candidate harness changes. Deterministic services and human policy own admission, permissions, budgets, evaluation, merge and sensitive actions. A probabilistic agent never grants itself authority.

## Merge and implementation order

1. Merge the foundational inference strategy after its review.
2. Merge the MVP repository-assembly contract.
3. Review these deeper contracts and merge this documentation PR.
4. Implement P0 control contracts before enabling a large worker fleet.
5. Run measured candidate bake-offs before adopting optional frameworks.
6. Only then add skill/harness evolution and DeFi-specific specialist workflows.

No document in this set deploys a service, downloads a model, starts a cloud GPU, spends credits, changes Studious Pancake or grants financial execution permission.
