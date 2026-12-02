# Быстрый запуск Hermes Agent на двух репозиториях

**Цель:** запустить один coding-agent worker Hermes из miniature-infrence, который использует существующий RepoIntel studious-pancake и текущий inference endpoint Miniature.

## Что уже соединено

~~~text
Goal / Task JSON
      |
      v
Miniature AgentScheduler + EventStore + BudgetGovernor
      |
      +---- Studious RepoIntel CLI (read-only)
      |       exact Git SHA -> verified snapshot -> manifest
      |       -> Python AST/import graph/reverse graph/SCC groups
      |       -> bounded source context pack
      |
      +---- Miniature RepoIntel CLI snapshot (read-only)
      |       same contract, separate repository_id and SHA
      |
      v
Hermes CLI coding worker
      |
      +---- loopback OpenAI-compatible gateway
      |       -> single InferenceAdmissionScheduler
      |       -> configured OpenAI-compatible model backend
      |       -> measured input/output usage in EventStore
      |
      +---- Docker terminal (no network, no host env forwarding)
      |
      v
candidate patch artifact
      |
      v
fresh clean clone + pinned Docker evaluator (no network)
      |
      v
PASS / FAIL / INCONCLUSIVE -> human review -> Draft PR
~~~

**Важное разделение:** RepoIntel остаётся владельцем code graph и source snapshots; Miniature остаётся владельцем единственного Agent Task DAG, ledger, inference admission, budgets и evaluator. Hermes — worker, а не второй orchestrator. В один запуск можно передать несколько read-only PR/SHA контекстов, но задача может изменять только один целевой репозиторий и разрешённые пути.

## 1. Получить актуальные PR-ветки в локальные Git-клоны

Ниже — PowerShell. Заменить каталоги на ваши реальные checkout. Fetch только получает Git-объекты; он не изменяет main и не сливает PR.

~~~powershell
$SP = "C:\work\studious-pancake"
$MI = "C:\work\miniature-infrence"

git -C $SP fetch origin refs/pull/719/head:refs/remotes/origin/pr-719
git -C $SP fetch origin refs/pull/721/head:refs/remotes/origin/pr-721

git -C $MI fetch origin refs/pull/10/head:refs/remotes/origin/pr-10
git -C $MI fetch origin refs/pull/14/head:refs/remotes/origin/pr-14

git -C $SP rev-parse refs/remotes/origin/pr-719
git -C $SP rev-parse refs/remotes/origin/pr-721
git -C $MI rev-parse refs/remotes/origin/pr-10
git -C $MI rev-parse refs/remotes/origin/pr-14
~~~

PR #721 — stacked на #720 и включает его commit history. PR #14 — вершина stack #9–#13. Контексты добавлены раздельными идентификаторами, чтобы одинаковые SHAs из разных репозиториев не смешивались.

Зафиксированные в примере SHA — проверенные head SHA на 2026-12-02. Если GitHub head изменился, обновить repo_refs в локальном config по результату git rev-parse; не запускать работу с устаревшей вершиной.

## 2. Подготовить локальную конфигурацию

Скопировать пример в локальный файл, не коммитить его с персональными путями:

~~~powershell
Copy-Item examples/hermes/config.example.json config/hermes.local.json
~~~

В config/hermes.local.json задать:

- studious_root — локальный checkout Studious Pancake.
- repository_roots — два checkout; алиасы PR могут ссылаться на тот же checkout.
- repo_refs — точные 40-символьные SHA для каждого идентификатора.
- repo_intel_python_executable — Python из Studious .venv, обычно C:/work/studious-pancake/.venv/Scripts/python.exe.
- scratch_root и repo_intel_state_root — отдельные папки вне обоих Git checkout.
- inference.upstream_base_url — локальный HTTP origin с портом, например http://127.0.0.1:8000; Miniature сам добавит /v1/chat/completions.
- inference.model_id и profile_id — exact model ID и реально квалифицированный serving profile.
- terminal_image и evaluator_image — digest-pinned images в формате image@sha256:<64 hex>, уже загруженные в локальный Docker cache.

Не использовать placeholder-значения из JSON-примера в реальном запуске. Настройка специально ограничена loopback endpoint. Для удалённой MI300X-машины использовать явный SSH local port-forward на 127.0.0.1; платный удалённый endpoint нельзя подключать скрытно или без отдельного бюджета.

