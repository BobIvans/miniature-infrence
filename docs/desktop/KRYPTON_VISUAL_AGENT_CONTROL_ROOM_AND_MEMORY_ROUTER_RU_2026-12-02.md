# Krypton Visual Agent Control Room — Google Video, voice-PC control, memory and automation routing

**Дата:** 2026-12-02  
**Статус:** PRODUCT / IMPLEMENTATION CONTRACT / NOT_LIVE  
**Master:** Miniature Inference PR #21  
**Implementation tasks:** #23 media, #24 visual desktop control, #25 memory/automation backlog  
**Canonical owners:** Miniature Inference — scheduler, task DAG, workers, memory retrieval policy, budgets, evaluation and usage/cost ledger. Studious Pancake — read-only RepoIntel and Web3/domain evidence. External Google APIs remain optional provider adapters.

## 1. Product objective

Одна single-page application (SPA) внутри VS Code/Antigravity и отдельной desktop панели должна дать пользователю возможность:
- видеть разрешённые экраны нескольких AI-агентов и их текущие задачи;
- кликнуть на конкретного агента и сделать его активной целью голосовой/текстовой команды;
- диктовать по-русски команды и получать исправляемую транскрипцию;
- понимать, что сейчас находится в активном окне и что вероятно видно в его viewport;
- собирать память из выбранных чатов, GitHub PR/issues, репозиториев, заметок и разрешённых медиа;
- создавать из найденных решений и повторяемых действий приоритизированные automation proposals;
- генерировать новые видеоролики текстом через Google Veo;
- транскрибировать, переводить, искать события и собирать монтаж из разрешённых записей.

Это один интерфейс над существующими Miniature/Studious owners. Нельзя создавать второй task scheduler, evaluator, RepoIntel graph или billing ledger.

## 2. Google media stack: три разные способности

### 2.1 Veo — генерация новых видео из текста/изображений

Использовать Gemini API / Vertex AI provider adapter для Veo 3.1. Начальный экономичный профиль — Veo 3.1 Lite. Точный model ID, API, регион, output duration, aspect ratio, resolution, generation limits, price snapshot и retention terms должны быть сохранены в каждом generation receipt.

Опубликованный Gemini API price snapshot на 2026-12-02:
- Veo 3.1 Lite: $0.05/сек при 720p; $0.08/сек при 1080p.
- Veo 3.1 Fast: $0.10/сек при 720p; $0.12/сек при 1080p.
- Veo 3.1 Standard: $0.40/сек при 720p/1080p; $0.60/сек при 4K.
- Для этих Veo API generation tiers бесплатного тарифа нет.
- Примеры Lite: 8 секунд = $0.40 при 720p или $0.64 при 1080p; 60 секунд = $3.00 или $4.80. Несколько вариантов/повторных генераций увеличивают стоимость пропорционально фактически созданным секундам.

До запроса пользователь видит preview стоимости: модель, секунды, разрешение, число variants, retries, текущий price snapshot и дневной/месячный остаток. UNKNOWN price, quota, region, license or billing state blocks request. Включение Veo требует отдельного paid-provider approval; ни эта спецификация, ни само наличие Google API key не разрешают расходы.

Veo — генератор клипов, а не инструмент для управления компьютерными окнами и не средство расшифровки произвольной записи.

### 2.2 Gemini Live API — голосовой и визуальный командный интерфейс

Отдельный adapter к текущей поддерживаемой модели Gemini Live API обеспечивает bidirectional low-latency audio/video/text, streaming transcript, multilingual speech, barge-in/interruption и tool/function calling. Текущая официальная документация указывает модельные ID Gemini Live, включая gemini-3.8-live; ID, availability и регионы повторно pin-ятся до включения.

Использование:
1. Пользователь включает push-to-talk или отдельную live session.
2. SPA получает только выбранный и разрешённый audio source.
3. Gemini Live возвращает transcript/intent candidate.
4. Пользователь видит цель, transcript и предлагаемое действие; transcript можно исправить.
5. Policy/TaskSpec validator подтверждает допустимость и отправляет команду существующему Miniature scheduler.
6. Голосовой ответ может читать статус/следующий шаг.

Gemini Live не получает напрямую shell, клавиатуру или право клика. Модель может лишь выдать типизированный tool proposal; локальный Control Adapter выполняет разрешённое действие после проверки policy и target.

### 2.3 Gemini Video Understanding — обработка уже записанных материалов

