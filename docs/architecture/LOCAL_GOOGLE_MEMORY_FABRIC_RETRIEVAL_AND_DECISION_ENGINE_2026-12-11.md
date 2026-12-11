# Local Google — Memory Fabric, Hybrid Search and Decision Engine

**Date:** 2026-12-11  
**Status:** Architecture and implementation contract; not a deployed service or benchmark result.  
**Parent:** Miniature PR #121, linked to PR #94 and the observation/memory specification in PR #120.  
**Scope:** Permissioned ingestion, durable source/evidence handling, local-first indexing, multilingual search, graph ranking, safe decision planning and Russian/English context normalization.  
**Resource objective:** Keep ingestion, parsing, indexing, language detection, embedding and retrieval on CPU/RAM by default. MI300X inference is optional, budgeted and never required for routine event capture or search.

## 1. Product decision

Build a **Local Google** for the user's authorized project knowledge: search across conversations, ideas, decisions, tasks, repositories, code symbols, browser/desktop events, voice transcripts, media timestamps, experiments and verified outcomes.

This is not a new source-of-truth database or another RepoIntel. It is the query/index/planning layer over the existing canonical systems.

The architecture must follow these invariants:

1. **One identity and provenance graph.** Existing typed source/message/artifact/topic/idea/decision/task/run/function IDs remain canonical.
2. **One authoritative task/event ledger.** Miniature EventStore and Task Ledger remain the operational truth.
3. **One recoverable MemoryArchive and Artifact Store.** Original source bytes and immutable evidence are retained by the existing owners.
4. **RepoIntel remains the repository graph owner.** Miniature queries it through exact SHA-bound retrieval; it does not clone the full code graph.
5. **All retrieval indexes are rebuildable projections.** FTS, dense vectors, aliases, graph adjacency, rank caches and summaries can be rebuilt from canonical records and source artifacts.
6. **Search is progressive.** Exact IDs and ACL first; lexical/entity next; vector/graph only where useful; full source ranges last.
7. **No semantic merge is destructive.** Similar records may be linked, but source occurrences and contradictory claims remain separately addressable.
8. **No hidden model reasoning is stored.** Preserve visible user content, authorized assistant outputs, tool actions/results, evidence, decisions and evaluator receipts only.
9. **No unlimited prompt or GPU assumption.** Logical history can grow across durable storage; active ContextPacks, embeddings, ASR and model calls remain resource-budgeted.
10. **Unknown means unknown.** Missing source coverage, stale indexes, ambiguous identity or unresolved contradiction must be visible to the caller.

PR #94 already specifies the typed identity graph, hybrid retrieval, source-linked ReviewBundle and canonical event contracts. PR #120 specifies selected-source observation, local delta normalization, raw evidence, Universal Distiller, Memory Gate, graph memory and adaptive Context Compiler. This document supplies the concrete retrieval/index/transfer/ranking and decision-planning implementation contract. It must not duplicate those systems.

## 2. System ownership and data flow

~~~text
Selected AI chats / exports / browser tabs / PC UIA / voice / repo / tools / benchmarks
                                      |
                        Permissioned source adapters
                                      |
                   Local capture spool + durable outbox
                                      |
                     Normalize / hash / redact / deduplicate
                                      |
          Content-addressed Raw Evidence Archive + ArtifactReceipt
                                      |
                    Canonical EventStore / MemoryArchive
                                      |
          Typed distillation + entity/idea/decision candidates
                                      |
              Canonical identity/provenance graph + Task Ledger
                                      |
               Rebuildable retrieval/index projections
             / exact / FTS-BM25 / vector / aliases / graph /
                                      |
                    Local Google query orchestrator
                                      |
                RRF / query-conditioned GraphRank / rerank
                                      |
             Evidence Coverage Gate + ContextPack Compiler
                                      |
           Nanbeige / Inkling / approved external AI workers
                                      |
            Tool events / tests / evaluation / DecisionReceipt
                                      |
                     Memory Gate and index refresh
~~~

### Canonical owners

