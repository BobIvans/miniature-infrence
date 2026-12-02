# Laya Desk — интерактивная Chrome-панель для voice-to-code

**Статус:** MVP implementation candidate, Draft PR stacked on the MI300X worker/benchmark chain.  
**Контракт:** laya/v1.  
**Точка входа:** python -m inference_factory.laya.desk.  
**Веб-интерфейс:** http://127.0.0.1:8765/.

## 1. Что это

Laya Desk — локальная интерактивная вкладка Chrome для работы с функциями репозитория и coding-agent задачами:

1. Пользователь явно нажимает кнопку записи и диктует задачу по-русски.
2. Браузер записывает только эту сессию; аудио отправляется исключительно на настроенный loopback STT endpoint.
3. Транскрипт передаётся локальной OpenAI-compatible inference модели на MI300X (если endpoint настроен). Модель предлагает JSON-сценарий Laya.
4. Пользователь редактирует сценарий и нажимает «Проверить».
5. Детерминированный компилятор проверяет SHA, каталожные function IDs, DAG, пути записи, команды тестирования, budgets и overlap.
6. Явное нажатие «Поставить в очередь» регистрирует задачу в существующих GoalContract/TaskGraph/EventStore/AgentScheduler.
7. Существующий worker может забрать задачу только при отдельном запуске и собственных hardware/context/budget gates.

Это одна тонкая интеграция, а не новый orchestrator.

## 2. Компоненты, которые остаются каноническими

| Область | Владелец |
|---|---|
| Function cards / exact repo symbol refs | inference_factory.functions |
| Goal and task contracts | contracts/goal.py, contracts/task.py |
| DAG and budget validation | contracts/validation.py |
| Task lifecycle, lease and fencing | control_plane/scheduler.py |
| Durable events and artifacts | ledger/store.py, ledger/artifacts.py |
| Coding worker and isolated worktree | Existing Hermes worker adapter |
| Model throughput qualification | Existing MI300X benchmark PR #19 |
| DeFi graph, lender/capital and flashloan evidence | Studious Pancake |

Laya function IDs bind to the exact function-catalog SHA. Static cards are references for navigation only. A function is marked as a callable candidate only if its card says runtime_verified, its composition is known and its side effects are not unknown. This UI does not dynamically import or invoke arbitrary functions.

## 3. Laya v1 script

The editor uses JSON (valid YAML subset). The compiler can also parse YAML when the optional PyYAML inference extra is installed.

~~~json
{
  "schema_version": "laya/v1",
  "goal_id": "laya-add-tested-function",
  "title": "Добавить проверенную функцию",
  "accountable_owner": "user",
  "repo_sha": "<exact-40-or-64-character-git-sha>",
  "budget": {
    "max_tokens": 8000,
    "max_output_tokens": 3000,
    "max_tool_calls": 0,
    "max_runtime_minutes": 45,
    "max_cost_usd": 0,
    "max_fanout": 2,
    "max_depth": 2,
    "reserved_tokens": 1000
  },
  "acceptance_criteria": ["Тесты проходят", "Изменения ограничены owned_paths"],
  "tasks": [{
    "task_id": "laya-task-001",
    "title": "Реализовать функцию и тесты",
    "owner": "user",
    "owned_paths": ["src/example.py", "tests/test_example.py"],
    "depends_on": [],
    "acceptance_command": "python -m pytest -q tests/test_example.py",
    "function_ids": [],
    "budget": {
      "max_tokens": 4000,
      "max_output_tokens": 1500,
      "max_runtime_minutes": 30,
      "max_fanout": 1,
      "max_depth": 1
    }
  }]
}
~~~

Compiler rules:
- Exact workspace SHA must match the script SHA and optional function catalog SHA.
- Every function ID must exist in the exact catalog.
- Agent-owned paths must be relative and under src/, tests/, docs/ or tools/.
- Protected, secret, credential and wallet paths are rejected.
- Overlapping write ownership is rejected before task registration.
- Acceptance commands must start with an allowlisted test/lint command; shell operators are rejected.
- Task graph, dependencies and child budgets are checked by the existing validator.

## 4. Start on Windows / Antigravity / VS Code

