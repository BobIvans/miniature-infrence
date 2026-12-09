# Laya Context Flightdeck — Topic Map, Telegram Memory and Token-Efficient Inference

**Date:** 2026-12-09  
**Parent mission:** Miniature PR #94, branch \`feat/one-pr-command-center-agent-swarm-2026-12-04\`  
**Status:** Product/engineering execution specification. This document does not claim that the UI, connector, automatic Telegram import or context-budget compiler is deployed.  
**Product naming:** “Laya Context Flightdeck” is a working UX label for the historical Laya/OCC-style source-selection surface; it does not create a second Library, memory graph or task ledger.

## 1. Product outcome

Give the founder one Russian-first workspace in which authorised information from connected applications, selected Telegram sources, files, browser captures and project conversations becomes a navigable source-backed topic map. A user can inspect any node, select only relevant evidence, see the estimated inference cost, and run a governed action.

The core loop is:

**Connect → Observe → Map → Inspect → Select → Compile Context → Run → Verify → Save.**

The system must not send an entire chat archive, app history or Library to a model for each question. It should use deterministic retrieval and compact references first, invoke inexpensive extraction only when needed, and spend stronger-model inference only on the selected problem.

## 2. First user experience

### 2.1 Main screen

Build the first screen as four linked areas, not a giant chat transcript:

1. **Source rail** — connected apps, imports, workspaces and source coverage. Each source shows connection state, granted scopes, last sync, last indexed cursor, missing ranges and revoke control.
2. **Topic / Aim map** — clickable graph with filters for Topic, Aim, Question, Decision, Source, Function, Task, Run, Artifact and Evaluation. Start with a list/tree fallback; graph canvas is progressive enhancement.
3. **Inspector** — exact source snippet, original-language content, date, author/source, attachments, transcript timecodes, confidence, rights/consent state and “open original” link.
4. **Context tray** — selected nodes/chunks, estimated input tokens by model route, output reserve, cost estimate, stale/missing evidence warnings, “remove”, “pin” and “compile” actions.

The primary user controls are:
- **Observe** — read and map authorised sources; no external side effects.
- **Inspect** — open exact source and its provenance.
- **Add to context** — select a source/topic/decision for a single task.
- **Create Aim** — turn a selected topic into a goal with outcome and acceptance criteria.
- **Run** — dispatch an approved function/task using the compiled ContextBundle.
- **Pause / Revoke** — stop future source reads and invalidate pending grants.

All user-facing labels and explanations should be available in Russian first. Keep source text in its original language; English normalization and cross-lingual search are derived projections, not replacements.

### 2.2 Topic map is a view, not another database

Reuse the existing identity/provenance graph and Aim chain:

AIM → TOPIC → IDEA → FUNCTION → TASK → RUN → EVENT → ARTIFACT → TEST → EVALUATION → DECISION.

Map nodes point to canonical source IDs, content hashes, chunk IDs, exact repo SHA/symbols and receipts. Do not copy source payloads into a second mind-map store. The map is a rebuildable projection over the existing Library, EventStore, context relay and task graph.

Each node must disclose its state, for example:
- source: IMPORTED / PARTIAL / MISSING / REVOKED;
- Aim: OPEN / PLANNED / IN_PROGRESS / BLOCKED / DELIVERED_VERIFIED / SUPERSEDED / NEEDS_REVIEW;
- task/run: PROPOSED / QUEUED / RUNNING only with valid evidence / SUCCEEDED / FAILED / CANCELLED;
- decision: DRAFT / APPROVED / REJECTED / SUPERSEDED.

A chat statement that something was completed cannot set DELIVERED_VERIFIED without the relevant artifact, test, evaluation or other outcome receipt.

## 3. Token-efficient Context Compiler

### 3.1 Retrieval ladder

Implement the compiler on top of existing W2-03 progressive C0–C3 retrieval, W2-24 compact provenance, W2-17 Assistant Context Relay and W4-01 model routing.

