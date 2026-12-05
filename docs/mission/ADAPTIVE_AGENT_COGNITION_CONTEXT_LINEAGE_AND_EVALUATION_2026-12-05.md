# Adaptive Agent Cognition, Context Lineage and Evidence-Based Evaluation

**Mission:** CC-MASTER-2026-12-04  
**Added:** 2026-12-05  
**Status:** Future architecture and experiment contract. Modes, weights and thresholds below are initial hypotheses that must be benchmarked, not claims about a standard cognitive taxonomy.

## 1. Product and research motto

**Maximise verified intelligence gained per unit of authorised information, token, second, joule and dollar.**

Operational loop:

Discover → qualify source and rights → acquire → index → connect → retrieve → reason → experiment → evaluate → distil → reuse.

The aim is not to maximize raw scraped bytes, prompt length or agent count. It is to build the highest-quality, best-provenanced and most useful knowledge graph from sources the user and platform are authorised to process. Source rights and platform terms are evaluated before ingestion or AI/ML use. A high-volume disallowed source remains disallowed; user acceptance of Miniature terms cannot grant rights that the user or platform does not have.

## 2. Adaptive cognitive depth controller

Define three internal execution modes as Miniature policy labels, not as claims that every model provider implements an identical “Type 1/2/3” architecture.

### T1 — Fast / reactive

Use deterministic functions first, then a short model call only where a model materially helps:
- task/source classification;
- PR metadata triage and status mapping;
- exact identifier lookup;
- routine formatting and schema validation;
- test-failure categorisation;
- cache/query selection and simple code navigation.

Prefer small/fast model routes, low token budgets, retrieval snippets and early exits. Do not use multi-agent debate for deterministic work.

### T2 — Deliberate / evidence-grounded

Use a structured sequence:
1. parse the Aim and acceptance criteria;
2. retrieve exact source evidence and current code/test context;
3. prepare a compact plan and alternatives;
4. produce one bounded implementation/review candidate;
5. verify with tests, type checks, static analysis and citations/source anchors;
6. return a concise decision/evaluation receipt.

Use for normal coding, PR reviews, architecture changes with limited blast radius, and function refactors. It should be the default for work requiring a non-trivial implementation or judgement.

### T3 — Deep / adversarial / multi-hypothesis

Use when the task has high consequence, high uncertainty, high novelty or broad dependency impact:
- critical security/privacy/authentication changes;
- platform architecture and scheduler/control-plane changes;
- rights and policy questions;
- costly or hard-to-reverse infrastructure choices;
- repeated failed implementations;
- novel algorithms and major performance claims;
- disputed reviewer findings or unexpected regressions.

Run several bounded independent hypotheses or role-diverse agents, then an adversarial critic and an evaluator that did not author the candidate. Prefer independent evidence and replayable experiments over unstructured debate. T3 remains bounded by an explicit token/time/compute budget and may terminate early when a decisive test settles the question.

No mode can grant permission, override security policy or self-approve a result. High-impact/irreversible actions still require the appropriate human approval and integration process.

## 3. Initial depth-selection score

Create a versioned ComplexityAndUncertainty score in the 0–100 range. Initial candidate dimensions:
- impact and consequence: 25%;
- uncertainty / evidence gaps: 20%;
- novelty / lack of known implementation: 15%;
- irreversibility / rollback difficulty: 15%;
- dependency and blast radius: 15%;
- repeated failure or disagreement: 10%.

Initial routing hypothesis:
- 0–34: T1;
- 35–64: T2;
- 65–100: T3.

Force a T3 evaluation plan regardless of score when security-critical, privacy-sensitive, data-rights, cross-tenant access, externally visible, production spend or irreversible control-plane actions are involved. A T3 model may produce a proposal, but policy authority is still determined by the canonical permission and approval plane.

The initial weights and cut-offs are not permanent. W2-23 must benchmark alternative scoring methods against a labelled corpus of past tasks. Compare quality, independent evaluator pass rate, missed risks, cost per accepted task, wall-clock time, rework and unnecessary T3 escalation. Optimise the routing policy offline; promote only after held-out evaluation and a versioned DecisionReceipt.

## 4. Token and compute efficiency policy

