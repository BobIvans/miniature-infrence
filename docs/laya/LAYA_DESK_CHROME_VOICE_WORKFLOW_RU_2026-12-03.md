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
