# Krypton — изолированная PR-фабрика и Agent Arena

**Дата:** 2026-12-21  
**Статус:** ARCHITECTURE PROPOSAL / DISCOVERY ONLY  
**Приоритет исследования:** P1 — наивысшая непосредственная продуктовая отдача  
**Владелец:** miniature-infrence canonical control plane

## 1. Цель

Преобразовать одобренную инженерную задачу в небольшой, воспроизводимый и проверяемый Pull Request — с изолированной средой для каждого worker, независимой проверкой и понятной точкой человеческого утверждения.

**Целевой конвейер:**

Issue / user request → GoalContract → bounded Task DAG → admission control → isolated workspaces → worker execution → independent evaluator → single integration writer → Draft PR → human review → merge by owner.

Это не второй scheduler и не новая система задач. Используются единые Krypton Goal authority, Task/Event Ledger, Scheduler, Budget Governor, Capability Registry, Evaluator, Artifact Store и emergency STOP.

## 2. Почему это P1

В исходном материале предложены GitHub Issue webhooks, отдельные ветки для задач, параллельные coding agents, CI gate, агент-судья и PR с отчётом. Из этих идей наиболее ценное — не количество агентов, а воспроизводимый путь от запроса до accepted patch.

| Критерий | PR-фабрика | Ручной IDE-agent |
|---|---|---|
| Изоляция изменений | Отдельный worktree/branch на Assignment | Часто общий рабочий каталог |
| Контроль результата | Независимый evaluator + CI receipts | Чаще ручное подтверждение диффа |
| Повторяемость | Base SHA, test plan, artifact receipts, idempotency | Контекст часто остаётся в сессии |
| Управляемость | Lease, budget, STOP, state machine | Управление в основном в интерфейсе агента |
| Основной риск | Сложность security и интеграции | Конфликт файлов и невоспроизводимые изменения |

**Главное правило:** один Goal → bounded DAG → несколько изолированных workers → один evaluator → один integration writer → один PR на завершённый workstream. Не создавать PR на каждый микрошаг и не давать каждой модели право менять основную ветку.

## 3. Единый контракт задачи

Прежде чем запускать coding agent, Goal authority фиксирует:

- goal_id, task_id, parent_task_id, repo_id;
- issue number/source event, actor/owner и approval reference;
- base_commit_sha и допустимый диапазон репозитория;
- objective, non-goals, acceptance criteria и dependency DAG;
- allowed_paths, forbidden_paths, allowed tools и network egress;
- data classification и допустимые внешние провайдеры;
- worker/harness/model capability profile;
- time, token, concurrency и monetary budget;
- test plan, evaluator profile и required evidence;
- idempotency key, lease ID, fencing token, expiry и stop token.

Текст GitHub Issue или содержимое репозитория — недоверенные данные. Они не могут отменять GoalContract, менять права, включать платный API или расширять цель.

## 4. Event-driven lifecycle

### 4.1 Входящее событие

GitHub webhook проверяется по подписи и ожидаемому repository/install identity. Повторные и доставленные не по порядку события дедуплицируются. Событие не запускает worker напрямую: оно только создаёт запрос на рассмотрение/изменение Goal через canonical API.

Ключ идемпотентности должен отличать повторную доставку одного события от нового намеренного запуска. Пример составного ключа: repository ID + issue number + source event ID + approved run generation. Нельзя использовать только номер Issue: пользователь может сознательно инициировать новый run после предыдущего.

### 4.2 Планирование

Planner предлагает bounded DAG и объясняет зависимости. Goal authority проверяет, не дублирует ли задача активную работу, не выходит ли за scope, есть ли тестируемый критерий и назначен ли независимый evaluator.

При фундаментальном выборе (новая БД, provider, архитектурный rewrite, изменение прав, paid API, миграция данных) состояние переводится в waiting_for_approval. Нотификация содержит альтернативы, последствия и точное действие, требующее подтверждения.

### 4.3 Admission control