| Data or function | Canonical owner | Local Google's role |
|---|---|---|
| Source identity and occurrence | Typed source/message ledger | Query projection |
| Raw imported files, screenshots, audio, video, logs, patches | Artifact Store / content-addressed archive | Resolve verified pointers and selected ranges |
| Operational actions and task lifecycle | EventStore / Task Ledger | Query and correlate; never replace |
| User/project memories and curated facts | MemoryArchive / Memory Gate | Search and context compilation |
| Repository symbols, dependencies, exact code ranges | Studious Pancake RepoIntel | Query through SHA-bound adapter |
| Model experiments and benchmark receipts | Existing experiment/evaluator owners | Search, compare and rank |
| Search indexes and graph cache | Rebuildable projection owned by this service boundary | Rebuild from canonical sources |
| Model execution | Existing inference gateway/admission | Submit only admitted requests |

Do not create a second MemoryArchive, task/event ledger, artifact store, RepoIntel graph, permission registry, model registry or GPU scheduler.

## 3. Typed ingestion contract

Use strict versioned schemas for ingestion and transfer. Pydantic v2 is a validation/serialization boundary; it is not the database. Publish JSON Schema for all cross-process envelopes and retain the existing AgentEventEnvelope, ArtifactReceipt and DecisionReceipt where they already satisfy the contract.

A memory observation record should carry at least:

- stable event/record ID and schema version;
- source ID, source occurrence ID and artifact reference, where applicable;
- tenant/project/workspace and authorization scope;
- source type, actor role, original language and capture method;
- observed-at time, source timestamp and timestamp precision;
- valid-time interval for facts that can change;
- source URL/path/repository/commit SHA/window/tab/thread/message locator;
- raw object SHA-256, normalized text SHA-256 and parser/normalizer version;
- parent event, causal parent, correlation ID and idempotency key;
- typed entities and relations, not only free-form strings;
- content kind: text, code, comment, docstring, transcript, log, screenshot, audio, video, diff, test or opaque;
- verification state: user-stated, assistant-proposed, source-derived, tool-observed, test-verified, evaluator-verified or human-approved;
- sensitivity label, retention class, redaction status and deletion lineage;
- derived translation/summary/chunk/embedding references with model and config fingerprints.

Use existing IDs and schema families: SRC, CONV, MSG, ART, DATA, TOP, IDEA, DEC, FUNC, TASK, RUN and SKILL. Do not mint a second parallel identity scheme. Where an existing type does not express a new relation, extend the canonical schema through the owning PR and migration policy.

### Ingestion stages

1. **Authorize:** require an explicit source scope, owner, purpose, capture start/expiry, retention and revocation path.
2. **Capture:** receive only permitted deltas/events. Prefer event subscriptions and incremental changes over repeated full snapshots.
3. **Spool:** write a durable local outbox record before acknowledging capture. /dev/shm may be a hot cache, never the only queue or durable store.
4. **Preserve:** save the original object or source locator plus immutable hash before parsing, translation or summarization.
5. **Normalize:** canonicalize metadata and timestamps without altering source bytes; redact secrets before derived indexes.
6. **Deduplicate:** exact hash first. Semantic similarity creates candidate links only; it does not erase source occurrences or merge different claims.
7. **Parse:** select the format-aware parser: Tree-sitter for code, Markdown parser for fences/headings, DOM/UIA for UI, structured parsers for JSON/CSV/Parquet, event parsers for logs, time-coded segmenters for audio/video.
8. **Chunk:** create source-versioned parent/child structural chunks with exact byte, line, page, symbol or timecode spans.
9. **Distil:** extract typed ideas, decisions, facts, questions, tasks, code patterns, entities and relations. Model extraction is optional; deterministic parsers run first.
10. **Index:** update only affected exact/FTS/entity/vector/graph projections and record the applied cursor/version.
11. **Gate:** unresolved ambiguity, conflicting facts, private data, low-confidence extraction and destructive memory changes go to review or remain UNVERIFIED.
12. **Receipt:** report expected/imported/skipped/unsupported/failed counts, source hashes, completed cursors, parser versions and COMPLETE/PARTIAL/BLOCKED/UNKNOWN_SCOPE outcome.

### Remote transfer and crash recovery

Use a cursor-based outbox/inbox protocol:

