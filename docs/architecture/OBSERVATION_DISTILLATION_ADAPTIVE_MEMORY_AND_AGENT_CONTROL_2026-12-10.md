# Observation Distillation, Adaptive Memory and Agent Control

**Date:** 2026-12-10  
**Status:** IMPLEMENTATION SPECIFICATION / PROPOSED WORK PACKAGES — not a deployed capability.  
**Parent:** Miniature PR #100 (Everything Agent roadmap), itself stacked on #97 and the canonical Command Center mission #94.  
**Owning repository:** `BobIvans/miniature-infrence`.  
**Related owners:** Studious Pancake owns RepoIntel/repository intelligence; Miniature owns memory consumption, task orchestration, compute routing and product UX.  
**User experience requirement:** agents do the reading and execution; the user sees concise live activity surfaces and intervenes only when needed.

## 1. Product decision

Build a **Quiet-by-default Agent Workbench** around one canonical observation/event pipeline, one MemoryArchive, one knowledge/evidence graph, one task ledger and one compute/resource controller.

The user must not have to read long model transcripts, repeatedly copy content between ChatGPT and Grok, or manually decide which old conversation to resend. The system should:

1. Observe only explicitly selected and authorized sources.
2. Convert high-volume raw activity into small, lossless event references and useful semantic records.
3. Preserve original evidence so any distilled claim can be inspected or reprocessed.
4. Deduplicate and link ideas, decisions, goals, questions, code, experiments and outcomes.
5. Select the smallest sufficient context slice for the current task, expanding only when evidence or confidence is inadequate.
6. Coordinate authorized agents and show their progress in compact parallel panels.
7. Make actions, evidence, resource use and approval state transparent without exposing hidden model chain-of-thought.
8. Learn from verified task outcomes and controlled experiments, not from unreviewed transcript accumulation.

**Do not promise infinite memory, unlimited inference or free unlimited usage.** The product provides scalable storage tiers, retrieval and bounded compute admission. Actual context and generation budgets come from each provider/model/runtime, not a universal fixed number such as 5,000 tokens.

## 2. Research correction: Google, YouTube and model distillation

### 2.1 YouTube grounding is not proof of training every video into Gemini

Google's current documentation describes Gemini Apps as using public YouTube information to find videos, playlists and channels and understand video content. YouTube's Ask feature uses Gemini LLMs and says answers draw on YouTube and web information. This establishes a useful **content discovery and video-grounding product capability**; it does not establish that every public YouTube video or every Ask YouTube conversation is automatically incorporated into Gemini model weights.

Keep these mechanisms separate:

- **Retrieval/grounding:** search public YouTube information and retrieve video-related evidence at answer time.
- **Product feedback and improvement:** YouTube states that Ask YouTube interactions, queries and feedback are collected to improve/develop products; a subset may be human-reviewed. The published help page says those feature conversations are automatically deleted after 45 days.
- **Gemini Apps training controls:** Google's Gemini Privacy Hub says future chats and shared content (including attachments, audio/video and screens, plus responses and tool activity) may be used to train generative AI models when the relevant History/activity setting is on; when off, future chats are not used for training unless feedback is submitted. The setting and terms are product/region-sensitive.
- **Third-party training on creator videos:** YouTube's third-party training setting is opt-in by the relevant rights holder and is off by default. It is not evidence that all third-party AI companies may train on all uploads.

**Architecture implication:** Miniature should compete through user-authorized, cross-source workflow memory, high-quality retrieval, action execution and measurable task outcomes—not by assuming privileged access to the world's video corpus or claiming Google trains on every upload.

### 2.2 Distillation is legitimate only with rights and policy boundaries

Knowledge distillation is a standard way to train a smaller model from an authorized teacher. In 2026, Anthropic and OpenAI each publicly described alleged coordinated attempts to extract protected model capabilities at scale. These are company-reported incidents, not proof that every Chinese lab or every distillation effort behaves this way.

Miniature must not scrape provider UIs, bypass rate limits, programmatically extract protected output, obtain hidden reasoning, or train on data where provider terms or content rights do not permit it. Use:
- user-authored material and source code the user has rights to use;
- user-selected exports for permitted personal memory workflows;
- official APIs under their terms;
- open-weight teachers and datasets with compatible licences;
- internal traces from our own agents, deterministic tools and independently verified tasks.