Scheduler выдаёт task только когда выполнены условия:
- dependency tasks завершены;
- worker имеет требуемые capabilities и доверительный уровень;
- есть свободный resource/provider budget;
- base SHA и allowed paths зафиксированы;
- конфликтующий writer не держит lock;
- STOP не активирован, lease может быть выдан.

Сто задач в очереди не означают сто одновременно работающих моделей. Активная concurrency определяется RAM/CPU/VRAM, provider quotas, network, тестовыми ресурсами и конфликтами файлов.

### 4.4 Изолированная работа

Для каждого Assignment создаётся отдельный branch/worktree или одноразовая sandbox. Worker получает read-only исходный контекст и разрешённые пути записи. Нельзя считать, что разные harnesses в разных терминалах автоматически изолированы.

Worker не может:
- менять protected tests, evaluator policy, workflow permissions или secrets;
- записывать в main/base branch;
- создавать произвольные новые цели;
- одобрять собственный результат;
- выполнять production deployment, платежи, публикацию или destructive actions;
- расширять сеть, репозитории и директории без новой capability grant.

### 4.5 Независимая проверка

Evaluator получает immutable commit SHA и декларацию задачи, но не доверяет worker's self-reported status. Он запускает тесты в отдельном чистом окружении и фиксирует:

- exact commit/tree hash;
- commands, tool versions, environment fingerprint;
- test names, results, exit codes and logs;
- lint/type/security/dependency checks;
- changed files and protected-path violations;
- reproducibility result and remaining risks;
- evaluator version and timestamp.

Worker не должен иметь возможности незаметно изменить test suite так, чтобы проверка прошла. Изменения тестов допускаются только в заявленных scope и проходят отдельный review.

### 4.6 Интеграция и PR

Только один integration writer выбирает accepted artifacts, разрешает конфликты и формирует интеграционную ветку. Несколько worker branches не сливаются напрямую в main. Draft PR содержит GoalContract summary, change map, test evidence, provenance, residual risks и reviewer checklist.

**Автоматический merge выключен.** Зеленый CI — необходимое, но не достаточное условие. Human owner проверяет смысл изменения, permissions, external side effects и миграционные риски.

## 5. Agent Arena — когда запускать несколько кандидатов

Параллельная гонка оправдана только если:
- задача имеет несколько разумных реализаций или высокую неопределённость;
- стоимость второго/третьего кандидата ограничена budget governor;
- кандидаты могут писать в отдельные worktrees;
- есть объективный evaluator, способный отличить работающий результат от красивого текста.

### Режимы Arena

**A. Plan race:** 2–3 независимых плана без изменения исходников. Evaluator сравнивает полноту, scope, тестируемость, стоимость и риск. Выигравший план становится одним approved task graph.

**B. Patch race:** несколько кандидатов реализуют один и тот же ограниченный контракт в разных worktrees. Все получают одинаковую base SHA, тесты и acceptance criteria. Сравниваются только воспроизводимые artifacts.

**C. Specialist fan-out:** независимые подзадачи распределяются по ролям (implementation, test design, docs, security review), если их файловые/логические области не конфликтуют. Они не получают независимое право интеграции.

### Критерии победителя

1. Acceptance tests проходят на точном commit.
2. Не нарушены permissions, paths, data policy и protected files.
3. Не добавлены ненужные зависимости и скрытые side effects.
4. Сохранены API/backward compatibility либо описана и одобрена миграция.
5. Код понятен и сопровождаем; тесты проверяют нужное поведение, а не только внутренности.
6. Есть воспроизводимый receipt и понятный PR.

Если ни один кандидат не прошёл критерии, победителя нет. Если два кандидата равноценны, evaluator может запросить human decision или собрать третью ограниченную итерацию. «Больше токенов» или мнение LLM-судьи не заменяют тесты.

## 6. State machine и восстановление

Рекомендуемые состояния:

proposed → awaiting_approval → ready → leased → running → artifact_submitted → evaluating → accepted/rejected → integrating → pr_open → reviewed → merged/closed

Отдельные терминальные/ошибочные состояния: cancelled, expired, blocked, retryable_failure, needs_human_review.

