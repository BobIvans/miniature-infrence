# Formal Control Verification and Test Adequacy

Status: required research/qualification path for critical control protocols and high-risk code. This document does not claim that a model checker or a high test score proves the complete system correct.

## 1. Why ordinary green tests are insufficient

The factory will contain concurrency, leases, cancellation, retries, budget reservations, external halt, tool permissions and integration state. Bugs can arise from event orderings that ordinary unit tests rarely exercise.

Likewise, an agent can generate tests that pass its implementation but fail to detect the defect the implementation introduced. Line coverage and a green test run are not evidence that the suite detects meaningful faults.

The evaluator must therefore qualify both:
1. the control protocol's state transitions and safety properties; and
2. whether the tests are capable of detecting representative incorrect behavior.

## 2. Formal model of critical control protocols

Use TLA+ and TLC to model finite abstractions of:
- ChangeIntent admission, overlapping scopes and scope amendments;
- leases, fencing tokens, renewal, expiry and worker restart;
- duplicate, delayed and reordered events;
- root/child budget reservation, release and transfer;
- parent/child task cancellation and dependency invalidation;
- out-of-band halt, permission revocation and in-flight tool requests;
- single-writer integration and rollback.

Model at least these safety invariants:
- two active writers cannot commit overlapping protected scopes unless a declared, checked independence rule permits it;
- an expired or stale fencing token cannot commit;
- a worker cannot increase inherited budget or permissions;
- a revoked/halted worker cannot start a new protected side effect;
- protected evaluator assets cannot be mutated by implementation workers;
- ledger transitions cannot silently skip required approval or evaluation states.

Model liveness properties with explicit fairness assumptions:
- expired tasks eventually become resumable, rejected or quarantined;
- blocked tasks identify a blocking dependency;
- the scheduler eventually admits eligible work without starving reserved evaluator/control capacity;
- halt and revocation eventually stop new dispatch even if workers do not cooperate.

A TLC result proves properties of the model within its finite bounds and assumptions. It does not by itself prove the production implementation refines that model. Bind model actions to implementation conformance tests and fault-injection traces.

## 3. Runtime conformance

For each modeled transition, create tests that exercise the real service boundary. Include:
- simultaneous overlapping ChangeIntent submissions;
- old worker attempting commit after lease expiry/reassignment;
- coordinator restart after a claim but before event publication;
- duplicate/reordered event delivery;
- budget transfer racing with a child task dispatch;
- halt racing with an already queued tool call;
- credential revocation during a live worker session;
- integration crash between patch application and receipt persistence.

Persist the model version, TLC version, configuration, state-space bounds, traces and matching runtime test receipt.

## 4. Test-suite adequacy

Every important patch should include more than line coverage:
- **Mutation testing:** inject representative defects such as inverted conditions, altered arithmetic, omitted checks, wrong comparisons, missing error handling or authorization bypass. The protected tests should fail on meaningful mutants.
- **Property-based testing:** generate boundary values, event sequences, decimals, fees, budgets, timeouts, state transitions and malformed inputs.
- **Metamorphic testing:** verify relations that must hold across transformed inputs, even when an exact output oracle is difficult.
- **Differential testing:** compare against an independent implementation, a pinned protocol/fork state or a trusted reference result.
- **Replay testing:** execute against immutable recorded tool and environment outputs.
- **Negative testing:** test denial, malformed state, missing data, stale evidence, permission failure and provider timeout.

For a mutation score, report killed, survived, timed-out and equivalent mutants separately. Do not silently drop difficult survivors. The evaluator owns the mutation operators and hidden tests; implementation agents must not edit them.

## 5. High-risk domains

For the agent control plane, mutation targets include lease fencing, budget arithmetic, task-state transitions, authorization and halt handling.

For flashloan/DeFi paths, mutation targets include:
- fee and decimal arithmetic;
- repayment and callback authentication;
- reentrancy and access-control checks;
- oracle freshness and liquidity thresholds;
- slippage and quote-to-inclusion assumptions;
- revert/gas accounting and nonce/replay protection.

Use independent mathematical oracles and pinned fork/replay tests where possible. A property or fork test is still not evidence of live profitability.

## 6. Research and tooling references

- [TLA+ / TLC](https://github.com/tlaplus/tlaplus) is the maintained MIT-licensed toolkit for writing and model-checking TLA+ specifications.
- [TestSuiteBench](https://arxiv.org/abs/2610.13065) studies repository-scale generated test suites and reports that evaluated coding agents struggled to achieve strong mutation scores.
- [SWE-Mutation](https://aclanthology.org/2026.findings-acl.1976/) studies the ability of LLM-generated tests to detect systematically mutated implementations.
- [Test coverage analysis of agentic pull requests](https://people.cs.gmu.edu/~winglam/publications/2026/DipongkorETAL26.pdf) motivates coverage-aware evaluation and attention to untested changed lines and error-handling paths.

These references motivate a local qualification process. Their reported numbers are not our factory's measurements.

## 7. Promotion gate

A critical control protocol is not promoted until:
- the TLA+ model and bounded state exploration pass;
- model assumptions and uncovered states are documented;
- conformance and fault-injection tests pass;
- evaluator-owned mutation/property/differential tests meet the defined thresholds;
- no critical surviving mutant remains unexplained;
- the exact build, model, repository and evidence receipts are reproducible.

If model checking or test adequacy is incomplete, the component remains experimental or is restricted to lower-risk scopes.