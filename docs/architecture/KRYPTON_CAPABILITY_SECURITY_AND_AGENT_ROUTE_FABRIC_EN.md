# Krypton Capability Security & Swarm Agent Route Fabric

**Status:** PROPOSED / DISCOVERY ONLY  
**Wave:** 004  
**Parent:** PR #143  
**Execution:** PARKED; repository freeze preserved; dispatch and spend disabled.

## 1. Objective

Build a secure route fabric for specialized agents, model endpoints, local tools and Web3 adapters. Every agent receives narrowly scoped authority for one task. The route fabric selects a worker based on capability, policy, trust, latency, cost and evaluation requirements.

The product is not a new blockchain. The core is capability-based security: authority is represented by explicit, verifiable grants that can be restricted, delegated only downward, expired and revoked.

A blockchain is optional for selected settlement or public commitments. It is not the default identity provider, permission engine, task ledger, secrets store or private data store.

## 2. Single control plane

Miniature Inference remains the sole authority for GoalContracts, Task DAG, policy, budgets, leases, event ledger, model routing, evaluation, integration and STOP.

```text
User / Voice / UI
      |
Identity + consent + intent
      |
GoalContract Authority
      |
Policy Decision Point <---- Capability Registry / Policy Store
      |
Typed Task DAG + risk class
      |
Capability issuer + constrained delegation
      |
Route planner + queue / budget / lease
      |
Isolated worker / tool adapter
      |
Network, filesystem, model and chain gateways
      |
Events + immutable artifacts + TaskReceipt
      |
Independent evaluator
      |
Human approval for consequential actions
      |
Single integration writer / release gate
```

Browser, PC companion, mobile UI, DAW, OBS, external APIs, wallets and chain adapters are execution surfaces. None may create a second scheduler or bypass the control plane.

## 3. Capability token model

Each grant binds:
- issuer, subject, audience and workload identity;
- tenant, project and task ID;
- exact resource identifiers and allowed operations;
- permitted data classes and source allowlist;
- filesystem paths, network destinations and tool names;
- expiry, nonce, invocation count and replay protection;
- maximum spend, token budget, rate, concurrency and output size;
- parent grant, delegation lineage and policy version;
- revocation handle, audit correlation ID and signature suite.

Default-deny. No wildcard resource access. Unknown, malformed, expired or unverifiable grants fail closed.

### Attenuation and delegation
A child grant must be a strict subset of its parent. It cannot increase scope, privileges, TTL, budget, rate, data access, network reach or output limits. Wallet signing, asset transfer, publication, paid spend, deletion and deployment are non-delegable by default.

Grants are short-lived and task-bound. Revoke at completion, cancellation, lease expiry or policy violation. High-risk actions require a separate owner approval and, where appropriate, a distinct owner-controlled signer.

## 4. Candidate implementation components

Candidates, not frozen dependencies:
- **Workload identity:** SPIFFE/SPIRE or equivalent short-lived service identity, with mTLS between services.
- **Policy decision/enforcement:** Cedar or OPA behind one stable PDP/PEP interface.
- **Delegable capability tokens:** UCAN and Biscuit evaluated against attenuation, caveat expressiveness, revocation, key rotation, language support and operational complexity.
- **Secrets:** cloud/local secret manager; never place secrets in task prompts, Git, event payloads, logs or chain data.
- **Audit:** append-only off-chain event ledger with hash chaining and signed receipts; optional periodic commitment only after privacy review.

Choose one implementation per interface after a threat model and proof-of-concept. Do not combine several policy engines in the MVP.

## 5. Agent route planner

A TaskContract includes task type, goal, input references, allowed source set, output schema, risk class, budget, deadline, required capabilities, evaluation plan and rollback.

Route selection should consider:
1. exact capability and model/tool compatibility;
2. privacy and data-residency policy;
3. quality/evaluation history on the task class;
4. expected latency and queue time;
5. cost per accepted result, not raw token price alone;
6. availability, retry budget and failure domain;
7. provider terms, model licence and retention behavior.

Use typed queues for interactive voice, coding, research/RAG, media batch, Web3 read-only analysis and financial workflow drafts. Interactive voice must not queue behind bulk generation.

Workers publish typed events and immutable artifacts. One owner edits each shared interface. The independent evaluator cannot approve its own implementation.

## 6. Web3 security and privacy architecture

### On-chain
Only publish data that genuinely requires public chain semantics: settlement, public ownership/transfer records or a carefully reviewed commitment. Never put personal conversation history, private prompts, identities, wallet secrets, medical records, API keys or raw model inputs on a public chain.

