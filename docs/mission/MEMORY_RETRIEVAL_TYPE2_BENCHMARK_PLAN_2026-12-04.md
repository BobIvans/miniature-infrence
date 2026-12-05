# Memory Retrieval, Typed Decisions and Type-2 Verification Benchmark Plan

**Date:** 2026-12-04  
**Owner:** Miniature — execution-side context compilation and evaluation  
**Canonical memory source:** Studious Pancake PR #731  
**Canonical contract:** `docs/agent-context/AGENT_MEMORY_CONSUMER_CONTRACT.md` on Studious PR #731  
**Status:** Design and benchmark plan; no performance gain is yet measured on the user's corpus.

## 1. Decision

Keep the typed source/topic/idea/decision/function ledger as the canonical identity and provenance layer. Do not replace it with a generic vector-memory product.

Add a hybrid retrieval and query-time context compiler around the typed ledger:

1. Exact IDs, hashes and source references.
2. Relational metadata, ACL and temporal filters.
3. BM25 / full-text keyword search.
4. Entity linking, aliases and canonical concept IDs.
5. Repository/function graph expansion.
6. Optional vector retrieval for paraphrase recall.
7. Temporal and contradiction-aware reranking.
8. Bounded context packing, linked to exact evidence.

The objective is minimum tokens and latency **per correct, source-grounded answer or accepted task**, not minimum tokens in isolation.

## 2. Source and identity model

Use the identifier families in Studious PR #731:

- `SRC-*`: original source / archive / connector.
- `CONV-*`: source conversation identity.
- `MSG-*`: immutable message occurrence.
- `ART-*`: attachment / audio / video / transcript / screenshot / artifact.
- `DATA-*`: data source or imported dataset.
- `TOP-*`: canonical topic.
- `IDEA-*`: semantic idea / requirement.
- `DEC-*`: typed decision and review record.
- `FUNC-*`: exact code function version.
- `TASK-*`, `RUN-*`, `SKILL-*`: Miniature task/run/skill references.

Every record preserves source identity, original language, content hash where available, timestamp precision, author role, provenance, ACL, import status and links to derived records.

English is the canonical agent-facing vocabulary. Original language and source bytes remain immutable. Translations and normalized summaries are separate, versioned derivations.

## 3. Deduplication rules — hard invariant

- Exact byte duplicates may share one content-addressed blob, but every source occurrence keeps a unique ID and provenance.
- Exact normalized message duplicates are linked; they are not erased.
- Semantic duplicate ideas create `SAME_IDEA_AS` or `ALIAS_OF` edges to a canonical idea, preserving all wording, sources and dates.
- A materially changed idea becomes `EVOLUTION`; an old idea returned to active scope becomes `REVIVAL`.
- Contradictions remain separate and receive `CONFLICTS_WITH` edges until adjudicated.
- Repeated terms and words remain in source text and vocabulary evidence; never delete repeated words.
- Distinct functions are never merged by title or embedding similarity. Function identity includes repository, exact commit SHA, file path, qualified symbol and signature.
- Used functions, historical implementations, task receipts and code evidence remain independently addressable.
- Ambiguous cases remain `UNRESOLVED` pending Type-2 review.

No destructive merge or source deletion is allowed as part of automatic ingestion.

## 4. Ingestion and retrieval pipeline

### Ingestion fast path

1. Preserve original bytes in private object storage before parsing.
2. Compute archive, object and normalized-record hashes.
3. Parse message/thread/attachment IDs and exact ordering deterministically.
4. Detect language and create English search projection separately.
5. Extract candidate topics, ideas, decisions and entity mentions in bounded batches.
6. Store append-only source occurrences and extraction events.
7. Resolve exact hash duplicates deterministically.
8. Generate semantic candidate links from lexical/entity/vector retrieval; do not merge yet.
9. Record parse gaps, inaccessible media and import cursor.
10. Emit a receipt with expected/imported/skipped/unsupported counts and a COMPLETE/PARTIAL/BLOCKED/UNKNOWN_SCOPE outcome.