**External memory makes a system more useful for a user; it does not change model weights.** Model improvement requires a separate, optional, permissioned training pipeline with dataset rights, de-identification, train/validation separation, safety checks and rollback.

## 3. Canonical architecture

```text
Selected ChatGPT / Grok / Gemini / X / Telegram / browser / desktop / repo sources
                               |
                    Permissioned Observation Adapters
                               |
                 Local Event Normalizer + Delta Filter
                 (metadata, hashes, dedup, redaction)
                               |
                Content-addressed Raw Evidence Archive
                               |
                   Observation / Media Distiller
             (ideas, decisions, tasks, questions, events)
                               |
                  Memory Gate + Knowledge Graph
          (provenance, duplicate links, conflicts, versions)
                               |
                   Adaptive Context Compiler
       (task query -> retrieve -> rank -> budget -> expand)
                               |
        Agent Scheduler / Model Router / Compute Gateway
                               |
       Coding, research, review, voice and local GPU workers
                               |
            Activity Panels + Approval / Voice Controls
                               |
          Evaluator -> verified outcomes -> memory updates
                               |
                   Strategy Intelligence Agent
```

Reuse the current owners:
- Miniature EventStore/task ledger, MemoryArchive, ContextPackBuilder, BudgetGovernor, agent scheduler, evaluator, ComputeGateway and existing accounting.
- Studious RepoIntel graph and SHA-bound repository capsules; do not copy the repository graph into Miniature.
- Existing browser-extension and Command Center work; do not create a second browser capture owner.
- Existing token counters: `cached_input_tokens`, `uncached_prefill_tokens`, `output_tokens`, `accepted_draft_tokens`, `rejected_draft_tokens`. Do not create a parallel accounting model.

## 4. Missing or incomplete capability families

These are **integration and product gaps in our current repositories**, not claims that no commercial or open-source implementation exists anywhere.

### A. Permissioned observation and high-volume event handling

1. **ObservationSession Manager** — selected tabs/apps/screen/audio scopes, owner, consent, expiry, retention, local-only/network policy and revocation.
2. **Selected-tab adapters** — separate adapters for ChatGPT, Grok, Gemini, X, GitHub and generic pages; use supported browser permissions and user-started capture.
3. **DOM/text delta capture** — emit added/changed visible text and stable element references rather than full-page snapshots on every mutation.
4. **Code activity observer** — detect visible code blocks, diffs, editor changes and generated artifacts; link to repo/branch/task when the user has authorized that workspace.
5. **Desktop observation connector** — selected window/app sessions with explicit OS permission; not unrestricted PC surveillance.
6. **Voice capture/transcription adapter** — user-started microphone sessions, streaming transcript segments, timestamps, language and source hashes.
7. **Video event segmenter** — split media into semantic events/topics and preserve timestamp ranges.
8. **Query-aware keyframe selector** — retrieve frames relevant to a question instead of sending every frame.
9. **Backpressure and priority queues** — preserve important task changes, drop/coalesce low-value repeated events and pause capture when limits are reached.
10. **Observation flood detector** — alert when raw observation rate, event queue, storage or inference cost grows faster than useful knowledge.
11. **Local-first source compressor** — deterministic filtering, deduplication, DOM/AST diffing and text normalization on the PC/node before any LLM call. Use a small local model only for semantic distillation where measured value justifies its cost.
12. **Evidence replay** — timestamped event timeline and optional annotated screenshot/video clips derived from authorized source artifacts.

Do not route every raw mouse move, scroll event, frame or DOM mutation through MI300X. Run inexpensive deterministic filtering on the capture host first. GPU inference is a scarce resource and must not become the mandatory compression bottleneck.

### B. Universal Distiller and governed memory