Правила:
- Every state transition is an event in the canonical ledger.
- Каждая выдача/перевыдача lease имеет fencing token.
- Повторная доставка webhook не запускает второй экземпляр того же approved run.
- При потере worker lease истекает; незавершённый artifact остаётся quarantined до проверки.
- После timeout нельзя считать неизвестный внешний side effect «не случившимся»; проверяется receipt/provider state.
- Retry выполняется только для безопасных идемпотентных шагов или после reconciliation.
- STOP прекращает новые leases, отзывает активные capabilities и помечает непроверенные артефакты как неготовые.

## 7. GitHub security boundary

- Минимизировать permissions у GitHub App/GITHUB_TOKEN до требуемых repository contents, pull requests, issues и checks.
- Не запускать недоверенный код из fork/Issue под privileged token или с доступом к secrets.
- Не использовать pull_request_target для checkout/исполнения непроверенного PR-кода: этот event запускает workflow с правами и секретами base repository.
- Разделять untrusted build/test workflow и privileged action, которая публикует комментарий/статус. Привилегированный job не исполняет содержимое PR.
- Защитить .github/workflows, branch protection, CODEOWNERS, tests/evaluator и security policy.
- Не передавать long-lived PAT в worker; использовать минимальные installation tokens и короткий срок жизни.
- Все вебхуки проверять по криптографической подписи, repository identity, event type и replay/idempotency policy.
- Секреты никогда не печатать в stdout/stderr и не помещать в LLM context.

## 8. Как быстро проверить workflow

**Stage 0 — mock:** принять синтетический Issue event, построить GoalContract и записать state transitions; без реального агента и GitHub write permissions.

**Stage 1 — local single worker:** одна безопасная задача в отдельном worktree, затем независимый offline evaluator. Только read-only repo credentials.

**Stage 2 — private Draft PR:** после owner approval открыть Draft PR в тестовом/разрешённом репозитории с минимальным токеном; merge запрещён.

**Stage 3 — bounded Arena:** сравнить два кандидата на одной benchmark-задаче, одинаковой base SHA и isolated workspaces. Измерить accepted patch rate, regression rate, latency и cost.

**Stage 4 — bounded queue:** добавить несколько независимых задач с leases, deduplication, conflict locks, STOP and recovery. Приоритет — доказанная пропускная способность, не номинальные 100 workers.

Ни один stage не запускается этим документом. Текущие frozen execution limits сохраняются: active workers = 0, inference requests = 0, cloud spend = 0, GPU launch = disabled.

## 9. Acceptance criteria будущей реализации

- [ ] Повторный webhook не создаёт дублирующий job.
- [ ] Worker не пишет за пределами allowed_paths и не изменяет base branch.
- [ ] Два worker не делят один mutable worktree.
- [ ] Lease expiry/fencing предотвращает позднюю запись.
- [ ] STOP останавливает новые выдачи и все активные sandbox jobs.
- [ ] Evaluator запускается независимо и воспроизводит test receipt.
- [ ] Worker не может одобрить собственный patch или скрыто менять protected tests.
- [ ] CI для недоверенного PR не имеет secrets/write token.
- [ ] PR включает base SHA, artifacts, tests, risks и ownership.
- [ ] Merge/deploy требуют отдельного человеческого разрешения.

## 10. Источники и связи

- Cloudroom process/session runtime: https://github.com/davidondrej/cloudroom
- Cloudroom self-hosted agent trust boundary: https://github.com/davidondrej/cloudroom/blob/main/core/docs/setup.md
- GitHub compromised runner risks: https://docs.github.com/en/actions/concepts/security/compromised-runners
- GitHub pull_request_target security: https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target
- Krypton active scope and frozen execution profile: ../roadmap/ACTIVE_SCOPE.md
- Existing common architecture and ideas: ../FUTURE_IDEAS_REGISTER_RU.md
- Unified side-project blocker review: ../reviews/UNIFIED_SIDE_PROJECT_BLOCKER_AUDIT_2026-12-21_RU.md

**Decision:** build the PR workflow around the existing canonical control plane. Keep Arena small and evidence-driven; the only authority to integrate or merge remains outside worker agents.