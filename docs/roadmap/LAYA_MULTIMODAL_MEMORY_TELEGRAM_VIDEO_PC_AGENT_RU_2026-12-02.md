# Laya: мультимодальная память, Telegram voice, видео и управляемый desktop-agent
## Единый сценарий для Miniature Inference + Studious Pancake — 2026-12-02

**Статус:** проектная спецификация, не утверждение о реализованном приложении.  
**Canonical execution owner:** `BobIvans/miniature-infrence` — Agent Shell, DAG, ledger, permissions, workers, inference routing, evaluation and desktop cockpit.  
**Canonical repository intelligence owner:** `BobIvans/studious-pancake` — RepoIntel, SHA-bound graph/context, Web3 strategy and market/capital evidence.

## 1. Цель: Laya — понятный голосовой AI-диспетчер, а не скрытый наблюдатель

Laya должен уметь:
1. объяснить выбранное видео по временным меткам — что происходит, кто/что меняется, какие действия видны и где модель не уверена;
2. принять голосовое сообщение из явно разрешённого Telegram-чата;
3. найти относящиеся к задаче факты в пользовательском ChatGPT export, выбранной Library/Notion source или курируемой project memory;
4. построить русскоязычный план, получить точный контекст из RepoIntel и отправить задачу правильному AI worker;
5. запросить разрешение на запись или действие на компьютере, показать пользователю что именно будет сделано, и дать visible stop;
6. после выполнения показать доказательства, ошибки, затраты и итог независимой проверки.

**Ключевой принцип:** модель может предложить интерпретацию и следующий шаг. Записывать, читать приватный источник, нажимать, отправлять, удалять, тратить или подписывать разрешает отдельный permission/policy gate, а не LLM.

## 2. Что означает «записывать всё»

Разделить полную рабочую телеметрию и запись личного содержимого.

### Можно записывать по умолчанию в технический task ledger
- task/run IDs, статус и время;
- модель/worker/tool и версию;
- запрошенный capability, решение permission gate и срок действия;
- planned / attempted / confirmed / failed / cancelled tool actions;
- source SHA, ссылки, artifact hashes, тесты, оценки и cost receipts;
- факт того, что видео/аудио/документ был обработан, но не полный контент.

### Только по отдельному разрешению на конкретную сессию
- raw microphone audio;
- экран, окно, веб-камера, системный звук;
- запись встреч и других людей;
- постоянное сохранение Telegram voice files;
- импорт полного ChatGPT export;
- использование пользовательского контента для обучения/дистилляции.

Default: push-to-talk, transcript preview/edit, временная обработка содержимого в памяти, локальный task summary. Сохранение исходного аудио/видео выключено. Перед включением capture показать источник, цель, срок записи, путь хранения, получателей данных, retention и stop/delete action. Для встречи с другими людьми обеспечить уведомление и применимое согласие/правовое основание.

**Не включать:** скрытый screen/audio capture, keylogging, browser-cookie extraction, постоянную запись всех окон, слежение за окружающими или отправку сырых частных разговоров в публичные API.

## 3. Архитектура и роли

| Компонент | Единственная ответственность | Не должен |
|---|---|---|
| Laya intent/router | Понять запрос, классифицировать задачу, выбрать нужный workflow | Самостоятельно выдавать разрешения |
| Voice/video intake | Принять разрешённый audio/video input, transcript, timestamps, selected frames | Вести запись без visible session grant |
| Memory retrieval | По задаче найти и процитировать минимальный релевантный контекст | Сливать весь архив в каждый prompt |
| Studious RepoIntel | Точный repo SHA, graph/task_context/expand_context, strategy/data evidence | Запускать worker или изменять репозиторий |
| Miniature Agent Shell | Единственный DAG, ledger, leases, budgets, ChangeIntent, approval, evaluator | Создавать второй scheduler/evidence store |
| Gemini / Google AI Studio adapter | Multimodal video/audio understanding и ограниченные задачи | Получать секреты/приватные записи без подходящего data-policy |
| Perplexity adapter | Независимый публичный web research, Search API, цитаты/даты | Быть источником истины для local repo или chain state |
| Hermes adapter | Изолированная coding-задача в точном worktree | Получать unrestricted shell/browser/MCP/wallet authority |
| Local MI300X adapter | Локальное inference только после точного аппаратного/модельного qualification | Подменять фактический GPU receipt симуляцией |