### Query-time fast path

1. Resolve explicit IDs and SHA constraints first.
2. Apply user/tenant/source ACL and temporal scope.
3. Run lexical/BM25 and entity lookup in parallel.
4. Expand only relevant RepoIntel or task graph neighbors.
5. Add vector search when query phrasing differs from stored wording.
6. Fuse/rerank, preserve source references, and pack to the requested token budget.
7. If evidence is insufficient, return UNKNOWN rather than fabricate an answer.

Large tool outputs stay in the artifact store. Prompt context contains a compact result plus a stable pointer; the agent re-fetches the exact content only if required. Re-fetchable tool results should be cleared or summarized outside the model prompt after they are no longer needed, while retaining the tool-call/evidence reference.

## 5. Type-2 review — deliberate reasoning only where it changes the outcome

Use Type-2 review for ambiguity and high-impact decisions, not every message or every status event.

Trigger when:
- two ideas look similar but constraints or intended outcomes may differ;
- a source appears to supersede or contradict a previous decision;
- a merge could conceal distinct function implementations or usage evidence;
- retrieval affects architecture, security, cost, data access, compute spending or Web3/financial operations;
- source freshness, author or completeness is uncertain;
- a critical task has been rejected or a prior result fails independent evaluation.

Type-2 review workflow:

1. Retrieve every relevant source occurrence and existing canonical record.
2. Compare material fields: scope, constraints, timing, actor, target repo/function, dependencies, risk and use evidence.
3. List evidence supporting and contradicting each candidate interpretation.
4. Separate user statements, assistant proposals, source-derived facts, repository observations and external research.
5. Choose a typed outcome: `SAME_IDEA`, `RELATED_BUT_DISTINCT`, `EVOLUTION`, `REVIVAL`, `CONFLICT`, `SUPERSEDES`, or `UNRESOLVED`.
6. Use an independent verifier for consequential or ambiguous outcomes.
7. Require explicit human approval for destructive, private-data, externally visible or financial actions.

Do not store hidden chain-of-thought. Save only an inspectable `DecisionReceipt`:

- decision ID and schema version;
- subject IDs and candidate alternatives;
- source message/artifact IDs and hashes;
- evidence and contradictions;
- outcome, confidence and calibration version;
- reviewer role and model/provider/version;
- short user-readable rationale;
- author/time, approval status and links to later reversal/supersession.

## 6. State-of-the-art reference points checked 2026-12-04

These are vendor-published results with different methodologies; they are not directly comparable and are not our own benchmark results.

### Mem0

Mem0's April 16, 2026 token-efficient-memory report describes:
- LoCoMo 92.5 vs its prior 71.4;
- LongMemEval 94.4 vs its prior 67.8;
- approximately 6.7–7.0K tokens per retrieval;
- full-context approaches in the comparison often use 25K+ tokens;
- single-pass ADD-only extraction, entity linking, parallel semantic/keyword/entity retrieval.

The associated Mem0 GitHub benchmark notes that managed-platform scores include proprietary optimizations not necessarily available in the open-source SDK. Its published p50 latencies are approximately 0.88s (LoCoMo) and 1.09s (LongMemEval).

### Zep / Graphiti

Zep's benchmark page reports:
- LoCoMo 94.7%, p50/p95 87/155ms, median context 5,760 tokens;
- LongMemEval 90.2%, p50/p95 104/162ms, median context 4,408 tokens;
- a simpler one-call auto-search mode reports 86.5% LoCoMo at 2,680 tokens, trading accuracy for a smaller context.

Graphiti is an open-source temporal context-graph framework. It is a useful candidate for a temporal/entity graph adapter, not a reason to create a second canonical graph if Studious RepoIntel already owns the relevant repo graph.

### Anthropic context engineering