Minimise wasted work, not the evidence needed for correctness:
- use deterministic code for parsing, hashing, state transitions and aggregation;
- retrieve by exact source/symbol/PR IDs before semantic search;
- pass source references and bounded excerpts rather than entire repositories or chat archives;
- deduplicate repeated content by stable hashes and re-use cached embeddings/derived summaries only when their source version and permissions remain valid;
- maintain a compact rolling state snapshot plus cursor-based deltas;
- separate working context from durable evidence storage;
- compress and reuse summaries, but retain traceable source references and the option to rehydrate permitted originals;
- stop early after a decisive test, or escalate when evidence conflicts or uncertainty remains;
- run cheap deterministic checks before model calls;
- avoid repeated full-context prompts and per-agent polling;
- route each task to the least expensive compatible model/node that meets the quality threshold;
- report cost per accepted task, not tokens/second in isolation.

A smaller token budget is not automatically more efficient if it causes missed context, false findings or rework. Measure accepted goodput and total lifecycle cost.

## 5. Context lineage: how every agent records what it used

Each run has a compact, versioned ContextManifest that links to immutable source/artifact identities rather than duplicating full context. Required identifiers:
- mission_id, task_id, logical_run_id, attempt_id, session_id and worker_id;
- model/provider and model-version snapshot;
- prompt/template hash and tool schema/version hashes;
- source_id, artifact_id, content hash, source revision and source ACL/rights receipt;
- chunk_id or symbol_id, content hash, byte/token range, chunker/index version;
- retrieval query hash or typed query descriptor, retrieval method, rank and score;
- ContextBundle ID/hash, token estimate, payload byte length and truncation/omission summary;
- parent run, prior iteration/handoff and decision/evaluation references;
- output artifact/patch/test/evaluation IDs and hashes.

Numeric, non-content telemetry should be cheap and available for every run:
- input, output and cached token counts where exposed;
- context bytes and token estimate;
- unique sources, artifacts, chunks and symbols;
- exact/semantic retrieval result counts;
- duplicate-content ratio;
- compression ratio;
- source coverage and unresolved source count;
- tool calls, retries, failed calls and cache hits;
- wall time, CPU/GPU/RAM/storage/network use where measured;
- model/provider route, estimated cost and usage-counter confidence;
- evaluation score, tests passed/failed, regressions, accepted/rejected result.

Never invent unavailable token or resource counts. Keep UNKNOWN when provider or runtime telemetry does not expose a counter.

Do not retain hidden chain-of-thought. Store the compact plan, public evidence anchors, tool/action records, structured alternatives, concise rationale, uncertainty, verdict and result. This creates an auditable work trace without storing private internal reasoning.

## 6. Efficient storage and compression

Use one canonical source identity/provenance graph and content-addressed artifacts:
- exact content hash identifies byte-identical objects;
- logical source occurrence IDs preserve where and when an item appeared;
- version IDs distinguish edited content;
- chunk and symbol IDs link derivations to source versions;
- ContextBundle IDs group selected references for one run;
- Merkle-style parent/child hashes may compactly prove bundle membership and derivation.

Deduplicate immutable payloads across the same lawful storage domain, but do not merge access control. Two tenants may refer to a public identical blob only if the rights and ACL model permits it; private objects remain tenant-isolated. Do not use a raw hash as a substitute for an ACL.

Candidate storage layout:
- small append-only metadata and events in the canonical database;
- immutable source objects/artifacts in a private object store;
- zstd or an equivalent standard compression for text/JSON/log bundles after measuring CPU versus bytes saved;
- rebuildable exact/FTS/BM25/entity/vector indexes;
- compact per-task ContextManifest plus bounded retrieval snippets;
- encrypted, retention-scoped raw source payload only when the user has selected it and it is needed.

For multimodal capture, default to transient media processing and persist only the approved transcript/derived evidence. Do not persist the raw video or audio, write it to logs/backups, or leave temporary blobs behind unless a separately disclosed and approved video-retention feature is enabled. A transcript can still contain personal or confidential data and needs the same source ACL, retention and deletion controls.

Compression must be lossless for canonical originals. Semantic summaries are derived, versioned, lossy retrieval helpers, and always link to the original source hash and omission report.

## 7. Agent scorecards and peer review

Agents may submit evidence-backed peer-review observations about another agent's specific task output. They must not assign themselves authority or directly write punitive reputation scores.