| Level | Name | Include | Default purpose |
|---|---|---|---|
| C0 | Topic scan | IDs, titles, dates, tags, graph links, source coverage, hashes | Find what exists without model inference |
| C1 | Aim capsule | Current Aim, constraints, accepted decisions, open questions, recent deltas, source pointers | Routine planning and continuation |
| C2 | Evidence pack | Selected source chunks, exact code/files, test receipts, transcript timecodes, conflicting evidence | Implement or answer with citations |
| C3 | Deep review | Additional full relevant sections, alternative evidence, adversarial checks, original media windows when explicitly required | High-impact or uncertain work |

The compiler must retrieve the smallest layer that can satisfy the task. Escalate from C0 to C3 only when the evidence/quality gate requires it.

### 3.2 Cheap-first processing pipeline

Run these stages in order:

1. **Ingest and identity:** preserve authorised original bytes or source reference; compute SHA-256; record tenant, source, source item ID, original language, timestamp, author/source role, attachment manifest, import cursor and consent grant.
2. **Deterministic parsing:** MIME/file type, timestamps, exact IDs, URLs, code symbols, repeated text, language detection, transcript segmentation and metadata extraction.
3. **Local/CPU indexing:** exact lookup, FTS/BM25, temporal filters, entity keys and graph edges. Do not call an LLM for operations a deterministic parser or database query can perform.
4. **Batch lightweight extraction:** use a qualified low-cost model or local model only for ambiguous topic labels, short fact candidates, summaries and link proposals. Cache by content hash + parser/model/prompt version.
5. **On-demand semantic retrieval:** query optional vector projections only after exact/lexical/graph retrieval; rerank a small candidate set rather than embedding and sending everything.
6. **Context compilation:** deduplicate, rank, budget, attach citations/provenance and create an immutable ContextBundle.
7. **Reasoning / execution:** route to the lowest-cost qualified model that meets the task profile; use deterministic tools for tests/builds.
8. **Outcome capture:** store actual provider usage receipt, accepted artifact, evaluation and decision references. Reuse summaries/indexes; do not rewrite the entire archive after each turn.

### 3.3 Budget calculation

For each request, compute:

- provider/model context ceiling;
- system and tool-schema reservation;
- output-token reservation;
- safety margin;
- task-specific input budget;
- estimated token count using the correct provider/model tokenizer or official count endpoint;
- actual usage from the provider receipt after completion.

The allowed input budget is:

