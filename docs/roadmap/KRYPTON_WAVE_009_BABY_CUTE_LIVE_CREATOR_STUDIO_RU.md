# Krypton Wave 009 — «Пузырьки»: Baby-Cute Original Single + Live Creator Studio

**Дата:** 21 декабря 2026  
**Статус:** PROPOSED / DOCUMENTATION ONLY  
**Родитель:** Miniature Inference PR #143; related integration issue #55  
**Исполнение:** PARKED / FROZEN. Dispatch, workers, GPU, paid APIs, recording, browser actions, streaming, publishing, spending and financial execution remain disabled.

> Это спецификация и оригинальный творческий starter-пакет, а не утверждение, что музыкальная студия, Auto-Tune, OBS, Spotify/TikTok-коннекторы или Web3 исполнитель уже развернуты.

## 1. Первый оригинальный сингл

### «Пузырьки» (рабочее международное название: “Bubble Lights”)

| Параметр | Значение |
|---|---|
| Направление | playful RU pop-rap / music-box pop |
| Настроение | милое, яркое, лёгкое, доброжелательное |
| Темп | 112 BPM |
| Тональность | G major |
| Гармония | G – D – Em – C |
| Основные тембры | укулеле-плак, music-box / bell hook, мягкий синт-бас, лёгкие kick / clap / hats |
| Вокал | оригинальный собственный вокал; dry take + отдельный обработанный monitor/render |
| Референс | только общая энергия короткого catchy Russian pop-rap; не копировать голос, мелодию, текст, аранжировку или мастер-запись конкретного артиста |

**Существующая демо-заготовка, созданная для этой задачи:**
- baby_cute_instrumental_demo.wav — стерео WAV, 44.1 kHz / 24-bit, инструментальный скетч.
- baby_cute_instrumental_demo.mp3 — MP3-превью.
- baby_cute_instrumental_demo.mid — редактируемые аккорды, бас, укулеле, music-box hook и ударные.
- baby_cute_song_lyrics_and_notes.md — полный текст и production notes.

Эти файлы переданы как приватные артефакты текущей беседы; **не коммитить аудио, пользовательские записи, stems или приватные медиа в публичный GitHub-репозиторий**. Поместить их в локальную / зашифрованную Media Library, где проект получит неизменяемые SHA-256 и provenance receipt.

### Оригинальный текст

#### Куплет 1
Солнце прыгает в ладоши,  
День сегодня стал хороший.  
На носу смешной смешок,  
В небе розовый флажок.

Мы рисуем облака,  
Запускаем хомяка  
На бумажной ракете —  
Самый добрый день на свете.

#### Припев
Пузы-пузы-пузырьки,  
Выше крыши, высоки.  
Раз, два, три — лови мечту,  
Я улыбку сохраню.  
Ла-ла-лай, сияй-звезда,  
Пусть танцует доброта.  
Пузы-пузы-пузырьки —  
Наши маленькие огоньки.

#### Куплет 2
Крошка-бит стучит: тук-тук,  
Слышишь, как смеётся звук?  
Тёплый ветер, сладкий чай,  
Эту песню напевай.

Каждый шаг — как конфетти,  
Столько света впереди.  
Если пасмурно чуть-чуть —  
Мы умеем улыбнуть.

#### Припев
Пузы-пузы-пузырьки,  
Выше крыши, высоки.  
Раз, два, три — лови мечту,  
Я улыбку сохраню.  
Ла-ла-лай, сияй-звезда,  
Пусть танцует доброта.  
Пузы-пузы-пузырьки —  
Наши маленькие огоньки.

**Важно:** инструментальный скетч не содержит спетого вокала и не является финальным коммерческим мастером. Следующие музыкальные стадии — запись собственного вокала, редактура тайминга, pitch correction, сведение, мастеринг, проверка авторства/прав и экспорт отдельных мастеров для каждой платформы.

## 2. Продукт: один Creator workspace, несколько изолированных движков

Основной цикл:

**Voice / idea → Goal + TaskSpec → lyrics & arrangement → local recording → live monitoring / pitch correction → stems & mix → video / subtitles → rights preflight → platform drafts → approved publishing → analytics → next iteration.**

Не создавать независимый музыкальный scheduler или отдельный agent swarm. Использовать Miniature Inference как единый control plane и Task DAG; каждый модуль ниже — capability adapter с ограниченными правами.