Per-attempt AgentScorecard dimensions:
- acceptance/correctness under independent tests;
- regression and escaped-defect rate;
- source/requirement coverage and citation/hash integrity;
- security/privacy/policy adherence;
- scope control and task-contract compliance;
- rework, retries and useful recovery;
- latency and cost per accepted task;
- context efficiency, deduplication and retrieval quality;
- tool selection quality and whether an existing qualified tool was reused appropriately;
- evaluator agreement, calibration and false-positive/false-negative history.

Security and permission failures are non-compensatory gates. A low cost or fast completion cannot offset a serious scope violation. Separate objective failure from missing evidence, environment failure and legitimate task difficulty.

Use:
- independent evaluator score as the primary quality label;
- blind pairwise reviews from agents that did not author the result;
- human review for high-consequence disagreements;
- task difficulty and environment version normalisation;
- confidence intervals and minimum sample size before aggregate rankings;
- time decay for old measurements, while preserving immutable historical scorecards;
- explicit appeals/corrections and a full audit trail.

An agent can flag a peer's possible rule violation, but the finding remains REPORTED until supported by exact tool/event/artifact evidence and independently adjudicated. Do not infer dishonesty or misconduct from a high token count, large patch, repeated resource request, low score, model identity or one failed run. Preserve dissent and uncertainty. Agent ratings are advisory evaluation inputs, not permission to dispatch, access secrets, change budgets or merge.

## 8. How to compare agents fairly

Use matched task sets and independent evaluation:
- same repository/base SHA and acceptance criteria;
- comparable context packet and budget;
- blinded reviewer labels where practical;
- separate model, prompt, toolchain and environment versions;
- repeated trials for noisy tasks;
- score quality, not style or verbosity;
- report accepted task rate, defect escape rate, time, cost, rework and reliability;
- avoid rewarding agents for generating more comments, tasks or tokens;
- compare performance on held-out tasks and adversarial cases.

The platform can learn routing preferences for model/harness/task profiles, but do not permanently rank an agent from one lucky or unlucky sample. Keep uncertainty ranges and explain what data supports every aggregate score.

## 9. Iteration and priority ranking

Every new improvement is a NextActionCandidate linked to a source, function, task, run, artifact, test, evaluation and prior decision. Use the existing W2-12 ranker; do not add a separate priority list.

Candidate initial priority dimensions:
- user/startup impact;
- verified correctness/security gain;
- expected reuse across repositories/tasks;
- confidence in evidence and measurement;
- unblocking/dependency value;
- implementation and operating cost;
- privacy/security/legal risk;
- reversibility and rollback difficulty;
- expected learning/benchmark value.

Rank by expected value and evidence quality, not excitement or estimated token volume. Keep exploration candidates so agents can periodically test novel hypotheses, but reserve a controlled fraction of research budget; do not allow novelty to starve core user workflow.

## 10. Sources and implementation tasks

- W0-09: SOTA durable execution, agent interoperability, observability and resource placement.
- W0-10: tool discovery and reuse before build/fork.
- W2-23: adaptive T1/T2/T3 cognitive-depth controller and offline routing benchmark.
- W2-24: context lineage, compact ContextManifest, deduplication and storage compression.
- W2-25: independent AgentScorecards and evidence-backed peer evaluation.
- W2-20: event-driven optimisation council; reuse it for the continuous learning loop.

Official references for implementation research:
- OpenTelemetry: https://opentelemetry.io/docs/
- OpenLineage: https://openlineage.io/docs/
- MLflow: https://mlflow.org/docs/latest/
- DVC: https://dvc.org/doc
- lakeFS: https://docs.lakefs.io/
- Ray placement groups: https://docs.ray.io/en/latest/ray-core/scheduling/placement-group.html
- Temporal: https://docs.temporal.io/
- Restate: https://docs.restate.dev/
- DBOS: https://docs.dbos.dev/
- MCP: https://modelcontextprotocol.io/
- A2A: https://a2a-protocol.org/
- ACP: https://agentcommunicationprotocol.dev/

Do not install or adopt every framework. W0-10 governs evidence-backed tool discovery, isolated evaluation, license/security review and reuse-versus-build decisions.


## Source-platform acquisition clarification — reviewed 2026-12-05