\`input_budget = min(model_limit - system_reserve - output_reserve - safety_margin,\ task_policy_cap)\`

Rank candidate evidence using task relevance, source authority, freshness, confidence, direct linkage to the current Aim, novelty and token cost. Preserve minimum evidence diversity when conflicting sources matter. Prefer a short canonical fact + exact source pointer over repeated copies of the same fact. Do not silently drop contradictory or safety-critical evidence to save tokens.

Use provider-reported usage as truth. Estimates are planning data only. Do not apply an OpenAI tokenizer to a different model/provider unless explicitly qualified. Track input, output, cached input, tool tokens when exposed, latency, cost, route, retries and accepted outcome separately.

### 3.4 Cache and reuse rules

- Content-address each source/chunk and derived summary.
- Rebuild a summary only when its input hash, extraction recipe or model version changes.
- Keep stable system/tool prefixes to benefit from provider prompt caching where supported.
- Cache per tenant and purpose. Never use a cross-tenant plaintext context cache for private content.
- Reuse the same Aim capsule and prior accepted decisions until a source delta invalidates them.
- Use incremental cursors and overlap reconciliation for imports; never re-index the whole source on every poll.
- Keep raw source, transcript, summary, embedding and ContextBundle as separate artifacts with explicit lineage.
- Do not market a token-saving percentage until a same-task, same-model, quality-matched benchmark proves it.

### 3.5 ContextBundle contract

Each compiled bundle must include:
- bundle ID, version, SHA-256 and compile timestamp;
- tenant/workspace/thread/Aim IDs;
- provider/model/route and tokenizer/counting method;
- selected source IDs, source hashes and selected chunk IDs;
- language and translation policy;
- exact retrieval methods and ranking/selection reasons;
- estimated input tokens, output reserve, configured limit and actual usage receipt when available;
- excluded source/chunk IDs with reasons (duplicate, irrelevant, stale, inaccessible, revoked, over-budget);
- permission/purpose grant IDs and ACL decision;
- redaction counts and untrusted-source boundaries;
- source coverage and missing-range indicators;
- prior bundle/cursor/delta references.

A ContextBundle is a bounded working set, not a substitute for the original source archive. Hidden chain-of-thought, internal prompts unrelated to user-visible messages and tool scratchpads are excluded.

## 4. App and account source discovery

Build source discovery through the existing typed integration registry (W3-03) and consent registry (W1-15). The user chooses each application and exact scopes. Use official OAuth/API/export, approved MCP, or a separately qualified user-mediated connector.

For every app connector, show:
- app and account identity;
- read scopes versus write scopes;
- specific collections/workspaces/channels selected;
- source coverage and last successful cursor;
- data region and named processor where relevant;
- retention and raw-media policy;
- connector status, last error, re-authentication and revoke action.

“Collect app settings” means import settings or metadata expressly exposed by that app's official API/export and authorised scope. It does not mean scraping cookies, session storage, private browser APIs, passwords, hidden DOM state or every installed application. Unsupported apps stay MANUAL / NOT_CONNECTED.

Suggested user-facing categories: Work, Projects, Telegram, Documents, Browser Bookmarks, Audio, Video, Code, Calendar, Notes and Creative Library. Every category opens its exact sources; no ambient whole-device indexing by default.

## 5. Telegram memory and voice intake

Telegram is a source adapter, not the canonical Library or an unlimited-storage promise.

### 5.1 Supported intake order

1. Official Telegram account export selected by the user.
2. A separately reviewed and approved TDLib/MTProto user-client path for the exact permitted personal archive use.
3. Telegram Bot API only for content the bot is actually permitted to receive (for example messages sent to the bot or selected groups/channels where it is present); do not imply a bot can read an account's arbitrary private history.
4. Compact Telegram continuity mirror (W3-09) remains a convenience receipt/pointer transport, not the transcript archive.

Do not bypass authentication, rate limits, CAPTCHA/human challenges, privacy settings or Telegram terms. Telegram Content Licensing/API terms must be reviewed for the exact personal-archive purpose. Do not use the imported archive as a cross-user AI/ML training, benchmarking or public corpus by default.

### 5.2 Resumable archive contract

Use the existing W5-05/W5-06 Telegram and W5-02 ingestion owners. Persist stable account grant, peer/channel identity, message ID, message date, media type, duration/size, content hash, transcript artifact ID, parser/ASR version, retry/error state, overlap cursor and missing/deleted/edited status. Scroll pixels are never the import cursor.

For voice messages:
- default to user-selected channel/chat and visible import session;
- process one message or a bounded batch at a time;
- transcribe Russian and supported language variants with timecodes and confidence;
- store the transcript and source reference in the private Library;
- raw audio is transient/discarded after successful transcription unless separately opted in for retention;
- preserve original language; English translation is a separate derived record;
- pause safely on revoked grant, expired auth, unclear source, rate limit or permission uncertainty.

The UI must report total items discovered, imported, transcribed, skipped, failed, inaccessible and remaining. “Complete” is allowed only after source coverage reconciliation, not merely when the visible scroll list ends.

## 6. “Click, inspect, then run” capability controls

The topic map and inspector can show functions from the existing 83-entry catalogue only after each action is reconciled with a real handler, permission, test and receipt. A catalogue description is not proof of an executable function.

Every action must declare:
- stable function ID and version;
- read/write effect class;
- required connector and scopes;
- input/output schema;
- preconditions, budget and timeout;
- idempotency key and retry policy;
- rollback/cancel support where possible;
- human approval requirement;
- exact receipt expected after execution.

Classify actions as:
- READ_ONLY: search, inspect, summarize, map;
- LOCAL_REVERSIBLE: create draft, local edit, bookmark, export to private Library;
- EXTERNAL_SIDE_EFFECT: send message, publish content, create campaign, purchase, deploy, delete, move funds or sign transaction.

External side effects require an exact preview and explicit approval at execution time. Selecting a node, viewing a video or granting read access does not confer write authority. Preserve the existing global defaults: send=false, live financial execution=false, signing=false, deployment=false and auto-merge=false.

## 7. Implementation order and existing owners

Do not create a parallel memory store, graph, task system or funding database.

| Order | Existing mission task(s) | Delivered slice |
|---|---|---|
| P0 | W1-03, W1-15, W2-03, W2-24 | Source-linked ContextBundle, ACL-aware retrieval and token-budget receipt for one real Aim |
| P0 | W4-01, W4-06, W1-17 | Provider route, usage/cost receipt and no-spend safe routing |
| P1 | W2-17, W2-22, W2-26 | Cross-session handoff, new-source revision and multilingual dedup/reconciliation |
| P1 | W3-03, W3-11, W5-02 | One official connector, selected-source import and source coverage dashboard |
| P1 | W7-02, W7-21 | Russian-first Topic Map, source inspector, Revisit Queue and manual Context Tray |
| P2 | W3-09, W5-05, W5-06, W7-04 | Telegram compact receipts plus separately qualified personal archive/transcription |
| P2 | W5-01, W5-03, W7-03 | User-started screen/audio capture, timeline and searchable derived artifacts |

### First vertical-slice acceptance

Start with one project source and one explicitly selected Telegram export or sample file; do not wait for all integrations.

The vertical slice passes only if:
1. the source appears with exact identity and coverage;
2. the topic map produces navigable topics and open questions linked to exact sources;
3. a user selects a Topic/Aim and sees the evidence included/excluded;
4. the compiler creates an immutable ContextBundle within a configured model budget;
5. the provider reports actual token usage and the UI stores the route receipt;
6. the user runs one approved task and receives a durable artifact/evaluation;
7. a second session resumes from the same Aim and only the later source delta;
8. revoke/pause prevents further reads and the inspector shows stale or revoked status.

### Token-efficiency benchmark

Compare the existing manual/full-context baseline against the compiler on the same task set, same model/provider/version and same acceptance tests. Report:
- input tokens per accepted task;
- cached input tokens and cache-hit rate;
- total provider cost per accepted task;
- wall-clock and p95 latency;
- exact source/citation coverage;
- answer/task acceptance and regression rate;
- omitted-source errors and retrieval misses.

Provisional target for the first benchmark, not a current claim: at least 30% median input-token reduction with no more than a 2 percentage-point drop in the pre-registered task acceptance/citation score. If the quality gate fails, spend more tokens or improve retrieval; do not optimise tokens by omitting required evidence.

## 8. Required tests

- duplicate import and changed-source invalidation;
- token counter per provider/model and provider-usage reconciliation;
- hard budget cap and output reserve;
- source provenance and citation resolution;
- exact/FTS/graph/vector retrieval ACL isolation;
- summary cache invalidation when source or model version changes;
- stale, missing, edited, deleted and revoked source handling;
- Telegram import resume by stable message ID, not viewport position;
- ASR timecode/language/confidence persistence;
- cross-tenant cache isolation and deletion propagation;
- prompt injection in imported messages cannot alter tool permissions;
- READ_ONLY versus LOCAL_REVERSIBLE versus EXTERNAL_SIDE_EFFECT approval gates;
- session A→B handoff with source delta and no hidden context capture.

## 9. External constraints and evidence

- OpenAI consumer conversations and model context windows remain separate unless the user uses a supported export, official connector or explicit share; this product does not scrape private sessions.
- Telegram's bot interface, personal account archive and AI/ML data use are distinct permission questions. Review official Telegram API and Content Licensing terms for the actual route before enabling a connector.
- Do not promise infinite memory, unlimited free tokens, universal app access, always-on recording or free third-party plan pooling.
- Do not treat a model-generated summary as the original source or a source-coverage receipt.

Related canonical specifications: W2-03 / W2-17 / W2-22 / W2-24 / W2-26 / W3-03 / W5-02 / W5-05 / W5-06 / W7-21.