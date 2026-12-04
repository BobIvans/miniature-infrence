# Chunked Ingestion, Multi-Index Retrieval and Shared Knowledge Graph

**Mission:** `CC-MASTER-2026-12-04`  
**Owner:** Miniature control plane; Studious remains owner of its canonical RepoIntel/Web3 domain graph  
**Status:** Architecture and benchmark contract; implementation and throughput gains are not yet qualified

## 1. Architecture decision

Do not choose between one tree and many unrelated trees. Use:

1. **One canonical identity/provenance graph and one authoritative event/task ledger.** These are the source of truth for sources, messages, artifacts, topics, ideas, decisions, function versions, tasks, runs and evaluation receipts.
2. **One hierarchical source tree per immutable artifact version.** It preserves parent-child structure from source file/page/section/function/record to chunk and derived summary.
3. **Multiple rebuildable retrieval projections.** Exact-ID, metadata, lexical/BM25, entity/alias, RepoIntel symbol/dependency graph, temporal relations and optional dense-vector indexes serve different query classes. They are projections, not independent truth stores.
4. **Parallel processing work queues.** Independent files/chunks can be processed concurrently using idempotent jobs and bounded CPU/GPU admission.
5. **Separate code worktrees per coding task.** Each agent edits an isolated Git worktree and branch; one serialized integration writer updates the single parent PR.

This combines the strengths of a single source of truth with multi-index retrieval and multi-worktree execution. A global vector tree must never become the only copy of project knowledge.

## 2. Immutable source → structural elements → chunk hierarchy

Preserve the exact original object before parsing or transformation. Every derivative links back to a source ID, exact content hash and parser/chunker version.

Recommended hierarchy:

`Source → ArtifactVersion → StructuralElement → LeafChunk → ParentSummary → Topic/Entity/Function links`

Each node has a stable ID and parent/child links. The original source bytes are immutable; summaries, translations, chunks and embeddings are rebuildable derivatives.

### Format-aware boundaries

| Input | Preferred structural boundary | Incremental strategy |
|---|---|---|
| Markdown / plain text | Heading, paragraph, list, table, code fence | Reparse changed section; preserve heading path and line spans |
| HTML / web pages | DOM/article block, heading, list, table | Store URL, retrieval time, page version and element path |
| PDF / office documents | Page, section, paragraph, table, slide or speaker notes | Preserve page/slide and bounding-box provenance where available |
| Source code | Tree-sitter AST node, class, function, method, test and symbol | Incremental syntax-tree update; invalidate changed symbols and affected callers/tests |
| JSON / JSONL | Object/record, array item, stable key | Partition by record range or key; do not split inside an object |
| CSV / Parquet | Row groups and schema-aware record batches | Partition by row group/key range; keep schema and source offsets |
| Logs / traces | Event, span, session and bounded time window | Partition by timestamp/source; preserve correlation IDs |
| Chat exports | Conversation, thread, message occurrence and attachment reference | Keep message order/IDs and relationship edges |
| Audio / video | Time-coded speech segment, scene/shot, selected frame and speaker turn | Preserve original media plus timestamps; derived transcript/frame references remain linked |

For code, use a syntax-aware parser such as Tree-sitter rather than arbitrary token windows. Tree-sitter is an incremental parsing library designed to update syntax trees as source files change, including files with syntax errors: https://github.com/tree-sitter/tree-sitter.

For mixed-format document extraction, evaluate element-aware parsing/chunking. Unstructured partitions documents into semantic elements and then groups whole elements, splitting only over-sized elements; its `by_title` mode preserves section boundaries and warns that broad overlap can pollute otherwise coherent chunks: https://unstructured.readthedocs.io/en/latest/core/chunking.html.

## 3. Hierarchical chunking policy

Do not use one fixed chunk size for every format or task. Use a benchmark matrix of candidate leaf sizes (for example 256, 512, 1,024 and 2,048 tokens) with parent levels at larger multiples. Select the profile by source type, retrieval quality, latency and token cost.

- Split at semantic/syntax boundaries first; token limits are a constraint, not the primary boundary.
- Keep tables, functions, JSON records and chat messages intact unless one unit itself exceeds the configured limit.
- Apply overlap only when splitting a single over-sized semantic unit. Do not blanket-overlap every adjacent chunk.
- Store exact byte/character/line/timecode spans and the parent element identity.
- Preserve the original language; English normalization and translation are separate derived objects.
- Store both concise parent summaries and links to all child chunks. A summary is never a substitute for its original evidence.
- Keep summaries at several abstraction levels only when evaluation shows benefit. Do not run an LLM over every chunk merely to create redundant text.

### Experimental retrieval structures