13. **Structured Distillation** — create typed records: `IDEA`, `DECISION`, `GOAL`, `QUESTION`, `TASK`, `FACT`, `CONSTRAINT`, `CODE_PATTERN`, `EXPERIMENT`, `RESULT`, `SOURCE`.
14. **Hierarchical memory cards** — L0 index, L1 concise topic/episode card, L2 source-linked excerpt, L3 original artifact/media segment.
15. **Exact + semantic deduplication** — exact hash first; semantic similarity second; never merge distinct claims without retaining source lineage.
16. **Delta-only memory updates** — attach a new observation to an existing node when it adds evidence or changes state; preserve history rather than duplicating the full content.
17. **Conflict and mutation resolver** — represent contradictions, changed preferences and superseded facts with time/version/source; do not silently overwrite.
18. **Memory write gate** — accept, reject, request human review or retain as unverified. Separate user statements, assistant suggestions, external claims and measured evidence.
19. **Acquisition-cost accounting** — retain estimated/actual tokens, bytes, model calls, latency and source processing cost used to acquire each memory item.
20. **Utility/reuse accounting** — track retrieval count, successful task contribution, freshness and storage cost; use this for ranking/retention, not as the only truth signal.
21. **Recoverable compression** — store summaries/cards plus pointers and hashes to original content; compression never destroys the only copy of user-authorized source evidence.
22. **Temporal and entity linking** — people/products/projects/versions/tasks/events with valid-time and observed-time semantics.
23. **Goal and question discovery** — detect unfinished aims, repeated unresolved questions, dependency blockers and abandoned-but-relevant work.
24. **Memory mutation benchmark** — measure whether updated or corrected information replaces stale answers and whether invalid memories are avoided.
25. **Retention and deletion control** — source-level export, expire, hide-from-retrieval and physical purge semantics; encryption-at-rest before sensitive imports.

### C. Adaptive Context Compiler

26. **Query-intent and task-complexity classifier** — classify quick lookup, implementation, debugging, multi-hop research, planning, benchmark analysis and high-risk action.
27. **Adaptive Slice Selector** — choose the minimum retrieval route that can answer the task; escalate retrieval depth only when coverage/confidence/evidence gates fail.
28. **Progressive retrieval** — index/summary first, entity/topic cards next, exact snippets after that, full artifact only when needed.
29. **Hybrid retrieval** — combine exact identifier/path/hash, lexical/BM25, metadata/time, graph traversal and semantic/vector retrieval.
30. **Task-conditioned reranker** — rank by task match, freshness, source authority, verification state, dependency proximity and contradiction risk.
31. **Multi-hop evidence planner** — retrieve connected records when a question depends on a chain of decisions, files, people or experiments.
32. **Provider-specific tokenizer packing** — use the selected model's tokenizer and actual context/output limits; byte budgets must never be labelled token counts.
33. **Evidence coverage and abstention gate** — indicate missing sources or unresolved contradictions instead of filling the context with weakly related material.
34. **Context cache reuse/invalidation** — cache by query/task identity, source hashes, model/tokenizer version and policy; invalidate only affected sections after source changes.
35. **Context cost predictor** — estimate retrieval, reranking, prefill, model and tool costs before dispatch; compare estimated and actual usage.
36. **Subagent context isolation** — each worker receives only its role/task capsule and returns a short summary plus artifact/evidence references; parent coordinator remains lean.
37. **Cross-provider capsule adapters** — create distinct context packs for Grok, ChatGPT, Gemini, Codex and local models; never assume a shared context window or identical tokenization.
38. **Automatic next-slice recovery** — continue from exact source offsets/cursors and a pinned query/manifest, without restarting whole-corpus retrieval.

### D. Quiet Agent Control Surface

39. **Parallel agent mini-panels** — compact cards for each session with objective, current phase, progress, model, resource use, last event and next expected action.
40. **Live output/artifact panes** — stream authorized visible output, file diff, tests, research sources and generated artifacts without forcing the user to read every token.
41. **Activity trace, not hidden chain-of-thought** — an optional “Explain activity” view shows task plan, tool/action timeline, assumptions, sources, decisions, uncertainty and evidence. Do not promise access to private model reasoning.
42. **One-click inspect/approve/reject/pause/stop** — actions are permission-scoped; STOP must prevent future dispatch and signal workers to halt.
43. **Voice command router** — speech-to-text intent plus confidence and action preview; low-risk navigation can execute, high-impact actions require explicit confirmation.
44. **Transparent desktop controls** — optional always-on-top overlay with visible capture indicator, global pause and kill switch; no hidden keystroke capture.
45. **User attention manager** — only interrupt for approval, failure, uncertainty or material milestone; batch routine updates into a concise digest.
46. **Task-to-source navigation** — clicking a panel opens the exact captured conversation segment, source page, repo file, diff or benchmark evidence.
47. **Session handoff** — transfer accepted task state and a compiled capsule between ChatGPT/Grok/coding agents without manual copy-paste.
48. **User preference for detail** — default collapsed; expand on demand, with configurable summary density and language.

