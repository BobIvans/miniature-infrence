# 2026-12-08 Conversation Capture: Product Requirements, PR Crosswalk and Next Work

**Mission:** CC-MASTER-2026-12-04  
**Primary owner:** Miniature Inference  
**Related repositories:** Scaling Chrome Extensions; Studious Pancake  
**Capture date:** 2026-12-08  
**Status:** additive requirements and repository audit; not a claim that the features are deployed or qualified

## 1. Source, scope and truthfulness

This document normalizes the product ideas stated in the 2026-12-08 ChatGPT conversation. The conversation contains Russian and English speech-transcription text. The original conversation remains the source; this document is a derived, searchable requirements record.

This is not a complete import of every prior ChatGPT, Grok, Gemini, DeepSeek, Telegram or Google document. Historical Library sources still require their own authorised exports/import receipts, source coverage and provenance checks. Do not mark an archive complete merely because this conversation has been summarized.

Requirement states used below:
- **Existing contract:** described by an open PR, architecture document or schema.
- **Partial implementation:** code exists in an open PR, but it is not merged, deployed or hardware-qualified.
- **Future gap:** no verified implementation was established in this audit.
- **Blocked / gated:** must not be enabled until the named permission, test, source or regulatory evidence exists.

An open PR is not a deployed feature. A passing schema or unit test is not a deployment receipt. No new cloud resources, paid APIs, continuous recording, device pairing, social publishing, trading or regulated-product sales were started by this record.

## 2. Consolidated product intent

Build one voice-first personal AI workbench and automation control plane. It should preserve the user's knowledge, turn spoken or imported intent into typed tasks, route each task to the least expensive qualified execution path, supervise authorised PC/browser operations, and support technology-content and creator workflows.

It is not a replacement for Windows, a chatbot with a longer prompt, or an unlimited free-token service. It is a system that connects user-owned sources, local devices, approved AI providers, local/remote AMD compute, agent workers and independent evaluators through one permissioned task and evidence model.

The user's expressed priorities, in order:
1. Reduce inference/API/token cost and preserve context without losing source evidence.
2. Build voice capture, transcription and voice-to-task automation on the Windows PC.
3. Consolidate authorised AI-chat, Telegram, browser and document knowledge into one navigable library and idea map.
4. Convert approved voice requests into bounded PC/browser actions, coding tasks, no-code app drafts and new automation functions.
5. Add content creation, music, podcast, video, recommendations and optional wearable input.
6. Continue Web3/flashloan research in its separate evidence-gated repository.
7. Explore regulated-product commerce only after product and country-level legal classification.

## 3. Requirements captured from this conversation

### 3.1 Unified knowledge library and idea map

The application should ingest user-authorised sources, preserve their originals and make them searchable together:

- AI conversations and exported transcripts from ChatGPT, Grok, Gemini and DeepSeek.
- Private Telegram channel/group content that the user is authorised to access, including text and voice messages.
- User-selected Chrome tabs, bookmarks, playlists, links and browser history within granted scope.
- YouTube links and user-selected playlists; later, supported X and other social sources.
- User-selected local files, audio, video, transcripts and project artifacts.
- Google Docs/Drive as a later source, not the first ingestion dependency.
- Voice notes and approved continuous-session transcripts.

Every original source/message occurrence must remain identifiable. Preserve source, author, timestamp, language, conversation/channel, access scope, object hash, parser/ASR version, extraction confidence, omissions, retention policy and parent/child artifact lineage. Repeated text may be linked to the same concept, but distinct message occurrences must not be discarded.

Original Russian/English/other-language content is immutable. Translation, English normalization, summaries, chunks, embeddings, tags and idea cards are derived records linked to their source spans; they never replace the original.

The navigable idea map should represent source-backed entities such as AIM, TOPIC, IDEA, FUNCTION, TASK, RUN, EVENT, ARTIFACT, TEST, EVALUATION and DECISION. Edges need provenance, timestamps, confidence, status and source links. The map is a view/projection over canonical memory and evidence, not a new competing graph database.

**Telegram has two distinct roles:**
- Import: an opt-in connector for channels and messages the user is authorised to read, using official/exported or otherwise permitted access. Voice messages can be queued for transcription with exact source links and timestamps. No access-control bypass, cookie theft or collection from channels the user cannot access.
- Mirror/publishing: optionally publish approved pointers, receipts, summaries or selected posts to the user's Telegram channel. Telegram is a secondary mirror, not canonical storage or the only backup.

### 3.2 Voice capture, transcription and voice commands

The user wants a low-cost path to voice capture that can operate for long sessions and, eventually, continuously.

Requirements:
- Start with a visible, consent-controlled Windows microphone capture service.
- Optional persistent capture must be explicitly enabled per source and purpose, visibly active, pausable, stoppable and revocable. It must not be covert recording.
- Use local voice activity detection (VAD), chunking, timestamps, bounded queues and resumable transcription. Keep capture and transcription out of the expensive reasoning-model loop.
- Prefer local CPU/AMD ASR for the initial route; benchmark accuracy, latency, energy and cost before selecting a cloud fallback.
- Preserve transcript segments as source-linked artifacts. Raw audio retention, upload and deletion must be explicit settings.
- Support RU/EN initially, with other languages added from measured language-specific quality.
- A spoken command is normalized into an editable, typed TaskSpec before execution. A transcript alone is not authorization for a shell command, payment, wallet action, trade, borrowing, deployment, posting or merge.
- Voice commands may create reminders and a next-morning plan, open user-selected browser tabs, resume saved work, launch an approved application, play a selected track or prepare a task. Actions with meaningful external side effects require confirmation.

The requested 24/7 capability is a future opt-in mode, not the default and not a reason to retain every raw recording forever. Provide recording indicators, local queue encryption, retention/deletion controls, pause windows, offline retry and a clear audit trail. Recording other people or shared environments requires the applicable consent and legal review.

### 3.3 Hands-free PC, browser and device control

The user wants to operate the PC and phone with voice and, later, gaze/eyebrow gestures, reducing mouse and keyboard interaction.

PC/browser requirements:
- Reuse the Miniature Local PC Agent contract and its device-scoped capability grants.
- Browser control should target a user-selected Chrome profile/session and selected tabs. Do not silently read cookies, passwords, tokens or private browser session stores.
- Windows desktop control should use an accessible-control interface such as UI Automation first. Mouse/keyboard injection is a separately granted fallback.
- Every command is bound to the exact app/window/profile, permitted operation, task, expiry and scope. Show the planned action and its evidence. STOP/revoke must cancel the process tree and prevent future dispatch.
- The morning workflow may reopen selected saved tabs and workspaces, but not indiscriminately capture or replay every site visited.

Gaze/eyebrow requirements:
- Start with the existing PC webcam/phone camera before buying a special cap or glasses.
- Treat gaze as an approximate pointer/selection signal and eyebrow raise/blink as configurable discrete gestures. Require calibration, confidence thresholds, debounce, false-activation tests and a clear enable/disable state.
- Process camera frames locally by default. Do not retain or upload raw video unless separately authorised.
- Do not market this as reading thoughts. Eye direction and facial gestures are observable input signals, not access to private thoughts. EEG/BCI remains a separate research track, not a promised feature.

The long-term cap/hat/glasses concept may combine microphone, camera and supported eye sensors, but hardware selection must follow measured gaps in the phone/webcam MVP. Do not assume a camera, eye-tracker or EEG sensor exists on a particular wearable without verifying the exact device and SDK.