From the repository root in PowerShell:

~~~powershell
$PY = if (Test-Path .venv\Scripts\python.exe) { ".venv\Scripts\python.exe" } else { "python" }
$SHA = (git rev-parse HEAD).Trim()
$DIR = "artifacts\laya-desk"
New-Item -ItemType Directory -Force $DIR | Out-Null
$CAT = "$DIR\functions-$SHA.json"

& $PY -m inference_factory.cli.main functions build --repo-root . --repo-sha $SHA --out $CAT
if ($LASTEXITCODE -ne 0) { throw "Function catalog build failed" }

& $PY -m inference_factory.laya.desk --repo-root . --repo-sha $SHA --catalog $CAT --db "$DIR\laya-desk.sqlite3" --inference-url http://127.0.0.1:8000/v1 --inference-model local-coder --stt-url http://127.0.0.1:8001/v1/audio/transcriptions --stt-model whisper --open-browser
~~~

The inference and STT endpoints in the example must already be running locally. Laya Desk does not launch a server, rent GPU hardware, download a model, or make a paid provider call.

Default mode is dry-run: queue submission is disabled. To enable the visible «Поставить в очередь» action, restart with --allow-submit after reviewing the plan and local repository state. That action only stores validated tasks in EventStore.

The launcher verifies that the passed SHA equals the actual Git HEAD and stores the generated catalog/ledger under the ignored artifacts/ directory. Queue submission is automatically disabled when the worktree is dirty. The local function catalog must be rebuilt whenever the repository SHA changes.

## 5. Voice and privacy

- Microphone access begins only after the user clicks «Начать запись».
- The UI displays an active recording state and requires an explicit Stop action; client recording auto-stops after 120 seconds.
- Audio is held in browser memory and POSTed only to the configured http://127.0.0.1:<port>/v1/audio/transcriptions (or equivalent localhost) endpoint.
- Server enforces a 20 MB limit and does not write audio to disk.
- Transcript is editable before it is sent to the local LLM.
- LLM/STT URLs must be HTTP loopback URLs; remote URLs, auth-in-URL, query strings and fragments are rejected.
- Laya Desk logs request paths only, not transcript/audio/prompt bodies.
- No hidden capture, background microphone, screen recording or keylogging.

## 6. Execution and MI300X boundary

The browser UI intentionally has no arbitrary shell, terminal, browser-control, Git commit/push, GitHub PR creation, wallet, signing, sender, flashloan, payment, deployment or provider-provisioning tool.

A queue receipt is QUEUED_NOT_EXECUTED, not a successful code run. The existing worker lifecycle must still verify:
- exact repo and context-capsule SHA;
- clean isolated worktree and allowed owned paths;
- context window and immutable model/runtime profile;
- hardware qualification and server-enforced output cap;
- budget, lease heartbeat, halt and independent evaluator.

No worker is started by this server. No GPU is rented or provisioned. Exact 30M coding output tokens/hour remains unqualified until the benchmark records sustained physical output and independently accepted coding work on one physical MI300X. Scheduler fan-out does not multiply the GPU's decode capacity.

## 7. Tests and verification

~~~powershell
& $PY -m pytest -q tests/test_laya_desk.py
~~~

The focused tests cover script compilation to existing contracts, stale SHA rejection, unsafe/protected path rejection, shell-operator and unallowlisted command rejection, overlapping file ownership, local-only inference/STT URLs and the requirement for a matching function catalog when function IDs are used.

No live model, microphone, STT provider, GPU or network endpoint is used by tests.


## 8. Импорт выбранного видео/аудио и перевод конца записи

Во вкладке «Рабочее место» можно выбрать локальный MP4/MOV/MKV/AVI/MPEG, audio file, WEBM или уже готовый TXT/SRT/VTT.

