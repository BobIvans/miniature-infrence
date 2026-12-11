# SOTA Memory Retrieval and Project-Specific Ablation Plan

**Mission:** CC-MASTER-2026-12-04  
**Decision:** retain the typed ledger; improve retrieval and context assembly around it.  
**Status:** external benchmark review complete; no project-corpus improvement measured yet.

## 1. Confirmed external reference points (checked 2026-12-04)

The user-provided figures referring to "Meto" appear to refer to Mem0.

### Mem0

Mem0's published research page reports:
- LoCoMo: score 92.5, mean 6,956 tokens per retrieval.
- LongMemEval: score 94.4, mean 6,787 tokens per retrieval.
- BEAM 1M: score 64.1, mean 6,719 tokens.
- BEAM 10M: score 48.6, mean 6,914 tokens.
- The same page compares this with full-context approaches consuming 25,000+ tokens/query.

Mem0 attributes its approach to single-pass ADD-only extraction, entity linking, temporal reasoning, and parallel semantic, keyword and entity retrieval followed by rank fusion.

Important caveat: Mem0 says these scores reflect its managed platform, including proprietary optimisations; the open-source SDK may not reproduce identical results. Its comparison is vendor-published, on its own benchmark harness, and must not be reported as our measured gain.

### Zep

Zep's current benchmark page reports the following on its own evaluation setup:
- LoCoMo multi-scope retrieval: 94.7% accuracy, median context 5,760 tokens, p50/p95 latency 87/155 ms.
- LongMemEval: 90.2% accuracy, median context 4,408 tokens, p50/p95 latency 104/162 ms.
- Zep Auto Search on LoCoMo: 86.5% accuracy, median context 2,680 tokens, p50/p95 latency 115/173 ms. It reports a 53% smaller context than the multi-scope mode, with lower accuracy.

This is a concrete example of the trade-off the user described: a smaller context can reduce accuracy. It does not mean retrieval is always worse, or that the exact same trade-off will occur on our code/history corpus.

### How to use these results

Mem0 and Zep use different datasets/configurations/methodologies; do not rank their headline scores against each other as if they were one controlled experiment. These values are baseline hypotheses and architecture references only.

## 2. Preserve the typed decision ledger

The current typed ledger is not replaced by Mem0, Zep, Graphiti, or a vector database.

The typed ledger remains authoritative for:
- immutable source/message occurrences;
- stable SRC, CONV, MSG, ART, TOP, IDEA, DEC, FUNC, TASK, RUN and SKILL identities;
- original language and provenance;
- exact repository/commit/path/symbol/signature identity for functions;
- temporal changes, explicit contradictions, approvals and supersession;
- canonical task/run/decision references and audit receipts.

Retrieval indexes are secondary, rebuildable projections. They cannot silently rewrite canonical IDs or erase an original source occurrence.

## 3. Target retrieval pipeline

Use progressive retrieval. Do not run every expensive stage for every question.

1. Exact resolution: explicit source/message/topic/function/task/run IDs, content hashes, exact repository and commit SHA.
2. Deterministic filters: tenant/source ACL, repository, branch/commit, author role, language, date/time range, status and provenance.
3. Lexical: SQLite FTS/BM25, normalized tokens and exact phrase/symbol search.
4. Entity and alias: canonical entity/topic/idea links with typed relations.
5. Repository/task graph: callers/callees, dependencies, task lineage, relevant PRs, prior accepted patches and evaluation receipts.
6. Dense semantic retrieval: optional multilingual embeddings for paraphrase and conceptual recall.
7. Fusion and reranking: Reciprocal Rank Fusion or learned/weighted fusion, then an optional cross-encoder on a bounded candidate pool.
8. Temporal/contradiction layer: prefer current valid evidence for current-state questions, while retaining historical versions and conflicts.
9. Context compiler: select a bounded, task-specific evidence capsule with exact source links, reason codes, hash list, coverage, uncertainty and omissions.

Exact IDs and deterministic constraints always outrank semantic similarity. If retrieval is incomplete or conflicting, return UNKNOWN, PARTIAL or CONFLICT rather than manufacture an answer.

## 4. Adaptive retrieval and context budget

The objective is not "fewest tokens"; it is **lowest cost per correct, source-grounded answer or independently accepted coding task**.

Use task-aware retrieval profiles:
- simple lookup: exact/FTS + small context;
- broad research: hybrid recall + entity/graph expansion;
- code change: exact SHA + function graph + tests + prior accepted/rejected task receipts;
- temporal question: current facts plus relevant history/supersession edges;
- high-impact decision: broader recall followed by Type-2 verification;
- low confidence/missing context: request additional evidence rather than compressing away uncertainty.

