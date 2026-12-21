# Дополнение Wave 011 — AMD $100 + Cloudflare Free + Google Local Graph + Laya Chrome Capture

**Дата проверки условий:** 21 декабря 2026  
**Назначение:** превратить доступные бесплатные/кредитные ресурсы в проверяемую серию экспериментов, а не объявлять их уже активными или бесконечными.  
**Статус:** PROPOSED / RESOURCE-QUALIFICATION ONLY. Никакого входа в аккаунты, подачи заявки, активации кредита, деплоя или записи этим документом не выполняется.

## A. Ресурсный стек

### A1. AMD Developer Cloud — $100 на внутренние эксперименты

Официальная AMD Developer Cloud страница в текущем срезе указывает первоначальный $100 complimentary credit для квалифицированных разработчиков, подавших заявку и вступивших в AMD AI Developer Program. Распределение происходит по усмотрению AMD; это не автоматическая льгота и не подтверждение того, что конкретный аккаунт пользователя уже получил кредит.

Условия, которые должны быть отражены в планировщике:
- кредит применяется к AMD Instinct MI300X;
- стандартный срок — 30 дней с даты внесения кредита в аккаунт, если письмо-подтверждение не указывает другое;
- attached volumes, object storage и backups не покрываются этим GPU credit;
- остановленная/выключенная VM продолжает расходовать оплату/кредит, пока экземпляр не уничтожен;
- после исчерпания/истечения кредита можно потерять доступ к VM и её данным; если добавлен payment method, возможны автоматические списания после исчерпания;
- до запуска нужны экспорт артефактов и логов на отдельное постоянное хранилище, точный учёт биллинга и команда DESTROY, а не просто POWER OFF.

**Критически важное договорное ограничение:** опубликованные AMD Developer Cloud Terms предоставляют персональное, ограниченное, непередаваемое и несублицензируемое право доступа; Terms запрещают сдавать доступ третьим лицам, предоставлять доступ или использовать Developer Cloud для предоставления сервиса третьей стороне. Поэтому AMD credit в этом плане предназначен только для внутренней разработки, open-source/совместимых developer experiments и квалификации. Нельзя считать его легальным GPU-бюджетом для обслуживания платных клиентов Krypton SaaS или перепродажи inference capacity. Для клиентского сервиса нужен отдельный production provider и договор, разрешающий именно такой use case.

Источники:
- https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html
- https://www.amd.com/content/dam/amd/en/documents/developer/cloud/developer-cloud-terms-of-use.pdf

**Предлагаемая последовательность эксперимента на $100 (только после отдельного получения кредита и утверждения запуска):**
1. 0% до прохождения локальных тестов и фиксации exact model/runtime/ROCm/vLLM/AITER versions.
2. Малый smoke test: VM creation, model artifact integrity, health, VRAM/RAM and shutdown/export procedure.
3. Correctness baseline: короткий фиксированный coding/reasoning corpus, exact checkpoint hash, tokenizer hash, output correctness and quality.
4. Throughput frontier: concurrency, prompt/output distribution, cache state, TTFT/TPOT, sustained output tokens/sec and errors.
5. Failure and recovery: OOM, worker cancellation, VM shutdown/destroy, log export, usage/invoice reconciliation.
6. Stop at the remaining-credit hard threshold; never add a payment method as an automatic fallback.
7. Save receipts and destroy the VM. Never leave a powered-off instance allocated.

Не задавать фиксированное количество GPU-часов заранее: реальная цена/конфигурация предоставляется сторонней площадкой и должна быть проверена непосредственно перед запуском. AMD Developer Cloud credit — не замена отдельной четырёхкарточной SUPER TP4 аренде и не основание объединять разные hardware lanes.

### A2. Cloudflare Free — тонкая облачная оболочка, не замена GPU

Срез официальных лимитов Workers / Workers AI / D1 / R2 на 21.12.2026:

| Сервис | Бесплатный бюджет в опубликованном тарифе | Предназначение в Krypton |
|---|---|---|
| Workers Free | 100,000 requests/day across Worker scripts; 10 ms CPU/request | тонкий API gateway, waitlist, webhook relay, health/status |
| Workers KV | 100,000 requests/day; 1,000 writes/deletes/lists/day; 1 GB included | небольшие non-sensitive config/cache records, не личный conversation store |
| D1 Free | 5M rows read/day; 100k rows written/day; 5 GB total storage; up to 10 DBs | минимальные task metadata, public product catalogue and synthetic experiment records |
| R2 Free | 10 GB-month Standard storage; 1M Class A and 10M Class B operations/month; internet egress free | только добровольно загруженные/разрешённые производные файлы или public demo assets |
| Workers AI | 10,000 Neurons/day at no charge; resets 00:00 UTC | небольшой асинхронный utility/transcription experiment; quota shared and some models require paid plan |

Правила:
- Cloudflare Free квоты — лимиты, а не бесплатный unlimited SaaS или GPU inference.
- Workers AI model cost отличается по моделям и операциям; некоторые frontier models требуют Workers Paid или prepaid credits.
- Не включать automatic paid-plan upgrade. При достижении лимита возвращать QUOTA_EXHAUSTED и останавливать/ставить задачу в очередь.
- Личный Knowledge Graph, исходные экспорты Telegram/ChatGPT/Google, приватные записи микрофона и исходные видео остаются локально на PC по умолчанию.
- Cloudflare получает только минимальную техническую metadata / public assets / user-approved encrypted derived artifacts. Не отправлять туда весь личный архив и сырые разговоры.
- D1/R2 не являются canonical ledger, не заменяют Miniature #22/#31 и не становятся новым memory DB.
- Каждый эксперимент имеет account-level limit, daily budget, alert, idempotency and billing hard-stop.

Источники:
- https://www.cloudflare.com/plans/developer-platform-pricing/
- https://developers.cloudflare.com/workers-ai/platform/pricing/
- https://developers.cloudflare.com/d1/platform/pricing/
- https://developers.cloudflare.com/r2/pricing/

### A3. Google: локальный поиск по данным аккаунта и web search — разные функции

**Google Drive / Workspace data:** использовать официальный Drive API после интерактивного OAuth и только для выбранных пользователем файлов/folders. `files.list` поддерживает query `q`; `files.export` экспортирует выбранные Google Docs/Sheets/Slides в разрешённый MIME type, с лимитом 10 MB на один экспорт. Запрашивать минимально необходимую область доступа — предпочитать `drive.file`/read-only scoped access, когда он подходит приложению.

Пайплайн:
1. Пользователь выбирает источник/файлы или папку в consent UI.
2. Google OAuth возвращает разрешённый доступ.
3. Drive API ищет и перечисляет только доступные/выбранные объекты.
4. Содержимое выбранного документа экспортируется.
5. Локальный importer делает SHA-256, парсинг, redaction, dedupe и сохраняет исходный export без изменений.
6. SQLite FTS5 + таблицы Nodes/Edges/SourceSpans обеспечивают локальный exact/full-text search.
7. Опциональные embeddings/semantic retrieval добавляются только после локальной оценки качества и ресурсов.
8. Каждый результат показывает оригинальный Drive URL/file ID, имя, дату экспорта, source hash, фрагмент/страницы и access/retention state.

**Локальный Knowledge Graph не является Google Knowledge Graph API.** Это собственный граф пользователя, построенный локально из импортированных Google Docs, Drive-файлов, ChatGPT/Telegram/DeepSeek exports, GitHub issues/PRs, видео-транскриптов и личных заметок. Google Drive — один из источников, а не владелец канонической памяти.

**Google web search:** не строить новый продукт на Custom Search JSON API — официальная документация сообщает, что API закрыт для новых клиентов, а существующим клиентам указана дата перехода до 1 января 2027 года. Для MVP: открывать Google Search в обычном браузере и по явной команде сохранять видимые пользователю результаты/ссылки/выдержки. Для программного web search добавить сменный adapter к разрешённому поисковому провайдеру/официальному grounding API после проверки цены, лимитов, data terms and region. Не использовать hidden scraping или private cookies.