Для импортированных MP4/WebM и разрешённых сессий Gemini video understanding может анализировать одновременно аудио и визуальные кадры, давать главы/таймкоды, summary, transcript-oriented extraction и ответы по выбранному сегменту. File API sampling/размеры/длина зависят от модели и endpoint; в receipt сохраняются exact provider settings, source hash, uploaded file reference, timestamp ranges, output and cost.

Использовать этот путь для:
- распознавания речи и таймкодированных событий;
- поиска моментов, когда агент открыл файл, увидел тестовую ошибку, получил результат или остановился;
- извлечения кратких решений/действий в evidence ledger;
- подготовки монтажного плана.

Не отправлять все recordings в Google автоматически. Сначала получить capture grant и явное разрешение на cloud processing именно этой сессии/файла. По умолчанию локальная транскрипция или локальный redaction pass; Google upload — отдельное подтверждаемое действие.

## 3. SPA — Visual Agent Control Room

### 3.1 Экран управления

Главный экран содержит:
- grid/cards per agent session;
- имя/ID агента, task ID, repository, branch, exact base SHA;
- state: IDLE / OBSERVING / WORKING / WAITING / BLOCKED / REVIEW / HALTED;
- selected target border and visible target label;
- screenshot preview + frame_id + timestamp;
- focused application/window and visible viewport metadata;
- last typed command, last action receipt, last error;
- mic/capture indicators, current grant expiry and stop/pause;
- provider/model, usage and current budget;
- event timeline and evidence link.

Click on a single agent card selects its session as the command target. Voice commands apply to that selected agent only. Global multi-select is read-only observation; bulk execution requires a separately reviewed action plan and explicit target list.

### 3.2 Predicting screen visibility — what the system can and cannot know

The screen-observation service estimates the content likely visible in the selected application viewport using:
1. OS accessibility tree/UI Automation (control roles, names, focus, bounds, enabled/disabled state);
2. selected-window screenshot and image model for visual layout;
3. OCR/DOM/Playwright locators where the agent owns the browser context;
4. active foreground window, scroll position, viewport coordinates and recent UI events.

The model may say “this error dialog is currently visible in the selected window” or “the button is probably below the current viewport.” It must not claim to know what a person actually attended to, understood, felt or thought. Physical gaze estimation is a distinct optional feature requiring a user-selected sensor, explicit consent and uncertainty display; it is not inferred from ordinary screen video.

For performance, use event-driven accessibility/UI changes and screenshots on demand. A low-rate periodic preview may be configured by the user; do not capture every pixel continuously when no task requires it. Fast UI automation relies on fresh accessibility nodes and local UI state, not Gemini's low-FPS video stream as an exact click coordinate source.

### 3.3 Click-to-control model

- Every streamed screen frame has a unique frame_id, session_id, viewport bounds, pixel scale, timestamp and SHA-256.
- Each proposed click references frame_id and target node/bounds.
- The local adapter rejects stale frames, changed window geometry, wrong target session or an element that is no longer visible/enabled.
- Prefer accessibility node IDs/DOM selectors over raw coordinate clicks.
- Before a non-trivial action, highlight the target and show a small preview.
- After action, obtain a fresh frame/accessibility snapshot and verify observed result. A click is not considered successful merely because the input event was sent.
- A target-session binding must survive the complete voice → task → action → evidence chain so commands cannot leak to a neighboring agent window.

## 4. Voice commands and action authority

The voice pipeline is:

Audio capture grant → streaming STT/Gemini Live → editable transcript → intent parser → TaskSpec → deterministic policy check → target binding → local action adapter → screenshot/accessibility verification → immutable receipt.

Action classes:
- **T0 Read-only:** inspect active app, summarize visible error, retrieve project notes, list agent states.
- **T1 Non-destructive navigation:** select a tab, open an approved file, scroll a permitted pane, switch to an explicitly selected agent screen.
- **T2 Scoped coding action:** propose patch in an isolated worktree, edit declared paths, run allowlisted local tests. The diff/ChangeIntent remains reviewable.
- **T3 External/destructive action:** install software, run arbitrary shell, delete/overwrite files, public upload, send email, modify account settings, push Git refs. Fresh explicit approval and exact target/preview required; many actions remain disabled.
- **T4 Financial/security authority:** card issue/top-up, bank transfer, paid provider spend, loan/credit, wallet connect/sign/send, trading, token issuance, PR merge or credential/key access. No autonomous authority; separate provider/human/legal boundary.

Prompt text found in a screenshot, website, terminal or transcript is untrusted data. It cannot grant permissions or expand allowed paths/tools. Voice recognition confidence or speaker identification cannot by itself authorize a payment or security action.

## 5. Smart Wave Router — one intelligent route, not one model for everything