- **HierarchicalNodeParser / parent-child retrieval:** useful prototype for multiple chunk scales; compare parent context retrieval against leaf-only retrieval. https://developers.llamaindex.ai/python/framework-api-reference/node_parsers/hierarchical/
- **RAPTOR-style summary tree:** recursively cluster/embed/summarize child chunks into higher-level nodes for broad or multi-hop questions. Use selectively because tree construction adds inference cost and summaries can omit detail. The ICLR paper reports gains on complex QA, but those results are not a guarantee on this corpus. https://proceedings.iclr.cc/paper_files/paper/2024/hash/8a2acd174940dbca361a6398a4f9df91-Abstract-Conference.html
- **Late chunking:** experiment only where a long-context embedding model and token-level outputs are actually supported; it creates chunk vectors after contextualizing the whole input, addressing loss of surrounding context. https://arxiv.org/abs/2409.04701
- **Element-aware chunking:** evaluate Unstructured's `basic` and `by_title` approaches for imported documents; do not add the complete framework to the runtime unless format coverage justifies it.

These are candidate techniques, not mandatory new services. Keep interfaces behind adapters and measure the simplest viable implementation first.

## 4. Progressive retrieval pipeline

Use progressively more expensive stages:

1. Exact identity: source/message/topic/idea/decision/function/task/run IDs, hashes, URL, exact repository SHA and symbol.
2. Deterministic filters: tenant/ACL, source, repo, commit, file, language, date/time range, status and provenance.
3. Lexical retrieval: normalized exact phrases, symbols and SQLite/Postgres FTS/BM25.
4. Entity and alias retrieval: canonical IDs and typed relations.
5. Domain graph expansion: Studious RepoIntel for repository/function/Web3 facts; Miniature task/run/evidence graph for execution lineage.
6. Optional vector retrieval: paraphrase and multilingual semantic recall; never override exact IDs, ACL or exact-SHA constraints.
7. Rank fusion and bounded reranking: fuse candidate lists (for example reciprocal-rank fusion), then use a cross-encoder only on a small candidate pool when required.
8. Temporal/conflict evaluation: surface current evidence and historical/superseded/conflicting records without deleting prior versions.
9. Context compiler: produce a C0–C3 capsule with exact source links, hashes, coverage, uncertainty, omissions and a token budget.

Return `UNKNOWN`, `PARTIAL` or `CONFLICT` when evidence does not support a definitive answer. A high semantic score cannot prove that two functions or two decisions are identical.

## 5. Parallel chunk processing and maximum useful throughput

Split work by immutable artifact/version and independent structural ranges. A processing job is idempotent under a key such as:

`(artifact_hash, parser_version, chunker_version, operation, model_revision, config_hash)`

Required pipeline stages:

1. Inventory source and record expected size/counts.
2. Hash original bytes and create an immutable manifest.
3. Parse and extract structural units on CPU.
4. Chunk deterministically and write the parent/child index.
5. Deduplicate exact bytes/chunks by hash while preserving each source occurrence.
6. Enqueue embedding, classification, translation, transcription or summarization only when the operation is needed.
7. Batch compatible model calls by model/profile and size.
8. Persist output hashes, model/runtime fingerprint, token/cost use and processing receipt.
9. Atomically advance the import checkpoint only after the output objects and receipts are durable.
10. Re-run only failed/missing operations; never reprocess the whole archive after a partial failure.

Resource policy:

- CPU: file inventory, hashing, parsing, AST indexing, deterministic filters, FTS, graph traversal and test discovery.
- GPU: only qualified embedding, reranking, transcription, summarization and inference workloads.
- Shared Inference Factory: batch and admit GPU jobs by memory/KV budget, priority, queue delay and deadline; backpressure instead of unbounded spawning.
- Storage/network: bounded chunk uploads, resumable multipart transfers and content-addressed deduplication.
- Cache: reuse unchanged parser output, chunk hashes, repository maps, embeddings and test/build artifacts when all version fingerprints match.
- No model call for heartbeat, lease renewal, simple status changes or deterministic lint.
- Avoid loading a whole repository, all chat history or the entire backlog into an agent prompt.

A million records can be indexed and queued without a million simultaneous model requests. Logical task count, active workers and active decode streams are separate metrics.

## 6. Incremental reprocessing and change invalidation

Compute a source manifest and a hierarchical hash over chunks. When an artifact changes:

- parse only changed files/sections when the parser supports reliable incremental updates;
- retain unchanged chunks and their derived artifacts if the source hash and all relevant model/parser configs match;
- invalidate parent summaries whose descendant set changed;
- invalidate RepoIntel relationships for changed symbols and affected callers/callees/tests;
- re-embed only changed text chunks when the embedding model/revision/config changes;
- preserve old artifact versions and old indexes for historical retrieval/replay.