В конфиге нет API key value. При необходимости ключ upstream API читается из указанной переменной окружения только в host-процессе и не пробрасывается в Docker terminal.

## 3. Установить зависимости Miniature и запустить проверку

В активном venv Miniature:

~~~powershell
python -m pip install -e ".[inference,dev]"
~~~

Установить/проверить Hermes CLI отдельно — PR не пытается автоматически устанавливать его или менять пользовательский Hermes config.

В той же PowerShell-сессии:

~~~powershell
$env:INFERENCE_API_KEY = "<set only when the local upstream endpoint requires it>"
infctl hermes doctor --config config/hermes.local.json
~~~

doctor проверяет:
- Hermes CLI доступен в PATH;
- Docker daemon доступен;
- terminal и evaluator images имеют SHA-256 digest pins и уже закэшированы локально;
- inference endpoint отвечает на GET /health;
- все локальные репозитории содержат точные Git SHAs.

Никакие model completions, GPU instances или платные ресурсы на этапе doctor не запускаются.

## 4. Запустить одну задачу

Пример привязан к Miniature PR #10 как write target. Он читает контекст PR #719/#721 из Studious и main/#14 из Miniature, но изменяет только локальный клон точного SHA PR #10.

~~~powershell
infctl hermes run `
  --config config/hermes.local.json `
  --goal examples/hermes/goal.example.json `
  --task examples/hermes/task.example.json `
  --db state/hermes-agent.sqlite3
~~~

Для другого задания создать отдельные Goal/Task JSON. Обязательные ограничения:
- task.repository_id — только studious-pancake или miniature-infrence;
- task.base_commit совпадает с configured SHA целевого репозитория;
- task.context_repositories перечисляет дополнительные read-only snapshot IDs;
- task.owned_paths — узкий список путей для изменения;
- конечные token budgets заданы и не превышают goal budget;
- acceptance command выполняется отдельным evaluator и не считается доказательством только по сообщению Hermes.

## 5. Как зафиксировать обе стороны

Для изменения Studious:
- write target: repository_id = "studious-pancake";
- base commit — точный SHA PR/ветки Studious;
- Miniature и другие Studious PR передаются через context_repositories и остаются read-only.

Для изменения Miniature:
- write target: repository_id = "miniature-infrence";
- base commit — точный SHA PR/ветки Miniature;
- Studious и остальные Miniature PR остаются read-only контекстом.

Это намеренно **две отдельные задачи**, а не атомарная двухрепозиторная запись. После первой задачи можно создать Draft PR и закрепить его точный head SHA как read-only контекст второй задачи. Никакого автоматического push, PR creation, merge или release worker не делает.

## 6. Ограничения текущего MVP

- Только один активный Hermes worker; первый gateway pump обслуживает запросы последовательно в потоке-владельце EventStore.
- RepoIntel code graph в текущем upstream анализирует Python; другие языки остаются явными coverage gaps, не «полной поддержкой».
- Недоступный/устаревший snapshot, неподтверждённый hash/blob, небезопасные manifest exclusions, неизвестное потребление токенов при finite budget или непроверенный image приводят к BLOCKED/INCONCLUSIVE.
- Docker terminal работает без сети и без forwarded host env. Docker evaluator тоже без сети, с read-only container root и отдельным writable mount только для чистого checkout.
- Патч не принимается без independent evaluator и human review.
- Голосовой desktop интерфейс, многопользовательский agent fan-out и две одновременные записи в разные репозитории не входят в первый runnable slice.

**30M committed output tokens/hour** остаётся исследовательской целью из отдельного inference workstream, а не достигнутой скоростью и не предпосылкой запуска Hermes.

## Источники и связанные PR

- Studious Pancake #719 — function/problem/tool index.
- Studious Pancake #720 — voice-to-task RepoIntel contract.
- Studious Pancake #721 — two-repo RepoIntel shell runbook.
- Miniature #9 — Inkling-2-Mini / MI300X benchmark target.
- Miniature #10 — Agent Shell / durable control plane.
- Miniature #11–#14 — CLI bridge, context seed, Voice AgentOS and Russian voice-to-paper planning.
- Этот implementation PR stack-ится на ветку PR #10 и не заменяет эти зависимости.