- Every delta has an idempotency key, sequence/cursor, source identity, schema version, byte length, checksum and ACL.
- Upload large artifacts as resumable, bounded chunks; verify the final SHA-256 before issuing an ArtifactReceipt.
- Transfer small structured batches as JSON/Protobuf; use Arrow IPC or Parquet for bulk columnar records/analytics, not for every control event.
- Zstandard may compress independent text/event batches before upload. Preserve an uncompressed content hash and record compression parameters.
- The receiver acknowledges only after durable persistence and ledger linkage.
- Replays are idempotent. A crash may repeat delivery, but may not lose an acknowledged artifact or advance a cursor past missing data.
- Browser disconnect does not stop local capture spool; revoked authorization does stop new capture and blocks further transfer.
- The local agent's temporary cache can use shared memory or memory-mapped files, but no design may claim cross-host zero-copy or durability from /dev/shm.

**Zero-copy correction:** memoryview, shared memory and Arrow can reduce particular copies at process boundaries. They do not make a Python pipeline globally zero-copy. Encoding, normalization, model tokenization, compression, IPC and remote transfer may still allocate or copy. Benchmark bytes copied, CPU time and latency instead of claiming zero-copy by construction.

## 4. Local Google search architecture

Use one query orchestrator and several independently rebuildable retrieval projections.

### Stage 0 — request scope and exact identity

Resolve explicit IDs, hashes, URL, exact repository SHA, branch, path, symbol, task/run/decision ID and date range. Apply tenant/source ACL, visibility, retention, language and status filters before any ranking. A vector or graph score cannot override authorization or exact-SHA constraints.

### Stage 1 — exact and lexical retrieval

- Exact lookup for IDs, hashes, symbols, filenames, error codes, API names, flags and phrases.
- BM25/full-text for natural-language search.
- Keep identifier/path search separate from natural-language stemming.
- Index original-language text and translated search projections separately, each linked to the same source occurrence.
- For DuckDB FTS, explicitly configure language/analyzer behavior. Its documented stemmer list includes Russian and Lithuanian but not Latvian; Latvian must use a no-stem/custom analyzer or another tested path. Do not use the default English-only tokenization/ignore expression for Cyrillic data.
- The FTS index does not automatically maintain itself unless configured for incremental updates; use the supported incremental mode with a NOT NULL/primary-key document ID, or update/rebuild in controlled batches. Do not rebuild an entire index for every individual event.
- DuckDB FTS is a candidate local index, not the canonical memory store.

### Stage 2 — metadata and entity search

Resolve canonical entity IDs and aliases for projects, model revisions, people, repositories, files, symbols, functions, tasks, PRs, experiments, error codes and decisions. Search structured metadata before embedding when the query names an exact entity or time/version.

Entity extraction is a proposal until linked to a source. Do not treat a string match as proof that two entities are identical.

### Stage 3 — multilingual dense retrieval

Use CPU embeddings by default, with a pluggable model/index adapter. Candidate evaluation:
- FastEmbed + ONNX Runtime for quantized CPU inference;
- a multilingual model such as sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 (384 dimensions, Apache-2.0 in the current FastEmbed model list);
- intfloat/multilingual-e5-small as an adapter candidate, noting that FastEmbed documents it as a custom-model registration example rather than a built-in model;
- keep English-only BAAI/bge-small-en-v1.5 out of the multilingual default because Russian queries and content need multilingual coverage.

Do not assert 1–2 ms per event before measuring on the target Windows PC/server CPU. Batch by text length, cap ONNX threads, use a dedicated bounded worker and measure real-time factor, p50/p95 and CPU contention. Store model revision, tokenizer, dimension, normalization and vector hash with each index generation.

The vector store is a **derived index**, never a source of truth. Start with exact cosine search for small/medium corpora and benchmark the crossover. Add an HNSW adapter only when Recall@K and p95 justify it.

DuckDB VSS/HNSW is experimental. Current DuckDB docs warn about persistence/recovery limits for custom HNSW indexes and require an experimental persistence switch for disk-backed databases. Therefore it is suitable for a local experiment or rebuildable cache, not the only durable vector index for production. Evaluate USearch, Qdrant or another adapter against the same corpus before selection; do not run multiple vector databases without evidence.

