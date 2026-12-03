# Krypton/Laya execution order — CAND-1500…2000, screen/audio, realtime English voice and PR/library aggregation

Date: 2026-12-03  
Umbrella: [Miniature PR #85](https://github.com/BobIvans/miniature-infrence/pull/85)  
Scope: planning and owner reconciliation only; no runtime activation or merge authority.

## 1. First correct the counters

- `CAND-1500…CAND-2000` is a range of **501 candidate records** and **51 distinct CAP/function keys**.
- `CAND-1999` is a candidate record named **“Отчёт всех рыночных исходов — согласованность CLI/UI/API”** (`negative_result_reporting`, CAP-100). It is **not GitHub PR #1999**.
- The private 2K catalogue has 2,000 unique candidate IDs/titles, but every card is proposal-only and has no populated `github_pr_number`; do not call these “2,000 PRs”.
- Candidate IDs are not execution order. Follow `phase_sequence` and dependencies, not numerical order.
- The catalogue source retains historical owner values: 1,760 records point to `BobIvans/scaling-chrome-extensions`, 240 to `BobIvans/studious-pancake`. The current intended control-plane owner is `miniature-infrence`, but each surviving candidate still needs a current path/owner audit.

## 2. Function titles in CAND-1500…CAND-2000

The source range contains one trailing slice of CAP-050, then ten records for each of CAP-051…CAP-100. Titles below are the distinct capability titles, not a claim that every engineering slice is a new function.

| Candidate range | CAP | Function key | Title | Priority | Phase |
|---|---|---|---|---|---:|
| CAND-1500 | CAP-050 | `isolated_worktree_job` | Изолированная задача разработки | P0 | 4 |
| CAND-1501…1510 | CAP-051 | `resume_after_crash` | Возобновление после сбоя | P0 | 3 |
| CAND-1511…1520 | CAP-052 | `stop_and_revoke` | Остановка и отзыв | P0 | 3 |
| CAND-1521…1530 | CAP-053 | `maintain_eval_set` | Набор проверочных задач | P2 | 7 |
| CAND-1531…1540 | CAP-054 | `compare_router_baselines` | Правила против модели | P2 | 7 |
| CAND-1541…1550 | CAP-055 | `measure_outcome_cost` | Стоимость завершённой задачи | P2 | 7 |
| CAND-1551…1560 | CAP-056 | `promote_only_after_eval` | Принятие улучшения | P0 | 4 |
| CAND-1561…1570 | CAP-057 | `discover_watch_only_universe` | Новые токены в watch-only | P2 | 8 |
| CAND-1571…1580 | CAP-058 | `verify_protocol_admission` | Допуск протокола | P2 | 8 |
| CAND-1581…1590 | CAP-059 | `qualify_sender_free_vertical` | Одна полная sender-free цепочка | P2 | 8 |
| CAND-1591…1600 | CAP-060 | `record_market_failures` | Журнал рыночных отказов | P2 | 8 |
| CAND-1601…1610 | CAP-061 | `build_source_watchlist` | Список первичных источников | P2 | 7 |
| CAND-1611…1620 | CAP-062 | `cache_public_research` | Кеширование разрешённого поиска | P2 | 7 |
| CAND-1621…1630 | CAP-063 | `generate_grounded_script` | Сценарий с источниками | P2 | 7 |
| CAND-1631…1640 | CAP-064 | `adapt_owned_song` | Адаптация собственной песни | P2 | 7 |
| CAND-1641…1650 | CAP-065 | `render_goal_cards` | Карточки целей | P2 | 7 |
| CAND-1651…1660 | CAP-066 | `show_context_diff` | Что изменилось | P2 | 7 |
| CAND-1661…1670 | CAP-067 | `explain_action_cost` | Показ стоимости и прав | P2 | 7 |
| CAND-1671…1680 | CAP-068 | `export_portable_workspace` | Переносимая рабочая область | P2 | 7 |
| CAND-1681…1690 | CAP-069 | `enforce_private_namespaces` | Изоляция приватных разделов | P0 | 1 |
| CAND-1691…1700 | CAP-070 | `separate_secret_broker` | Отдельное хранилище секретов | P1 | 6 |
| CAND-1701…1710 | CAP-071 | `validate_plugin_manifest` | Проверка plugin-контракта | P2 | 8 |
| CAND-1711…1720 | CAP-072 | `record_effect_audit` | Журнал внешних действий | P0 | 3 |
| CAND-1721…1730 | CAP-073 | `push_to_talk_windows` | Голосовая команда по нажатию | P1 | 5 |
| CAND-1731…1740 | CAP-074 | `wake_word_opt_in` | Локальное ключевое слово | P1 | 5 |
| CAND-1741…1750 | CAP-075 | `voice_stop_cancel` | Голосовая остановка задания | P1 | 5 |
| CAND-1751…1760 | CAP-076 | `native_host_registered_tools` | Windows host для зарегистрированных действий | P1 | 6 |
| CAND-1761…1770 | CAP-077 | `pause_on_session_lock` | Пауза при блокировке Windows | P1 | 6 |
| CAND-1771…1780 | CAP-078 | `opt_in_startup_worker` | Запуск выбранного worker при входе | P1 | 5 |
| CAND-1781…1790 | CAP-079 | `foreground_capture_scope` | Выбор приложения для наблюдения | P1 | 6 |
| CAND-1791…1800 | CAP-080 | `adaptive_battery_budget` | Режим ресурсов на батарее | P1 | 5 |
| CAND-1801…1810 | CAP-081 | `incremental_dom_capture` | Инкрементальный захват чата | P1 | 6 |
| CAND-1811…1820 | CAP-082 | `single_heavy_worker` | Ограничение тяжёлых локальных моделей | P1 | 5 |
| CAND-1821…1830 | CAP-083 | `rollback_windows_package` | Откат пакета Windows без потери данных | P1 | 6 |
| CAND-1831…1840 | CAP-084 | `windows_latency_profile` | Профиль задержек на Dell | P1 | 5 |
| CAND-1841…1850 | CAP-085 | `tenant_service_quotas` | Квоты рабочего пространства | P2 | 7 |
| CAND-1851…1860 | CAP-086 | `coedit_derived_documents` | Совместное редактирование производных документов | P2 | 7 |
| CAND-1861…1870 | CAP-087 | `meter_completed_outcomes` | Учёт стоимости завершённого результата | P2 | 7 |
| CAND-1871…1880 | CAP-088 | `chatgpt_library_plugin_ui` | Интерфейс собственной библиотеки в ChatGPT | P2 | 7 |
| CAND-1881…1890 | CAP-089 | `offline_sync_conflicts` | Синхронизация после работы без сети | P2 | 7 |
| CAND-1891…1900 | CAP-090 | `pilot_activation_measurement` | Пилот полезности для разработчиков | P2 | 7 |
| CAND-1901…1910 | CAP-091 | `extract_entities_with_evidence` | Извлечение сущностей и решений | P2 | 7 |
| CAND-1911…1920 | CAP-092 | `task_receipt_experience` | Карточка результата голосовой задачи | P0 | 3 |
| CAND-1921…1930 | CAP-093 | `token_account_identity` | Идентичность mint и особенности токена | P2 | 8 |
| CAND-1931…1940 | CAP-094 | `coherent_slot_snapshots` | Согласованные снимки пулов | P2 | 8 |
| CAND-1941…1950 | CAP-095 | `full_cost_candidate_sizing` | Размер с полной стоимостью маршрута | P2 | 8 |
| CAND-1951…1960 | CAP-096 | `quote_staleness_admission` | Срок годности исполнимой котировки | P2 | 8 |
| CAND-1961…1970 | CAP-097 | `lender_and_rent_role_evidence` | Раздельные доказательства lender и rent роли | P2 | 8 |
| CAND-1971…1980 | CAP-098 | `chronos_laya_holdout` | Chronos и Laya на отложенных наблюдениях | P2 | 8 |
| CAND-1981…1990 | CAP-099 | `reuse_pr357_pr358_evidence` | Использование существующих исследовательских владельцев | P2 | 8 |
| CAND-1991…2000 | CAP-100 | `negative_result_reporting` | Отчёт всех рыночных исходов | P2 | 8 |

## 3. Correct implementation order for the 1500+ range

Follow the catalogue's phase numbers, not record IDs:

1. **Phase 1 — privacy and namespace boundary:** CAP-069 (`enforce_private_namespaces`).
2. **Phase 3 — durable safety and truth:** CAP-051 resume-after-crash; CAP-052 stop/revoke; CAP-072 effect audit; CAP-092 task receipts.
3. **Phase 4 — bounded engineering work:** CAP-050 isolated worktrees; CAP-056 evaluation-only promotion.
4. **Phase 5 — voice interaction and resource caps:** CAP-073 push-to-talk; CAP-074 opt-in wake word; CAP-075 voice stop; CAP-078 opt-in worker startup; CAP-080 battery budget; CAP-082 one heavy worker; CAP-084 latency profile.
5. **Phase 6 — controlled PC integration:** CAP-070 secret broker; CAP-076 registered native tools; CAP-077 pause on session lock; CAP-079 selected foreground app; CAP-081 incremental DOM capture; CAP-083 Windows rollback.
6. **Phase 7 — evidence, library, creator and SaaS:** CAP-053/054/055 evaluation, routing and cost; CAP-061/062 research sources/cache; CAP-063/064 grounded script and owned-song adaptation; CAP-065/066/067/068 UI, diff, cost/rights and portable workspace; CAP-085…091 service quotas, co-edit, outcome metering, library UI, offline sync, pilot measurement and evidence-backed entity extraction.
7. **Phase 8 — isolated Web3 qualification:** CAP-057…060 and CAP-093…100. Keep watch-only, sender-free, evidence-bound and separate from desktop capture/OBS.

Do not skip phases simply because a later ID looks closer to the user's immediate feature. A voice-triggered action must first have privacy, stop/revoke, audit and task-receipt controls.

## 4. Requested end-to-end creator/streaming outcome

User requirement: capture a chosen screen/window or browser tab, keep music and microphone/system audio distinguishable, produce an original-language transcript, translate spoken Russian to English while speaking, make the English voice audible to OBS, and save a synchronized record with captions.

### Reuse before adding new code

| Existing PR | What it actually covers | Limitation to preserve |
|---|---|---|
| [#32 Laya Desk](https://github.com/BobIvans/miniature-infrence/pull/32) | Browser workbench, explicit mic recording, selected media import, local transcript/editing, local post-record translation and Laya task planning | No hidden capture; no screen recording or screen-action understanding; media translation is post-record/selected-segment, not a live dubbing service |
| [#72 Windows PC capture + local STT](https://github.com/BobIvans/miniature-infrence/pull/72) | One-shot Windows mic or default WASAPI system-output capture, loopback-only faster-whisper endpoint | Not a screen recorder; records one bounded clip and currently does not persist raw audio; target laptop hardware validation is outstanding |
| [#52 bilingual transcript export](https://github.com/BobIvans/miniature-infrence/pull/52) | Design for original/English transcript plus aligned Russian translation and export; optional batch ASR fallback | Documentation-only; the referenced DeepSeek ASR endpoint is batch, not streaming. Does not provide audible English TTS into OBS |
| [#74 voice/music/work-video contract](https://github.com/BobIvans/miniature-infrence/pull/74) | Design for selected-tab music recognition, local song-history metadata, PC voice controls, work-evidence videos and human sign-off | Documentation-only; music fingerprint/metadata is not a licence to record or redistribute a copyrighted song |
| [#66 session capture + memory](https://github.com/BobIvans/miniature-infrence/pull/66) | Consent-first capture/memory specification | Does not mean a 24/7 recorder is running |
| [#67 AI music creator pipeline](https://github.com/BobIvans/miniature-infrence/pull/67) | Original-music and short-video creator workflow specification | Does not mean a music generation model or TikTok publishing integration is deployed |
| [#70 Chrome history/media import](https://github.com/BobIvans/miniature-infrence/pull/70) | Design for selected Chrome history and user-chosen PC media import | Not unrestricted access to every service account or a complete ChatGPT history export |
| [#82 Knowledge Studio](https://github.com/BobIvans/miniature-infrence/pull/82) | Local library for selected docs, transcripts and official user-exported AI chat files | Uses user-selected exports; does not unlock private provider internals or inaccessible conversations |

### New implementation slices still required

These are explicit user-origin requirements to add to the candidate review queue; no CAND-2001+ IDs are assigned until semantic dedupe and current owner-path review is complete.

- **MEDIA-1 — selected screen/window/tab capture:** user-visible start/stop, chosen source, source timestamp, privacy indicator, no background capture by default.
- **MEDIA-2 — split audio sources:** microphone, selected Chrome tab, and optional Windows WASAPI system mix must be separate tracks. Warn that WASAPI default-output loopback can include notifications and unrelated apps.
- **VOICE-1 — true streaming ASR:** voice-activity detection, incremental partial/final segments, word/segment timestamps, confidence and bounded recovery. Batch Whisper/DeepSeek requests must not be labelled real time.
- **VOICE-2 — RU→EN live translation:** preserve immutable original Russian, create aligned English segments, use a technical glossary and keep low-confidence segments visibly uncertain.
- **VOICE-3 — streaming English TTS:** synthesize short translated segments in order, support interruption/stop, avoid feedback into the recognition microphone, and do not imitate an identifiable person's voice without permission.
- **OBS-1 — virtual audio output:** send English TTS to a selectable Windows virtual audio device; add that device as an OBS Audio Input Capture source. Optionally add subtitle/browser overlay with original and translated lines.
- **OBS-2 — synchronized recording/stream:** keep separate mic, source/system audio, translated TTS and optional music tracks; record captions/timecodes and provenance. Verify A/V sync and listen to a local test recording before enabling a public stream.
- **PC-1 — safe computer-control adapter:** typed action registry, selected-app scope, visible preview, allowlist, one-owner task queue, action receipts, cancel/revoke/kill switch. No free-form shell or arbitrary mouse replay.

Suggested stream route:

`selected mic/tab/system source → streaming ASR → RU→EN segment translator → streaming TTS → virtual cable → OBS audio input`

Parallel evidence route:

`selected screen/window + source audio → local recording → transcript/captions + timecodes + source hashes → Knowledge Studio`

Keep the original audio, translation and TTS as separate signals. Do not feed translated TTS back into ASR. Avoid capturing the copyrighted song track into an archive by default; song identification should prefer metadata/fingerprints, with source-link and rights records.

### OBS connection: known-compatible architecture

OBS documents Windows Audio Input/Output Capture for specific devices and Application Audio Capture for per-app sources. Its official guide also describes routing an application through a virtual cable and adding the cable's recording endpoint as an OBS Audio Input Capture source. OBS supports multiple recording audio tracks, which is appropriate for keeping source and translated voice separate.

- OBS audio sources: https://obsproject.com/kb/audio-sources
- OBS application audio capture: https://obsproject.com/kb/application-audio-capture-guide
- OBS multi-track recording: https://obsproject.com/kb/multiple-audio-track-recording-guide
- VB-Audio VB-CABLE: https://vb-audio.com/Cable/

The application must still check installed device names and ask for selection; it must not silently change the system default speaker or OBS scene. No virtual cable driver is installed by this planning update.

## 5. Agent swarm, AI compute, and old-library aggregation order

Use one canonical owner for each system:

1. **One task/control plane:** keep Miniature as the single task DAG, scheduler, lease/worker, policy/approval and evidence owner. Reuse [#17](https://github.com/BobIvans/miniature-infrence/pull/17), [#18](https://github.com/BobIvans/miniature-infrence/pull/18), and [#37](https://github.com/BobIvans/miniature-infrence/pull/37); do not create a second scheduler or ledger.
2. **Repo and worker integration:** keep [#57](https://github.com/BobIvans/miniature-infrence/pull/57) as repo-to-swarm architecture. Studious stays a read-only data/research producer, linked via its own PR #728/#729; verify its current exact SHA and producer tests before use.
3. **Compute safety/qualification:** maintain one heavy local worker on the Dell; qualify CPU/RAM first. Reconcile [#64 compute governance](https://github.com/BobIvans/miniature-infrence/pull/64) and [#19 MI300X qualification](https://github.com/BobIvans/miniature-infrence/pull/19) before any GPU allocation. “Chip control” means measured, budgeted, observable scheduling—not unrestricted control of hardware or unattended spend.
4. **Library ingestion:** reuse [#70 selected history/media intake](https://github.com/BobIvans/miniature-infrence/pull/70) and [#82 Knowledge Studio](https://github.com/BobIvans/miniature-infrence/pull/82). Preserve original bytes, hashes, source IDs, provenance, source language, capture date and permission scope.
5. **History → candidate graph:** reuse PR #85's history/catalogue manifest; normalize sources, deduplicate against CAP/FN/action/workflow/backlog/task/code and open PRs; then convert only confirmed gaps into bounded implementation PRs. Imported chats and AI-generated suggestions are untrusted data, never fresh execution instructions.

## 6. PR dependency order observed on 2026-12-03

This is an observed branch relationship, not an instruction to merge blindly:

- Worker/compute line: `#16 → #17 → #18 → #19 → #32` (the #32 base equals the #19 head).
- Laya implementation line: `#32 → #72`; #82 is currently a sibling on #32 and edits some of the same Desk/UI files as #72, so rebase/reconcile it after #72 rather than treating the two as conflict-free parallel merges.
- Design siblings on the #32 head: #52, #66, #67 and #70. They are documentation/specs, not proof the described features are running.
- Swarm/governance design line: `#57 → #64 → #71 → #73 → #75`; #74 is a sibling of #73 on the observed #71 head.
- Umbrella and history index: #85, kept as a Draft map and not a substitute for component code PRs.

All component PRs listed above were observed open/Draft and unmerged in this pass. Refresh their heads, changed files, review threads and CI before implementation or merge decisions. Sibling branches with overlapping files must be reconciled before merging.

## 7. 4K versus 8K decision

**Stop at a 4K candidate ceiling for now; do not manufacture 8K records or PRs.**

- First 2K: immutable baseline.
- Second 2K: target range for genuinely new and semantically distinct, source-backed candidate requirements only.
- 8K: defer until the 4K catalogue has passed semantic dedupe, current-owner mapping, code/PR audit and quality review. An 8K headline adds no product capability by itself.
- One confirmed gap may become one focused PR, while related candidate slices can belong to the same PR. Do not create one PR per candidate. A candidate may map to an existing implementation, an issue, a blocked item, or no code change.

## 8. Acceptance gates for the requested streaming MVP

1. The user explicitly selects the screen/tab/window and audio sources and sees a recording indicator.
2. Start, stop, pause, delete, mute, revoke and kill-switch work independently of ASR success.
3. Microphone and system/tab audio do not feed back into one another; translated TTS is not re-transcribed.
4. Original RU/mixed-language segments remain immutable; EN translations retain stable IDs, order and timecodes.
5. TTS output reaches the chosen virtual device and is visible in the OBS mixer; no OBS or system device is silently changed.
6. A local recording proves source audio, translated speech, captions and screen video are synchronized; gaps and low-confidence text remain visible.
7. Tests cover dropped chunks, delayed translation, provider outage, reconnect, out-of-order results, stop during playback, duplicate segments, device disconnect and permission revocation.
8. Latency, translation delay, TTS time-to-first-audio, queue depth, CPU/RAM/GPU use and dropped frames are measured on the actual Windows laptop before any performance claim.
9. No paid fallback, GPU provisioning, public stream, account connection or publication happens without separate explicit approval.

## 9. Safety and delivery status

This document is documentation-only. It does not install OBS/VB-CABLE, start screen/audio capture, run streaming ASR/TTS, activate an agent, control a GPU, upload media, publish a stream, provision hardware or merge any PR.

Keep `production-ready-default-off`, `live_enabled=false`, `sign_enabled=false`, `send_enabled=false`, `execution_authority=NONE`.