### E. Strategy Intelligence and model improvement

49. **Research intake queue** — collect user-submitted links, exports, papers, benchmark reports and approved X content.
50. **Hypothesis normalizer** — extract mechanism, target bottleneck, prerequisites, expected metric, quality risk and provenance.
51. **Repo capability mapper** — map each hypothesis to existing symbols, PRs, tests and capability IDs; flag duplicate and partial implementations.
52. **SOTA question finder** — rank unresolved questions by expected impact, uncertainty, evidence gap, recurrence and cost to answer.
53. **Token-aware next-action scorer** — expected verified-goodput gain / total acquisition and execution cost, with confidence intervals rather than a single ungrounded score.
54. **Experiment designer** — pin baseline, workload, hardware, model, config, tokenizer, metrics, repetitions, stop conditions and rollback.
55. **Controlled experiment runner** — one variable at a time initially; then interaction tests for combinations that individually pass.
56. **Independent evaluator** — verify quality and correctness separately from the agent that authored the change.
57. **Knowledge promotion gate** — only validated results become recommended runtime configurations; negative results are retained.
58. **Memory-to-model training gate** — optional fine-tuning/distillation dataset builder from licensed, consented, validated examples; held-out evaluation and model rollback required.
59. **No automatic model-weight update** — merely storing more conversations improves retrieval, not model parameters. Training is a separately approved workflow.
60. **Continuous strategy cycle** — Research → Normalize → Map → Rank → Select → Implement → Benchmark → Evaluate → Promote/Reject → Learn.

## 5. Video and multimodal memory: current research directions

Use event-level memory rather than treating a long video as a flat sequence of frames:

1. Transcribe/align speech and visible captions with timestamps.
2. Segment into topic/event units.
3. Store an event gist, entities, actions, claims and timestamp interval.
4. Select representative keyframes and retain pointers to the original video.
5. Build searchable video memory cards.
6. At query time, retrieve event cards first, then expand only the relevant timestamp range/frame/audio.
7. Evaluate missed-event recall, temporal ordering, answer grounding, visual token cost and latency.

Research worth benchmarking includes:
- **MemoryCard (EMNLP 2026):** event/topic-level video memory cards with event gists and representative visual moments.
- **SMORE (Findings of EACL 2026):** query-guided captions, importance modulation and adaptive frame compression for video moment retrieval.
- **HiLoCo (Information Sciences, 2026):** hierarchical localization and query-aware visual-token optimization.
- **MARC (2025):** memory-augmented retrieval followed by RL-based visual token compression.
- **Long-video understanding survey (2026):** organizes query-aware frame selection, visual-token compression, persistent memory, hierarchical retrieval and agentic evidence acquisition.

These are research candidates, not components to activate blindly. Reproduce relevant baselines on our own authorized video traces.

## 6. Market positioning: what is actually differentiated

Do not claim that long-term memory, agentic RAG, video QA, screen capture, browser automation, distillation or multi-agent orchestration are absent from the market. Existing vendors and open-source projects cover many of these individually.

The product opportunity is the **integrated, user-controlled loop**:

- capture authorized work across multiple AI providers and apps;
- preserve original evidence and provenance;
- distill into one governed memory/knowledge graph;
- compile task-specific context for each model using actual token accounting;
- display agents and evidence in a quiet parallel workbench;
- let the user direct the system by voice or visible controls;
- execute through bounded workers and user-owned/local/cloud compute;
- evaluate completed work and learn from accepted outcomes.

Defensibility should come from user-authorized longitudinal workflow data, high-quality memory updates, cross-provider interoperability, task/evaluation receipts, integrations and switching value—not an unsupported claim of owning all public internet/video data.

## 7. Retrieval and memory benchmark plan

Create a frozen benchmark corpus from user-selected, sanitized traces and synthetic fixtures. Include:

- **LongMemEval:** multi-session factual, temporal, update and abstention questions.
- **LoCoMo:** long-term conversational recall, multi-hop and temporal reasoning.
- **BEAM / MemoryAgentBench / MemoryArena / DolphinBench:** extreme-length memory and memory-guided agent actions where licences and data are available.
- **HaluMem / From Recall to Forgetting-style tests:** stale-memory reuse, contradiction, consolidation and mutation failures.
- **BEIR / MTEB:** retrieval baselines and embedding/ranking comparisons.
- **MemoryCard / SMORE / video-moment retrieval tasks:** event-level video retrieval and visual token budget evaluation.
- **Internal coding/research replay:** pinned repository SHA, exact query, ground-truth source ranges, required decisions, independent task evaluator.