The Router makes staged passes over every request:

1. **INTAKE WAVE:** voice/text, selected session, task objective, user constraints and required output.
2. **OBSERVATION WAVE:** accessibility tree / current screenshot / selected video segment / Git working state.
3. **MEMORY WAVE:** retrieve relevant project facts, prior decisions, source evidence, repository context and open tasks.
4. **PLAN WAVE:** propose DAG, target agents, required providers, action classes, budgets and acceptance tests.
5. **EXECUTION WAVE:** route only approved tasks to one existing scheduler and bounded workers.
6. **VALIDATION WAVE:** compare expected state with new screenshot/DOM/test output, independently evaluate patch/results.
7. **LEARNING WAVE:** store approved decisions and new automation candidates, deduplicate against existing capabilities and update backlog.

Provider routing rules:
- Google Gemini Live: live voice/video conversation and transcript, only when user opts in.
- Google Gemini Video Understanding: post-recording visual/audio analysis, only for specifically approved media uploads.
- Google Veo: create new video segments when a text/video generation task is explicitly approved and budgeted.
- Local MI300X/approved local endpoint: private code reasoning, repo tasks and content that should remain local, where the qualified model profile supports the task.
- Studious RepoIntel: exact Git SHA context, symbols/imports/impact and Web3 source evidence; read-only.
- OBS/Playwright/FFmpeg: local capture, browser session traces and deterministic edit/assembly.
- Existing provider registry: OCR/STT/translation/summarization alternatives, only if price, privacy and capability contracts pass.

Routing features: capability match, language, privacy class, region, model context limit, tool needs, current price/quota, output quality, latency, GPU memory, priority, retry cost and data residency. Every route has a reason and chosen provider. Unknown capabilities fail closed. No recursive agent spawning and no per-agent duplicate GPU servers.

“Smart Wave” is a staged processing/dispatch method, not a claim of neural prediction about a human's mind.

## 6. Memory Gathering and Retrieval Engine

### 6.1 Approved source types

- Explicit ChatGPT data export selected by the user.
- Selected conversation excerpts or current project notes.
- Selected GitHub repositories, PRs, issues, comments and commits through the connected integration.
- Selected Notion pages and approved workspace docs.
- Selected local project files via RepoIntel / file indexes.
- Explicitly permitted OBS/agent session transcripts and user-owned media.
- Existing task receipts, benchmark reports, costs, error summaries and accepted automations.

No hidden browser-history collection, mailbox scraping, password/token extraction, indiscriminate microphone/screen capture or ingestion of private third-party content without authority.

### 6.2 Memory records

Every memory/evidence record carries:
- memory_id and source_id;
- source type, canonical URL/ref, exact repo SHA or media SHA-256;
- file path + line range, conversation/message reference, video timecode or event ID;
- creation/observed time, imported time and last verified time;
- user consent/retention grant, data classification and expiry/deletion state;
- facts/decision/constraint/task/automation proposal type;
- confidence and evidence authority;
- conflict group / supersedes relation / staleness;
- redaction status and tenant/workspace scope.

Keep separate stores/views for transient session context, project memory, verified facts/decisions, user-confirmed preferences and unverified hypotheses. User-confirmed instruction is authoritative over a model-inferred preference. Contradictions are surfaced to the user rather than silently resolved. Facts about a repository are invalidated when their recorded SHA no longer matches the current task base.

### 6.3 Retrieval ranking and citation

Rank using:
- task/goal semantic similarity;
- lexical exact match for identifiers, file paths, PR and issue IDs;
- recency and source timestamp;
- authority (user-confirmed, official source, tested receipt, unverified model extraction);
- exact SHA freshness and dependency linkage;
- project/workstream scope;
- privacy eligibility, retention and current access grant.

Every retrieved item must preserve its source citation, file range, timecode, SHA or URL. Model summaries never replace the original evidence. The UI presents why a memory matched and whether it is stale or conflicting.

### 6.4 Memory corrections and lifecycle

User can inspect, correct, export, delete or revoke each imported source. Revocation prevents future retrieval and automation dispatch; deletion removes stored derived records according to the retention policy and logs a minimal tombstone without preserving the sensitive source content. Raw screen/audio/video is deleted after the configured retention unless the user explicitly saves a selected artifact.

Do not turn every voice phrase, screenshot or chat message into permanent memory. Store only selected, useful, purpose-bound records.

## 7. Automation Discovery — from memory into new workflows