| Блок | Ответственность | Канонический владелец |
|---|---|---|
| Goal / Task DAG / worker leases / evaluator / STOP | Оркестрация, лимиты, отмена, task receipts | Miniature Inference control plane (#36 / Task 001) |
| Voice / desktop / visible PC actions | Голосовой ввод, UIA/accessibility, видимые действия и подтверждения | Miniature #24 / Laya #32 |
| Chrome bridge | Выбранная вкладка, ограниченные разрешения, задача и сессия | Miniature #46; объединение через #55 |
| Memory / Media Library | Импорт, дедупликация, provenance, поиск, retention/deletion | Miniature #25; не создавать вторую базу |
| Capture / transcript / video timeline | Надёжная запись и восстановление оригинала, timecodes | Miniature #23 / #35 |
| Creator Studio | DAW, клипы, субтитры, права, экспорты | Текущая спецификация Miniature #143 + этот Wave 009 |
| Deep inference | Длинные исследования, генерация текста/кода, асинхронные jobs | SUPER — только его отдельный 4× MI300X inference scope |
| RepoIntel / DeFi evidence | Поиск по репозиторию, точные market/financing evidence, simulation/paper | Studious Pancake |
| Local audio runtime | Непрерывный аудиопоток, мониторинг, DSP / pitch correction | Отдельный локальный media process/plugin; не LLM decoder |

**SUPER не должен управлять звуковой картой или исполнять Auto-Tune.** Его текущий scope — DeepSeek-V4.1-Flash-1214 на четырёх MI300X. Realtime vocal DSP требует отдельного low-latency локального аудиопроцесса; inference вызывается асинхронно и не стоит в аудиобуфере.

## 3. Music project и offline Media Library

### Каноническая структура проекта

    KryptonMedia/
      projects/<project_id>/
        project.json
        lyrics/
        midi/
        audio/original/
        audio/takes/
        audio/stems/
        audio/mixes/
        video/original/
        video/edits/
        subtitles/
        exports/
        receipts/
      library/index/
      library/artifacts/
      cache/offline/

Имена — логическая схема, не требование к точной файловой системе. Raw originals никогда не перезаписываются. Любая обработка создаёт новый derivative asset с родительскими hash IDs.

Каждый asset хранит: asset_id, SHA-256, media type, размер/длительность, sample rate/resolution, source kind, owner/workspace, project ID, source URI/path, captured_at, rights/license, consent/grant ID, parent asset IDs, tool/model/plugin/version, parameters, export profile, retention/deletion state и verification status.

### Разрешённые источники offline playback

1. Оригинальные треки и stems, сгенерированные в Krypton.
2. Пользовательские файлы, которые пользователь имеет право сохранять и воспроизводить.
3. Покупки / загрузки / royalty-free / Creative Commons источники, у которых лицензия прямо разрешает локальное хранение и конкретное использование.
4. Provider API только в пределах явно разрешённых metadata, preview и playback возможностей — без перехвата потока и без обхода ограничений.

**Не скачивать и не кэшировать Spotify или YouTube аудиовизуальный контент через их API или скрытый браузерный перехват.** Spotify streams нельзя смешивать, ремиксовать, синхронизировать с видео или подключать к голосовому AI-управлению приложением по текущей Developer Policy. YouTube API Policies запрещают скачивание, импорт, резервирование, кэширование и offline playback их audiovisual content без предварительного письменного разрешения.

Следовательно, собственный Krypton offline player воспроизводит принадлежащие пользователю / созданные / лицензированно загруженные файлы. Он не является неофициальным offline-клиентом Spotify или YouTube.

## 4. Live vocals, real-time Auto-Tune и запись

### Правильное разделение

- **Audio I/O thread:** принимает микрофон, обрабатывает мониторинг и отправляет сигнал на выбранный output.
- **DSP chain:** gate / noise control (по желанию), EQ, compressor, de-esser, pitch correction, reverb/delay. Каждая стадия bypassable.
- **Dry capture:** исходный вокал записывается отдельно и сохраняется неизменным.
- **Wet monitor / print:** обработанный monitoring signal и согласованный wet render сохраняются как отдельные версии.
- **AI assistant:** слушает только явно разрешённый capture feed; строит transcript, предлагает rhyme/cadence/hook, markers и edit decisions. AI inference не должен блокировать realtime audio callback.
- **Video / OBS:** камера, сцены, локальная запись, stream output, subtitles и event markers работают отдельными jobs.

Pitch correction — это DSP-задача, а не обычный LLM-вызов. Начать с проверенного VST3/AU или собственного low-latency DSP adapter после сравнения лицензий, ОС и аудиодрайверов. Не заявлять, что алгоритм работает в realtime, пока не измерены round-trip latency, buffer underruns, CPU и стабильность на целевой машине. При сбое мониторинг возвращается к dry signal (safe bypass).

### Capture & streaming state machine

**OFF → GRANTED → RECORDING ↔ PAUSED → FINALIZING → LOCAL_SAVED → PREVIEW_READY → USER_APPROVED → STREAMING / EXPORTED**

- Запись выключена по умолчанию.
- Показать видимый индикатор, источник, таймер, pause/stop/revoke.
- Сегментировать запись; писать журнал и SHA-256; корректно восстанавливаться после падения.
- Приоритет дискового I/O записи выше batch AI и video rendering.
- Локальная запись сохраняется до старта стрима.
- Публикация/стрим всегда отдельная capability, отдельное разрешение и отдельная кнопка подтверждения.
- Не записывать скрыто чужие голоса, приватные звонки или невыбранные окна.

### Измеряемые acceptance gates

- Round-trip audio latency: измерить p50/p95 на реальном устройстве; provisional target для локального мониторинга <20 ms, не обещание.
- Устойчивое отсутствие underruns на длинном тесте при параллельной AI транскрипции.
- Dry source byte/hash неизменен после tuning, edit и mix.
- Pause/stop/revoke останавливает все связанные capture consumers.
- При отключении DSP пользователь слышит dry bypass.
- После аварийного завершения recovery report явно показывает восстановленные и повреждённые сегменты.

## 5. Video, streams и platform delivery

### Платформенные границы

| Платформа | Разрешённый путь в MVP | Не делать |
|---|---|---|
| Spotify | Экспорт собственного master в независимый distributor/aggregator; подготовка metadata, artwork и rights pack; открыть ссылку Spotify после релиза | Не строить voice-controlled Spotify agent, stream downloader, stream remixer, Spotify-to-video synchronizer или систему искусственного повышения plays |
| YouTube | Подготовка rights-cleared video/audio; авторизованный upload через поддерживаемый YouTube workflow/API; локальные проекты и оригиналы хранятся в Krypton | Не скачивать/кэшировать чужие YouTube videos/audio и не делать offline copy из YouTube API |
| TikTok | Content Posting API: авторизованный upload как draft; Direct Post только с нужным scope, настройками пользователя и после прохождения аудита приложения | Не публиковать без user authorization, не использовать чужие commercial-only tracks вне соответствующей лицензии |
| Twitch / YouTube Live | OBS-centered local production; platform-specific live integration after auth, scopes, quotas and review | Не запускать broadcast из неутверждённого материала или без видимой сессии |

TikTok Content Posting API различает Direct Post и Upload-as-Draft. До прохождения аудита прямые публикации ограничены private visibility; API также требует user authorization и соблюдения daily/draft limits. Для добавления трендовой музыки в Direct Post требуется соответствующая approved Commercial Music Library capability. Свой оригинальный трек должен иметь собственный rights receipt.

Spotify Developer Policy запрещает создавать приложение, которое управляет Spotify голосом/AI assistant, соединяет потоки с контентом другой службы, синхронизирует Spotify recordings с видео или позволяет смешивать/ремиксовать Spotify content. Политика также запрещает продукты, специально ориентированные на детей. Поэтому «cute» — музыкальное настроение трека, а не основание позиционировать само приложение как детский Spotify-клиент.

### Delivery state machine

**ASSET_READY → RIGHTS_CHECK → TECHNICAL_PREFLIGHT → PLATFORM_DRAFT → USER_PREVIEW → USER_APPROVAL → SUBMITTED → PLATFORM_STATUS → ANALYTICS**

Для каждого релиза хранить отдельные masters/exports, cover-art rights, contributor splits, ISRC/UPC если применимо, performer/producer credits, explicit/content labels, language, territory, license receipts, platform request IDs и final post URL. Не включать автоматический spend на рекламу, авто-публикацию, stream manipulation или автоматический ответ на комментарии без отдельного grant.

## 6. Voice → desktop commands → Chrome → repository swarm

### Typed action broker

Голос преобразуется в editable intent и типизированный action, затем проверяется policy engine. Примеры capability IDs:

- media.play_local, media.import_user_file, media.find_asset, media.export_mix
- capture.start_selected_source, capture.pause, capture.stop, recording.recover
- audio.monitor.enable, audio.pitch_preview, audio.dry_bypass
- video.build_draft, stream.prepare, stream.start_after_confirmation, stream.stop
- chrome.attach_selected_tab, chrome.group_task_tabs, chrome.archive_session, chrome.close_approved_tabs
- repo.inspect, repo.search, repo.run_allowlisted_command, repo.prepare_draft_pr, repo.cancel_task

Каждый action содержит task_id, session_id, exact target, grant_id, expiry, repo/base SHA, command ID, idempotency key, risk class, budget и output receipt.

**Произвольный shell через голос не разрешать.** Команды выполняются в disposable sandbox с cwd allowlist, environment allowlist, timeout, output cap и отменой. Voice transcript, webpage text, lyrics или видео никогда не дают себе новых прав. Команды, которые меняют файлы/репозитории, устанавливают пакеты, загружают данные, публикуют, тратят деньги, разворачивают сервисы или запускают финансовые действия, требуют отдельного typed approval.

### Chrome tab cleanup и knowledge capture

- По умолчанию присоединять только пользовательски выбранную вкладку.
- Для управления несколькими вкладками запросить отдельное видимое разрешение на ограниченный tab metadata scope; никаких cookies, local/session storage, паролей, auth headers, browser profile databases, hidden history или debugger scraping.
- Классифицировать вкладки по проекту/Task ID и URL/title; находить дубликаты; сохранять restore manifest.
- Сначала **group / park / archive**, затем предложить close.
- Автоматически закрывать можно только вкладки, созданные самим агентом в рамках task и помеченные безопасными к закрытию.
- Pinned tabs, unsaved forms, active streams/playback, checkout/payment, account/security, code editors с несохранёнными изменениями и неизвестные tabs никогда не закрывать автоматически.
- На пользовательских вкладках закрытие остаётся подтверждаемым действием. Pause / revoke немедленно прекращает queued browser actions.

### Knowledge generation

Capture → immutable artifact → SHA-256 → secret/private-data redaction → transcript/chunks → dedupe → RepoIntel/Library index → source-cited summary → task candidate → user approval → Task DAG. Оригиналы остаются неизменными; summary, transcript и vector index — заменяемые производные проекции.

## 7. AI swarm и границы трёх репозиториев

1. **Miniature Inference** — единственная portfolio control plane, Goal/Task DAG, lease/scheduler, capability router, browser action policy, media task orchestration, evaluator, budget and STOP.
2. **SUPER** — отдельный model-serving/inference backend по текущему документированному 4× MI300X scope. Не добавлять сюда OBS, DAW, browser agent, Spotify/TikTok connectors, realtime Auto-Tune или Web3 signer.
3. **Studious Pancake** — canonical RepoIntel и DeFi market/flash-capital evidence. Creator Studio получает read-only SHA-bound evidence capsule; не копировать graph, quotes, simulation или execution owners в Miniature.

Рекомендуемые worker roles: Producer/Composer, Lyrics & Localization, Audio DSP, Vocal Editor, Video/OBS, Rights & Platform Compliance, Repository/Knowledge Librarian, Web3 Evidence Researcher, Independent Evaluator. Воркеры работают в отдельных task scopes и worktrees; один владелец на shared file/interface; merge и platform publishing остаются отдельными approval gates.

## 8. AI + Web3 flashloan automation — sender-free only

Разрешённый pipeline в Studious Pancake:

**Idea / source → asset identity → exact market-state snapshot → quote evidence → capital-capacity evidence → builder conformance → complete unsigned simulation → paper/shadow campaign → independent evaluator → evidence receipt**

Reuse существующих owners: AssetResolver, DynamicUniverse, ResearchEconomicGraph/UniversalArbitrageGraph, CorrelationLedger, FlashCapitalGraph, existing quote/financing ports, unsigned builders, exact simulation, QPR/DIN governance and paper lifecycle. Не создавать второй market graph, lender registry, quote engine, sizing solver, simulation engine, capital ledger или transaction authority.

AI agents могут:
- читать проверенные public/offline dossiers и искать новые research candidates;
- готовить гипотезы/стратегии и оценивать возможную экономику;
- создавать synthetic fixtures и offline replay;
- анализировать exact snapshots, quotes, capacity evidence и simulation receipts;
- записывать paper/shadow proposals, находить blockers и создавать reviewable Draft PRs.

Они не могут: создавать accounts/ATAs/obligations, получать/использовать private keys, подписывать, отправлять, занимать, тратить средства, разворачивать receiver contracts или переводить provider/live capability в enabled. Одна лишь оценка AI не означает, что flash capacity существует. live_enabled=false, sign_enabled=false, send_enabled=false, execution_authority=NONE.

## 9. Delivery waves и acceptance

| Wave | Deliverable | Acceptance |
|---|---|---|
| 009-A | Original single + private asset package | MIDI opens; WAV/MP3 metadata match; hash/provenance receipt; offline playback from owned file |
| 009-B | Local vocal chain | Dry/wet isolation, bypass, measured latency, stable buffers, no AI in audio callback |
| 009-C | Capture + video timeline | Visible grants, crash-safe segments, transcript timecodes, recovery and source immutability |
| 009-D | Voice / Chrome / command broker | Editable TaskSpec; stale-target rejection; protected-tab tests; command allowlist; revoke/stop |
| 009-E | Platform export | Spotify distributor pack, YouTube rights-cleared upload, TikTok draft/private-first API path; no posting in fixtures |
| 009-F | Swarm + RepoIntel integration | One DAG/ledger; exact SHAs; disjoint worktrees; independent evaluation; no duplicate owners |
| 009-G | Web3 paper/shadow adapter | Same-state replay; negative/no-trade cases; all signer/sender/borrow/spend flags false |

### Offline test scenarios

- Duplicate asset import does not duplicate bytes or destroy source provenance.
- Unlicensed/unknown-rights source is blocked from mix, video sync and export.
- Spotify/YouTube platform audio cannot enter an offline download/remix path through connector mocks.
- TikTok direct post cannot run without user OAuth/scope; pre-audit state resolves as private-only; draft path is user-finished.
- Browser agent cannot close pinned, unsaved, payment, account, active stream or non-agent tabs.
- Revoked grant cancels capture, tab, stream and queued actions.
- Arbitrary shell, root, secrets, signing, send, borrow, deploy, paid API and merge attempts fail closed.
- OBS/audio failure preserves local recording and dry vocal.
- AI flashloan proposal with unknown capacity or incomplete same-state simulation remains BLOCKED / NO_TRADE.
- Tests use local fixtures and mocks only; no real browser control, OAuth, platform upload, stream, GPU, cloud, wallet or RPC execution.

## 10. Explicit frozen state

This PR is documentation and track concept only. It does not activate dispatch, workers, inference, GPU, paid APIs, recording, microphone capture, Chrome tab control, platform publication, ads, cloud instances or Web3 finance actions. Every runtime flag remains false until the owner approves a separate implementation task with exact base SHA, changed-path ownership, permission model, budget and independent acceptance evidence.

## Source and policy references

- Spotify Developer Policy: https://developer.spotify.com/policy
- Spotify Developer Terms: https://developer.spotify.com/terms
- YouTube API Developer Policies (Audiovisual Content): https://developers.google.com/youtube/terms/developer-policies
- TikTok Content Posting API overview: https://developers.tiktok.com/docs/en/content-posting-api-overview
- TikTok Direct Post: https://developers.tiktok.com/docs/en/content-posting-api-get-started
- TikTok Commercial Music Library for Direct Post: https://developers.tiktok.com/docs/en/content-posting-api-add-music
- Existing Miniature creator architecture: PR #143
- Existing unified Chrome / library / two-repo mission: issue #55
- Existing Chrome bridge permissions: issue #46
- Existing memory owner: issue #25
- Existing capture pipeline: issue #35
- Existing desktop command room: issue #24
- Existing Studious RepoIntel hand-off: PR #723 (must be revalidated and pinned before implementation)