- Видео: FFmpeg из локального PATH извлекает mono 16 kHz audio; локальный ASR endpoint возвращает transcript и, когда поддерживает, timed segments.
- SRT/VTT: оригинальные временные интервалы сохраняются как milliseconds. TXT: timestamps явно помечаются unavailable, а не придумываются.
- Каждый transcript document хранит source SHA-256, extractor/model revision, filename, language hint, segment IDs и status.
- Пользователь выбирает последние 1–100 сегментов и переводит их на русский локальной моделью. Translation хранится отдельным полем, original source text и timecodes не меняются.
- Кнопка «Вставить конец транскрипта в Laya» добавляет выбранные segment IDs и source hash в `media_context`. Модель получает только выделенный хвост; transcript остаётся untrusted input.
- Оригинальные аудио/видео байты обрабатываются в памяти / temporary directory и не сохраняются EventStore. В EventStore остаётся производный transcript artifact; это всё ещё пользовательский текст, подлежащий retention/deletion policy.
- Upload limits: 200 MB per selected media; extracted audio max 80 MB; voice dictation 20 MB; transcription max 240 seconds HTTP timeout. FFmpeg subprocess has 300 second timeout.
- For a WebM video container FFmpeg extracts audio when browser reports video/webm. An audio/webm dictation goes directly to ASR.

Это аудио/транскрипт pipeline. Видеоряд, экранные клики и последовательность действий UI из картинки пока не извлекаются. Для обучения по демонстрации понадобится отдельный visible Teach session: screen frames + DOM/accessibility snapshots + user-reviewed semantic actions + expected postconditions. Нельзя воспроизводить экранную запись как blind mouse coordinates.

## 9. JPY/EUR/USD и оригинальная песня — demo panels

Новая вкладка «Капитал / музыка» содержит:

- `POST /api/finance/jpy-paper`: чистая Decimal-модель JPY principal, interest, FX in/out spread, user-supplied asset return, purchase/sale fees, debt repayment и break-even asset return. EUR/USD spot values и asset return вводятся вручную. Результат и assumptions сохраняются как immutable artifact.
- `POST /api/music/draft`: локальная LLM создаёт новый текст песни, структуру, темп и production brief; сохраняется в EventStore. Audio rendering = NOT_RUN, publication = DRAFT_ONLY.

Для локального видео/голоса/перевода/песни задайте только локальные endpoints в PowerShell. Если ASR и text model используют один MI300X, их нагрузка делит память/время GPU и должна измеряться; пример ports в runbook — placeholders, а не утверждение, что сервер уже запущен.

Финансовый модуль — paper only: он не является кредитным брокером, не подаёт заявку, не обменивает валюту, не покупает активы, не подключает банк/брокера/CEX, не открывает wallet. DEX и flashloan отсутствуют. Любое будущее размещение реального заказа должно принадлежать отдельному лицензированному provider adapter с отдельным authority/approval contract.

Детальный финансовый scope и источники: `docs/laya/JP_YEN_AND_AI_STUDIO_DEMO_RU_2026-12-03.md`. Примеры: `examples/laya/jpy_funding_paper_demo.example.json` и `examples/laya/original_song_brief.example.json`.

## 10. Установка локального FFmpeg и запуск

FFmpeg должен быть установлен отдельно и доступен в PATH. Если executable имеет другое имя/путь, передайте `--ffmpeg C:\\path\\to\\ffmpeg.exe`. Параметр `--media-language` может быть `auto`, `en`, `ru` или `lv`; выбор в UI применяется для конкретного файла.

Пример endpoints:

~~~powershell
$env:LAYA_INFERENCE_URL = "http://127.0.0.1:8000/v1"
$env:LAYA_INFERENCE_MODEL = "local-coder"
$env:LAYA_STT_URL = "http://127.0.0.1:8001/v1/audio/transcriptions"
$env:LAYA_STT_MODEL = "whisper"
$env:LAYA_MEDIA_LANGUAGE = "auto"
$env:LAYA_FFMPEG_EXE = "ffmpeg"
.\\tools\\laya_desk\\start-laya-desk.ps1
~~~

Both inference and STT must actually be served by the user's local hardware / approved local tunnel. Laya Desk disables OS proxies and HTTP redirects for these calls. No cloud API fallback is implemented.

## 11. Проверки

~~~
& $PY -m pytest -q tests/test_laya_desk.py tests/test_laya_media.py tests/test_laya_finance_demo.py tests/test_laya_music.py
~~~

This test command still needs to run on the branch/CI before the PR may be considered verified.