For each query measure:
- evidence Recall@k, Precision@k, MRR/nDCG;
- answer correctness and groundedness;
- citation/source validity;
- stale fact and contradiction rate;
- abstention calibration;
- total context tokens by actual tokenizer;
- cached input vs uncached prefill vs generated output;
- retrieval/rerank latency and storage/RAM/VRAM usage;
- model/tool calls and cost per independently accepted task;
- user correction/attention time.

Compare at least: full-history baseline, current lexical retrieval, hybrid retrieval, hierarchical memory cards, adaptive retrieval depth and cached adaptive retrieval. Report quality and cost together. A 10x compression claim is invalid if it silently loses required facts or increases follow-up calls.

## 8. Proposed implementation work packages

These are proposed package IDs; register them in the canonical mission DAG only after collision/dependency review. They do not imply that workers have started.

| ID | Package | Primary deliverable | Depends on |
|---|---|---|---|
| OBS-01 | Observation session and permission contracts | Selected-source session, consent, expiry, revocation and event schema | #94 mission / existing browser owner |
| OBS-02 | Local delta/event normalizer | DOM/text/code deltas, redaction, dedup, backpressure and event receipts | OBS-01 |
| DST-01 | Universal Distiller | Typed memory cards with hashes, source pointers and duplicate links | OBS-02, #102 MemoryArchive |
| MEM-01 | Memory Gate and mutation resolver | Conflict, versioning, fact provenance, accept/reject/escalate | DST-01 |
| CTX-01 | Adaptive Context Compiler | Query planner, progressive hybrid retrieval, exact tokenizer budgets and provider adapters | MEM-01, #110 ContextPack |
| UI-01 | Quiet parallel Agent Workbench | Live agent panels, activity trace, output/artifact pane, inspect/pause/stop | #94 Agent Floor / OBS event schema |
| VOX-01 | Voice and overlay control | Intent routing, action preview, confirmation and global stop | UI-01, existing voice owner |
| VID-01 | Video Memory Cards | Timestamped segments, transcript alignment, representative frames and query-time expansion | OBS-01, DST-01 |
| STR-01 | Strategy Intelligence Agent | Research ingestion, code mapping, novelty/impact/cost rank and experiment plans | CTX-01, RepoIntel adapter |
| GPU-01 | Telemetry-aware compression/admission | Real AMD SMI/ROCm telemetry, node RAM/VRAM budgets and backpressure policy | #118 Compute Fabric |
| EXP-01 | Experiment and promotion loop | Paired benchmark, independent evaluator, result memory and rollback | STR-01, GPU-01 |
| DIST-01 | Permissioned local-model distillation | Licensed dataset builder, held-out evaluation, fine-tuning receipts and model version registry | EXP-01 |

### Recommended first vertical slice

Deliver an end-to-end **selected-tab → distilled memory → quiet agent panel → task capsule** path before 24/7 desktop capture or model training:

1. User explicitly starts an observation session for one selected ChatGPT or Grok tab.
2. Extension emits visible-text deltas and source metadata, not hidden page/account data.
3. Local deterministic normalizer removes duplicate/no-change events and stores exact source artifacts by hash.
4. Distiller creates a few typed candidate cards: idea, decision, open question, task or code artifact.
5. Memory Gate keeps provenance and marks uncertain/conflicting claims for review.
6. Context Compiler retrieves a task-specific capsule using the selected model's actual tokenizer and budget.
7. UI shows a compact agent card with source links, current action, progress and optional expanded activity trace.
8. The agent returns an artifact/evaluation receipt; accepted outcome updates memory.
9. User can pause/revoke capture or stop the workflow at any time.

Start with CPU/local deterministic normalization. Do not require MI300X for the first observation path. Add optional local-model semantic distillation only after measuring accuracy, latency and resource cost.

## 9. Resource, privacy and action boundaries