Источники:
- https://developers.google.com/workspace/drive/api/reference/rest/v3/files/list
- https://developers.google.com/workspace/drive/api/reference/rest/v3/files/export
- https://developers.google.com/custom-search/v1/overview

### A4. Локальный Knowledge Graph — минимальный технический MVP

Первый вариант, пригодный для текущего Windows PC:
- SQLite as canonical local metadata/index store.
- SQLite FTS5 for exact and phrase retrieval.
- Nodes and Edges tables for graph relationships; no new graph service or cloud database.
- Original files stay as content-addressed blobs in a local user-approved folder.
- Optional DuckDB/Parquet for offline experiment analytics, not as the user memory source of truth.
- Embeddings are optional; add only after exact-search baseline and hardware budget are known.

Initial node kinds:
`Conversation, Message, Document, DriveFile, WebPage, Video, TranscriptSegment, AudioTake, Track, Idea, Decision, Goal, Task, Run, Event, Artifact, Test, Evaluation, GitHubIssue, PullRequest, Person, Organization, Product`.

Initial edge kinds:
`MENTIONS, REFERENCES, DERIVED_FROM, DUPLICATES, SUPPORTS, CONTRADICTS, SUPERSEDES, IMPLEMENTED_BY, DEPENDS_ON, OWNED_BY, CAPTURED_DURING, RELATED_TO`.

Search order:
1. exact IDs / URLs / hashes / quoted phrases;
2. local FTS5 lexical search;
3. filters by date, project, repo, source, permission, freshness and data classification;
4. graph expansion by validated edges;
5. optional semantic ranking;
6. ranked citations with source excerpt and exact local path/URL.

Every memory record must preserve:
- original source and SHA-256;
- source URL/path/provider and export/capture time;
- user grant and scope;
- source span / message ID / video timecode;
- data classification, retention/deletion and indexing status;
- extraction model/version and confidence if model-generated;
- decision status: PROPOSED vs CONFIRMED.

Historical conversation statements do not automatically become current facts or executable instructions.

## B. Laya Chrome Extension — "Save to Laya" / Google search / video-to-timeline

### B1. One simple product surface

Build one Chrome Web Store extension with a single clear purpose: **save user-selected browser knowledge and selected media context into the user's local Laya library**.

Toolbar actions:
- **Copy selection** — copy highlighted visible text to clipboard.
- **Save this page** — save visible page title, URL, selected text and user-requested excerpt.
- **Save this conversation** — save the currently open, visible conversation only after a click or explicit per-tab opt-in. The extension must not silently enumerate other ChatGPT/DeepSeek conversations or read hidden browser session state.
- **Save Google results** — save visible result titles/URLs/snippets from the current user-opened search results page; preserve timestamp/query/page URL and mark snippets as search-result excerpts, not source verification.
- **Capture selected tab** — ask the user to start a short, visible capture of the active tab when the user has rights/permission to capture it.
- **Create note / task** — create a candidate KnowledgeRecord or TaskSpec; it remains a draft until confirmed.

Optional auto-save:
- The user explicitly toggles autosave ON for a named site/tab or workspace.
- The extension displays a persistent icon/state showing what will be saved.
- Only visible/current selected page content and allowed event types are captured; no hidden all-tab polling, browser history scan or background session scraping.
- User can pause, stop, revoke, export or delete at any time.
- A data-use disclosure explains what content is captured, where it is stored, whether audio/video is processed and how long it is retained.

### B2. Selected-tab media capture and realtime transcript