The March 20, 2026 Claude Cookbook distinguishes:
- compaction: summarizing an expanding conversation;
- tool-result clearing: removing bulky, re-fetchable tool outputs while preserving the record that a tool call occurred;
- persistent memory: writing structured notes outside the context window.

This supports our design to keep artifacts outside prompts and retrieve them on demand.

## 7. Are these faster/better than the typed ledger?

Not yet established. The typed ledger is a data model and identity system; Mem0/Zep are retrieval/extraction approaches. They solve overlapping but not identical parts of the problem.

The strongest architecture to test is:
- typed append-only records for correctness and ownership;
- hybrid search/graph/entity retrieval for recall;
- query-time context packing for token efficiency;
- Type-2 adjudication for uncertain/high-impact cases only.

Do not make the user choose between typed decisions and hybrid retrieval. Keep the typed ledger as truth, and let SOTA retrieval improve how agents find it.

## 8. Required A/B benchmark

Build a fixed evaluation corpus from authorized source exports and synthetic fixtures. Public LoCoMo and LongMemEval may be used for external comparability. Do not put private user conversations into public benchmark services.

Compare:

A. Raw history / large-context baseline.  
B. Typed IDs + deterministic filters + current metadata/FTS.  
C. Typed records + BM25 + entity linking + RepoIntel graph + optional vectors + temporal reranking + bounded context packing.  
D. Configuration C with Type-2 verification for ambiguous/high-impact questions.

Include at least these query classes:
- exact message/source recall;
- topic → all linked ideas and message occurrences;
- new/existing/revival/evolution classification;
- temporal updates and conflicting decisions;
- distinct-function and same-name-function discrimination;
- repository/function/task retrieval against an exact commit SHA;
- multi-session, multi-hop and agent handoff continuation;
- attachment/transcript/timecode retrieval;
- ACL/permission denial;
- source completeness and unknown-scope questions.

Report:
- answer accuracy and source-grounded accuracy;
- Recall@K, Precision@K, MRR/nDCG where ranking applies;
- exact source/message/function ID accuracy;
- false-merge and false-split rates;
- stale/conflicting fact rate;
- p50/p95 retrieval latency;
- input/output tokens per query and context tokens returned;
- extraction/indexing cost and query cost;
- ingest throughput and recovery/resume correctness;
- downstream task acceptance, correction and rework rate.

Run the same fixed questions, models, model versions and token budgets for every configuration. Keep a chronological held-out set. A result passes only when token/latency improvements do not materially reduce source-grounded accuracy, recall or downstream task acceptance. Store the test set version, query IDs, result hashes, model/runtime fingerprints and evaluator receipt.

No percentage efficiency improvement is claimed before this test is run on the actual project corpus.

## 9. Integration with the master agent roster

- M1-001 History Capture: append-only import, source manifest, immutable objects, checkpoint/restart and completeness receipts.
- M1-002 Topic and Idea Registry: stable IDs, temporal relations, duplicate candidates and Type-2 escalation.
- M1-003 Context Retrieval Compiler: exact/lexical/entity/graph/vector retrieval and token-budget packing.
- M1-006 Repo Intelligence: exact-SHA function retrieval and Studious capsule verification.
- M1-008 Independent Security and Evaluation: benchmark, ACL tests, false-merge tests and decision receipt verification.

Do not create a second graph, event ledger or task store. Studious owns its RepoIntel graph; Miniature owns execution/task/run state; the memory contract owns the source/topic/idea/decision identity model.

## 10. References

- Mem0 token-efficient memory algorithm: https://mem0.ai/blog/mem0-the-token-efficient-memory-algorithm
- Mem0 open-source implementation and benchmark notes: https://github.com/mem0ai/mem0
- Zep benchmark methodology/results: https://www.getzep.com/research/memory-benchmarks/
- Graphiti temporal graph: https://github.com/getzep/graphiti
- Anthropic context engineering cookbook: https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools

All vendor benchmarks must be rechecked at implementation time. Their scores and costs are not promises for this system.