### Stage 4 — candidate fusion

Retrieve bounded candidate lists in parallel:
- exact identifiers/phrases;
- BM25/FTS;
- structured entities and aliases;
- dense multilingual vectors;
- RepoIntel symbol/dependency results;
- task/run/evidence graph neighbors.

Fuse ranked results with Reciprocal Rank Fusion (RRF) or a calibrated weighted ranker. RRF is a useful baseline because it combines ranks without pretending that incomparable raw BM25, cosine and PageRank scores share one scale.

Candidate set size, top-K values and fusion constant are versioned and benchmarked. Search may skip vector retrieval when exact/lexical recall is sufficient.

### Stage 5 — query-conditioned graph ranking

Use the canonical Miniature knowledge/evidence graph for non-repository relationships and the Studious RepoIntel graph for code symbols/dependencies. Connect them via exact IDs, task/run/artifact/function references, not graph duplication.

Candidate relation families, subject to reconciliation with existing schemas:
- SOURCE_OF / DERIVED_FROM;
- MENTIONS / REFERS_TO;
- ALIAS_OF / SAME_IDEA_AS;
- RELATED_TO / EVOLVES_FROM / REVIVES;
- CONFLICTS_WITH / SUPERSEDES;
- CAUSED_BY / FOLLOWED_BY;
- TASK_USES / PRODUCES / VERIFIED_BY;
- FUNCTION_VERSION_OF / CALLS / DEPENDS_ON.

Use query-seeded 1–2 hop expansion and optional Personalized PageRank over a bounded subgraph. Weight edges by relation type, provenance, validity and verified outcome. Do not compute a full-graph PageRank for every query.

**GraphRank is not Google's ranking algorithm.** PageRank is only a graph-centrality signal. It can amplify popular/repeated nodes, so it must never replace source authority, exactness, verification or task relevance. A frequently mentioned false claim must not outrank a one-off verified source.

### Stage 6 — temporal, provenance and evidence-aware reranking

Rank by task match, exactness, source quality, current validity, verification, temporal relevance, contradiction risk and outcome evidence. Keep observed_at and valid_time separate. Preserve superseded facts for historical queries.

Use exponential time decay only as one feature and only for query classes where recency matters. Do not make old but still-valid architecture facts disappear automatically. A rejected experiment should be surfaced as a scoped anti-pattern for the same model/runtime/workload conditions, not as a universal negative score.

Use calibrated confidence and explicit reason codes. Similarity and graph centrality are retrieval hints, not truth labels.

### Stage 7 — evidence coverage and ContextPack

Return a ReviewBundle/ContextPack with:
- query and scope;
- top relevant records and source/artifact IDs;
- exact source hashes/revisions and selected ranges;
- relation path explaining why a graph result was included;
- verification and freshness state;
- unresolved contradictions, missing sources and explicit omissions;
- token budget and actual tokenizer estimate for the target model;
- index/model generation IDs and retrieval latency.

If evidence is insufficient, return UNKNOWN/PARTIAL/CONFLICT and request the missing source rather than inventing a complete answer.

## 5. Retrieval score and ranking safeguards

A first ranking candidate can be:

FinalRank = RRF(exact, BM25, entity, vector, RepoIntel) + bounded_GraphRank + calibrated_source_quality + task_match + verified_outcome - contradiction_risk - staleness_penalty

All terms are normalized or calibrated from held-out queries. No coefficient or expected latency is hard-coded as proven.

Rules:
- Exact ID and permission checks are gates, not soft score features.
- Source occurrences are not ranked by aggregate PageRank alone.
- Human/user-authored statements, model suggestions, web claims, runtime measurements and evaluator-verified facts have distinct evidence types.
- Negative decisions retain their context, runtime/model identity and date.
- A superseded fact is not silently discarded; current-state queries prefer its successor, historical queries can still find it.
- Relevance and authority are separate: an authoritative document may be irrelevant to a particular task.
- Explain retrieval with concise evidence paths, not private model reasoning.

## 6. Typed decision memory and planning

### Decision memory