### Off-chain
Keep customer data encrypted, tenant-isolated and access-controlled. Use data minimization, retention/erasure rules and key rotation. Hashes can still be linkable or personal data in context; do not assume hashing makes personal data anonymous.

### Wallet boundary
Agents may prepare unsigned transactions, inspect contracts, run static analysis, simulate transactions and generate risk reports. They do not hold seed phrases or private keys and cannot sign or transfer assets. Signing remains in an owner-controlled wallet / hardware signer / separately governed multisig with explicit confirmation and transaction display.

### Privacy model
Use selective disclosure and scoped attestations where useful. Do not promise anonymity, concealment from lawful tax reporting, or guaranteed privacy from public chain analytics. Privacy must be threat-modelled against chain observers, RPC operators, payment processors, application logs and counterparties.

## 7. Stablecoin payment rails for AI services

MVP: sell ordinary software / inference services with an invoice and optional stablecoin settlement through a qualified, appropriately authorized payment provider. Keep a fiat-denominated price, record token, network, amount, exchange-rate timestamp, transaction hash, invoice ID and accounting treatment.

Do not launch a new stablecoin, custody customer assets, exchange tokens for customers, operate a bridge, provide transfer services or promise yield in the MVP. These activities can trigger financial regulation and require jurisdiction-specific analysis and authorization.

For EU-facing operations, assess MiCA and Latvian authorization boundaries before providing crypto-asset services professionally. A payment adapter for the company's own invoice is not equivalent to operating a customer wallet or exchange; classify the actual flow with counsel.

## 8. Service products to test

- **Inference API:** OpenAI-compatible endpoint for selected open-weight models, with tenant keys, quota, usage receipts and rate limits.
- **Private Code Agent:** isolated repository analysis, patches, tests and review receipts.
- **Smart Contract Review:** static analysis, dependency checks, fork simulation and human-reviewed findings; no autonomous deployment or trading.
- **Private Knowledge/RAG:** customer-controlled encrypted corpus with retention controls.
- **Agent Workflow Runtime:** customer-defined automations with typed capabilities, sandboxing and audit receipts.

Start with inference API and private code/contract analysis as prototypes. Do not promise uninterrupted uptime until monitoring, queue failover, capacity reservations, incident response and support are tested.

## 9. Threat model and non-negotiable gates

Threats include prompt injection, confused-deputy attacks, capability theft, token replay, privilege escalation, cross-tenant leakage, malicious tools, compromised model providers, supply-chain compromise, RPC spoofing, chain reorgs, bridge exploits, key theft, rate-limit abuse and denial of service.

Release gates:
- independent threat model and security review;
- per-tenant isolation and adversarial tests;
- capability attenuation/revocation/replay tests;
- fail-closed authorization and network egress controls;
- secret scanning and immutable artifact provenance;
- independent code/security evaluator;
- provider/model licences and data-retention terms pinned;
- cost/abuse limits and kill switch;
- legal review of payment and crypto-asset service classification;
- human approval for all signing, transfers, deployment and irreversible actions.

## 10. Wave 004 workstreams

| ID | Workstream | Status |
|---|---|---|
| W4-A | Capability schema, registry and policy interface | parked |
| W4-B | Workload identity, mTLS and tenant boundary | parked |
| W4-C | UCAN vs Biscuit proof-of-concept and revocation tests | research_only |
| W4-D | Model/tool route planner and cost-quality scheduler | parked |
| W4-E | Isolated agent runner, egress and artifact receipts | parked |
| W4-F | Read-only Web3 contract analysis and fork simulator adapter | parked |
| W4-G | Owner-controlled transaction preview/signing boundary | research_only |
| W4-H | Stablecoin invoice / authorized payment-provider adapter | research_only |
| W4-I | Privacy threat model, data minimization and selective disclosure | parked |
| W4-J | Security evaluation suite and incident/STOP workflow | parked |

## 11. Acceptance criteria for a future offline prototype

- Unauthorized action denied in every negative test.
- Child capability cannot exceed parent capability.
- Expired/revoked/replayed grants rejected.
- Cross-tenant reads and writes rejected.
- Worker cannot access unapproved paths or network hosts.
- Worker cannot read secrets or signer material.
- Unsigned transaction preparation cannot silently become signing.
- Every task has traceable Goal ID, capability ID, artifact hashes and TaskReceipt.
- Independent evaluator reproduces the same authorization outcome.
- Cost, latency and accepted-task quality are reported separately.

## 12. Current execution boundary

This document is a proposal only. The repository remains FROZEN under PR #127. No worker dispatch, code runtime, GPU, paid API, customer payment, wallet operation, chain transaction, deployment or merge is authorized. A new owner-approved versioned GoalContract and execution profile are required before implementation.