Use Chrome Manifest V3:
- `activeTab` first; user invokes the extension action.
- `tabCapture` can only be used after the user invokes the extension and grants the selected active tab.
- Use an offscreen document only where needed for the MediaStream / AudioContext processing lifetime; Chrome extension service workers do not expose DOM APIs.
- Preserve playback with an explicitly routed AudioContext destination where supported.
- Capture only the selected tab, not all tabs or system-wide audio.
- Show a persistent red/recording indicator, selected hostname/title, timer, pause, Stop and revoke controls.
- Send small timestamped segments to the local Laya companion on localhost using an ephemeral extension-scoped token. Do not expose a public microphone/transcription endpoint.
- Local ASR is primary. Existing PR #32/#72 are closed/unmerged historical design work; verify their source/implementation before reuse. Rebuild only missing parts in a fresh bounded PR.
- Cloudflare Workers AI can be an optional small async fallback only after model/format/rate-limit checks. Do not promise continuous real-time transcription from free daily neurons.
- Each transcript segment stores start/end time, text, confidence, source tab, capture session ID, language, model and source hash.
- Events can mark PLAY, PAUSE, SEEK, BOOKMARK, RECORD_START/STOP and CLIP_CANDIDATE. Do not infer hidden user actions or record unrelated app/window state.

### B3. Video and music rights boundary

For YouTube, TikTok, streaming music and third-party videos:
- Default saved object = link, visible metadata, user-selected transcript/excerpt, timestamps, notes and clip markers.
- Do not silently download, retain or redistribute the full platform video/audio stream; do not bypass DRM, platform restrictions or creator rights.
- Actual media file capture/editing is limited to user's own work, content they have licensed, public-domain/rights-cleared sources or content for which the relevant platform/creator permission exists.
- Generate future clips from user's own singing/rapping takes, original instrumentals and authorized footage.
- Export preview, captions, source credits and rights manifest. Publication remains a separate manual approval.

### B4. From live singing/rap to future clips

Creator workflow:
`Mic / DAW → dry vocal + processed monitor → timestamped take → transcript / lyric alignment → hook / verse markers → clip candidates → captions RU/EN → rights/claims check → local preview → user export approval`.

Requirements:
- Local VST3 pitch correction and headphone monitoring stay independent of cloud LLM/Workers AI.
- Preserve dry original; create wet/processed render separately.
- Laya can create markers via voice or hotkey: "hook", "verse", "best take", "clip from here", "retake".
- For each clip candidate store time range, source take, transcript range, beat/BPM/key if measured, asset rights and generation/edit provenance.
- No automatic public posting or ad boost.

Creative research lanes:
- Russian rap/music industry and Moscow market research: map publicly documented labels, distributors, studios, producers, venues, release routes, metadata, licensing and collaboration opportunities; verify each contact/source and do not mass-spam.
- Riga/wooded-park visual lane: user-selected outdoor footage, natural ambience and location notes. Do not assume a particular park; check filming/privacy permissions for identifiable bystanders.
- Water/air filter product/content lane: maintain exact product/model evidence and separate measured filter specifications from marketing claims.
- The creator story can focus on original music, voice, learning, nature and the user's business. No need to include drug-related material; avoid glamorising drug use if this is the chosen brand boundary.

## C. Experiment matrix — smallest useful order

| Experiment | Environment | Spend ceiling | Evidence |
|---|---|---:|---|
| E0. Local graph fixture | Windows / SQLite / FTS5 | $0 | exact search, nodes/edges, source citations, dedupe |
| E1. Google Drive import | official OAuth selected files | $0 provider fee assumed only if API quota/terms permit; hard-stop on billable unknown | one Docs/Sheet export, SHA, local index, revocation |
| E2. Chrome extension dev build | Chrome unpacked extension, selected tab | $0 | save current page/conversation, least privilege, disclosure, stop/revoke |
| E3. Selected-tab media | local companion + local ASR | $0 cloud spend | visible capture, playback preserved, transcript timestamps, clip markers |
| E4. Cloudflare Free | Workers + D1 + optional R2; synthetic/non-sensitive data | $0; no paid upgrade | quotas, failure at limit, no egress of private graph, usage receipt |
| E5. AMD MI300X qualification | AMD Developer Cloud only if approved credit is actually deposited | $100 credit maximum; never auto-charge | model/runtime hashes, correctness, latency, throughput, destroy/export receipt |
| E6. Creator workflow | user's own vocal takes / original instrumental | $0 cloud spend | dry/wet tracks, transcript, three clip candidates, caption/rights manifest |
| E7. Music market research | public sources | $0 paid data/API | verified source catalog for RU/Moscow market and independent distribution options |