Represent useful episodes as linked typed records:

ContextSignature → Hypothesis/ActionProposal → AuthorizedAction → Artifact/ToolResult → EvaluationReceipt → DecisionReceipt → LaterOutcome

A decision is not merely outcome_score=+1/-1. Store:
- exact model/runtime/repository/config/workload identity;
- task objective and acceptance criteria;
- chosen action and considered alternatives;
- source and artifact hashes;
- test/evaluator status and independent reviewer;
- quality outcome, cost, latency, retries and resource usage;
- blockers, scope and conditions where the result applies;
- supersession/conflict links and rollback reference.

Success/failure labels require an evidence receipt. A generated claim that a patch passed tests is not a verified outcome until the test/evaluator receipt exists.

### Bounded action search

MCTS is a research candidate, not the default live scheduler. Start with deterministic planning, best-first/beam search and rule-based next-action ranking over typed actions such as:
- ReadSource / SearchMemory / InspectRepo;
- RunStaticAnalysis / RunTest / BenchmarkCandidate;
- CreatePatchProposal / CompareCandidates;
- RequestApproval / Checkpoint / Handoff / Stop;
- PromoteCandidate / RollbackCandidate.

A planning rollout may simulate candidate paths, but it does not execute external actions or acquire permissions. Actual execution remains behind existing capability checks, ChangeIntent, budgets, leases/fencing and human approval.

Compare beam search and MCTS on the same bounded repository/task replay:
- same allowed actions and branching budget;
- same model calls and token budget;
- deterministic tool simulation where possible;
- evaluator-grounded reward: accepted task outcome, correctness, time/cost, risk and resource use;
- no self-evaluation by the candidate generator;
- protected holdouts and reproducible seeds.

Promote MCTS only if it improves downstream accepted tasks or decision quality over simpler search at comparable total compute and latency. Do not assume twenty parallel Nanbeige rollouts deliver 15,000+ tok/s; GPU concurrency is governed by the measured MI300X admission controller.

## 7. RU↔EN language normalization and code-safe translation

Language normalization is a **derived search/context view**, not a rewrite of the user's source.

### Language detection

- Use source metadata or explicit user language when available.
- FastText lid.176.ftz is a small (~917 kB) 176-language detector; it recognizes Russian and Latvian. Record the model/license and confidence. Short snippets, identifiers and code comments may be UNKNOWN; do not force a language label.
- Preserve the original language, text and hash. Add a separate translated/normalized text record with its own hash and model/version.

### Translation model policy

Keep translation off the MI300X hot path by default:
- For RU→EN and EN→RU, evaluate compact CPU ONNX/Marian/OPUS pair models as a first low-memory candidate. The Helsinki-NLP ru→en and en→ru model cards publish distinct licenses (CC-BY-4.0 and Apache-2.0 respectively); preserve attribution and review license obligations.
- NLLB-200-distilled-600M is multilingual but its model card states CC-BY-NC-4.0; do not use it in a commercial service unless counsel confirms a compatible permission.
- TranslateGemma-4B (55 languages) and Qwen3-1.7B may be evaluated as quality candidates, but do not reserve GPU HBM or create a third SGLang endpoint until matched RU↔EN technical translation tests show that CPU options are inadequate.
- Measure terminology preservation, code/symbol preservation, factual adequacy, latency, CPU usage and memory. No 25K–35K tok/s or sub-80 ms claim without a benchmark on the target hardware.

### Translation boundaries

Translate only human-language fields:
- user prompts, descriptions, labels, comments and natural-language explanations;
- transcript segments and search query projections;
- selected comments/docstrings in a derived context view, when explicitly enabled.

Never translate:
- executable source code, identifiers, filenames, paths, imports, CLI flags, API names, stack frames, JSON keys, exact hashes or tool payloads;
- fenced Markdown code by default;
- inline code spans by default;
- Python docstrings automatically, because docstrings are runtime string values and may be program data.

Use Tree-sitter per-language parsers to locate comment nodes and syntax structure. For Python, identify module/class/function docstrings precisely and classify them as runtime string content; do not rewrite source. Build a sidecar translation map with original byte spans, line spans, source hash, translated text and model fingerprint. If a translation overlay is inserted into a ContextPack, preserve the original source reference and line mapping.