The motto is **scrape, index, aggregate, connect and distil the highest-value sources that are legally and contractually available to us, then maximise verified intelligence gained per unit of authorised information, token, second, joule and dollar**. “Scraping” is not a universal permission and must never be treated as the default acquisition path.

For ChatGPT specifically, the current OpenAI Terms of Use effective January 1, 2026 state that users may not automatically or programmatically extract data or Output from the Services. An authorised account holder cannot waive that platform restriction through Miniature's Terms. The approved acquisition designs for ChatGPT material are:
- an official ChatGPT data export requested and downloaded by the account holder, then explicitly uploaded/imported by that user;
- a user-selected manual transfer of a bounded ReviewBundle, response or conversation excerpt;
- an official ChatGPT Apps SDK/MCP app flow where ChatGPT passes the relevant user-selected context to Miniature as part of the app interaction.

Do not automate ChatGPT DOM extraction, account-history traversal, hidden endpoint calls, cookie reuse or extraction of output from logged-in tabs. The fact that the source is the user's own ChatGPT account does not make automated extraction permitted.

OpenAI states that, as between OpenAI and the user and to the extent permitted by law, the user retains rights in Input and owns Output. The user must still have rights to all Input and third-party material they submit. User-owned output can be a valuable source for Miniature when supplied through a permitted route; it is not a right to automatically scrape the ChatGPT service or use all embedded third-party material.

Telegram remains a separate, stricter source gate: its Content Licensing and API Terms prohibit AI/ML scraping, indexing, aggregation and development uses, subject only to the narrow case-specific consent exception described in W7-04. Miniature's own Terms cannot override either platform's contract.

Sources:
- OpenAI Terms of Use (effective January 1, 2026): https://platform.openai.com/policies/terms-of-use/
- OpenAI export instructions: https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data
- Telegram Content Licensing Terms: https://telegram.org/tos/content-licensing


## 11. Normalised intent identity and temporal evolution

Do not rely only on an LLM to decide whether a sentence is new. Use deterministic normalisation plus multiple retrieval signals and a temporal relation model:
- preserve the exact original sentence, language, source locator, author kind, timestamp and content hash;
- create a locale-aware normalised text projection (Unicode NFC, whitespace, casing, punctuation and safe typographic normalisation);
- derive a structured IntentFrame with subject, desired action, object, constraints, measurable outcome and scope;
- compute exact and normalised hashes;
- retrieve lexical candidates with FTS/BM25, entity/symbol matches, graph links and optional semantic vectors;
- score candidate relations using pinned, versioned thresholds;
- classify EXACT_DUPLICATE, NORMALISED_DUPLICATE, NEAR_DUPLICATE, RELATED_EXTENSION, CONFLICT, SUPERSEDES, REOPENED or UNRELATED;
- compute a novelty delta: new requirements, constraints, scope, evidence or success criteria absent from the older item;
- preserve old and new source occurrences, temporal versions, supersession links and previous decisions.

Never overwrite or delete the older idea because a newer paraphrase looks similar. An uncertain semantic match is a review candidate; an exact duplicate may link automatically while preserving each source occurrence. Cross-language Russian/English paraphrases require multilingual retrieval and evaluator-labelled pairs. W2-26 owns the full contract and benchmark.

## 12. When research agents should run the intelligence acquisition motto

Invoke source discovery selectively:
- when a new Aim or startup wedge is proposed;
- before a non-trivial custom function, dependency or fork;
- before an architecture, provider, storage, inference, networking or protocol decision;
- when a PR changes a critical function or introduces an upstream dependency;
- after failed tasks, regressions, rate limits, security incidents or unexplained resource spikes;
- on version/security advisory changes to pinned tools;
- weekly for a bounded frontier/benchmark digest and monthly for a deeper architecture review;
- before financing, tax, marketing or market-entry decisions.

Every SOTA sweep returns sources, retrieval date, pinned version/commit, license/security state, matched benchmark, uncertainty and a coverage classification. Research does not imply dependency adoption. Use fixed network/interconnect fixtures to compare goodput, p95/p99 latency, jitter/loss, data locality, protocol overhead, queue delay, storage IOPS and cost per accepted task. Do not search or invoke an LLM for routine deterministic state transitions.