### 3.4 Voice-to-app, no-code and automation creation

A user should be able to say what they want to build or automate. The system should:
1. Preserve the utterance and source context.
2. Draft a structured Goal/TaskSpec and ask for review when intent or permissions are ambiguous.
3. Decompose the goal into a bounded dependency DAG.
4. Generate code/configuration in an isolated worktree with exact base SHA and owned paths.
5. Run deterministic tests/builds and an independent evaluator.
6. Return a diff, evidence, budget usage and limitations.
7. Open a Draft PR for human review; no autonomous merge or deployment by default.

This should reuse the existing scheduler, task graph, leases, worktrees, evaluator, budget governor, event ledger and single integration writer. Do not create a second agent runtime or allow generated functions to grant themselves new permissions.

### 3.5 Technology content, podcast and music creation

The desired creator workspace includes:
- Technology-related video and short-form content generation from approved research, selected links and the user's idea library.
- Podcast recording, speech-to-text, editing, captioning and bilingual transcript/translation.
- Recording the user's own vocals and music ideas hands-free.
- Original instrumentals, arrangement drafts, stems and sound design based on a user-supplied creative brief.
- RU/EN lyric adaptation that preserves meaning, rhyme, meter, stress and singability rather than literal word-for-word translation.
- User-vocal pitch correction/Auto-Tune, monitoring and offline mix/export.
- Future collaborations with real artists, subject to each artist's explicit approval and licensing of voice, likeness, stems, composition and territory.

Separate live monitoring from cloud rendering. A concert/podcast monitor path needs measured round-trip latency and should prefer local DSP/audio hardware; round-tripping live vocal audio through a remote LLM/cloud model is not a safe latency assumption. Cloud/AMD inference can assist with offline stem separation, translation, arrangement, mastering suggestions and batch rendering.

Do not build an unauthorized artist-voice cloning or impersonation feature. Voice replication, source-song remixing, samples and distribution require documented rights/permissions and platform/provider compliance. The application should disclose AI-generated or transformed content where required.

### 3.6 Personal content discovery and publishing

The user wants a recommendation feed based on music, YouTube playlists, videos and links that they explicitly share. Build a user-controlled interest profile and source-backed recommendations; show why an item was suggested and allow correction, mute and deletion. Use official APIs, user-selected links or permitted exports and respect rate limits and access controls.

Publishing workflow:
- Draft content from source-linked materials.
- Show media/source rights, provenance and destination.
- Require a human preview and explicit approval for public posts.
- Support the website and an optional Telegram channel mirror.
- Keep publishing credentials and platform permissions isolated; never treat a transcript or model-generated draft as a publish authorization.

### 3.7 Regulated-product commerce

The conversation also raised Europe-wide dropshipping for medicines, supplements and experimental substances. Treat this as a separate future business vertical, not an enabled automation target.

Before any catalog import, listing, advertising, order acceptance or fulfilment automation, the product must be classified item-by-item and country-by-country. Medicines, prescription products, medical devices, food supplements and other substances have different regulatory routes. Require verified supplier/distributor authority, product safety and traceability, claims/label review, applicable licences/registrations, prescription and age restrictions, pharmacovigilance where relevant, consumer-protection/VAT checks and jurisdiction-specific legal approval.

Do not infer that a product is legally saleable from a supplier description or the user's category name. No automated medical advice, efficacy claims or sale of unapproved/restricted substances. This workstream stays blocked until a competent compliance review establishes exactly what may be listed and where.

### 3.8 Web3 and flashloan automation

Continue Web3 research in Studious Pancake, not in the general desktop automation authority. Reuse its market data, strategy graph, evidence receipts, replay and paper/shadow lifecycle. Preserve the repository's existing fail-closed rules: no private keys, account/ATA creation, signing, sending, borrowing, spending, deployment or live trading; fixtures are not live evidence and unknown values are not zero.

### 3.9 AI model and AMD compute aggregation

The system should route work across authorised frontier providers, open-weight models and AMD/local inference. The user named DeepSeek, GPT-class models, Gemini and Inkling 2 Mini as examples, with other SOTA/open-source models to be assessed later.

Use the least expensive qualified path:
- deterministic code, parsers, search and graph operations before any LLM call;
- small/local models for bounded classification, extraction and short summaries when evaluation supports them;
- stronger hosted models for genuinely difficult reasoning, coding or high-risk evaluation;
- local AMD inference for suitable workloads when the exact model/runtime/hardware profile is qualified;
- batch and cache stable work where the cache key and data permissions permit it.

A user's ChatGPT/Gemini subscription allowance is not a transferable shared token pool. Use user-authorised connectors, BYOK or approved service/API routes; do not pool accounts, share credentials or evade free-tier limits.

## 4. Canonical component ownership

| Concern | Canonical owner | Reuse rule |
|---|---|---|
| Product, Mission DAG, TaskSpec, scheduler, leases, budgets, evaluator, STOP, agent UI | Miniature Inference | One authority; no competing scheduler |
| Canonical memory, EventStore, provenance, source IDs, context relay and provider usage ledger | Miniature Memory Fabric / existing mission contracts | One source of truth; indexes/caches are rebuildable |
| Browser extension-specific capture and local Library adapters | Scaling Chrome Extensions | Adapter/importer role; do not create a second canonical SaaS memory store |
| Market/Web3 datasets, flashloan strategy and Studious RepoIntel producer | Studious Pancake | Read-only context/data exports to Miniature; retain safety gates |
| MI300X serving, accelerator admission, runtime profiles and benchmark receipts | Miniature Inference Factory | Separate inference capacity from logical agent count |
| Local PC control | Miniature Local PC Agent | Explicit device grants; no arbitrary remote localhost access |
| Telegram | Import connector plus optional secondary mirror | User-authorised access; mirror is not canonical storage |

## 5. Current open-PR crosswalk observed 2026-12-08

The following counts came from GitHub open-PR searches: Miniature 40, Studious Pancake 61, Scaling Chrome Extensions 19. These are repository-wide open PR counts, not counts of unique workstreams. Stacked branches and overlapping draft specifications are present. Re-fetch exact heads, base SHAs, checks and review state before dispatching agents or deciding to merge.

### Miniature Inference — existing work to reuse