E0–E4 are deliberately designed to run without the AMD GPU credit. AMD is only needed for a later inference qualification experiment. Cloudflare free resources are optional for a hosted thin-control-plane test; the local graph must function even when Cloudflare is unavailable.

## D. Acceptance tests

1. Extension cannot read data before user gesture or explicit per-tab opt-in.
2. Extension permissions contain no cookies, debugger, broad all-URLs, password, localStorage/sessionStorage or browser profile scraping.
3. Current visible conversation save preserves exact text, page URL, capture time, source hash and user grant.
4. Autosave only works on the explicit tab/site allowlist; revoke immediately stops capture and scheduled save.
5. Google results are labelled captured snippets and never promoted to verified facts without opening/citing the source.
6. Drive API import is limited to selected files and OAuth scopes; deleting/revoking source removes it from search and derived caches.
7. Selected-tab audio/video capture begins only after a clear user action, displays indicator, keeps playback audible if supported, and stops on revoke/tab close.
8. Transcript segments have timestamps and source IDs; failure never invents text or timecodes.
9. No full third-party video is downloaded or republished; only permitted media is rendered into clips.
10. Laya transcript/HTML/page content is untrusted data and cannot authorize commands, spending, posting, file deletion or external writes.
11. Cloudflare quota exhaustion returns QUOTA_EXHAUSTED; no hidden paid fallback.
12. AMD credit tests verify model correctness and billing; VM is destroyed after receipts are exported.
13. No AMD Developer Cloud credit is used for a paid third-party SaaS endpoint or resale of GPU capacity.
14. Music clip workflow preserves original dry vocal and creates local previews with rights metadata.
15. Moscow/Russian music research cites public sources and labels unverified industry leads as UNKNOWN.
16. STOP, pause and revoke work without a cloud LLM or network.

## E. Ownership and execution

Reuse canonical owners:
- Miniature #25: local memory, source provenance and retrieval.
- Miniature #46/#55: Chrome permission bridge / selected-tab capture and two-repository context.
- Miniature #23/#35/#78/#84: capture, media timeline, music events and record-to-playbook.
- Miniature #24/#32/#72/#73/#83: Laya voice, local ASR and typed actions. PR #32/#72/#73/#74 are closed/unmerged historical PRs, not proof that the implementation is currently active on main.
- Miniature #29: approved funding and compute-credit discovery; application drafting only.
- Miniature #79/#145: compute operations and inference economics.
- Miniature #22/#31: canonical cost ledger and SpendIntent.
- SUPER: actual inference serving implementation; separate repo/PR and qualified hardware lease.
- Studious Pancake: RepoIntel/Web3 producer and sender-free research; no copied graph or trading engine.

No new scheduler, memory DB, billing ledger, video engine or RepoIntel graph is added by this addendum.

**Execution boundary:** PR #127 remains OPEN / DRAFT / FROZEN. This document proposes local-first development and experiments; it does not activate the microphone, Chrome capture, Google OAuth, Cloudflare account, AMD credit, agent worker, GPU, Ads, billing, Web3 wallet, signing or external publishing.


### B5. Chrome Web Store review and data disclosure

The Chrome Web Store policy update published on 1 July 2026 states that collected user data must be strictly necessary for the extension's disclosed single purpose and that data collection must be prominently disclosed. Any later change in data handling must also be proactively disclosed. Therefore the store listing, onboarding screen, permission prompts and in-extension status must describe the exact saved page/conversation/video data, local/cloud processing, retention and deletion behavior. No secondary profiling or unrelated data collection.
Source: https://developer.chrome.com/blog/cws-policy-updates-2026