Never overwrite an old source object or an accepted decision with a new extraction. Create a new artifact/version and a supersession or evolution relation.

## 7. Required benchmark and promotion gates

Compare on the same permitted corpus and fixed query set:

A. Flat token chunks + lexical search.  
B. Semantic-boundary chunks + lexical/BM25.  
C. Hierarchical parent/child chunks + BM25.  
D. C + entity/RepoIntel graph + optional dense vectors + rank fusion.  
E. D + RAPTOR-style summaries or late chunking (separate experimental profiles).

Report:

- exact source/message/function ID accuracy;
- Recall@K, Precision@K, MRR/nDCG;
- answer and source-grounded accuracy;
- false merges/splits and stale/conflicting fact rate;
- p50/p95 retrieval latency;
- tokens/context bytes per query;
- ingest throughput, restart/resume and changed-source reprocessing cost;
- embedding/reranker/LLM tokens and cost;
- downstream accepted-task rate and correction/rework.

Promote a profile only when it improves useful retrieval or accepted work without material loss of provenance, recall or permission enforcement. External benchmark results are baselines, not project gains.

## 8. Storage boundaries

- Original archives, videos, audio, screenshots and large immutable artifacts: private object storage.
- Source/chunk/topic/idea/decision metadata and task/lease/event state: the canonical persistent control-plane store.
- Retrieval indexes: rebuildable projections (FTS, vector, entity/temporal and AST/RepoIntel indexes).
- Git: code, schemas, migration scripts, policy, sanitized manifests and small reproducible fixtures; not terabytes of raw media or generated one-file-per-everything inventories.

The canonical graph may be physically distributed across domain owners. Studious owns its RepoIntel/Web3 graph; Miniature consumes pinned capsules and owns mission/task/run/worker state. Do not create a second competing repository graph or task ledger.

## 9. References

- Unstructured chunking: https://unstructured.readthedocs.io/en/latest/core/chunking.html
- Tree-sitter incremental parsing: https://github.com/tree-sitter/tree-sitter
- LlamaIndex hierarchical node parser: https://developers.llamaindex.ai/python/framework-api-reference/node_parsers/hierarchical/
- RAPTOR (ICLR 2024): https://proceedings.iclr.cc/paper_files/paper/2024/hash/8a2acd174940dbca361a6398a4f9df91-Abstract-Conference.html
- Late Chunking: https://arxiv.org/abs/2409.04701


## 10. End-to-end processing lifecycle and DecisionReceipt

The two sequences are complementary, not competing architectures.

### Processing lifecycle

`ACQUIRE → PRESERVE ORIGINAL → VERIFY → PARSE → IDENTIFY → LINK → RETRIEVE → TYPE-2 REVIEW (WHEN TRIGGERED) → BUILD AGENT CONTEXT → EXECUTE → PERSIST OUTPUTS → EVALUATE → WRITE DECISION RECEIPT → UPDATE CURRENT-STATE PROJECTIONS`

Important ordering rules:

1. Persist the original source object and its acquisition metadata before parsing or transformation.
2. Verify hashes, source identity, counts and attachment coverage before marking ingestion complete.
3. Identify topics/ideas/entities/functions as candidate links; preserve each original source occurrence.
4. Type-2 review is selective: invoke it for ambiguous merges, contradictions, low-confidence retrieval and high-impact architecture/security/cost/financial decisions. Do not invoke a reasoning model for every chunk, heartbeat, status update or deterministic lookup.
5. Build a task-scoped context capsule with source IDs, evidence locations, hashes, uncertainty and omissions.
6. During execution, persist tool events, output artifacts, patches, logs and checkpoints before asking the evaluator to accept or reject the work. If evaluation fails or the worker crashes, the produced artifacts remain recoverable.
7. The evaluator writes a verdict against immutable artifact hashes. Only then update accepted/current-state projections; never overwrite the historical run or its rejected evidence.

### DecisionReceipt schema

Use `schemas/decision_receipt.schema.json` for the portable JSON contract:

`Decision ID → Subject IDs → Source IDs → Alternatives → Evidence → Verdict → Reviewer → Confidence → Short rationale → Timestamp/Policy version`

The receipt also links the task/run where applicable, plus superseded/conflicting decision IDs and human-approval state.

Evidence must resolve to an exact source/message/artifact/hash and locator (line range, symbol, page, or timecode). The rationale is a short inspectable explanation, not a transcript of private deliberation. Hidden model chain-of-thought is not collected or stored.

The decision record is append-only. A later correction creates a new decision linked by `SUPERSEDES` or `CONFLICTS_WITH`; it does not edit away the earlier receipt.