- [#94 — single-PR AI Command Center and swarm mission](https://github.com/BobIvans/miniature-infrence/pull/94): parent mission and source-of-truth architecture. Its latest recorded exact-head CI receipt in the PR body is a contract/test pass, not a deployment receipt.
- [#89 — bounded autonomous coding loop and task budgets](https://github.com/BobIvans/miniature-infrence/pull/89): Goal/Task DAG, BudgetGovernor, leases, evaluator and finite agent loop. It is a child of #87 and must not be merged independently.
- [#88 — MI300X runtime portfolio, coding swarm and voice operator](https://github.com/BobIvans/miniature-infrence/pull/88): evidence-gated inference profile router and single-card qualification portfolio. The 30M/hour objective is unqualified, not achieved.
- [#87 — unified control center](https://github.com/BobIvans/miniature-infrence/pull/87): Chrome-first operator surface, voice booth and creator preview; not a finished production DAW or always-on recorder.
- [#82 — local Knowledge Studio](https://github.com/BobIvans/miniature-infrence/pull/82): imports user-exported ChatGPT/DeepSeek/Grok/Gemini conversations, selected media and documents into a source-aware local library. Reuse it for AI-chat ingestion.
- [#72 — Windows PC capture and local transcription](https://github.com/BobIvans/miniature-infrence/pull/72): bounded one-shot microphone/system capture and loopback faster-whisper service; the PR states hardware and tests were not yet qualified.
- [#70 — consent-first Chrome history and selected media import](https://github.com/BobIvans/miniature-infrence/pull/70): read-only, bounded Chrome history import and selected-file flow; it does not mean every active tab or every browser page is captured.
- [#66 — consent-first 24x7 capture specification](https://github.com/BobIvans/miniature-infrence/pull/66): architecture/specification, not a deployed recorder.
- [#67 — AI music and creator pipeline](https://github.com/BobIvans/miniature-infrence/pull/67): rights/provenance-aware original music and short-video design; documentation only.
- [#68 — glasses/watch voice-vision integration](https://github.com/BobIvans/miniature-infrence/pull/68) and [#20 — wearable input plan](https://github.com/BobIvans/miniature-infrence/pull/20): staged wearable design; no device qualification is claimed.
- [#73 — voice-to-task language and governed agents](https://github.com/BobIvans/miniature-infrence/pull/73), [#74 — voice, tab music, PC work and sign-off](https://github.com/BobIvans/miniature-infrence/pull/74), [#32 — Laya RU/EN voice-video workbench](https://github.com/BobIvans/miniature-infrence/pull/32): reuse the same TaskSpec, media and PC-control owners.
- [#16 — Studious SHA-bound RepoIntel capsule consumer](https://github.com/BobIvans/miniature-infrence/pull/16): verifies and renders capsules but states that producer/worker integration remains incomplete; pair with Studious #723.

### Scaling Chrome Extensions — existing capture/storage work

- [#10 — opt-in local Telegram import and offline transcription](https://github.com/BobIvans/scaling-chrome-extensions/pull/10): existing Telegram import direction; reconcile and integrate rather than build a parallel scraper.
- [#25 — deterministic Laya advisory router](https://github.com/BobIvans/scaling-chrome-extensions/pull/25), [#26 — consent-bound local RU/LV ASR benchmark](https://github.com/BobIvans/scaling-chrome-extensions/pull/26), [#27 — atomic provider budget before API calls](https://github.com/BobIvans/scaling-chrome-extensions/pull/27), [#28 — budget-gated OpenAI Responses adapter](https://github.com/BobIvans/scaling-chrome-extensions/pull/28), [#29 — Hugging Face provider adapter](https://github.com/BobIvans/scaling-chrome-extensions/pull/29): existing routing, ASR and budget work to inspect before proposing new code.

PR #27 already owns a local, durable atomic reservation pattern in the existing Content Lab SQLite store: BEGIN IMMEDIATE protects used + reserved <= hard cap; reservation is idempotent; settlement, proven-not-sent release and bounded retries are defined; uncertain outcomes remain reserved in NEEDS_RECONCILIATION. Its runtime is still zero-spend (money_budget=0), and positive caps occur only in tests. PRs #28/#29 are backend adapter drafts; their descriptions report fixture validation, zero real provider calls and no actual spend. Reuse these contracts and receipts, but integrate them with Miniature's shared task/worker/goal budget authority rather than keeping two independent budget ledgers.
- [#31 — fail-closed browser action contract](https://github.com/BobIvans/scaling-chrome-extensions/pull/31), [#32 — installed browser transport harness](https://github.com/BobIvans/scaling-chrome-extensions/pull/32): browser authority and qualification foundations.
- [#4 — durable IndexedDB library](https://github.com/BobIvans/scaling-chrome-extensions/pull/4), [#5 — content-addressed originals](https://github.com/BobIvans/scaling-chrome-extensions/pull/5), [#33 — portable archive lineage](https://github.com/BobIvans/scaling-chrome-extensions/pull/33): reuse local archive and source-provenance work.
- [#64 — fasting product, health-home and ambient operator goals](https://github.com/BobIvans/scaling-chrome-extensions/pull/64): preserve as a separate product direction; do not treat it as a medical-product sales compliance approval.

### Studious Pancake — existing retrieval/token work

- [#681 — 42-question golden retrieval corpus and native baseline](https://github.com/BobIvans/studious-pancake/pull/681).
- [#684 — zero-LLM deterministic repo graph and task-context API](https://github.com/BobIvans/studious-pancake/pull/684).
- [#685 — adaptive task-type retrieval, directory refs and continuation cursor](https://github.com/BobIvans/studious-pancake/pull/685).
- [#686 — unified read-only data plane](https://github.com/BobIvans/studious-pancake/pull/686).
- [#700 — polyglot graph and full-tree coverage](https://github.com/BobIvans/studious-pancake/pull/700).
- [#702 — tokenizer-accurate, loss-aware task context retrieval](https://github.com/BobIvans/studious-pancake/pull/702).
- [#703 — nine-tool read-only MCP/client handoff](https://github.com/BobIvans/studious-pancake/pull/703).
- [#723 — verified SHA-bound RepoIntel capsule exporter](https://github.com/BobIvans/studious-pancake/pull/723).

The #684 → #685 → #686 → #700 → #702 → #703 dependency chain is already the token-efficient deterministic retrieval foundation. PR #702 reports a real local tokenizer, a 42/42 golden-ref recall receipt at a 2,000-token budget and an explicit overflow/expansion contract. These PRs are still open in the observed search; their results are not merged-main guarantees. Do not create another repository graph, tokenizer packer, lexical retriever or MCP backend. Finish this stack through its existing review order, then connect it to Miniature #16/#723.

Other relevant Studious work includes #706 (runtime event capture), #709 (evidence-backed test selection), #713 (performance diagnostics), #719 (function/problem/tool index) and #728 (read-only Market Fabric export). Reconcile their exact owners before adding new intelligence instrumentation.

## 6. Resource efficiency: supporting metric, not the top-level priority

The December 4 Inference Factory efficiency contract already names progressive context retrieval, stable prompt prefixes, structured outputs, avoiding narration overhead, task-aware model selection, batching, original-preserving transformations and retry accounting. Miniature #89 also defines finite per-task model/tool/step limits. Studious #684–#702 adds LLM-free indexing and measured token-aware context packs. These are valuable capabilities, but their purpose is to improve verified outcomes and total lifecycle economics; token reduction is not the mission and should not displace the P0 execution/recovery work.

The evidence points to an integration gap, not an empty budget implementation. Miniature #89 defines hierarchical goal/worker/task budgets, but the #94 mission audit explicitly says usage is process-local and not a durable shared reservation across workers. Scaling #27 already implements a durable local provider-budget contract in the existing Content Lab SQLite store: atomic BEGIN IMMEDIATE reservation, idempotent operation keys, settle/release and NEEDS_RECONCILIATION for unknown outcomes. Its runtime still requires money_budget=0 and the contract does not by itself provide Miniature-wide multi-worker accounting. Scaling #28/#29 add strict backend adapters that report usage, but their PRs report zero real provider calls/spend and do not invent actual charges. The missing work is to connect/extend these existing owners into Miniature's one canonical cross-worker reservation and usage ledger, not to create another database or duplicate the SQLite provider-budget system. The next optimization work should be measurement-led, not a blind addition of semantic cache or another model router.

### Candidate after the P0 execution baseline — integrate durable provider budgets with shared agent usage

**Suggested title:** feat(usage): durable provider usage receipts and hierarchical reservations

**Owner:** Miniature Inference Factory / existing provider-usage and EventStore owners. Reconcile Scaling #27 and the existing Miniature provider/budget contracts before coding; do not create a second ledger.

**Problem:** Miniature's hierarchical task governors are not yet a durable shared reservation across workers. Scaling #27 proves a useful transactional provider-budget pattern in its own local store, but it is not the Miniature-wide multi-agent ledger. Provider adapters #28/#29 report usage from mock/fixture paths and do not prove actual billing or provider access. Extend and integrate these existing contracts through one canonical persistence owner so concurrent workers, retries and restarts cannot overspend or double-count.

**Implementation outline:**
1. Normalize provider/local-engine usage into one versioned UsageReceipt: mission/goal/task/worker/attempt IDs; provider and exact model/revision; request and idempotency IDs; input, output, cached-input and other provider-reported token classes; usage provenance (provider-reported, tokenizer-counted, estimated or unavailable); latency, retry/error state; pricing/rate-card version; currency; and optional GPU time/energy attribution.
2. Reserve parent and child budgets transactionally before dispatch. Child limits are intersections of goal, worker, task and user limits; a child cannot widen a parent envelope.
3. Append usage receipts idempotently and reconcile reserved versus actual consumption after success, timeout, cancellation and crash recovery.
4. Keep estimate, provider-reported cost and locally measured GPU cost distinct. Unknown usage/cost stays UNKNOWN/UNAVAILABLE, never silently zero.
5. Attribute cost and accepted work to task class, provider, model, route, worker and evaluator verdict. Do not count prompt/cache/prefill/rejected speculative tokens as committed output.
6. Emit telemetry out-of-band from the model prompt. Never require agents to narrate token usage or include private prompt contents in metrics.

**Acceptance criteria:**
- Concurrent workers cannot overspend a shared parent budget under race tests.
- Duplicate receipts and retried requests do not double-charge.
- Restart/replay restores reservations and usage state from the durable ledger.
- Missing provider usage remains unavailable and is surfaced as such.
- Per-task and per-provider dashboards reconcile to raw receipts and versioned rate cards.
- Tests cover success, partial stream, timeout, cancel, retry, crash recovery, idempotency and child-budget narrowing.
- Offline replay proves the same run produces deterministic accounting.

### Second new PR candidate — measured quality-adjusted provider routing

**Suggested title:** feat(router): route by task quality, latency and verified cost

Only begin after the usage ledger exists. Reuse Miniature #88's inference-profile selector and existing provider-route policy schema; do not confuse GPU engine selection with the separate decision to use deterministic CPU, local model, approved API or frontier model.

Use deterministic rules first for file lookup, parsing, hashing, graph traversal, schema validation and simple transformations. Route small extraction/classification/summarization to a qualified lower-cost profile. Escalate only when the task class, confidence, evaluator result or risk justifies it. Compare same-task outputs on a frozen golden set and report quality, latency, error/retry rate and cost per accepted result. Fallback must respect user grants and remaining budgets; a cheaper model is not acceptable if it materially reduces correctness.

### Third new PR candidate — exact cache, duplicate-request coalescing and optional semantic cache

**Suggested title:** feat(inference): add permission-aware request coalescing and measured cache

Start with exact deterministic caching and in-flight identical-request coalescing. Add semantic response caching only if the usage baseline proves a repetitive workload and the benchmark demonstrates safe hits.

Cache keys must include the provider/model/revision, prompt/template version, tool schema, relevant context/source hashes, policy/permission scope and freshness requirements. Never share results across tenants or permission boundaries. Volatile market quotes, private personal context, non-idempotent tools and side-effectful operations must bypass response reuse unless a separate freshness/safety contract proves otherwise. Measure net token/cost savings, hit rate, stale-hit rate, false-hit rate and quality impact; a high hit rate alone is not success.

### Additional efficiency opportunities — do not open duplicate PRs

- Preserve stable system/tool prefixes and use provider prompt-cache features only where currently supported and measured.
- Retrieve a small source-linked context pack first, then expand exact omitted references; preserve the Studious token-aware packer.
- Keep tool outputs compact and typed. Store raw events/artifacts outside prompts; pass only the minimal evidence needed for the next action.
- Prefer deterministic parsers, AST, SQL, exact search, FTS/BM25 and graph queries over LLM extraction where they meet the quality bar.
- Batch independent offline ASR/transcription and extraction jobs; do not batch interactive voice-control requests in a way that harms latency.
- Avoid blind retries, repeated identical tool actions and self-spawning agent loops; enforce the existing loop policy and shared budget.
- Benchmark cost per accepted task/artifact, not raw token throughput alone.

## 7. Future implementation PR candidates beyond token efficiency

These are candidates for the backlog, not instructions to dispatch all of them at once.

| Order | Candidate | Reuse / dependency | Why it is new work |
|---|---|---|---|
| P1 after token ledger | Telegram + AI-chat connector bridge into the canonical Memory Fabric | Miniature #82, Scaling #10, #4/#5; authorised Telegram access only | The import designs exist, but a verified end-to-end connector, receipts, replay and idea-map publication still need cross-repo qualification |
| P1 | Active-tab context adapter and user-reviewed browser workspace restore | Miniature #70/#87 and Direct Local PC Agent contract | Chrome visit-history import is not the same as a live, explicitly selected active-tab context |
| P1 | Continuous local voice capture runtime | Miniature #66 spec, #72 one-shot capture, #32 workbench, #26 local ASR benchmark | Persistent VAD/chunking/queue/resume/retention and real Windows device qualification are not delivered by one-shot capture |
| P2 | Voice-to-app/no-code project builder | Miniature #89 bounded loop and #94 mission schemas | Reuse current task graph and evaluator; add a guided template/spec/scaffold/test/review flow, not another agent scheduler |
| P2 | Rights-aware music and bilingual vocal production | Miniature #67/#87/#74 and local audio capture | Current work is mainly specification, preview and metadata; full audio DSP, prosody alignment, stems, live-latency and export QA remain separate |
| P2 | Personal content recommendation and explainable feed | #67 creator plan, #82 Knowledge Studio, approved YouTube/X sources | No qualified recommendation pipeline was established; build from user-shared sources and feedback, not broad scraping |
| P2 | Gaze/eyebrow discrete-input adapter | Miniature #20/#68 wearable contracts and Local PC Agent grants | Existing wearable plans do not prove calibrated, low-false-positive webcam gesture control |
| P3 / blocked | EU regulated-product catalog and dropshipping compliance gate | Scaling #64 and a separately approved product/legal workstream | Product classification, supplier and country-specific legality must precede any listing/order automation |

## 8. Recommended execution order — verified outcomes first

1. **Reconcile ownership and exact refs:** refresh branch heads, base SHAs, changed paths, CI and dependency order for Miniature #94/#89/#88/#87/#32/#82/#72, Scaling #10/#25–#29, and Studious #684→#703 plus #723. Do not start duplicate work from stale descriptions.
2. **Finish the existing P0 control-plane work:** atomic claims, path/interface reservations, generation fencing, atomic event/projection updates, checkpoint/restart, durable budget reservations, process-tree STOP and a real sandbox. Reuse the already assigned RES/STATE/BUDGET/STOP/PAR owners rather than opening a parallel architecture PR.
3. **Prove one real vertical slice:** one founder/operator, one repository, one Aim, one real worker and one independent evaluator. Deliver a hash-bound patch/artifact, reproducible test receipt, real usage/time record, STOP and restart/recovery proof.
4. **Qualify the cross-repo integration:** pin one Studious #723 producer SHA and one Miniature #16 consumer SHA; run producer and consumer contract fixtures together and record the compatibility pair.
5. **Qualify trust boundaries and external effects:** run adversarial prompt-injection/secret/ACL tests across retrieved inputs and tool paths; verify uncertain remote outcomes are reconciled before retry. Reuse existing security and Function/Skill contracts.
6. **Reduce operator overload:** prototype the read-only Operator Attention / Decision Inbox over existing events and NextActionCandidate. Measure interruptions, approval wait and operator minutes before enabling live approvals.
7. **Measure user value:** capture a manual baseline, then compare the same task class through Miniature. Measure correctness, elapsed time, operator effort, rework, recovery and user return—not only generated tokens.
8. **Optimise the economics:** reconcile durable usage receipts with Scaling #27 and Miniature's budget/EventStore owners; compare CPU/RepoIntel, local AMD, low-cost API and frontier routes on matched held-out tasks. Only then add quality-aware routing or request coalescing.
9. **Expand sources and modalities selectively:** integrate authorised chat/Telegram imports, visible voice capture, active-tab/PC actions, creator workflows and wearables only when the core loop and data-lifecycle gates pass.
10. **Scale and commercialise later:** two-worker concurrency after P0; more workers, multi-tenant SaaS, broad marketplace and large GPU federation only after isolation, reliability, support and unit economics are independently qualified.

## 9. Non-negotiable safety, privacy and evidence boundaries

- No hidden microphone, webcam, screen or browser capture. Persistent capture requires opt-in, visible state, pause/stop, retention and deletion.
- Do not capture passwords, cookies, tokens, private keys, arbitrary clipboard contents or raw RAM.
- Private Telegram content is imported only through a permitted account/export/bot path and only where the user has rights to access it.
- Every connector has source scope, purpose, ACL, retention, revocation and provenance.
- Voice, gesture, browser context or a model response is not authority for a financial, public, destructive or regulated action.
- No self-granted PC permissions, arbitrary shell execution, unsandboxed worker, unbounded retry or agent budget expansion.
- No public post, order, sale, wallet/flashloan transaction, merge or deployment without its separate explicit approval and verification gates.
- Do not read or claim to read thoughts. Do not clone a real artist's voice without explicit rights/consent.
- Preserve original media and texts; derived summaries are not substitutes for source evidence.
- Keep LIVE/sign/send/borrow/spend/deploy hard-denied in Studious until the repository's own independent gates and explicit owner approval are satisfied.
- Report measured, estimated, unavailable and unqualified values separately. Never invent token savings, GPU throughput, accuracy, legal eligibility or deployment status.

## 10. Decision

The previous recommendation to make token efficiency the first incremental PR was too narrow and is superseded by the strategic register dated 2026-12-09.

The highest-leverage direction is **verified end-to-end execution plus human-attention control**. First close the known Miniature P0 control-plane gaps and prove one real task through a real worker, independent evaluator, artifact receipt, STOP and restart. In parallel, qualify one exact Studious-to-Miniature context-capsule compatibility pair.

The first new product-control candidate is the Operator Attention / Decision Inbox. The next cross-repository candidate is producer/consumer contract qualification. External side-effect reconciliation, source revocation/deletion and prompt-injection isolation must be proven at runtime using the existing canonical owners.

Token accounting, routing, request coalescing and caching remain important supporting optimisations. They should be measured against accepted task quality and total lifecycle cost after a correctness/recovery baseline exists—not treated as the main product objective.

See [STRATEGIC_LEVERAGE_AND_BLIND_SPOT_REGISTER_2026-12-09.md](STRATEGIC_LEVERAGE_AND_BLIND_SPOT_REGISTER_2026-12-09.md) for the ranked strategic risks, new work-package candidates and acceptance criteria.

## 9. Product boundary, first vertical slice and disclosure policy — 2026-12-09

### 9.1 What Miniature is

**Product working name:** Universal AI Workspace / Miniature.

Miniature is the company's own browser-based workspace and automation/control plane. It is not a ChatGPT clone, a prompt catalogue, a reseller of free quotas or a claim that every external model is already connected.

The core product promise:

> **One workspace. Your AI apps. One continuous mission.**

The web tab should ultimately combine:
1. **Workspace / Aims:** user goals, projects, current missions and decisions.
2. **AI App Library:** catalog of external AI applications, model/provider adapters, tools and their verified capabilities, permissions, availability and cost/credit status.
3. **Knowledge Library / Universal Memory:** user-selected conversations, files, transcripts, code and project evidence with timestamps, provenance, source hashes and retrieval controls.
4. **Mission Control:** task DAG, agent/task state, assignments, events, checkpoints, review and evaluation.
5. **Automation Workspace:** GitHub, browser, IDE and later local-device operations behind explicit, revocable grants.
6. **Resource Control:** model selection, local/remote GPU, approved cloud/HPC allocations, credit expiry, cost reservations and hard stops.

These are product areas, not six separate products or six simultaneous MVP commitments. The canonical ledger, task graph, memory identity and resource governor must be shared; UI areas are views over shared contracts, not duplicate databases or schedulers.

### 9.2 AI applications are integrations, not company personnel or partners

ChatGPT, Gemini, Claude, Codex, Grok, DeepSeek and other AI systems are **external software/model/tool integrations or user-selected reasoning surfaces**.

They must never be represented as:
- co-founders, employees, contractors or human team members;
- advisors, mentors, investors or legal/technical partners;
- confirmed commercial partners or committed contributors;
- people who have agreed to participate in the company or accelerator.

Their use in a workflow does not confer any partnership, endorsement, sponsorship, commitment, exclusive access or team status. Only real people who have knowingly agreed to participate may be listed as company/team members, advisers or project participants, with the correct relationship and permission to disclose.

The product can let multiple AI applications collaborate through explicit handoffs:
- the user selects a source/context bundle or task;
- Miniature creates a bounded, provenance-preserving handoff;
- the user or a permitted connector sends that handoff to an AI app/model;
- the returned answer/artifact is explicitly imported and linked to its source, provider and task;
- the evaluator checks the result before it changes canonical project state.

A handoff is not an implicit connection to an account, full chat history, hidden model reasoning, private subscription allowance or another provider's credentials. Each integration needs its own supported API/MCP/export route, account consent, scope, cost policy and terms review.

### 9.3 ChatGPT's role and integration boundaries

There are three separate concepts; keep them separate in architecture, UI and investor language:

1. **ChatGPT as a user-operated reasoning surface:** the founder/user can manually move a selected Context Bundle or ReviewBundle between Miniature and ChatGPT. This is a practical early workflow, not an API connection and not a team relationship.
2. **An official Miniature app inside ChatGPT:** a future Apps SDK/MCP integration candidate, subject to OpenAI's current publication, product, plan and Latvia/EEA eligibility. It could let ChatGPT supervise a Miniature mission through narrowly scoped authenticated tools. It is not implemented or approved today.
3. **ChatGPT model inference inside Miniature's own website:** a separate provider/API or expressly approved plan-use route. ChatGPT Free browser access must not be treated as an external API, a transferable token pool or an embedded model entitlement.

Do not iframe, scrape or automate private consumer sessions; do not copy cookies/tokens; do not assume the ChatGPT GitHub connector can write to repositories. Miniature's own GitHub App and integration writer must own its separately authorised repository changes. The ChatGPT GitHub connector and Miniature GitHub connection remain distinct actors/scopes.

Use provider-neutral contracts so the product can work with manual handoffs, user-selected exports, local/open-weight models and supported external APIs even if a particular ChatGPT integration is unavailable.

### 9.4 First closed experiment — one complete vertical slice

Start with one founder/operator, one Miniature workspace, one selected repository and one mission. One user is sufficient for technical qualification; this is not market validation or proof of product-market fit.

The first demonstrator must do one real, repeatable job end to end:

1. Create a typed Aim/Goal with success conditions, non-goals and a hard budget.
2. Select one project/repository and one user-authorised context bundle.
3. Create a small task plan with explicit ownership and acceptance tests.
4. Dispatch one real worker in an isolated worktree against a pinned base SHA.
5. Capture real run/task/heartbeat/checkpoint events and actual tool/token/time costs.
6. Return a patch/artifact with a hash and reproducible test/evaluation receipt.
7. Display it in the web tab with source context, status, diff, blockers and next action.
8. Support pause/stop and restart/recovery without losing mission history.
9. Keep merge, deployment, external publication, paid spend and other consequential actions behind separate explicit approvals.

The initial UI may use mock fixtures for visual development, but it must label them as simulated. The acceptance demo must distinguish simulated state from a real process/worker receipt. Do not build a broad model marketplace, full multi-provider auto-routing, multi-tenant SaaS or full local-PC automation before this vertical slice is reliable.

### 9.5 Build now, build next, build later

**P0 — foundation and one real vertical slice**
- Reconcile PR #87/#89/#82 source branches and dependencies against exact current main/base SHAs; no blind cherry-picking or merging of stacked PRs.
- Fix the existing control-plane gaps from the 2026-12-04 code audit: atomic task claims; repository path/interface reservations; generation-fenced heartbeat/release/submit; atomic event/projection writes; durable hierarchical budget reservations; restart/checkpoint recovery; process-tree STOP; an actual host sandbox boundary.
- Keep execution sequential/fan-out 1 until the above concurrency/fault tests pass.
- Connect one real worker and one independent evaluator to the durable mission state.
- Build the minimal browser tab: workspace/aim, selected context/library view, task/run timeline, agent status, artifact/diff/evaluation view and STOP.
- Provide a manual, assistant-agnostic Context Bundle handoff first; no hidden consumer-account integration.

**P1 — qualify the core collaboration loop**
- Two genuinely overlapping workers in separate worktrees only after P0 acceptance.
- A single integration writer and clean-checkout independent evaluator.
- One canonical Library/EventStore owner selected after audit; source hash, provenance, access scope and retention are preserved.
- First read-only Studious RepoIntel context adapter against exact SHA-bound capsules; no duplicate repository graph.
- GitHub repository installation/selection through Miniature's own least-privilege app and explicit grants.
- One or two external provider/model adapters selected by cost, capability, terms and measurable quality; keep local/open-weight lane separate.
- Compare solo vs two-worker runs on matched tasks; promote parallelism only if accepted work per cost/time improves.

**P2 — expand sources and automation selectively**
- Opt-in imports for ChatGPT/Gemini/Claude/DeepSeek/Grok exports, selected files and transcripts; no assumption of automatic full-account history access.
- Hybrid exact/FTS/BM25/repo-graph retrieval; optional embeddings/reranking only after same-corpus tests justify their cost.
- Voice intake and one-shot transcription, then user-selected browser actions and a separately paired Windows Local PC Agent with revocable permissions.
- Task-specific provider routing and cloud/HPC/GPU placement with true price, quota, regional and licence checks.
- Official ChatGPT Apps SDK/MCP app research and eligibility test; manual bridge remains available if app distribution is not eligible or approved.

**P3 — only after product/security/economics gates**
- Multi-tenant SaaS, team collaboration, billing, role-based access and customer BYOC.
- Broad autonomous browser/PC workflows, long-running opt-in audio/video ingestion and personal Telegram archive connectors.
- Android/wearables, creator/media workflows, recommendation feeds and broader no-code automation.
- Multi-GPU AMD/NVIDIA federation, large model-serving infrastructure and large-scale compute marketplace.
- Studious/Web3 workflows beyond read-only research/evidence integration; retain their separate domain and financial execution controls.

Deferred ideas are not rejected. They are kept in the backlog with owners, dependencies, evidence gates and no promise of an MVP date.

### 9.6 What to show to whom

| Audience | Show / disclose | Keep out unless specifically required |
|---|---|---|
| Founder/internal workbench | Full requirement register, architecture, trade-offs, failures, source history, budget envelope, provider status, backlog, permission model and detailed next tasks | Secrets/credentials still never enter docs, prompts or PRs |
| Public site / early users | The problem, the real working flow, actual integrations, permissions, privacy/retention, current limits and honest roadmap | Unbuilt features, private algorithms, provider account details, unverified performance or credit ceilings |
| Investors | Product thesis, narrow wedge, live demo, measurable differentiation, market, go-to-market, actual human team, IP strategy, traction/LOIs only if real, roadmap, capital request/use and material risks | Full private backlog, detailed security internals, unfiled patentable implementation recipes, personal data and unawarded provider-credit ceilings as if committed |
| Grant agencies / technical evaluators | Relevant technical novelty, research question, current baseline, work packages, methods, deliverables, measurable results, budget, co-financing, risks, IP ownership, eligibility and actual applicant/team CVs | Claims that AI tools are human team members, invented partners/users, concealed ineligible costs or duplicate-funded invoices |
| Engineering PRs | English requirements/contracts, exact status, source/commit references, file ownership, dependencies, acceptance tests, security boundaries, validation receipts and blockers | Marketing claims, unsupported implementation status, private personal history and secrets |

Investor material may describe ChatGPT/Gemini/Codex/etc. as **targeted integrations or compatible tools** when accurate; it must not imply endorsement or a partnership. Show only integrations actually tested as connected, with future connectors clearly labelled planned.

A grant application may require more technical detail than an investor deck. Do not withhold required R&D methodology, budget, team or eligibility facts from a funding evaluator. Public marketing can remain concise without making the grant submission misleading.

### 9.7 Evidence and status language

Use these exact status distinctions in product, investor and funding materials:
- **Implemented:** code exists on an identified branch/commit and relevant tests/receipt are recorded.
- **Tested:** named tests passed on an exact commit; state what they do not prove.
- **Connected:** a real provider/account/device integration was authenticated and a dated receipt exists.
- **Qualified:** independent acceptance criteria and benchmark conditions are met.
- **Planned:** approved roadmap item without implementation evidence.
- **Blocked:** a named requirement, permission, funding, provider, hardware or test is missing.

An open Draft PR, architecture document, mocked worker, provider-credit application or AI-app catalogue entry is not proof of an implemented or connected capability.

### 9.8 Current progress finding and immediate engineering direction

The 2026-12-04 gap audit inspected code on the unmerged PR #87/#89 stack and found that:
- the autonomous coding loop was deliberately sequential;
- task leases lacked repository path/interface reservations;
- lease acquisition and fencing checks had race windows;
- event append and materialized state updates were separate operations;
- budgets were process-local rather than durable shared reservations;
- worktree isolation was not an OS/container sandbox;
- the browser prototype was local/read-only and not a live hosted Command Center;
- chunked ingestion and the decision service were still specifications rather than complete runtime services.

The mission-contract CI pass reported for PR #94 validates static mission contracts and selected tests only. It does not prove a deployed hosted product, real multi-worker concurrency, real provider connections, sandbox isolation or restart/STOP qualification.

Accordingly the immediate route is **P0 control-plane correctness → one real end-to-end worker/evaluator loop → minimal browser workspace → two-worker overlap → selective providers and larger memory imports**. Do not add a competing scheduler, second memory store, parallel PR tree or another feature catalogue.



---

## 10. Investor thesis: Universal AI Workspace + Intelligence / Inference Exchange — 2026-12-09

### 10.1 Competitive ambition

Miniature's ambition is not to be a thin chat interface or a directory of model names. It is to compete across two connected layers of the AI stack:

**Layer A — Universal AI Workspace and orchestration**
- A persistent workspace that unifies selected AI applications, user-authorized data sources, context, memory, goals, skills, tools and task execution.
- A source-backed knowledge graph / mind map that connects chats, topics, ideas, decisions, goals (Aims), tasks, functions, artifacts and evidence.
- A voice-first and text-first interface that turns a user's intent into bounded, inspectable work across supported browser, desktop, repository and cloud applications.
- A versioned function/skill registry that aggregates permitted API, MCP, CLI, browser and local-PC capabilities into reusable workflows.
- A durable mission/event layer that preserves progress, evaluates results and asks for human approval before consequential side effects.

**Layer B — AI API aggregation, intelligent inference routing and own serving**
- Integrate third-party frontier-model APIs first, using their published interfaces and the user's authorized provider accounts/keys, to deliver difficult reasoning, research, coding and multimodal capabilities that a new startup cannot economically reproduce immediately.
- Build a provider-neutral API and inference gateway: normalized request/response contracts, provider/model capability registry, credentials by tenant or BYOK vault reference, usage metering, quotas, policy filters, retries/fallbacks, data-retention controls and auditable cost attribution.
- Route to the best qualified execution path using measured task capability, accepted-result rate, effective cost per accepted result, time-to-first-token, throughput, latency, context limits, tool-call reliability, availability, privacy/retention requirements, region and license constraints.
- Gradually add Miniature-operated inference endpoints and open-weight/local models for workloads where measured cost, latency, privacy, capacity or customization justify owning the serving layer.
- Keep external API access, provider-hosted open-weight inference, and Miniature-owned inference as separate execution classes with separate billing, permissions and evidence.

The API/gateway ambition is in the same broad category as model aggregation and routing platforms such as OpenRouter. Miniature must not claim to have already built an equivalent infrastructure or imply that an upstream provider is a partner. OpenRouter documents provider routing across effective price, speed/throughput, time-to-first-token, failure/rate-limit behaviour and tool-call quality; Miniature should benchmark against this real competitive baseline rather than describe the category as a trivial proxy.

**Differentiation:** the inference gateway is only one part of the product. Miniature's intended advantage is that routing is informed by the user's source-linked Library, project and task state, evolving Aim graph, available skills/functions, permissions, independent evaluator and the real-world outcome required. A raw model response is not the final product; a verified, recoverable task result is.

### 10.2 Investor-ready description

> Miniature is building a Universal AI Workspace and Intelligence Exchange: one persistent environment that connects a user's AI applications, context, knowledge, tools and automations. We use leading third-party model APIs to solve demanding problems today, while developing a provider-neutral inference gateway and our own serving capabilities to improve the economics of routine and specialized workloads over time.
>
> The product turns voice or text into source-backed goals, maps related conversations and topics into an evolving knowledge graph, selects relevant context, dispatches work to the most suitable authorized AI apps or agents, and returns verified outcomes to one continuous workspace. Users can supervise work across supported web apps, repositories and local-PC tools without rebuilding project context for every provider or session.
>
> Our differentiation is not simply access to more models. It is the continuous system around them: Universal Library, context lineage, Aim graph, function/skill aggregation, governed automation, inference routing, evaluation and recovery. We measure progress by accepted work per euro and per unit of compute—not by the number of models listed or tokens consumed.

Use terms such as **targeted integrations**, **supported provider APIs**, **planned gateway**, and **own inference roadmap** where accurate. Do not imply API partnerships, co-selling, model-provider endorsement, special quotas or access commitments without written agreements.

### 10.3 The model-performance target is a qualification objective, not a current claim

The product target is **Sonnet 5.5-class capability on a defined Miniature workload suite** covering long-horizon coding, repository understanding, browser/desktop task completion, research synthesis, tool use, memory retrieval and reliable recovery.

Inkling 2 Mini is an important open-weight candidate for this research, not a proven equivalent to Sonnet 5.5:
- It is a newly released open-weight, multimodal model under Apache 2.0 and supports a 1M-token context window.
- Published model materials describe a compact looping architecture and strong results within its model class.
- The model's reported benchmarks use different suites and conditions from Claude Sonnet 5.5. They do not prove capability equivalence.
- The first qualification must pin the exact checkpoint, runtime, precision/quantization, GPU SKU, VRAM, driver and framework. AMD MI300X compatibility and performance must be independently tested; it must not be inferred from NVIDIA/Apple reference setups or a different Inkling model.

Required evidence:
1. Pin exact benchmark task set, source commits, prompts/tool settings, timeouts, evaluator and data rights.
2. Run frontier API baselines and open-weight/local candidates on the same tasks and acceptance criteria.
3. Record first-pass and final accepted results, regression rate, tool-call success, latency, tokens, cost, GPU-hour and failure/recovery.
4. Separate capability score from infrastructure speed and from orchestration improvements.
5. Promote an open-weight model to a route only for task classes where quality and reliability meet the declared threshold.
6. State the tested hardware/runtime envelope; anything else remains NOT_QUALIFIED.

The Sonnet 5.5-class objective is a long-term performance target and research comparator, not a representation that Inkling 2 Mini, MI300X or the current Miniature stack has achieved it.

### 10.4 Universal Library, Aim graph and continuous context

The Library must turn scattered user-authorized information into a navigable map of work, not an unfiltered transcript dump.

Canonical relationships:
SOURCE → CONVERSATION / DOCUMENT / REPOSITORY / MEDIA → TOPIC → IDEA → AIM → GOAL → TASK → FUNCTION / SKILL → RUN → EVENT → ARTIFACT → TEST → EVALUATION → DECISION.

- **Topic** means a subject to investigate. **Aim** means an intended outcome. One topic may support several aims; one aim may draw evidence from many topics and sources.
- Preserve immutable source identity, original content or permitted source pointer, timestamps, author/role, scope/ACL, hashes, import method, coverage gaps, retention and deletion/revocation state.
- Build and update a mind map of topics, chats, goals, decisions, project functions, missing evidence and next research tasks. It is a queryable projection over canonical records, not another database with duplicate truth.
- A user can select any node/aim and ask Miniature to find relevant prior conversations, Telegram messages, code, files, browser sources, research and completed work.
- The system creates a bounded Context Bundle for the selected aim and chosen provider. It records exactly what was shared, with which application/provider, for what task, and which outputs came back.
- Returned provider results are attributed and treated as candidate evidence. They do not silently overwrite the original source or become an approved user requirement.
- A context update is versioned and source-linked. The user can accept, reject, correct or supersede it. New sessions can resume from compact state, event cursor and relevant evidence rather than copying all historical conversations into every prompt.

The founder's named Telegram "Day start" channel is a concrete future import/use case **only for messages the user is authorized to access**. The first implementation requires the user to select/export/connect the source using a supported route, then records exact channel identity, date/cursor coverage, message IDs, media/transcription provenance and gaps. Do not claim that the channel or all historical Telegram content is already imported or available to Miniature.

### 10.5 Voice-to-Aim and cross-application automation

The intended universal workflow is:

VOICE / TEXT / SELECTED SOURCE → INTENT PARSE → AIM / TOPIC / GOAL GRAPH → CONTEXT RETRIEVAL → PLAN → TOOL / AI APP ROUTE → EXECUTE → VERIFY → LEARN / UPDATE → NEXT ITERATION.

Examples:
- "Resume the Miniature funding work" retrieves current dated requirements, program terms, draft documents and pending questions.
- "Research this topic" creates a bounded research Aim, finds related prior material, identifies unresolved questions and distributes research/evaluation tasks.
- "Build this mind map on my PC" creates a structured graph in the workspace first, then uses a specifically authorized local-PC connector if the user requests writing/opening it on the device.
- "Continue the repository task" resolves the exact repository and SHA, retrieves the prior run and context, and proposes the next bounded code task.
- "Send this to another AI app" builds an explicit provider-specific Context Bundle for user-mediated handoff or a supported authorized API/MCP integration.

Function/skill registry contract:
- stable function/skill ID and version; purpose and supported app/provider;
- typed input/output schema, preconditions, result/verification receipt and failure modes;
- transport adapter: official API, MCP, CLI, browser/DOM/accessibility or paired local-PC service;
- least-privilege scope, tenant/user consent, resource/cost envelope and data classification;
- side-effect class, idempotency, timeout/retry and rate-limit policy;
- human approval requirement, rollback/cancel plan and audit event;
- benchmark/evaluation history and compatibility version.

"Automate any app" is the product ambition, not an unconditional guarantee. Automation is enabled only where the app exposes an authorized API/MCP route, a supported connector, or a separately qualified browser/desktop interface. Unsupported apps remain MANUAL / NOT_CONNECTED. Screen observation or video demonstration may propose a reusable skill later, but never silently grants permission to execute it. Browser cookies, credentials and private sessions are never scraped or copied. Voice recording remains visible, consent-controlled and retention-limited; always-on recording is not part of the first pilot.

### 10.6 Product moat and business model hypotheses

Potential defensibility comes from the combination of:
- source-linked and continuously versioned user/project memory;
- a typed Aim-to-task graph that survives provider and chat changes;
- a permissioned function/skill catalogue and reliable cross-app execution;
- outcome-aware routing and provider/model evaluation over the user's actual workload;
- reusable execution traces, independent evaluation and recovery evidence;
- customer-controlled provider choice, BYOK, local deployment and data locality.

Potential monetization hypotheses to validate, not commitments:
- paid workspace / orchestration subscription;
- metered use of the Miniature API gateway and managed provider routing;
- Miniature-hosted inference where it is cost- and performance-competitive;
- private/enterprise workspace, governance and deployment options;
- paid connectors/automation packs or marketplace participation only after rights, support, safety and unit economics are demonstrated.

Do not repackage or pool individual ChatGPT/Gemini/Codex subscriptions. Provider API costs and customer BYOK remain explicit, attributable and controlled by each provider's terms.

### 10.7 Founder-only build order

**P0 — prove one complete mission**
- Keep one founder/operator and one connected repository.
- Implement source-backed Aim/Context Bundle and one provider/manual handoff.
- Complete one real task through a real worker, independent evaluator, artifact receipt, STOP and restart.
- Record end-to-end accepted-goodput and cost.

**P1 — provider/API foundation**
- Establish provider-neutral request/response schemas and capability registry.
- Add one or two officially supported external API adapters with user-owned credentials in a vault and strict spend limits.
- Add per-provider usage receipts and matched evaluation.
- Prototype routing over measured quality/cost/latency/availability and privacy constraints.
- Add read-only Studious RepoIntel capsules by exact SHA.

**P2 — continuous Library and function aggregation**
- Opt-in chat/Telegram/file/browser imports with explicit source coverage.
- Aim graph and source-backed mind map.
- Versioned function/skill registry and first approved browser/PC workflows.
- Context handoff and result ingestion across multiple supported AI applications.
- Voice intake and local PC connector behind visible pairing and revocable grants.

**P3 — build own inference and platform scale**
- Qualify Inkling 2 Mini and other open-weight candidates on the same benchmark suite.
- Test MI300X and other hardware independently; do not assume compatibility.
- Operate the first Miniature inference endpoint and expose a stable developer API only after metering, isolation, reliability, retention and economics are proven.
- Multi-tenant API gateway, hosted inference, BYOC, billing, marketplace and broader application control come after the founder-only vertical slice and two-worker qualification.

### 10.8 Investor communication truth boundary

The investor story can be ambitious and explicitly competitive. It must still separate:
- **Existing / tested:** exact code, branch, tests and evidence receipts.
- **Connected:** a real provider/account/app authorized and tested, with dated evidence.
- **Qualified:** independent acceptance criteria met on a defined workload/hardware envelope.
- **Planned:** roadmap item without implementation evidence.
- **Target:** measured objective such as Sonnet 5.5-class task capability.
- **Research candidate:** model or technology being assessed, not yet qualified.
- **Partner:** only a real human or organization with an actual agreement/consent to be named.

ChatGPT, Claude, Gemini, Codex, Grok, DeepSeek, Inkling and OpenRouter are external products, providers, models or market comparators—not the company's team, co-founders, advisers, employees or confirmed partners.

No automatic access to all private conversations, every Telegram source, arbitrary desktop applications or unlimited API quotas is implied. The product builds authorized connectors and workflows progressively, and exposes unsupported operations as NOT_CONNECTED / MANUAL.

### 10.9 External reference points checked 2026-12-09

- Anthropic, Claude Sonnet 5.5 announcement (2026-09-28): https://www.anthropic.com/claude-sonnet-5-5
- Thinking Machines Lab / Hugging Face, Inkling 2 Mini model card: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Hugging Face release/technical overview (2026-11-20): https://huggingface.co/blog/inkling2mini
- OpenRouter provider selection and routing overview: https://learn.openrouter.ai/courses/what-is-openrouter/how-routing-works
- OpenRouter routing controls: https://learn.openrouter.ai/courses/control-routing/provider-selection

These sources establish external reference points only. They are not partnerships, endorsement, performance results for Miniature or evidence that the planned gateway/inference services have been implemented.


### 10.10 Legacy archive reconciliation — useful seed, not runtime evidence

The founder's historical OCC / Laya Context Library archive includes:
- a dated action/function catalogue snapshot labelled 2026-10-02, with 83 registered action descriptions across context/library, file ingestion, repository intelligence, worktrees, GitHub, model routing, local inference and manual/multi-model handoff;
- a local context-library shell with Corpus, Automation Scenarios, Prior Goals, Roadmap and Runtime Truth views;
- explicit selection of source items into a bounded outgoing context pack before export;
- an explicit distinction between historical content and current authorization.

The same archived HTML labels microphone/voice and execution controls NOT_CONNECTED / disabled. This material is a historical requirements/catalogue seed, not a verified list of 83 functioning runtime handlers. Reconcile each candidate action against current code, schema, permission/effect class, tests, provider/OS support and an observed receipt before labelling it implemented.

The exact Telegram source referred to by the founder as "Day start" has not been independently coverage-audited in this PR. Treat it as a user-selected future import source until the actual authorized export/connector is imported with message IDs, time coverage, hashes and gap accounting. Do not imply that all messages or all earlier chats are already present in the canonical Library.
