# Управление swarm через GitHub — практический протокол

**Состояние:** DESIGN ONLY / DISPATCH DISABLED  
**Назначение:** единый операторский канал для будущей системы. GitHub сейчас служит журналом/интерфейсом, но не запускает скрытое выполнение сам по себе.

## 1. Рекомендуемая схема

`Owner → один Control Issue → Command Parser → Task Ledger → Scheduler → Workers → Evaluator → Integrator → один Summary PR`

- Один central control issue/thread на кампанию, а не сотни разбросанных комментариев.
- Один parent goal; каждая работа получает Task ID, budget, allowed paths, acceptance и owner.
- Worker получает отдельный branch/worktree и ограниченный ChangeIntent.
- Работники возвращают commit/artifact/test receipt в ledger.
- Интегратор группирует только совместимые проверенные изменения в один PR на workstream/wave.
- Evaluator не должен быть тем же агентом, который написал изменение.

## 2. Команды оператора

При будущем включении parser должен принимать только строгие команды из центрального control issue:

```text
SWARM PAUSE
SWARM RESUME
SWARM STOP_AFTER_WAVE
SWARM FREEZE
SWARM CANCEL task=INF-123
SWARM PRIORITY task=INF-123 value=P1
SWARM LIMIT workers=4
SWARM LIMIT active_inference=2
SWARM STATUS
```

Команда — это текст с версионированным command ID, а не произвольное предложение. Для каждой команды сохранять автора, timestamp, sequence, scope, result и audit hash.

## 3. Безопасность команд

- Выполнять команды может только allowlist owner/operator GitHub IDs.
- Игнорировать команды в произвольных issue/PR, fork, code snippets и цитатах.
- Проверять repo, issue number, command schema, command ID и sequence.
- Дубликаты должны быть idempotent.
- `PAUSE/FREEZE/CANCEL` должны выполняться быстрее обычной очереди.
- Сбой LLM не должен блокировать STOP; аварийный halt — отдельный deterministic control path.
- Emoji reactions можно показывать как UI-сигналы, но **не** использовать как единственный управляющий протокол.

## 4. Как не получить 1000 PR

Не делать PR на каждую мелочь и не давать каждому агенту писать в main.

1. До 1000 — это допустимый размер очереди/набора логических задач, но не одновременно работающих генераций.
2. Дробить на bounded waves с фиксированным concurrency budget.
3. Каждый worker сдаёт короткий TaskReceipt: Task ID, base/head SHA, changed files, tests, result, blockers, usage/cost.
4. Локальный интегратор собирает проверенные патчи в один workstream branch.
5. Создаёт **один сжатый Draft PR** с несколькими независимыми секциями: summary, accepted tasks, files, tests, metrics, risks, unresolved items.
6. ChatGPT/человек читает этот PR, оставляет один общий review и точечные inline comments. Затем только нужная часть возвращается worker-ам.

Так мы будем читать десятки обзорных PR, а не тысячу шумных PR.

## 5. Команды/ревью через ChatGPT

В подключённом GitHub-контуре можно:
- получить PR, diff, файлы, комменты и review threads;
- оставить review/comment;
- предложить конкретный fix и затем обновить PR.

Это **ручной turn-based цикл**, если не настроен отдельный webhook-приёмник. Я не наблюдаю GitHub непрерывно между обращениями. Для review пользователь указывает PR/issue или просит проверить центральный control inbox; затем я читаю свежие данные и отвечаю в том же контуре.

## 6. Реальное время — что требуется отдельно

Для реакции на комментарий за секунды/минуты нужен собственный постоянно работающий control service:
- GitHub App webhook `issue_comment`, `pull_request_review`, `pull_request`;
- проверка подписи webhook и allowlist автора;
- durable command queue и idempotency key;
- control service отправляет команды Task Scheduler;
- scheduler обновляет статусы и пишет подтверждение обратно в GitHub.

GitHub Actions может быть простым event bridge, но критичные команды должны проходить в проверяемый сервис с durable state и out-of-band halt. Не запускать shell-команды из текста comment напрямую.

## 7. Границы ChatGPT Go

- Go включает доступ к Codex, но использование ограничено плановыми лимитами; сложные задачи и инструменты расходуют allowance по-разному.
- Codex Cloud не входит в Free/Go; поэтому Go сам по себе не предоставляет облачную ферму из 1000 Codex-агентов.
- Event-triggered Tasks в ChatGPT Work для GitHub activity недоступны на Free/Go. Нельзя рассчитывать, что ChatGPT Go автоматически проснётся на каждый PR comment.
- API usage не включён в Go и тарифицируется отдельно.
- GitHub connection в ChatGPT позволяет читать разрешённые файлы/репозитории, но доступность зависит от плана и поверхности продукта; подключение не означает непрерывный синхронизированный watcher.

**Практический вывод:** Go использовать как операторский/review cockpit в ручном цикле. Сам swarm, task queue, webhook, sandbox, budget governor и inference serving должны работать в вашей собственной инфраструктуре и оплачиваемых/бесплатных model-provider лимитах отдельно. Не рассчитывать, что подписка Go обеспечивает токены для 1000 workers.

## 8. Рекомендуемый режим старта

- Один операторский control issue.
- Один координатор и один integrator.
- Небольшая измеренная worker wave; расширять только после успешных replay/fault-injection тестов.
- Отдельный inference admission limit на GPU.
- Один Draft PR на завершённый workstream.
- Все агенты должны проверить `dispatch_enabled`, active goal и owner approval до старта.

Пока репозиторий FROZEN — этот документ не разрешает запуск.