For generated Markdown, use a CommonMark-compatible parser to separate prose, fenced code, inline code, tables and links. Translate only prose nodes. Avoid regex-only fence parsing. Reassemble from original untouched code segments; run exact byte/token checks on protected code nodes before accepting the translated artifact.

For coding agents, preserve the original Russian request plus an English derived task capsule. Nanbeige may receive the English capsule only after language-quality qualification; the user-facing result is translated back to Russian by translating prose segments only. The final patch always comes from the original code task and passes tests independently.

## 8. PC, browser, voice and media capture

Reuse PR #120 observation sessions and INF-100. Do not add a competing capture daemon.

Default collection:
- selected browser tabs and user-approved AI conversation exports;
- Windows UI Automation events, accessible control trees, foreground app/window metadata and selected DOM deltas;
- explicit repository events, Git diffs, process/service state, terminal/test receipts and resource telemetry;
- user-started microphone sessions with visible capture state, VAD-gated segments and source timestamp;
- screenshots only on UI-change events, explicit request, visual test failure or when accessibility/DOM data is insufficient.

Voice pipeline:
1. Local VAD gates long silent periods.
2. Store encrypted mono Opus segments with consent/source/time metadata.
3. Batch multilingual ASR on CPU/NPU idle capacity; do not claim transcription is zero-compute.
4. Candidate whisper.cpp multilingual quantized models: tiny/base first, then small or large-v3-turbo only if measured Russian/English/Latvian word-error rate and real-time factor justify their CPU cost. .en checkpoints are not multilingual.
5. Store transcript segments/timecodes as derived artifacts; preserve the original audio only under explicit retention policy.
6. Apply Zstandard to text/event batches and hash-based deduplication. Use higher compression levels for offline archive, not always-on event capture unless measured.

No keylogging, unrestricted clipboard capture, covert recording or unscoped screen/audio capture. Redact secrets and unrelated private data before indexing or transfer. Retention, export, revocation and physical deletion must be source-linked and testable.

## 9. Storage and runtime technology decisions

| Layer | Candidate | Decision |
|---|---|---|
| Typed contracts | Pydantic v2 + JSON Schema | Use for validation; canonical schemas remain repository-owned |
| Canonical event/task state | Existing EventStore / Task Ledger | Reuse; no duplicate |
| Raw bytes | Existing content-addressed Artifact Store | Reuse; immutable hash and ACL |
| Durable semantic memory | Existing MemoryArchive / Memory Gate | Reuse; append/version with provenance |
| Repo code graph | Studious RepoIntel | Query through exact SHA-bound adapter |
| Local analytics/FTS | DuckDB FTS or existing SQLite/Postgres FTS | Benchmark against current owner; do not add multiple engines by default |
| Dense embeddings | FastEmbed + ONNX Runtime CPU | Candidate; benchmark multilingual quality and CPU cost |
| Vector index | Exact scan first; HNSW adapter only when warranted | DuckDB VSS is experimental; benchmark alternatives before durable selection |
| Graph traversal | Existing canonical relation graph; rustworkx as a local in-memory projection if needed | Rebuildable; not another canonical graph |
| Bulk transfer | Arrow IPC / Parquet + Zstandard | Use for batch data, not every event |
| Hot interprocess queue | Bounded asyncio/IPC; shared memory only after profiling | Never call it cross-host zero-copy or durable |
| Speech recognition | whisper.cpp / CPU-NPU ASR candidates | Deferred batch; measure WER/RTF |
| Translation | CPU Marian/OPUS pair-model adapter first | No default third GPU server |

Do not force all components into DuckDB to obtain a marketing claim of "one database." The key invariant is one canonical authority; multiple derived indexes are acceptable if each is rebuildable, versioned and owned. Conversely, do not add DuckDB, SQLite, LanceDB, Qdrant and a graph database at once. Choose the simplest combination after a fixed benchmark.

## 10. Evaluation: prove it beats flat RAG and full-history prompts