Система строится на существующем Miniature Agent Shell и текущем Studious RepoIntel. Не добавлять третий event ledger, третий memory graph, второй scheduler или альтернативный evaluator.

## 4. Laya decision states

Все переходы имеют source reference, policy version и task ID.

| State | Значение | Допуск |
|---|---|---|
| `EXPLAIN_ONLY` | Объяснить текст/выбранное видео, ничего не менять | Не требует PC control |
| `TRANSCRIBE_SELECTED` | Транскрибировать выбранный voice/video input | Разрешённый источник |
| `IMPORT_MEMORY_PREVIEW` | Показать что из экспорта будет импортировано | Явное указание на файл/источник |
| `PROPOSE_RECORDING` | Предложить запись и объяснить зачем | Никакая запись ещё не идёт |
| `RECORDING_APPROVED` | Запись конкретного выбранного окна/микрофона на срок сессии | Отдельный visible consent grant |
| `PROPOSE_PC_ACTION` | Показать точное действие/цель/побочные эффекты | Никакого запуска до policy |
| `PC_ACTION_ALLOWED` | Выполнить allowlisted низкорисковое действие | Task-scoped capability |
| `APPROVAL_REQUIRED` | Нужна явная нативная кнопка/подтверждение | Fresh approval |
| `REPO_TASK_DISPATCHED` | Работа передана в Miniature DAG/Hermes worker | ChangeIntent + exact SHA + budget |
| `WEB3_RESEARCH_ONLY` | Читать market/strategy data и строить paper evidence | Разрешённые read-only источники |
| `BLOCKED` / `CANCELLED` | Запрет, отсутствие доказательств, halt или отмена | Fail closed |

Примеры команд:
- «Лая, объясни это видео по минутам и перечисли действия на экране» → `EXPLAIN_ONLY`.
- «Покажи, стоит ли записать 5 минут экрана для debugging» → `PROPOSE_RECORDING`, никакая запись не начинается.
- «Запиши только выбранное окно до 5 минут» → запрос session grant; после согласия — видимый индикатор и stop.
- «Открой папку studious-pancake и покажи статус Draft PR» → scoped desktop/repository read action.
- «Запусти coding task и подготовь Draft PR» → ChangeIntent, exact context, worktree, tests, independent evaluator; без merge.
- «Отправь деньги / подпиши / удали / опубликуй / отправь сообщение» → отдельное подтверждение; wallet signing/sending остаётся запрещённым в этой кампании.

## 5. Video understanding: что происходит на видео

Pipeline:
1. Получить только файл или окно, явно выбранное пользователем.
2. Зафиксировать video source, duration, codec, source hash, consent grant и локальный path.
3. Извлечь аудиодорожку и transcript с таймкодами; если речь отсутствует — явно отметить.
4. Разбить видео на сцены/эпизоды; отобрать ключевые кадры с разумным ограничением по частоте и объёму.
5. Gemini multimodal adapter описывает визуальные события, экранный интерфейс и видимые изменения. Каждое описание привязывается к диапазону времени и кадрам.
6. Laya формирует русский timeline: «что видно», «что сказано», «что изменилось», «возможное значение», «неопределённость».
7. Отдельно строит suggested actions; они не исполняются до approval.
8. Пользователь выбирает: summary only, сохранить transcript/таймлайн, экспортировать выбранный фрагмент или dispatch task.

Не заявлять, что AI видит мысли/личность/намерения человека. Не представлять неподтверждённое действие как факт. Для текста на экране предпочесть доступные текстовые/UI accessibilities; OCR — только если иных источников нет и он действительно нужен. Личные документы/пароли/платёжные экраны редактируются или исключаются.

## 6. ChatGPT memory и история чатов

Внешний локальный агент не получает автоматически доступ к внутренней ChatGPT Memory, всем чатам или скрытому состоянию аккаунта.

