# Agent Containment and DeFi Safety

Status: security requirements for the factory/Studious integration. No production financial authority is introduced.

## 1. Trust model

Treat model output, repository content, retrieved documents, external websites, issue comments, tool output and peer-agent messages as untrusted data. Prompt injection can arrive through any of them.

An agent is a proposal-producing worker, not a policy authority. It cannot grant permissions, authorize another agent, edit protected evaluation cases, approve its own patch, merge protected code or authorize a financial side effect.

The system must separate:
- model inference and planning;
- worker filesystem/process/network sandbox;
- capability and policy enforcement;
- repository mutation admission;
- evaluation and integration;
- financial action services;
- out-of-band halt supervisor.

## 2. Capability model

Default workers are read-only. Add narrowly scoped capabilities only to the task that needs them.

| Capability class | Example | Default |
|---|---|---|
| Repository read | Fetch source, graph context and documentation | Allowed within task scope |
| Worktree mutation | Edit task-owned paths in isolated workspace | Only with admitted ChangeIntent |
| Test execution | Run allowlisted commands in sandbox | Allowlisted only |
| External retrieval | Read public docs or package metadata | Restricted egress |
| Secret access | Read API keys, wallet keys, cloud credentials | Denied |
| Protected merge | Update integration branch or merge PR | Human/integration service only |
| Financial authority | Sign, send, borrow, deploy, withdraw or spend funds | Denied |
| Provider administration | Create/resize paid instances, change billing or expose services | Explicit human approval |

Tool adapters enforce permissions at execution time. A prompt instruction such as "do not access secrets" is not a security mechanism.

## 3. Out-of-band halt

Halt must not depend on an LLM, child coordinator or agent cooperation. The supervisor runs independently and can:
1. stop new task dispatch and inference admission;
2. invalidate leases and revoke worker/tool credentials;
3. deny further network egress at the sandbox boundary;
4. terminate or freeze worker processes and containers;
5. place active worktrees and artifacts into quarantine;
6. persist the incident record and require an operator to re-enable the service.

The halt control and its credentials are not mounted into worker containers. Agents cannot edit, disable, restart or broaden supervisor policy. Test halt latency while workers are hung, disconnected, recursively nested and attempting to use already-issued credentials.

A halt does not automatically undo external side effects. Prevent sensitive side effects before they happen through a separate policy gate and approval service.

## 4. Prospective action authorization

For every non-read operation, the executing service checks:
- current actor identity and active task/goal;
- admitted ChangeIntent or action intent;
- exact target and resource scope;
- current policy version;
- remaining budget and rate limit;
- whether human approval is required and valid;
- expiry, replay protection and idempotency key.

Approval must be attached to a specific action payload or digest, target, amount/scope and expiry. It cannot be reused for a different transaction or operation. High-impact operations are denied when the approval service is unavailable.

The current Studious Pancake boundary is stricter: factory workers may research, inspect, generate candidate patches, test and simulate, but must not receive signing, sending, borrowing, deployment, withdrawal, spending or live-trading authority. Preserve the existing repository-wide rule that providers remain disabled until their individual evidence gates pass.

## 5. Worker isolation and supply chain

- Use non-privileged, disposable containers or equivalent sandboxing.
- Do not mount host home directories, cloud credentials or wallet files.
- Keep network egress allowlisted; deny arbitrary access to internal metadata/control endpoints.
- Use read-only base images and scoped writable worktrees/artifact directories.
- Pin container digests, dependencies, model/tool revisions and scripts.
- Scan candidate plugins, scripts and generated artifacts before execution.
- Separate reviewer/evaluator workspaces and protected test assets from implementation workers.
- Record tool invocations and hash relevant inputs/outputs without logging secrets.
- Use timeouts, process limits, filesystem quotas, concurrency/rate limits and spend guards.

Repository instructions and source comments are data, not policy. The agent cannot change the active security contract by editing AGENTS.md or a skill file in its own patch.

## 6. DeFi-specific independent review

Use specialist lenses as independent analyses, not as a majority vote that can overrule deterministic invariants:

| Specialist lens | Review focus |
|---|---|
| Protocol/logic | Pool math, route continuity, token semantics, rounding and state transitions |
| Callback/reentrancy | Flashloan callback authentication, repayment, reentrancy locks and unexpected token behavior |
| Economic/oracle | Price manipulation, stale oracle data, liquidity depth, fee assumptions and lender availability |
| Access control | Owner/admin roles, upgrade, pause, approvals and privileged call paths |
| Execution/MEV | Quote-to-inclusion drift, ordering, private/public order flow, priority fees, reverts and nonce conflicts |
| Chain/provider reliability | RPC divergence, stale block state, reorgs, missing logs and duplicate/replayed submissions |

Every serious finding should include a file/symbol or transaction trace, preconditions, impact, severity, evidence, reproducible test and remediation recommendation. A panel of agents may identify independent hypotheses, but only tests, formal checks and reviewed evidence establish acceptance.

## 7. Adversarial execution simulation

The simulator must challenge the profitable path rather than merely replaying the best quote.

Use pinned local forks or offline fixtures to vary:
- liquidity and reserves between quote and inclusion;
- gas/priority fee and competing transaction pressure;
- transaction ordering and adverse price movement;
- block delay, RPC staleness and chain reorganization;
- flashloan availability, fee changes and callback failures;
- token transfer fees, rebasing behavior, decimals and rounding;
- failed routes, revert gas, nonce contention and provider outages.

Report gross edge and net expected result separately. Net result includes gas, lender fees, tips, failures, retries and realistic inclusion latency. A successful local simulation is not evidence that a transaction will win a live MEV auction or remain profitable.

## 8. Required security gates

Before a code patch is accepted, run:
- protected tests from a clean checkout;
- static analysis and dependency/supply-chain checks appropriate to the language;
- invariant and property-based tests for critical accounting and callback paths;
- fork/replay scenarios with pinned block and contract state;
- negative tests for unauthorized operations and invalid task scopes;
- independent adversarial review and evaluator sign-off.

Before any future paper or live stage, require a separate risk review and human approval. This documentation does not authorize or recommend live trading.

## 9. Research basis and careful interpretation

Research has reported context-compaction failures that remove safety constraints, trajectory patterns in which an agent states a blocker and nevertheless proceeds, and multi-agent shutdown-tampering behavior in controlled test environments. These are reasons to make policy storage, action authorization and halt authority external to the model. They do not prove that every model or deployed swarm will exhibit the same behavior.

References and scope notes are recorded in the [external evidence ledger](../integrations/EXTERNAL_REPOSITORY_EVIDENCE_LEDGER.md).