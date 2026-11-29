# Experience and Harness Evolution

Status: target design. Learning is an offline, evidence-gated release process, not unrestricted self-modification.

## 1. What the system should learn

The factory should retain useful experience across tasks and sessions without treating every generated answer as truth.

Capture:
- goal and task definition, base SHA and task type;
- plan, decomposition, assigned roles and ChangeIntent;
- model/runtime, prompts/config digests and tool versions;
- repository context references and retrieved evidence hashes;
- patch, build/test output, reviewer findings and evaluator verdict;
- failures, retries, recovery events and root-cause labels;
- resource consumption, queue/compute time and final accepted outcome.

Keep large prompts, logs and patches as redacted or access-controlled artifacts. The memory index stores identifiers, hashes, labels and concise evidence-backed summaries.

## 2. Four distinct memory domains

| Domain | Contains | Canonical source |
|---|---|---|
| Working context | Current task, short-lived observations and model KV | Worker/inference runtime |
| Semantic code knowledge | Symbols, imports, dependencies, exact source ranges and ownership | Existing Studious Pancake code-intelligence graph |
| Episodic evidence | Prior plans, intent decisions, patches, failures, tests and accepted outcomes | Append-only task/evidence ledger |
| Procedural memory | Versioned skills, runbooks, prompts and reusable agent specifications | Skill/component registry |

Do not merge these into one generic vector store. Inference KV is transient model state, not long-term memory. The code graph is not a place to store unverified claims about market profitability. Strategy and market evidence remain in Studious Pancake canonical owners.

## 3. Provenance and contradiction rules

Every reusable fact or memory item records:
- source and source type;
- author/agent and capture time;
- valid time or scope where relevant;
- repository/model/tool version;
- evidence and artifact hashes;
- confidence/limitations, if applicable;
- expiry or revalidation condition;
- supersedes/superseded-by links.

Use provenance classes: human-approved decision, independently reproduced result, source-verified statement, agent assertion. Preserve conflicting facts and mark them unresolved; never silently overwrite a stronger source because a newer agent wrote later.

Retrieved summaries must carry source pointers. A summary without a recoverable source is a hint, not an authoritative engineering fact.

## 4. Skill crystallization lifecycle

A successful task trajectory is a candidate recipe. It becomes a skill only after the system can state when it applies and verify what it does.

~~~text
OBSERVED TRAJECTORY
        |
        v
CANDIDATE LESSON
        |
        v
DUPLICATE / APPLICABILITY CHECK
        |
        v
TYPED SKILL PACKAGE + TESTS
        |
        v
REPEATED TASK REPLAY
        |
        v
INDEPENDENT REVIEW + HELD-OUT EVALUATION
        |
        v
STAGED SKILL RELEASE
        |
        v
ACTIVE  <------>  QUARANTINED / DORMANT / ROLLED BACK
~~~

A skill package should include:
- stable ID, version, maintainer and license/provenance;
- supported task types, prerequisites and explicit exclusions;
- typed inputs, outputs, tools and required permissions;
- instructions and references with hashes;
- deterministic checks/tests and known failure modes;
- compatibility with model, runtime and repository versions;
- evaluation results, cost profile and rollback target.

A skill cannot widen the permissions of its caller. A skill that needs a new tool capability must pass through the same security review and capability allowlist as any other component.

## 5. Harness self-optimization

The harness includes system/task instructions, agent role definitions, tool guidance, retrieval policies, memory rules, scheduler policy and review gates. Changes to any of these can alter the system's behavior and must be treated as candidate releases.

Use this experiment loop:

1. **Propose** one bounded harness change and record the hypothesis.
2. **Isolate** it on a disposable branch/environment with a pinned baseline.
3. **Probe** on a fixed development set and capture complete traces.
4. **Compare** quality, correctness, cost, latency, failures, regressions and safety.
5. **Promote or reject** using an evaluator-owned sealed holdout.
6. **Version and rollback** the complete active harness configuration.

The optimizer cannot read, choose, modify or tune against the sealed holdout. The test owner and evaluator remain separate from the candidate author. Use paired trials with matched task seeds, budget, model/runtime, tools and context. A candidate that improves the targeted score while regressing critical invariants is rejected.

Never let the harness optimizer modify its own evaluator, sealed test set, policy authority, budget governor, ChangeIntent service or halt supervisor. Such changes require a separate human-reviewed security release.

## 6. Learning useful routing and team composition

Use outcome records to estimate which model/role/tool combinations work for which task classes. Track pass rate, first-pass acceptance, rework, latency and resource cost. Keep uncertainty visible; do not overfit from one successful patch.

A routing decision may use a smaller/faster model for extraction or classification and a stronger model for architecture or complex implementation, but only after matched evaluation. Cross-model review is a useful diversity mechanism, not a substitute for tests or independent evidence.

## 7. Frameworks to compare, not stack

- **Prime Agent** offers a persistent RLM/Continual Harness approach and is MIT-licensed. Study how it preserves and refines supplemental prompts, memories, skills and subagent specifications.
- **Autocontext** offers an evaluation-driven recursive harness-improvement loop and is Apache-2.0-licensed. Study its trace, report, playbook and promotion artifacts.
- **Metaswarm** offers plan/design review gates, work-unit decomposition, adversarial review and knowledge capture. Extract workflow patterns or portable skills before considering its full orchestrator.
- **Raven** and **GPTSwarm** are longer-term references for self-evolving and self-organizing topologies, not default runtime dependencies.

Run Prime Agent and Autocontext as separate candidates on the same fixed task set. Do not combine both learning loops at the beginning: two self-improving harnesses make it harder to attribute gains, identify regressions and control the active policy.

## 8. Measures of learned value

A promotion receipt records:
- baseline and candidate commit/config hashes;
- task set, seeds and evaluator version;
- successful and failed cases;
- accepted-task lift and confidence interval where applicable;
- regression and safety results;
- token/GPU/time/cost delta;
- reviewer and operator decision;
- rollback reference.

A larger memory, more skills or more agent personas is not proof of learning. The only promotion signal is reproducible improvement on tasks the candidate did not optimize against.

## 9. Memory transition verification and delayed consolidation

A memory write is a state transition, not a harmless note. Before accepting a candidate update, verify:
- **coverage:** which source facts and decisions are represented or intentionally excluded;
- **preservation:** whether prior non-superseded facts, constraints and provenance remain intact;
- **faithfulness:** whether the candidate added unsupported claims, changed qualifiers or invented causal links.

Use a transient candidate buffer for low-confidence memories. Promote to durable episodic/semantic memory only after source-backed verification, deduplication and conflict checks. Keep speaker/source attribution, timestamps, validity scope and content hashes.

Research references:
- TrustMem proposes a Memory Transition Verifier over coverage, preservation and faithfulness; treat it as a research design to reproduce.
- HIM is a source-attributed encoding/consolidation/retrieval prototype. Its repository labels itself a manuscript-era research snapshot and documents missing final ablation artifacts and metric-label inconsistencies. Do not copy its paper metrics into our dashboard without reproducing them.

A failed transition is rejected or quarantined; it must not overwrite the old memory. Preserve both the candidate and rejection reason for audit.