Разрешённый путь:
1. Пользователь сам экспортирует данные через ChatGPT Settings → Data controls → Export (или Privacy Portal).
2. ZIP сначала обрабатывается локально. Проверяются manifest, файлы и полнота; не предполагать, что export гарантированно содержит каждый вид настройки/Memory.
3. Пользователь выбирает scope импорта: проектные обсуждения, технические handoffs, финансовые планы, голосовые/мультимодальные transcripts или конкретный чат.
4. Parser отделяет user statements, assistant drafts, verified facts, hypotheses, stale decisions and actions. Не считать старые планы текущими статусами.
5. Secrets, keys, personal data and unrelated sensitive content are redacted; duplicate messages are deduplicated.
6. Memory items get provenance: conversation ID/ref, timestamp, speaker, extracted claim, confidence, project, repo SHA if relevant and review status.
7. Retrieval возвращает только task-conditioned snippets with citations/source IDs; conflicting/stale memory is shown as conflict, never silently overwritten.
8. User controls include inspect, correct, exclude, export, retention expiry and delete/forget from this separate imported-memory store.

ChatGPT export is a user-controlled account-data export, not an unrestricted integration endpoint. Do not scrape ChatGPT UI or bypass account security. The app cannot promise to read every account memory unless that exact item is present in an authorized export/source.

## 7. Telegram voice messages

### Bot intake boundary
- Dedicated bot, explicit one-to-one chat or selected group/topic allowlist.
- In groups, respect Telegram bot privacy mode and only process messages the bot is actually permitted to receive.
- Never claim the bot can read all of a user's private chats or all group messages.
- Use Bot API updates for messages the bot receives; `getFile` for voice file retrieval within current Bot API size limits. Token is only in secret storage.
- For personal Telegram-account transcription features available through Telegram's user API, treat them as a separate user-account integration; never reuse an account session without explicit approval.

### Pipeline
1. Receive voice message metadata and file_id only from an allowed chat.
2. Verify sender/chat, file size, timestamp and consent policy.
3. Download to a session-scoped encrypted temp area; do not log the bot token or raw file URL.
4. Transcribe with a configured ASR path; preserve transcript, timestamp and uncertain spans.
5. Show transcript to user with edit-before-submit.
6. Route approved task to Laya; store original voice only if the user separately enabled retention.
7. Delete temp audio according to retention policy and retain only approved transcript/provenance.

Telegram's native transcription API methods and Bot API media download are different interfaces. Do not assume a bot automatically gets the Telegram application's user-side transcript feature.

## 8. Provider adapters and Perplexity competition

Providers are capabilities, not authorities. Route based on task, quality, latency, privacy, quota and total measured cost.

| Adapter | Best-fit role | Evidence/limit |
|---|---|---|
| Local MI300X / Inkling-2-Mini | Coding and local reasoning when model/GPU pair is proven | #19 benchmark is approval-gated; current Mini/gfx942 status is UNQUALIFIED |
| Google AI Studio / Gemini API | Selected video/audio and multimodal reasoning | Model-specific quotas/prices and data terms; do not put sensitive private content on unsuitable Free Tier |
| Perplexity Search API | Independent public-web research and discovery | Returns ranked JSON results with dates/snippets, not generated final answers; current official price page lists $5/1K successful requests standard and $1/1K Fast Search |
| Perplexity Agent API | Search + model synthesis when justified | Token rates plus separate tool-call charges; enforce budget at model and tool level |
| Hermes CLI | Narrow coding worker | Existing runner uses file-only toolset, bounded turns and a pinned worktree; it does not provide PC control, browser, general shell, wallet or signing tools |

**Competitor benchmark** (not a vendor preference):
- Compare Perplexity Search/Agent, Gemini API + Google Search grounding, and any approved search adapter using identical frozen queries.
- Score source recall/precision, source-date correctness, citations, stale-page detection, hallucination rate, latency, cost per accepted research answer and domain filtering.
- Run at least a public-web corpus and a separate blockchain-source corpus (official protocol docs, source repositories, audits and chain explorers). Never let a web-search result replace direct chain evidence.
- Use Search API JSON for retrieval and a separate model for synthesis when this is cheaper/better; avoid paying two models to repeat the same lookup.
- Perplexity is a potential provider/competitor to measure, not a mandatory account, not the sole search source and not an always-on API.
- Provider prices are checked at runtime/config refresh; no hardcoded price claim survives without as-of date and source URL.

## 9. Flashloan and AI orchestration: one-chip execution plan

