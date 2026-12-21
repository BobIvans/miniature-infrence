# Krypton — переносимый handoff беседы: Capture, Voice, Agent OS, Creator Studio, Web3 и Compute

> **Назначение:** переносимый контекст проекта для продолжения работы в новом или старом чате ChatGPT/Codex без необходимости заново объяснять историю решений.
>
> **Срез:** 21 декабря 2026 года (Europe/Riga).
>
> **Основной portfolio super-repo:** [BobIvans/miniature-infrence](https://github.com/BobIvans/miniature-infrence).
>
> **Связанные проекты:** [studious-pancake](https://github.com/BobIvans/studious-pancake), Krypton One Click Context, Desktop Companion, Creator Studio / Music Waves.
>
> **Статус:** документация и согласование архитектуры. Этот файл не разрешает запуск GPU, workers, платных API, deployments, автоматической торговли, скрытой записи или действий с пользовательскими аккаунтами.

---

## 0. Как использовать этот файл в новом чате

Сначала прочитать этот файл и затем проверить актуальные GitHub PR/ветки и связанные документы. Этот handoff — навигация и сжатая история решений, а не замена исходным PR, репозиториям, исходному видео и официальным источникам.

### Готовый prompt для продолжения

Скопировать в новый чат:

> Мы продолжаем разработку Krypton. Сначала прочитай файл docs/handoffs/KRYPTON_CONVERSATION_HANDOFF_2026-12-21_RU.md в репозитории BobIvans/miniature-infrence, затем проверь связанные PR и документы, на которые он ссылается. Сохраняй разделение между подтверждёнными решениями, текущим состоянием репозитория и предлагаемыми идеями. Не проси меня повторять уже известный контекст. Основная задача: довести One Click Context + Desktop Companion + OBS capture + Universal Library + голосовое управление Hermes + безопасные code/browser automations до сквозного работающего MVP. Miniature Inference остаётся управляющим/control plane; Cloudroom рассматривается как сменный runtime/sandbox adapter; Studious Pancake остаётся Web3 market intelligence и flashloan research/paper-shadow репозиторием. Не менять frozen execution state без отдельного GoalContract и разрешения. Не запускать платные API, GPU, workers, deployments, запись, wallet actions или mainnet transactions без необходимых подтверждений. Перед изменениями проверь текущее состояние GitHub и сначала предложи минимальный безопасный PR.

### Правило обновления handoff

После важных решений дополнять разделы «Текущее состояние», «Решения», «Открытые вопросы» и «Следующие действия». Не переписывать исходные архитектурные основания молча: сохранять историю решения и причину изменения. Старые или отклонённые идеи архивировать со статусом, а не удалять.

---

## 1. Единая цель продукта

**Krypton — Personal AI Operating System:** единая среда, где пользователь может:

1. Записывать экран/окна/голос на своём компьютере по явной команде.
2. Отправлять записи, скриншоты, транскрипты, браузерный контекст и кодовые логи в собственную библиотеку на сайте.
3. Искать по старым разговорам, видео, действиям, файлам, репозиториям и решениям.
4. Управлять агентами голосом и через One Click Context в Chrome.
5. Безопасно запускать browser automation, локальный код, тесты, PR и повторяемые workflow.
6. Генерировать видео, клипы, субтитры, музыку, рекламные материалы и локализованные версии.
7. Подключать специализированные AI apps, модели, локальные и облачные worker nodes.
8. Исследовать Web3, smart contracts, DEX liquidity, DeFi и flashloan opportunities через отдельные контролируемые workflows.
9. Сохранять знания и доказательства выполнения так, чтобы результаты не зависели от одной модели или одного провайдера.

**Главный UX:** одна кнопка/панель Chrome и голосовая команда. **Главный принцип реализации:** одна связанная платформа, но отдельные безопасные компоненты с чёткими границами ответственности.

Не строить отдельные несвязанные продукты и не пытаться реализовать внутри расширения весь execution/runtime/storage stack.

---

## 2. Главная архитектура

### 2.1 Канонический поток

Chrome Side Panel / Voice → Desktop Companion / Browser Bridge → Ingestion API → Universal Context Vault → Miniature Inference Control Plane → Agent Runtime / Tools → Evaluator → Website Dashboard.

### 2.2 Компоненты и владельцы

| Компонент | Ответственность | Не должен становиться |
|---|---|---|
| **One Click Context — Chrome Extension** | Пользовательский capture, текущая страница/выделение, вкладки по разрешению, быстрый запуск записи/агента, отображение статуса | Полноценным control plane, хранилищем секретов или способом скрыто читать cookies |
| **Desktop Companion** | OBS control, screen/audio capture, локальные файлы, Native Messaging, action broker, локальные worker nodes | Скрытым keylogger/stealth recorder или процессом с неограниченными правами |
| **Krypton Website / Dashboard** | Авторизация, проекты, Library UI, поиск, playback, workflow editor, billing, настройки доступа | Единственным местом хранения всех больших media blobs |
| **Universal Context Vault** | Файлы, транскрипты, диалоги, события, знания, ссылки на источники, версии и экспорт | Непроверенным DOM dump или неаудируемой памятью модели |
| **Miniature Inference** | Goal authority, Task DAG, event ledger, scheduler, model routing, budgets, policy, evaluator, STOP | Ещё одним отдельным агентом без контроля и полномочий |
| **Hermes Agent** | Один из основных agent harness: tool use, voice/task workflows, memory skills и взаимодействие с инструментами | Владельцем всей платформы, GitHub credentials или произвольного Chrome-профиля |
| **Cloudroom** | Кандидат на локальный/облачный coding runtime и sandbox adapter | Единственным источником истины для памяти, задач и прав |
| **Creator Studio / Music Waves** | Video ingest, editing, rendering, music, subtitles, ad creatives, publication workflows | Неконтролируемым автопубликатором чужого контента |
| **Studious Pancake** | Web3 market intelligence, flashloan research, liquidity/strategy data, simulation и paper/shadow evidence | Общим хранилищем пользовательской памяти или главным SaaS scheduler |
| **Super Repo / Krypton portfolio** | Архитектурные решения, product roadmap, handoffs, интеграции и связанные PR | Замещением специализированного кода каждого проекта |

### 2.3 Event-driven control plane

Предпочтительный процесс — события, а не polling каждого агента:

1. Worker публикует событие: старт, diff, test, ошибка, блокировка, завершение, расход ресурсов.
2. Deterministic Event Processor проверяет schema, idempotency key, sequence, hash, budget и права.
3. Состояние задачи и граф знаний обновляются.
4. Scheduler принимает действие: продолжить, запросить уточнение, повторить, отменить или направить evaluator.
5. Системные и опасные действия проходят policy gate; критичные действия требуют human approval.
6. Внешний STOP прерывает выполнение независимо от очереди.

Ключевые объекты графа знаний:

AIM → TOPIC → IDEA → FUNCTION → TASK → RUN → EVENT → ARTIFACT → TEST → EVALUATION → DECISION.

KV/cache/resource policy из предыдущих архитектурных обсуждений: GPU HBM → CPU DRAM → NVMe, с учётом повторного использования/частоты доступа; не загружать один и тот же контекст без необходимости.

---

## 3. One Click Context: текущее наблюдение и исправления

В этой беседе пользователь прикрепил запись экрана 20261221-0109-17.8334292.mp4 (ориентировочно 2:25, 1080p, 30 FPS, около 160 MB). В кадрах видна боковая панель One Click Context.

**Это исходное вложение беседы; само видео в Git не помещено.** Большие видео и потенциально приватные screen recordings не следует добавлять обычным Git commit. Хранить их в пользовательском media storage, Git LFS или отдельном согласованном архиве.

### 3.1 Наблюдавшиеся признаки в интерфейсе/логе

- Agent not launched.
- DOM_CAPTURE_UNVERIFIED.
- Около 3 785 записей и 246 862 байта извлечённых данных.
- SINGLE_TOP_TO_BOTTOM_SCAN.
- Контейнеры сообщений не распознаны.
- Возможны конфликты порядка сообщений и отсутствующие уникальные IDs.
- Полнота серверной истории ChatGPT не подтверждена.
- По одной только записи нельзя утверждать, что весь архив диалога выгружен или сохранён.

В прикреплённой записи средний уровень аудио был очень низким (ориентировочно −38,5 dBFS, peak около −25,9 dBFS). Полная транскрипция звука в этой беседе не выполнялась. Проверить настройки микрофона и системного audio mix отдельно.

### 3.2 Статусы доверия для источников

Использовать отдельные состояния происхождения:

- VERIFIED_EXPORT — официальный экспорт пользователя, структура и контрольные суммы проверены.
- USER_CAPTURED — содержимое сохранено явным пользовательским действием.
- DOM_PARTIAL — извлечена только часть открытой страницы.
- DOM_UNVERIFIED — полнота/порядок/структура не подтверждены.
- NEEDS_REVIEW — конфликт идентичности, последовательности или содержимого.
- PROCESSING / PROCESSED / FAILED — состояние pipeline обработки.

Не называть DOM_UNVERIFIED полной библиотекой истории. Не удалять одинаковый текст как дубликат без сохранения отдельных событий: два одинаковых сообщения могут быть разными действиями. Если уникального source ID нет, использовать fingerprint только как candidate duplicate signal, сохраняя исходные строки и provenance.

### 3.3 Правила исправления

1. Сначала зафиксировать один источник правды для каждого source artifact.
2. Сохранять source_id, capture_id, conversation_id, message_id (если он действительно предоставлен источником), sequence, timestamps, URL и hash.
3. Сопоставлять DOM-порядок с исходным экспортом, не угадывать отсутствующие сообщения.
4. Отделить raw capture от нормализованной версии.
5. У каждого сообщения должна быть ссылка на оригинальный артефакт и transformation version.
6. Показывать пользователю coverage, ошибки и неуверенность.
7. Предоставить reprocess и export; не перезаписывать raw material.

Для архивов ChatGPT использовать официальный user-initiated export. Для текущей вкладки — capture выбранного пользователем содержимого. Не читать скрытые сессии, cookies, токены или приватные вкладки.

---

## 4. PC recording → сайт → транскрипция → библиотека

### 4.1 Предлагаемый минимальный путь

1. Пользователь нажимает Record PC в Chrome panel или Desktop Companion.
2. Desktop Companion запускает/останавливает OBS через локальный защищённый WebSocket API.
3. OBS сохраняет запись локально, желательно в устойчивый формат с последующим remux при необходимости.
4. Companion получает recording.finished, вычисляет SHA-256, duration, codec, resolution, audio tracks и размер.
5. Companion запрашивает короткоживущий upload URL у Krypton API.
6. Видео загружается напрямую в object storage, не через Chrome Native Messaging.
7. Backend создаёт запись media artifact и ставит задания на transcription/thumbnail/analysis.
8. Пользователь видит запись, прогресс и готовую транскрипцию в Library.
9. Из транскрипта можно выделить chapters, идеи, решения и задачи.

### 4.2 Обсуждавшиеся инструменты

| Задача | Кандидат | Роль/ограничение |
|---|---|---|
| Запись всего PC | OBS Studio | Бесплатный open-source recorder; сцены, display/window capture, mic/system audio; управлять через защищённый OBS WebSocket |
| Запись вкладки/браузера | Screenity | Открытый Chrome recorder; удобен для коротких tutorials; проверить лицензию/условия до коммерческого встраивания |
| Browser screen/audio capture | Chrome tabCapture / desktopCapture | Только после пользовательского жеста и разрешений |
| Desktop-to-extension bridge | Chrome Native Messaging | Только команды/небольшие сообщения; видео через него не передавать |
| Real-time media routing | MediaMTX | Рассматривать при необходимости live streaming и media routing; не нужно для первого MVP |
| Speech-to-text | faster-whisper | Сильный кандидат для transcription, timestamps/VAD; CUDA backend не означает автоматическую поддержку AMD ROCm |
| Object storage | Cloudflare R2 или совместимое S3 storage | Большие media files и derivatives |
| App metadata/auth/DB | Supabase/PostgreSQL | Metadata, auth, access policies; большие media blobs лучше вынести в object storage |

Ссылки:
- OBS: https://obsproject.com/
- OBS WebSocket docs: https://github.com/obsproject/obs-websocket
- Screenity: https://screenity.io/extension
- Chrome tabCapture: https://developer.chrome.com/docs/extensions/reference/api/tabCapture
- Chrome desktopCapture: https://developer.chrome.com/docs/extensions/reference/api/desktopCapture
- Native Messaging: https://developer.chrome.com/docs/extensions/develop/concepts/native-messaging
- MediaMTX: https://github.com/bluenviron/mediamtx
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Cloudflare R2: https://www.cloudflare.com/developer-platform/products/r2/
- Supabase Storage: https://supabase.com/docs/guides/storage

### 4.3 Базовые сущности для библиотеки

Рекомендуемая схема (эскиз, не миграция и не утверждённые имена таблиц):

- sessions: capture session, owner, start/end, client node, consent/config.
- artifacts: media/document/code/log object, URI, SHA-256, size, MIME, source, trust status, encryption metadata, retention.
- transcript_segments: artifact, start_ms, end_ms, speaker, text, confidence, engine/version.
- screen_observations: artifact, timestamp, window/app/url (если разрешено), extracted text, screenshot reference.
- conversation_messages: conversation/source ID, message ID, sequence, role, content reference, provenance.
- execution_runs: task, runtime, worktree/container, command metadata, start/end, exit code, resource cost.
- events: source, event type, idempotency key, sequence, timestamp, payload reference.
- knowledge_entities и knowledge_edges: AIM/TOPIC/IDEA/FUNCTION/TASK/RUN/EVENT/ARTIFACT/TEST/EVALUATION/DECISION.
- approvals: requested action, scope, user decision, expiry, actor and audit trail.

Raw source artifacts immutable-retained according to the user's retention policy; transformations are versioned, reproducible and reversible.

### 4.4 Приватность записи

- Recording только при ясном действии пользователя; явные Start/Pause/Stop и индикатор.
- Не делать stealth recording, скрытый keylogging или скрытый захват вкладок.
- Записи разговоров с другими людьми требуют корректного согласия и соблюдения применимого закона.
- По возможности локально маскировать пароли, access tokens и private data до отправки.
- Для внешнего AI provider показывать, какие данные уходят наружу.
- Пользователь управляет сроком хранения, экспортом и удалением.

---

## 5. Universal Library и интеллектуальный каталог

Одна библиотека должна включать:

| Подбиблиотека | Содержание |
|---|---|
| PC Sessions | Видео, аудио, таймлайн, события приложений и окон |
| Conversation Library | ChatGPT official exports, Gemini и иные разрешённые пользовательские источники |
| Transcription Library | Полные транскрипты, speakers, таймкоды и главы |
| Browser Library | Активные страницы, выбранный текст, URL, screenshots и DOM snapshot с trust status |
| Code Execution Library | Python/PowerShell logs, diffs, terminal output, tests, artifacts |
| GitHub Library | Репозитории, PR, commits, issues, reviews |
| Agent Memory | Задачи, навыки, ошибки, summaries и решения |
| Media Library | Видео, музыка, thumbnails, subtitles, renders |
| Web3 Library | Контракты, pools, on-chain data, simulations, PnL evidence |
| Compute Library | Узлы, GPU, runtime, quotas, provider grant status и usage |

### Принципы памяти

- Долговременное хранение — внешний vault/graph, а не только контекст модели.
- Context Compiler достаёт только необходимые фрагменты с provenance.
- Каждая идея имеет статус: proposed, active, parked, rejected, superseded, validated.
- Старые/непринятые идеи сохранять в архиве с причиной, а не удалять.
- Решения содержат alternatives, evidence, chosen option, date, owner и conditions for reconsideration.
- Агенту не разрешено менять факты источника или превращать гипотезу в факт.
- Пользователь может отследить, когда впервые упоминалась идея.

---

## 6. Voice OS и Hermes integration

### 6.1 Голосовой UX

Примеры желаемых команд:

- «Запиши текущий экран».
- «Сохрани этот разговор».
- «Найди, когда мы обсуждали AMD/ROCm».
- «Покажи все задачи по Hermes».
- «Сделай видео из этой записи».
- «Переведи ролик на английский».
- «Создай PR с этим изменением».
- «Найди разрешённые бесплатные compute grants».
- «Просимулируй flashloan opportunity».
- «Проверь этот контракт».
- «Подготовь ежедневный отчёт».
- «Останови все выполняющиеся задачи».

Путь команды:

Voice → Speech-to-Text → Intent Resolution → Task Plan → User Preview/Policy → Sandbox/Tool → Evaluator → Spoken + Visual Result.

Голосовой агент должен сообщать, что собирается сделать, давать краткое подтверждение для опасных действий и возвращать ссылку на доказательства результата.

### 6.2 Hermes

Кандидат: [NousResearch Hermes Agent](https://github.com/NousResearch/hermes-agent).

Роль: agent harness для voice/task interaction, tool calling, memory/skills, scheduled workflows и browser interaction. Его не следует делать центральным источником истины или выдавать ему полный доступ к пользовательскому браузеру.

Рекомендуемая интеграция:

Chrome Side Panel → Local Companion → Krypton Control API → Miniature Inference policy/scheduler → Hermes adapter → Playwright MCP / Cloudroom / local tools.

Нужно закрепить конкретный version/commit после проверки лицензии и API. До этого это candidate integration, не production dependency.

### 6.3 Изоляция браузера

- Не использовать основной личный Chrome profile для agent automation.
- Создать отдельный ephemeral browser profile на задачу/workspace.
- Доступ только к разрешённым доменам и origins.
- Native Messaging host проверяет extension origin и валидирует JSON schema.
- Секреты выдаются через временный Secrets Broker, не из Chrome cookies.
- Login/OAuth через официальные пользовательские разрешения; не собирать session tokens.
- Browser trace, screenshots и действия логируются; опасные actions требуют approval.
- Не обходить CAPTCHA, антибот, paywall, rate limit или условия доступа.

Источники:
- Hermes: https://github.com/NousResearch/hermes-agent
- Playwright MCP: https://github.com/microsoft/playwright-mcp
- Native Messaging: https://developer.chrome.com/docs/extensions/develop/concepts/native-messaging

---

## 7. Cloudroom, coding agents и application catalog

### 7.1 Cloudroom — кандидат, не control plane

Рассматривается как runtime/sandbox adapter для coding agents: local/cloud environments, isolated workspaces, запуск команд и workflow. Miniature Inference должен оставаться владельцем GoalContracts, Task DAG, event ledger, model routing, permissions, budget, evaluator и STOP.

Публичный pricing snapshot, обсуждавшийся в беседе 21.12.2026 (перед бюджетированием/покупкой повторно проверить):
- Free: $0, около 1 000 one-time Cloud Credits, до 5 parallel jobs.
- Pro: $50/мес., около 55 000 credits, 5–50 parallel.
- Super: $150/мес., около 180 000 credits, 50–150 parallel.
- Ultra: $500/мес., около 650 000 credits, 150–500 parallel.

Эти credits описывались как cloud-compute credits, а не модельные токены. Local agents заявлялись как доступные без подписки. Все числа и ограничения требуют повторной сверки с текущими условиями: https://www.cloudroom.dev/

Cloudroom core и managed service — разные объекты. Перед коммерческим embedding проверить точный repository, лицензию, trademark, pricing, secret handling, multi-tenancy, isolation и допустимость customer-facing SaaS.

### 7.2 Другие инструменты-кандидаты и заметки

| Инструмент | Функция | Статус/заметка |
|---|---|---|
| OBS Studio | PC recording | Начальный рекомендуемый recorder |
| Screenity | Chrome recording | Проверить коммерческую лицензию и способ white-label/embedding |
| faster-whisper | Transcription | ROCm путь отдельно проверить |
| Playwright MCP | Browser automation | Отдельный профиль и domain allowlist |
| Hermes | Agent harness | Adapter, не control plane |
| Cloudroom | Coding sandbox/runtime | Adapter; self-host и managed отдельно |
| Activepieces | Workflow automation | Проверить текущую лицензию/тариф для SaaS |
| n8n | Workflow automation | Community self-host не равен SaaS white-label праву; проверить Sustainable Use License/commercial terms |
| E2B | Code sandbox | Сравнить с Cloudroom и локальным sandbox по стоимости/изоляции |
| ComfyUI | Node-based image/video workflows | Модели/custom nodes могут иметь отдельные лицензии |
| Wan 2.2 | Video generation models | Большой compute footprint; AMD ROCm compatibility отдельно |
| OpusClip | SaaS clipping | Платный benchmark/optional connector, не core |
| Descript | Editing/transcription SaaS | Платный benchmark/optional connector |
| Screenpipe | Local screen context | Проверять коммерческую лицензию до SaaS embedding |

Ссылки:
- Activepieces: https://www.activepieces.com/pricing
- n8n pricing/licensing: https://n8n.io/pricing/ и https://docs.n8n.io/sustainable-use-license/
- E2B: https://e2b.dev/pricing
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- Wan: https://github.com/Wan-Video/Wan2.2
- OpusClip: https://www.opus.pro/pricing
- Descript: https://www.descript.com/pricing
- Screenpipe: https://github.com/mediar-ai/screenpipe

Не нужно подключать все инструменты сразу. App Registry должен хранить provider, version, license, cost model, data access, permissions, health, capabilities и replacement candidate.

---

## 8. Creator Studio: видео, музыка, реклама

### 8.1 Сквозной video pipeline

Video Ingest → Metadata/hash → Audio/Video analysis → ASR/Transcription → Chapters → Highlight extraction → Creative brief → Edit graph → Render variants → QA → Human approval → Publish.

Логические роли:
- Ingest/rights checker.
- Video analyzer.
- Audio/transcription worker.
- Speaker and timestamp aligner.
- Creative Director.
- Highlights/Shorts selector.
- Script and localization writer.
- Editor/render worker.
- Music/license checker.
- QA/evaluator.
- Publisher (только с approval).

Несколько ролей не означают, что надо запускать десятки агентов на каждую запись. Параллелить независимые этапы; использовать очередь и budget governor.

### 8.2 Автоматически создавать

- PC tutorial → YouTube tutorial.
- Длинный разговор → short clips.
- GitHub PR → техническое видео с демонстрацией изменений.
- Research report → объясняющая анимация.
- Web3 audit → запись воспроизводимого теста в sandbox.
- Один ролик → 9:16 / 1:1 / 16:9 версии.
- Один ролик → субтитры и дубляж на нескольких языках.
- Product demo → ad variants для X/YouTube/других площадок.
- Музыкальный трек → stems, visualizer и видеоподложка.

### 8.3 Music Factory

- Только оригинальная/лицензированная музыка и разрешённые stems.
- Генерация оригинальных instrumental beds.
- Темп, настроение, key/BPM tagging.
- Синхронизация видео с beat.
- Music library с авторами, лицензией, версиями и attribution.
- Экспорт stems и master formats.

Не использовать copyrighted tracks без прав; voice cloning требует согласия/прав.

### 8.4 Advertising Studio

- Product demos, рекламные сценарии, баннеры и видео.
- Несколько hook/CTA вариантов.
- A/B creative packs и tracking links.
- Campaign draft и аналитика результатов.
- Отдельное подтверждение расхода бюджета и публикации.
- Ясная маркировка рекламного/AI-generated материала там, где это требуется правилами площадки/законом.

---

## 9. Web3, flashloan и Studious Pancake

### 9.1 Разделение репозиториев

- **Miniature Inference / Krypton:** универсальная память, orchestration, execution, security, model routing, agent factory.
- **Studious Pancake:** Web3 market intelligence, DEX/liquidity research, flashloan strategies, simulation, paper/shadow evidence.
- **Krypton UI/Extension:** capture, dashboard и пользователю видимые управления.
- **Creator Studio:** media workflows и publishing.

### 9.2 Роли Web3 agents

- Smart Contract Builder.
- Solidity/Rust Testing Agent.
- Smart Contract Security Auditor.
- Fuzzing and invariant-test worker.
- DeFi Pool Monitor.
- DEX Liquidity Scanner.
- Flashloan Simulator.
- Arbitrage Strategy Researcher.
- MEV Risk Analyzer.
- Wallet Transaction Explainer.
- On-chain Data Analyst.
- Tokenomics Researcher.
- Protocol Monitoring Agent.
- Security Patch Generator.
- Independent Audit Reviewer.

### 9.3 Flashloan boundary

Начинать с public-data research, simulation, paper/shadow и собственных тестовых сред. Flashloan — атомарная on-chain операция, а не международный кредит из одной географической точки в другую. Прибыль не гарантирована: учитывать liquidity, premium, gas, slippage, MEV и вероятность revert.

- Не хранить пользовательские seed phrases/private keys.
- Не исполнять клиентские транзакции автоматически.
- Не использовать customer funds.
- Не делать mainnet deploy/trade без отдельного approval и security/legal gate.
- Результат должен включать route proposal только в безопасном unsigned формате, simulation trace, expected costs и independent review.

---

## 10. AMD / ROCm / distributed compute / grants

Цель: собрать управляемый пул доступного compute, а не обещать «бесконечные бесплатные токены».

Возможные источники:
1. Собственные AMD GPU/локальные worker nodes.
2. Добровольно подключённые компьютеры участников по принципу BYOC (Bring Your Own Compute).
3. Cloud grants/credits, привязанные к аккаунтам участников, только если правила провайдера это разрешают.
4. Платные cloud GPU для временных пиков, только при отдельном approval.
5. Research/institutional compute programmes.

**Не перепродавать чужие гранты и не передавать provider account credentials.** Квоты, ownership и billing остаются под контролем владельца ресурса. Участник должен явно выбрать задачи/данные, которые разрешает запускать на своём узле.

### Compute node contract

- Node identity и attestation (на доступном уровне).
- Worker version/image hash.
- Hardware inventory и доступная RAM/VRAM.
- Supported runtime/precision/model.
- CPU/GPU/network quotas.
- Task class allowlist.
- Data classification: public / private / confidential.
- Network egress allowlist.
- Budget and time lease.
- Signed result receipt и resource usage.
- Revocation/STOP.

**Данные пользователя не отправлять в недоверенные community nodes в plaintext.** Использовать public/open datasets либо локальную обработку; для приватных данных требуются доверенная среда, encryption-at-rest/in-transit и явное согласие.

### AMD/ROCm notes

- ROCm support по моделям, драйверам, vLLM/SGLang, attention backend, quantization и custom kernels должен проверяться по конкретной версии и commit.
- Не предполагать, что любой CUDA-first проект автоматически работает на ROCm.
- Тестировать отдельно: install, model load, correctness, memory, throughput, concurrency, stability и power.
- Для MI300X и других AMD accelerator setups benchmark публиковать с model checkpoint, precision, runtime commit, batch/concurrency, context, prompt/output lengths и hardware topology.
- Цель измерять как cost per accepted task / accepted code diff / useful output, а не только tokens/hour.

---

## 11. Money System 2.0 / Glitch — отдельное направление

Пользователь уточнил, что **Glitch** относится к американскому brainstorm о Money System 2.0, а не к приложению или энергетическому инструменту.

Исходный документ найден в другом репозитории:

[studious-pancake — US Technology Capital Mobilization & Financial Democracy 2.0](https://github.com/BobIvans/studious-pancake/blob/b37533024b147cf407545c28e13e4af53c353366/docs/strategy/us-technology-capital-mobilization-financial-democracy-2027-2040.md)

В документе:
- proposed ambition: до $10T additional US technology/productive-capacity capital mobilization в 2027–2028 годах;
- long-range ambition: до $110T cumulative investment through 2040;
- multiple sources: private, institutional, household/retail, foreign, project finance, federal grants, guarantees, state/local, university/philanthropic;
- public balance sheet and capped borrowing against public assets — не unlimited money;
- financial democracy platform: proposals, petitions, advisory budget priorities, transparent allocation and audits;
- productive capital: AI compute, chips, memory, AMD, energy/grid/storage, robotics, biotech, cybersecurity, research infrastructure;
- grants/loans and public investment mechanisms require lawful authority, transparent fiscal cost, risk disclosure, independent audit and democratic oversight.

**Важно:** это policy/research proposal, а не существующее государственное обязательство или реализованный инструмент. Miniature Inference может быть technology/intelligence layer для evidence, analysis, compute scheduling и transparent reporting, но не становится органом US government и не получает финансовых полномочий.

В Krypton portfolio это отдельный research/strategy track. Не смешивать с повседневной capture/video/agent product roadmap.

---

## 12. Dubai, Web3 и налоговая цель

В беседе обсуждалась цель вести Web3/AI business из Дубая и стремиться к эффективной налоговой нагрузке не выше 1%.

Сохранить следующее:
- Нельзя обещать универсальный «1% Web3 tax» в ОАЭ.
- 0% Corporate Tax для qualifying Free Zone Person применим только к qualifying income и при выполнении условий.
- Обычный UAE Corporate Tax: 0% до AED 375,000 taxable income и 9% выше порога.
- VAT, лицензии, payroll, substance, banking, audits, accounting, fees и compliance — отдельные затраты.
- VARA licensing perimeter зависит от фактической деятельности: custody, exchange, broker-dealer, transfer/settlement, management/investment и другие услуги могут требовать лицензии.
- Латвийское налоговое резидентство нельзя прекратить только регистрацией UAE company или визой.
- Latvia–UAE treaty, TRC, beneficial ownership, centre of vital interests, effective management и substance нужно анализировать персонально.
- Сначала software, AI coding, security tools и read-only Web3 research; custody/managed client assets/exchange execution — позже, после legal opinion.

Подробный материал и источники:
[PR #135 — Krypton 2027 Business Model, Pricing, Tax and Security (RU)](https://github.com/BobIvans/miniature-infrence/pull/135)

PR #135 — Draft, 1 documentation file, 351 lines, no runtime changes (на дату handoff).

---

## 13. Безопасность и trust boundaries

### 13.1 Agent execution

Каждая задача обязана иметь GoalContract:
- конкретная цель и acceptance criteria;
- allowed paths/domains/tools;
- network allowlist;
- budget, timeout и resource limits;
- inputs/data classification;
- rollback strategy;
- approval requirements.

Workers:
- отдельные worktrees/containers;
- краткоживущие capabilities/leases;
- не могут редактировать protected tests и сами себя утверждать;
- не могут менять scope без нового GoalContract;
- не могут получать seed phrases/private keys;
- не имеют доступа к основному браузерному профилю или всем секретам.

Независимые роли:
- Goal authority — цель и scope.
- Scheduler — выбор runtime/worker.
- RepoIntel — состояние репозитория.
- Model Router — модель/провайдер.
- Worker — ограниченное исполнение.
- Evaluator — независимая проверка.
- Integration writer — сборка результатов.
- Budget Governor — расход.
- STOP — внешний emergency control.

### 13.2 E2EE и AI

Целевое хранилище — client-side encryption/E2EE, envelope keys, encrypted blobs, минимальные метаданные. Но если пользователь разрешает внешней облачной модели анализировать документ, plaintext или его раскрытая часть должны быть доступны этой модели/провайдеру. UI должен показывать локальный vs cloud AI режим и провайдера, который получает содержимое. Не обещать абсолютное «никто не может прочитать» при передаче plaintext внешней модели.

### 13.3 Human approvals

Требуют подтверждения:
- публичная публикация;
- платеж/покупка/изменение billing;
- удаление данных;
- отправка сообщений/изменение аккаунтов;
- deploy/merge в защищённую ветку;
- wallet signing, mainnet transaction;
- торговля/финансовые операции;
- запуск дорогостоящих GPU/cloud resources;
- запись других людей, если требуется их согласие.

---

## 14. Текущее состояние GitHub / PR map

Снимок на 21.12.2026. Каждый PR нужно проверять перед продолжением: статусы и base/head могли измениться.

| PR | Содержание | Статус/роль |
|---|---|---|
| [#127](https://github.com/BobIvans/miniature-infrence/pull/127) | Freeze backlog, neutral four-accelerator scope | OPEN/DRAFT; execution disabled |
| [#130](https://github.com/BobIvans/miniature-infrence/pull/130) | Music Waves creator platform discovery | OPEN/DRAFT |
| [#131](https://github.com/BobIvans/miniature-infrence/pull/131) | Unified Krypton side-project portfolio / blocker review | OPEN/DRAFT; parent portfolio branch |
| [#132](https://github.com/BobIvans/miniature-infrence/pull/132) | Hybrid Agent Execution Fabric | OPEN/DRAFT; architecture-only |
| [#133](https://github.com/BobIvans/miniature-infrence/pull/133) | Isolated PR Factory Arena | OPEN/DRAFT; architecture-only |
| [#134](https://github.com/BobIvans/miniature-infrence/pull/134) | Adaptive Model Router & Evaluation | OPEN/DRAFT; architecture-only |
| [#135](https://github.com/BobIvans/miniature-infrence/pull/135) | 2027 Business Model, Pricing, Tax & Security (RU) | OPEN/DRAFT; one Markdown document |

Additional notes:
- #132–134 — docs/design only, no runtime implementation.
- #135 — doc with product portfolio, indicative pricing, Latvia/UAE tax and regulatory context, security and 2027 launch plan.
- Parent portfolio #131 groups product tracks; do not merge stack branches blindly.
- Keep new feature scopes as separate child/sibling Draft PRs with explicit base branch.

### PR #127 frozen execution state

Из предыдущей проверки:
- REPOSITORY_STATE=FROZEN.
- Dispatch disabled, 0 workers, 0 inference, $0 spend.
- Paid APIs off, GPU launch disabled.
- 25 INF packages and 15 MVP workstreams parked.
- Discovery/design/docs allowed.
- Unknowns before accelerator launch: hardware/provider/model/runtime/precision/workload/budget.

Это действует, пока отдельное решение/GoalContract не разрешит изменение.

---

## 15. Предлагаемый roadmap — вертикальные срезы

Ниже — предлагаемый порядок. Это ещё не принятые/реализованные задачи, а рекомендуемая последовательность, чтобы получить работающую цепочку с минимальным числом компонентов.

### Slice 0 — One Click Context correctness

- [ ] Выделить raw capture и normalized conversation.
- [ ] Добавить trust states и coverage indicator.
- [ ] Сохранять IDs, sequence, timestamps, URL, source, hashes.
- [ ] Сверять DOM capture с official export.
- [ ] Исправить дубликаты без потери отдельных событий.
- [ ] Сделать reprocess/export и показать errors.
- [ ] Добавить regression fixtures для неполных/переставленных сообщений.

**Acceptance:** пользователь видит, какой источник сохранён, насколько он полон, что не подтверждено и где исходный файл.

### Slice 1 — PC recorder to website

- [ ] Desktop Companion MVP.
- [ ] OBS discovery/start/stop/status via protected localhost WebSocket.
- [ ] Separate mic/system audio tracks where supported.
- [ ] Local recording manifest and SHA-256.
- [ ] Signed/resumable direct upload to object storage.
- [ ] Metadata insertion in Supabase/Postgres.
- [ ] Website Library card, playback and delete/export.
- [ ] Recording indicator and explicit permission flow.

**Acceptance:** один клик начинает PC recording; Stop создаёт upload и видимую запись в Library; перезапуск не теряет уже сохранённый файл.

### Slice 2 — Transcription & searchable session memory

- [ ] Queue-based transcription.
- [ ] Word/segment timestamps, speaker labels when reliable.
- [ ] Search transcript and jump to video timestamp.
- [ ] Create chapters/highlights.
- [ ] Extract tasks/decisions with source citations.
- [ ] Keep original media and raw transcript immutable/versioned.

**Acceptance:** запрос на естественном языке находит запись и открывает точный временной фрагмент.

### Slice 3 — Voice command and agent bridge

- [ ] Local STT/TTS or selected provider.
- [ ] Intent registry and action catalog.
- [ ] Chrome Native Messaging host with origin validation.
- [ ] Krypton Control API.
- [ ] Hermes adapter.
- [ ] Playwright isolated profile.
- [ ] Visible command preview, approval and audit.
- [ ] Emergency STOP.

**Acceptance:** голосовая команда запускает простое разрешённое действие в отдельном профиле и возвращает доказательство выполнения.

### Slice 4 — Code automation / PR Factory

- [ ] GoalContract schema.
- [ ] Isolated worktree/container.
- [ ] Shell/tool allowlist and budget.
- [ ] Test/evaluator pipeline.
- [ ] PR creation with evidence.
- [ ] No auto-merge by default.
- [ ] Worker cannot alter protected tests or grant itself additional permissions.

**Acceptance:** агент может выполнить ограниченную задачу и предложить PR с тестами и evidence; человек контролирует merge.

### Slice 5 — Creator Studio

- [ ] Video ingest and rights/provenance record.
- [ ] Transcription and chapters.
- [ ] Highlights and short clips.
- [ ] Captions/subtitles and localization.
- [ ] ComfyUI/selected media backend adapter.
- [ ] Music license/provenance registry.
- [ ] QA, render credits and approval.
- [ ] Export and optional publishing connectors.

**Acceptance:** одна PC recording превращается в воспроизводимый, проверяемый media project с одобренными вариантами.

### Slice 6 — Web3 Security & Flashloan Research

- [ ] Read-only data connectors.
- [ ] Contract source verification.
- [ ] Local testnet/fork simulations.
- [ ] Fuzzing/invariant tests.
- [ ] Flashloan PnL/gas/slippage/MEV model.
- [ ] Independent findings evaluator.
- [ ] Evidence report and PR.
- [ ] Paper/shadow mode first; no customer funds/custody.

**Acceptance:** результат — reproducible research report and safe code/test artifact, not automatic funds movement.

### Slice 7 — Compute Commons

- [ ] Node registration, hardware/capability manifest.
- [ ] Explicit BYOC consent and task allowlist.
- [ ] Provider grant eligibility/terms registry.
- [ ] Per-node quotas, budget and revocation.
- [ ] Container image signatures and network isolation.
- [ ] Data classification and no plaintext private content on untrusted nodes.
- [ ] AMD/ROCm compatibility benchmark matrix.

**Acceptance:** участник может подключить собственный разрешённый compute и отозвать его; Krypton учитывает расходы/квоты и подтверждает результат.

---

## 16. Что измерять

Не оптимизировать «триллион токенов/строк кода в час» как самостоятельную цель. Это не гарантирует полезный продукт и может стимулировать ненужные вычисления.

Основные KPI:
- capture completeness/verification rate;
- transcript word error rate and timestamp accuracy;
- time from recording end to searchable transcript;
- successful tasks per dollar of compute;
- accepted PR rate and regression rate;
- cost per accepted code change;
- cost per publishable video minute/clip;
- voice-command success and latency;
- percentage of tasks with independent evidence;
- re-use of prior knowledge/components;
- security incidents, permission violations and STOP latency;
- gross margin per product plan;
- D7/D30 retention and paid conversion.

---

## 17. Открытые вопросы, которые нельзя молча считать решёнными

1. Где будет размещён Krypton website: existing WordPress/site, separate web application или both?
2. Какой конкретный Desktop Companion stack выбран (Rust/Tauri/Electron/Python)?
3. Где будут храниться большие media assets: R2, Supabase Storage или другой S3-compatible provider?
4. Какие точные версии Chrome Extension и One Click Context сейчас установлены? Где исходный source repo?
5. Какая конкретная интеграция Hermes/Cloudroom нужна первой и какие version/commit зафиксировать?
6. Какой speech stack будет использоваться локально и в облаке; есть ли ROCm backend с нужным качеством?
7. Какая целевая машина и AMD GPU для первых локальных tests?
8. Какие PC/browser sources пользователь хочет записывать всегда, а какие только вручную?
9. Какие SaaS планы будут first: Context, Creator, Team или private?
10. Какие commercial licenses нужны для встроенных automation/media tools?
11. Как разделить user-private vault и public/research data?
12. Какие Web3 functions остаются read-only и какие будут требовать legal authorization?
13. Какие grant programs действительно разрешают pooling/third-party compute? Не предполагать transferability.
14. Какой статус и база текущих PR после последнего GitHub refresh?

Не блокировать всю архитектуру из-за неизвестных деталей. Сначала сделать минимальный vertical slice и фиксировать решения по мере получения evidence.

---

## 18. Источники и связанные документы

### В этом portfolio

- [PR #127 — freeze/four accelerators](https://github.com/BobIvans/miniature-infrence/pull/127)
- [PR #131 — unified Krypton portfolio](https://github.com/BobIvans/miniature-infrence/pull/131)
- [PR #132 — hybrid agent execution fabric](https://github.com/BobIvans/miniature-infrence/pull/132)
- [PR #133 — isolated PR factory](https://github.com/BobIvans/miniature-infrence/pull/133)
- [PR #134 — adaptive model router](https://github.com/BobIvans/miniature-infrence/pull/134)
- [PR #135 — 2027 business model/pricing/tax/security](https://github.com/BobIvans/miniature-infrence/pull/135)

### Другие репозитории

- [Studious Pancake](https://github.com/BobIvans/studious-pancake)
- [Money System 2.0 / Financial Democracy 2.0 concept](https://github.com/BobIvans/studious-pancake/blob/b37533024b147cf407545c28e13e4af53c353366/docs/strategy/us-technology-capital-mobilization-financial-democracy-2027-2040.md)

### Официальные project/tool references

- OBS: https://obsproject.com/
- Chrome Extensions: https://developer.chrome.com/docs/extensions/
- Native Messaging: https://developer.chrome.com/docs/extensions/develop/concepts/native-messaging
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- Playwright MCP: https://github.com/microsoft/playwright-mcp
- Cloudroom: https://www.cloudroom.dev/
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- MediaMTX: https://github.com/bluenviron/mediamtx
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- Wan 2.2: https://github.com/Wan-Video/Wan2.2
- Supabase: https://supabase.com/docs
- Cloudflare R2: https://developers.cloudflare.com/r2/

Tool pricing, API availability, GPU support, licensing and provider quotas are time-sensitive. Verify terms and versions before adoption.

---

## 19. Privacy boundary of this public handoff

The target GitHub repository is public. This file therefore records project architecture, software decisions, public product research and technical plans; it does **not** reproduce private medical details, personal health allegations, private account information, secrets, cookies, tokens, private keys or raw recordings. The screen-recording attachment itself is not committed to Git. Sensitive personal material requires a separate private storage destination and an explicit choice of scope before being archived.

---

## 20. Final working principle

**One Click Context is the entrance. Universal Context Vault is the memory. Miniature Inference is the control plane. Hermes is an agent harness. Cloudroom or another runtime is replaceable execution infrastructure. Desktop Companion controls the PC with consent. Creator Studio transforms media. Studious Pancake researches Web3. The portfolio super-repo preserves architecture and decisions.**

Every new chat should begin from this handoff and the linked source documents, refresh actual repository state, then continue with the smallest testable implementation slice.