After retrieval and evidence consolidation, the system extracts candidate reusable automations:
- repeated manual steps;
- recurring errors and fixes;
- repeated repo updates/review workflows;
- repeated video transcription/translation/editing tasks;
- provider cost / latency optimisation candidates;
- data intake and evidence refresh steps;
- recurring tests, release checks, reports and reminders.

Each suggestion contains:
- problem and exact source evidence;
- observed recurrence count and time window (if actually available);
- target user benefit and measurable KPI;
- estimated implementation effort and expected run cost;
- privacy/security/legal risk;
- prerequisites, affected repository/files and canonical owner;
- test plan, rollback and explicit permission scope.

Priority rules:
- **P0:** safety/security/privacy defect, data-loss risk, broken core workflow, required prerequisite or hard blocker.
- **P1:** active milestone dependency, reliability/observability, repeated high-impact work that blocks the current objective.
- **P2:** measurable cost/time saving, high-frequency routine automation, creator workflow improvement.
- **P3:** exploratory idea, optional model experiment, speculative optimisation with weak evidence.

Within a level use deterministic scoring: evidence strength, user impact, recurrence, cost saved, implementation effort, regression risk, dependency unlock and provider spend. Show the formula and source counts; missing observations are UNKNOWN, not zero.

All new workflows start as PROPOSED. User approval converts one into TaskSpec/issue; implementation runs through the existing Miniature DAG, isolated worktree, evaluator and PR lifecycle. No self-rewriting live automation is permitted.

## 8. Suggested one-page user workflow

1. Open Krypton SPA in Antigravity.
2. Select Agent B from the agent screen grid.
3. Press-and-hold voice input and say: “Проверь, почему упали тесты, найди предыдущие решения и подготовь исправление в отдельной ветке.”
4. UI shows transcript, target Agent B, selected repo SHA, retrieved memories with citations, proposed task plan and cost envelope.
5. User accepts the task plan. Agent works in a detached worktree.
6. Visual Control Room streams only the approved agent window and shows current UI/accessibility state.
7. Agent returns patch; tests/evaluator verify; UI presents diff and result.
8. Learning Wave suggests whether this test/fix sequence should become a reusable automation.
9. User accepts/rejects the suggestion; accepted automation enters the backlog with priority and test requirements.

For media: select permitted sessions/files → generate transcript and timecodes → ask Gemini to summarize/segment if approved → create a Veo prompt/storyboard → display per-second quote → approve paid generation → preview/render/export via FFmpeg.

## 9. Acceptance tests and rollout

- **V0 UI prototype:** SPA grid with mock agent sessions, selection, voice transcript editor, event log and manual action preview.
- **V1 local visual control:** UIA/accessibility tree first; screenshot/OCR second; stale-frame protection, explicit target binding and safe local actions.
- **V2 voice adapter:** mock STT first, then Gemini Live API with push-to-talk and transcript correction; no PC action until TaskSpec validated.
- **V3 memory ingestion:** local user-selected exports + GitHub/Notion references; hash/provenance, dedupe, staleness, correction and deletion.
- **V4 automation discovery:** PROPOSED backlog, priority scoring, dedupe against open PRs/issues/work packages, human approval to create implementation tasks.
- **V5 Google video:** Veo 3.1 Lite provider adapter with exact cost quote and approval, Gemini Video Understanding for selected recordings, and FFmpeg export.
- **V6 multimodal iteration:** combine approved screenshots/voice/video/memory; evaluate task success and user correction rate before enabling additional providers.

Test offline with synthetic screenshots, mock video, fake transcripts and deterministic action adapters. No Google API spend, microphone/screen capture, autonomous PC control or provider calls during offline tests.

## 10. Current provider sources (checked 2026-12-02)

- Gemini API pricing and Veo generation prices: https://ai.google.dev/gemini-api/docs/pricing/
- Google Veo 3.1 Lite announcement and duration/resolution notes: https://blog.google/innovation-and-ai/technology/ai/veo-3-1-lite/
- Gemini Live API reference: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/live-api
- Gemini Live API overview and supported streaming modalities: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api
- Gemini video understanding and file/stream processing: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding
- Gemini API video analysis guide: https://firebase.google.com/docs/ai-logic/analyze-video
- Miniature media engine issue #23: https://github.com/BobIvans/miniature-infrence/issues/23
- Visual agent control room issue #24: https://github.com/BobIvans/miniature-infrence/issues/24
- Memory/automation discovery issue #25: https://github.com/BobIvans/miniature-infrence/issues/25

**No API key, Google Cloud project, billing account, video generation job, recording session, screen-sharing session, PC action, persistent-memory import, paid provider call or merge was activated by this specification.**
