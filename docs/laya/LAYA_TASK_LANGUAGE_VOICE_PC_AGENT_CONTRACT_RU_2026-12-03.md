# Laya Task Language — Voice, PC, Memory and Governed AI Agents

**Статус:** PROPOSED / документационный контракт / Draft PR.  
**Дата:** 2026-12-03.  
**Владелец:** Miniature Inference — Laya UX и единственный Task DAG/control plane.  
**Потребители:** Notion Memory Adapter, Studious Pancake read-only RepoIntel, существующие Miniature EventStore/AgentScheduler/worker/evaluator.

## 1. Цель продукта

Laya — голосовой и настольный интерфейс оператора Krypton. Пользователь говорит по-русски, английски или-латышски, выбирает файл/окно/репозиторий и поручает AI-агентам исследование, программирование, тестирование, подготовку PR или отчёта.

Пример команды:

> «Лая, проверь два репозитория, найди блокеры по открытым PR, подготовь следующий Draft PR, обнови Notion и запиши короткий видеоотчёт. Ничего не сливай, не публикуй и не подписывай».

Laya превращает запрос в структурированный **Laya Task Contract (LTC)**. Голос и текст — только способы ввода. Каноническая задача — типизированный документ с целью, контекстом, ограничениями, бюджетом, агентами, выходными артефактами и approval gates.

Laya не является универсальным shell-исполнителем, а транскрипт не является разрешением на побочное действие.

## 2. Канонические владельцы — без дублирования систем

| Система | Единственный владелец | Ответственность |
|---|---|---|
| Laya Desk | Miniature #32 | UI, голос, task preview, результаты |
| Windows capture / local STT | Miniature #72 | Видимый захват выбранного источника и локальная транскрипция |
| Выбранный импорт | Miniature #70 | Явно выбранные файлы и ограниченный импорт Chrome History |
| Universal Memory | Существующий Miniature Memory #25 | Каноническая память, provenance и approved decisions |
| Notion | Notion Adapter в Miniature | Читаемая база знаний, решения, задачи и ссылки |
| Repository graph / RepoIntel | Studious #700/#702/#703/#723 | Read-only graph, retrieval и SHA-bound capsules |
| Task DAG / scheduler / ledger | Miniature Task 001 / EventStore / AgentScheduler | Единственный control plane, leases, budgets, worktrees, cancellation |
| Independent evaluation | Miniature evaluator | Проверка actual diff, tests, acceptance и evidence |
| Video report | Miniature Laya media/report adapter | Рендеринг отчёта из выбранных материалов и проверенных событий |
| Signing/payment authority | Отдельный human-controlled provider | Подпись и финансовое подтверждение вне AI worker |

Notion не становится второй execution database. GitHub остаётся источником актуального состояния PR, веток, commits и checks. Studious не становится вторым scheduler. Laya не создаёт параллельный task ledger.

## 3. Laya Task Language (LTL) v1

LTL — небольшой декларативный язык задач. Это не Python, PowerShell и не произвольный код. Голосовая команда никогда не исполняется напрямую.

### 3.1 Типы действий

| Операция | Назначение | Политика по умолчанию |
|---|---|---|
| CAPTURE | Запустить видимую запись или выбрать готовое медиа | Только явное действие пользователя |
| TRANSCRIBE | Получить текст с таймкодами | Только выбранный источник |
| RECALL | Найти утверждённые записи памяти и точный SHA-контекст | Read-only |
| PLAN | Построить план и DAG | Можно подготовить автоматически |
| INSPECT | Читать файлы, PR, CI, issues и evidence | Read-only |
| PROPOSE | Подготовить Notion draft, patch или Draft PR | Ограниченный scope/worktree |
| TEST | Запустить разрешённые тесты | Изолированный worker |
| RENDER | Создать preview-видео и отчёт | Только утверждённые артефакты |
| PUBLISH | Опубликовать внешний материал | Отдельное подтверждение |
| SIGN | Подготовить пакет на электронную подпись | Подписание выполняет сам пользователь у провайдера |
| MERGE | Слить GitHub PR | Human approval; выключено по умолчанию |
| PAY | Инициировать платёж/транзакцию | Запрещено AI worker; отдельный signer и human approval |
| BORROW | Задействовать заём/flashloan | Только research/paper/shadow в текущем scope |
| STOP | Отменить задачу и отозвать временные разрешения | Доступно оператору всегда |

### 3.2 Канонический контракт

Пример ниже — предлагаемый формат LTL v1, а не утверждение о существующем parser/runtime.

~~~yaml
api_version: laya.task/v1
kind: TaskContract
id: generated-by-control-plane
locale: ru-RU
request:
  text: "Проверь два репозитория, обнови Notion, подготовь Draft PR и видеоотчёт"
  source:
    type: voice_or_text
    transcript_ref: artifact://source-transcript
    source_sha256: "<sha256>"
goal:
  outcome: "Проверяемая сводка, план зависимостей и Draft PR"
  acceptance:
    - "Каждый факт имеет URL, commit SHA или evidence receipt"
    - "Изменения ограничены разрешёнными путями"
    - "Видео показывает проверенные действия и не содержит секретов"
repositories:
  - name: BobIvans/miniature-infrence
    base_sha: "<exact-sha>"
    mode: propose
  - name: BobIvans/studious-pancake
    base_sha: "<exact-sha>"
    mode: read_only
memory:
  notion:
    mode: read_and_propose
    save_approved_decisions: true
  retrieval:
    strategy: hybrid_keyword_vector_graph
    max_context_tokens: 12000
agents:
  team:
    - coordinator
    - repo_researcher
    - implementer
    - test_engineer
    - independent_reviewer
    - video_producer
  max_parallel_workers: 3
  max_retries: 1
limits:
  max_runtime_minutes: 45
  max_cost_eur: 0
  allowed_paths:
    - "docs/laya/**"
    - "docs/krypton/**"
  denied_capabilities:
    - arbitrary_shell
    - host_admin
    - secret_access
    - wallet_signing
    - payment
    - trading
    - borrowing
    - deployment
    - auto_merge
    - legal_signature
outputs:
  - evidence_report
  - notion_proposal
  - draft_pull_request
  - video_preview
approval:
  plan_review: required
  branch_write: after_plan_preview
  external_publish: human_required
  merge: human_required
  payment: deny
  electronic_signature: human_only
  on_ambiguity: stop_and_ask