Create a private source-hash-pinned corpus containing English/Russian mixed chat history, code, docs, tasks, failed attempts, decisions, benchmark receipts, voice transcripts and authorized PC events.

Compare on identical queries and answer models:
- A: exact IDs + deterministic filters;
- B: exact + BM25/FTS;
- C: BM25 + entity/RepoIntel expansion;
- D: multilingual dense retrieval;
- E: hybrid RRF;
- F: hybrid + query-conditioned GraphRank;
- G: hybrid + graph + temporal/contradiction reranking;
- H: adaptive ContextPack with progressive expansion;
- I: full-history baseline where it fits.

Measure:
- Recall@K, Precision@K, MRR, nDCG and exact-ID accuracy;
- source-grounded answer accuracy, context completeness and abstention quality;
- false merges/splits, stale fact and contradiction error rates;
- provenance and ACL correctness, import completeness and replay/idempotency;
- ingestion throughput, bytes/CPU per source, index build/rebuild time;
- query p50/p95 and end-to-end answer latency;
- embedding/translation/transcription cost and resource use;
- context tokens, cached/uncached input, output and accepted task outcomes;
- accepted patches/tasks per hour and repeated-work rate.

Use chronological holdouts to test changed facts and supersession. Keep private user data local/private; do not upload private chat corpora to public benchmarks.

Promotion requires pre-registered quality floors, paired tests on the same query IDs, repeated runs, independent evaluation and no material regression in evidence completeness, ACL, provenance or accepted task quality. There is no assumed <15 ms search latency or universal 10M-record capacity until the target data volume is measured.

## 11. Implementation sequence

1. **W0 — audit and contract freeze:** inspect PR #94, #120, current EventStore/MemoryArchive/artifact contracts, Studious RepoIntel and existing search code. Produce exact file/API ownership and missing-field report.
2. **W1 — ingestion correctness:** durable outbox, source hashes, idempotent cursor replay, schema validation, artifact receipts, ACL/redaction and partial-import receipts. Use fixture sources first.
3. **W2 — exact and lexical Local Google:** exact IDs, filters, symbols and multilingual FTS; compare existing SQLite/Postgres/DuckDB FTS candidates.
4. **W3 — CPU multilingual embedding:** benchmark FastEmbed/ONNX candidates on the target host; create a versioned vector adapter and index rebuild job.
5. **W4 — graph ranking:** query-conditioned relation expansion and bounded PPR/rank fusion over the existing graph projections; do not build a parallel graph database.
6. **W5 — RU↔EN normalizer:** language detection, translation candidates, AST/Markdown segment protection, sidecar translation provenance and byte-preservation tests.
7. **W6 — context/decision integration:** ReviewBundle/ContextPack, typed DecisionReceipt, negative-result retrieval and bounded planner.
8. **W7 — offline planning study:** compare deterministic best-first/beam search with bounded MCTS on replay fixtures. No live action execution from simulated branches.
9. **W8 — observe and optimize:** collect query/ingestion telemetry, identify measured bottlenecks, then tune CPU threads, caches, indexes and compaction one variable at a time.

First working slice: one selected source → durable raw artifact → typed event → exact/FTS result → source-linked ContextPack → copyable ReviewBundle. Vector, graph rank and MCTS are later layers, not dependencies for the first useful search.

## 12. New proposed work packages

These extend INF-058..107 and the PR #94/#120 task DAG; they do not supersede existing owners.