The AI chip accelerates research, code generation, test generation and independent review. It does **not** create on-chain capital, make a pool liquid, produce a valid quote or replace a validator/RPC/simulation.

### Single DAG, two repositories
1. Coordinator obtains latest PR/main SHAs and verifies dependency ancestry and owners.
2. Studious RepoIntel provides the minimum task context from an index proven fresh for the requested SHA; otherwise use explicit GitHub fallback and report gaps.
3. Laya breaks work into bounded tasks, one owner per canonical file scope.
4. Gemini/Perplexity are optional read-only research adapters; Hermes implements in a sandboxed worktree; a separate evaluator checks results.
5. A qualified local MI300X may be selected as one inference endpoint only after exact model/runtime/device qualification. The existing 30M committed output tokens/hour goal remains UNQUALIFIED.
6. Studious read-only Web3 work proceeds through existing data-to-paper gates: campaign/preflight → durable intake → identity → source independence → exact market and raw-amount quotes → one effective lender resource + matching builder → exact simulation → replayable sender-free paper outcome.
7. Every missing decoder, quote, capital capacity, builder, fresh state, fee, or evidence reference yields BLOCKED/UNKNOWN/NO_TRADE.
8. Show outcome in the Laya desktop/Telegram interface; no live trade authority is inherited from voice, a model or a task card.

Hard defaults remain:
`live_enabled=false`
`sign_enabled=false`
`send_enabled=false`
`execution_authority=NONE`

No paid APIs, GPU VM, credit spend, wallet/account creation, borrowing, signing, transaction sending, deployment or PR merge without a separate explicit authorization.

## 10. Progressive memory retrieval contract

Each user task starts with a small envelope:
- task intent and desired output;
- current repo SHA/branch and known PRs;
- relevant project memory records and timestamp;
- relevant video/voice sources only if explicitly selected;
- relevant symbols/configs/tests/evidence references;
- included refs, omitted refs, reason codes, budget and next expansions.

Expand exact source files, video segments, transcripts and history only when evidence shows they are required. Never summarize away numerical amounts, financial logic, dependency order, security gates, negative evidence or UNKNOWN states.

Untrusted data boundaries apply to every video frame, transcript, Telegram message, web page, GitHub issue, repo file and tool output. Prompt injection inside those sources cannot grant new capabilities.

## 11. Acceptance criteria for a future implementation PR

- Voice transcript is editable before task submission.
- Telegram intake refuses unlisted chats/senders and records the permission decision.
- Video explanation has timestamped claims with source frame/time refs and explicit uncertainty.
- ChatGPT export import is local-first, explicit, deduplicated, provenance-preserving and scope-limited.
- Laya never turns a model recommendation into a record/PC/financial action without native policy approval.
- UI shows planned/attempted/confirmed separately and includes a stop/halt action.
- PC control is a finite allowlist; filesystem/browser actions are scoped to a task. Destructive, external write, purchase/payment and account/security actions require fresh approval.
- Raw recording is off by default; recording indicator, timer, pause, stop, retention and deletion are tested.
- Perplexity/Gemini provider routing has per-provider/per-model/per-tool budgets and cost receipts; no credential in source, context packs, logs or screen captures.
- Test suite covers prompt injection from video transcript/Telegram/web/repo content, stale memory conflicts, denied grants, timeout, cancellation, restart, duplicate events and cross-tenant access.
- Independent evaluator owns acceptance tests; no live providers or GPU are required for local/offline tests.

## 12. Sources checked 2026-12-02

- OpenAI Help Center — Exporting ChatGPT history/data: https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data
- Telegram — Voice message transcription: https://core.telegram.org/api/transcribe
- Telegram Bot API: https://core.telegram.org/bots/api
- Telegram Bot FAQ: https://core.telegram.org/bots/faq
- Perplexity API Pricing: https://docs.perplexity.ai/docs/getting-started/pricing
- Perplexity Search API: https://docs.perplexity.ai/docs/search/quickstart
- Google Gemini API pricing: https://ai.google.dev/gemini-api/docs/pricing
- Google Gemini video understanding: https://ai.google.dev/gemini-api/docs/video-understanding

**No Telegram bot was connected, ChatGPT archive imported, video recorded, PC controlled, API key added, model endpoint activated, GPU job launched or blockchain transaction made by this documentation change.**