Context Capsule layers:
- C0: mission, user constraints, safety policy and top priorities.
- C1: task contract, exact repository/base SHA, owned paths, dependencies and acceptance tests.
- C2: selected source messages, topic/idea records, function contracts, code/test evidence, prior results and contradictions.
- C3: on-demand artefact references and large source ranges; retrieve only when the agent needs them.

Do not include full histories, full repositories, every function or raw event streams in every model prompt. Keep operational events in the durable ledger and pass source-linked references to workers.

## 5. Type-2 verification

Run deeper verification only when it can change an important decision:
- ambiguous semantic deduplication;
- evolution/revival/supersession/conflicting instructions;
- different functions with similar names or embeddings;
- uncertain source freshness or partial history;
- security, private data, spending, provider activation or financial/Web3 decisions;
- repeated evaluator failure or material mismatch between user goal and implementation.

Persist an inspectable DecisionReceipt with subject IDs, evidence IDs/hashes, alternatives, outcome, short rationale, confidence/calibration version, verifier role/model/version, timestamp, approval state and links to reversal/supersession. Do not store hidden chain-of-thought.

## 6. Fixed A/B benchmark on our actual corpus

Create a private, versioned, source-hash-pinned test set from authorized archives and repository fixtures. Never upload private conversations to public benchmark services. Include Russian and English questions and preserve original source wording.

Compare all modes on identical queries and identical source corpus:

| Arm | Retrieval configuration |
|---|---|
| A | Full-history context baseline (where it fits the model context) |
| B | Typed exact IDs + deterministic filters + current SQLite FTS |
| C | BM25/FTS + entity linking + RepoIntel/task graph |
| D | Dense semantic retrieval |
| E | Hybrid BM25 + dense/entity with RRF |
| F | Hybrid + bounded cross-encoder reranking |
| G | Adaptive retrieval with temporal/contradiction-aware expansion and Type-2 escalation |

Keep the answer model, version, system prompt, query order, allowed tools, context ceiling and run repetitions fixed. Record ingestion/extraction cost separately from query/answer cost. Use a held-out chronological split so later facts test update handling.

### Query categories

- exact message/source/artifact retrieval;
- topic → all linked idea/message occurrences;
- exact function retrieval on a pinned commit;
- same-name versus distinct-function discrimination;
- temporal update, revival, supersession and conflict resolution;
- cross-chat handoff and continuation;
- task/run/evaluator evidence retrieval;
- original language and English projection fidelity;
- incomplete import / unsupported media / unknown-scope detection;
- access-control and cross-tenant denial;
- source-backed coding change and test selection.

### Metrics

- answer accuracy and source-grounded accuracy;
- context completeness and evidence sufficiency;
- Recall@K, Precision@K, Hit@K, MRR and nDCG where ranking applies;
- exact source/message/function ID accuracy;
- false-merge and false-split rates;
- stale fact and contradiction error rates;
- token counts: query, context, input/cache/output, ingestion/extraction;
- p50/p95 retrieval and end-to-end latency;
- cost per correct answer and cost per accepted task;
- downstream patch acceptance, regression, correction and rework rates;
- restart/import idempotency and provenance integrity.

Use paired comparisons on the same query IDs, confidence intervals and repeated runs. Report quality regressions as well as efficiency gains. Choose the simplest retrieval profile that stays above pre-registered quality floors for the relevant task class.

### Promotion rule

A retrieval strategy is promoted only when its saved tokens/latency/cost do not materially reduce source-grounded accuracy, recall, context completeness, or downstream task acceptance. Store the query-set version, model/runtime hashes, config, result hashes and evaluator receipt.

No claimed percentage token reduction or quality improvement until this test runs on our own data.

## 7. References

- Mem0 research and token results: https://mem0.ai/research
- Mem0 algorithm detail: https://mem0.ai/blog/mem0-the-token-efficient-memory-algorithm
- Mem0 benchmark code and caveats: https://github.com/mem0ai/mem0
- Zep memory benchmark and Auto Search: https://www.getzep.com/research/memory-benchmarks/
- Zep memory docs: https://help.getzep.com/v4/llms.txt
- MemEval common evaluation harness: https://github.com/ProsusAI/MemEval
- Long-term agent memory benchmark reference: https://github.com/AML-memory/agent-memory-leaderboard