- Capture is off by default and limited to explicitly selected tabs/windows/sessions. A true continuous mode must be an explicit, visible, revocable opt-in with a global kill switch and configured retention.
- No silent 24/7 screen, microphone, keyboard or clipboard recording.
- Never capture cookies, credentials, password fields, hidden account state or unrelated private windows.
- Do not claim a browser extension can inspect every app, protected page, DRM video or mobile screen. Use separate OS-authorized desktop/mobile connectors where supported.
- Raw media and transcript data remain local/private by default; encryption-at-rest, access control, export and physical deletion are prerequisites for sensitive archives.
- RAM/VRAM use is bounded per process, node and session. The user does not donate all PC memory to the website. Use measured headroom, admission limits and backpressure.
- Keep capture/normalization separate from GPU decode where possible so observation does not starve inference.
- Voice commands may navigate or request summaries; actions with cost, external sharing, code writes, deployments or irreversible effects require explicit approval.
- A “show reasoning” control must expose an activity explanation (plan, tool events, sources, assumptions, decisions and evidence), not private hidden chain-of-thought.
- Provider adapters must respect each service's APIs, export mechanisms, rate limits, terms and data permissions.
- No public deployment, provider account scraping, paid compute provisioning, training run, production merge or external action is authorized by this specification.

## 10. Acceptance criteria

The first vertical slice is accepted only when:

1. Permission is explicit, scoped, visible and revocable.
2. Raw source artifacts are retrievable and hash-verifiable.
3. Repeated/no-change observations do not create duplicate memory records.
4. Every distilled record links to source ID, timestamp/span and artifact hash.
5. Contradictions are retained as conflicts or versioned updates, not silently overwritten.
6. The compiled capsule uses the exact selected model tokenizer or clearly labels a fallback estimate.
7. Retrieval benchmark demonstrates measured quality/cost trade-offs on a frozen corpus.
8. The user can see each agent's status, current action, output artifact and evidence without reading the full transcript.
9. Pause/stop prevents new capture and future dispatch; revocation blocks subsequent observation.
10. Resource use remains within configured RAM/VRAM, token, latency and storage budgets.
11. No hidden reasoning or unverified performance uplift is claimed.
12. CI tests cover permission boundaries, redaction, replay, deduplication, context budgets, conflict resolution, stale-cache invalidation and recovery.

## 11. Research sources and policy references

Primary/current sources, checked 2026-12-10:

- Google Gemini Help — Find and ask about YouTube content: https://support.google.com/gemini/answer/16622858
- YouTube Help — Ask YouTube while you watch; response grounding and use of interaction data: https://support.google.com/youtube/answer/14110396
- YouTube Help — Third-party training on creator content; rights-holder opt-in and default-off setting: https://support.google.com/youtube/answer/15509945
- Google Gemini Apps Privacy Hub — History, review, model training and data controls: https://support.google.com/gemini/answer/13594961
- Anthropic — Detecting and preventing distillation attacks (2026-02-23): https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks
- OpenAI — Disrupting a coordinated model-distillation campaign (2026-09-30): https://openai.com/index/disrupting-a-coordinated-model-distillation-campaign/
- OpenAI Terms of Use: https://openai.com/policies/terms-of-use/
- MemoryCard, EMNLP 2026: https://aclanthology.org/2026.emnlp-main.553/
- SMORE, Findings of EACL 2026: https://aclanthology.org/2026.findings-eacl.87/
- HiLoCo, Information Sciences (2026): https://doi.org/10.1016/j.ins.2026.123821
- MARC, 2025: https://arxiv.org/abs/2510.07915
- Long-video understanding and key-frame selection survey (2026): https://kanchaniit.github.io/files/long-video-understanding-survey.html
- From Recall to Forgetting: Benchmarking Long-Term Memory for Personalized Agents (2026): https://aclanthology.org/2026.findings-acl.1337/
- Learning to remember: advances in memory mechanisms for large language models (2026): https://link.springer.com/article/10.1007/s44336-026-00044-1
- RAG architecture, optimization and open challenges survey (2026): https://link.springer.com/article/10.1007/s44163-026-02859-9

## 12. Decision

Prioritize the selected-tab observation → local delta normalization → governed distillation → adaptive context capsule → quiet parallel agent panel vertical slice. This directly removes manual copy/paste and long transcript reading while building the foundation for video memory, voice control, cross-model collaboration and AMD-aware closed-loop optimization.

Do not start broad always-on capture, autonomous model training or multi-GPU scheduling before the first vertical slice passes its privacy, retrieval-quality, context-cost and independent evaluation gates.