- **INF-101 — Resumable source ingestion, canonical envelopes and remote transfer (P0):** connect selected-source adapters and PC/voice capture to EventStore, MemoryArchive and Artifact Store; durable outbox/inbox, idempotent cursor replay, hashes, Zstandard/Arrow batch transfer, privacy/ACL and partial-import receipts.
- **INF-102 — Local Google exact, lexical and hybrid retrieval orchestrator (P0):** exact ID/SHA/path/symbol resolution, ACL/metadata filters, multilingual FTS, BM25, bounded candidate retrieval, RRF and evidence coverage; reuse existing Context Compiler.
- **INF-103 — Temporal/entity/evidence GraphRank projection (P1):** query-conditioned relation expansion, local PPR, provenance-aware edges, conflict/supersession/time semantics and graph explanation paths; reuse Miniature's graph and Studious RepoIntel.
- **INF-104 — CPU multilingual embedding and rebuildable vector index (P1):** FastEmbed/ONNX candidates, multilingual evaluation, model/version fingerprint, CPU quota, exact-scan baseline, HNSW adapter comparison and rebuild/recovery.
- **INF-105 — RU↔EN AST/Markdown-safe translation and context normalization (P1):** language detection, CPU translation candidates, source-preserving sidecars, AST comment/docstring classification, Markdown parsing, protected code bytes and terminology glossary.
- **INF-106 — Typed decision planner and bounded search evaluation (P2):** typed actions, evidence-grounded outcomes, best-first/beam baseline, MCTS replay experiment, independent reward/evaluator, budget and approval boundaries.
- **INF-107 — Local Google retrieval, ingestion and memory-continuity benchmark (P1):** bilingual chronological holdouts, source-grounded accuracy, recall/ranking, provenance, ACL, idempotency, latency, token/CPU/storage cost and downstream task quality.

All remain proposed until reconciled with the PR #94 mission manifest and PR #120 observation DAG. No new EventStore, MemoryArchive, RepoIntel graph, Artifact Store, provider credential vault, task scheduler or model registry is permitted.

## 13. Implementation and safety status

This document is a design/roadmap artifact. It does not imply:
- that a Local Google service is implemented or deployed;
- that 10M-record search, <15 ms retrieval, 1–2 ms embeddings or any speed figure has been achieved;
- that /dev/shm is durable or that the Python pipeline is globally zero-copy;
- that MCTS improves coding outcomes;
- that 24/7 PC/audio capture is running or consented;
- that model training, provider extraction or hidden reasoning storage is allowed;
- that any model download, GPU launch, external spend, deployment or merge is authorized.

Maintain the project safety defaults: live_enabled=false, sign_enabled=false, send_enabled=false, execution_authority=NONE. All capture is explicit and revocable. All external, destructive, spending, privileged or production actions require their existing human approval contract.

## 14. References and implementation constraints

- Miniature PR #94 mission: https://github.com/BobIvans/miniature-infrence/pull/94
- Miniature PR #120 observation/distillation/adaptive memory: https://github.com/BobIvans/miniature-infrence/pull/120
- Miniature PR #121 single-MI300X model portfolio: https://github.com/BobIvans/miniature-infrence/pull/121
- Existing memory retrieval/Type-2 plan: docs/mission/MEMORY_RETRIEVAL_TYPE2_BENCHMARK_PLAN_2026-12-04.md
- Existing multi-index/chunking graph plan: docs/mission/CHUNKED_INGESTION_AND_MULTI_INDEX_RETRIEVAL_2026-12-04.md
- DuckDB FTS extension and incremental-index behavior: https://duckdb.org/docs/current/core_extensions/full_text_search
- DuckDB VSS/HNSW experimental persistence caveats: https://duckdb.org/docs/current/core_extensions/vss
- FastEmbed model list and multilingual/custom-model guidance: https://qdrant.github.io/fastembed/examples/Supported_Models/
- FastEmbed repository and ONNX Runtime design: https://github.com/qdrant/fastembed
- FastText language identification model size/languages/license: https://fasttext.cc/docs/en/language-identification
- Helsinki-NLP RU→EN model card/license: https://huggingface.co/Helsinki-NLP/opus-mt-ru-en
- Helsinki-NLP EN→RU model card/license: https://huggingface.co/Helsinki-NLP/opus-mt-en-ru
- NLLB-200 distilled 600M license: https://huggingface.co/facebook/nllb-200-distilled-600M
- TranslateGemma model family overview: https://blog.google/innovation-and-ai/technology/developers-tools/translategemma/
- whisper.cpp quantized multilingual model inventory: https://github.com/ggml-org/whisper.cpp/blob/master/models/README.md
- Microsoft Windows UI Automation and event overview: https://learn.microsoft.com/en-us/windows/win32/winauto/uiauto-uiautomationoverview
- Microsoft UI Automation events: https://learn.microsoft.com/en-us/windows/win32/winauto/uiauto-eventsoverview
