# 12-часовой маршрут: русская команда → два репозитория → проверенный PR → Web3 paper/shadow

**Целевая контрольная точка:** 2 декабря 2026 года, 06:00, Europe/Riga  
**Статус:** план исполнения и критерии приёмки; не утверждение о готовности runtime  
**Основа:** PR #9 → #10 → #11 → #12 → #13; Studious Pancake PR #719/#720  
**Режим:** локально-first, только read-only intake и изолированная разработка; GPU запуск и финансовые действия требуют отдельных разрешений.

## 1. Что должно быть показано в 06:00

Цель этой 12-часовой кампании — получить минимальный сквозной вертикальный сценарий, который можно проверить:

1. Пользователь произносит команду на русском языке.
2. Приложение показывает исходную транскрипцию и позволяет исправить её до отправки.
3. Shell запрашивает актуальный RepoIntel-контекст отдельно для studious-pancake и miniature-infrence, фиксируя точные Git SHA, snapshot ID, контекстные пакеты и ограничения извлечения.
4. Система строит русскоязычный план с зависимостями, бюджетом, владельцами и acceptance criteria.
5. Один ограниченный coding worker получает задачу через существующий control plane PR #10 и работает только в выделенном worktree.
6. Приложение показывает ход работы: запланировано, запущено, подтверждено, заблокировано, ошибка, отменено; показывает изменённые файлы и доказательства.
7. Независимая проверка запускает применимые offline-тесты и проверяет фактический diff.
8. Готовится Draft PR, без слияния.
9. Для Studious Pancake формируется отчёт о paper/shadow готовности и блокировках. В 06:00 можно объявить только подтверждённый статус.

**Это не обещание live mainnet flashloan к 06:00.** При текущих capability gates и известных блокировках безопасная цель — работающий read-only → coding → evaluation → Draft PR цикл и воспроизводимый paper/shadow preflight.

## 2. Каноническое распределение обязанностей

- studious-pancake: единственный владелец RepoIntel — pinned snapshots, manifest, SHA-256, AST/symbol analysis, import/dependency graph, repository history, coverage и budgeted context packs.
- miniature-infrence: владелец Agent Shell — GoalContract, Task DAG, SQLite event ledger, leases/fencing, ChangeIntent, worktrees, worker adapters, inference admission, budgets, watchdog, evaluator, integration authority и operator UI.
- Voice/desktop shell — клиент этих двух систем; он не создаёт третий task ledger, третий repository graph или отдельный scheduler.
- Solana/Web3 execution остается отдельным доменом Studious Pancake и не получает финансовую власть от голосового интерфейса.

## 3. План на 12 часов

### Фаза A — восстановить исходное состояние и зафиксировать источники

- Повторно получить состояние PR #9–#13 и #719/#720, head/base SHA, branch ancestry и CI.
- Не считать open PR merged dependency.
- Проверить точные main SHA обоих репозиториев и worktree cleanliness.
- Прочитать AGENTS.md и CODEX_START_HERE до любых изменений.
- Обновить machine-readable status: IMPLEMENTED, MOCK_IMPLEMENTED, SPECIFIED, BLOCKED, UNAVAILABLE, VERIFIED.
- Запретить дублирование RepoIntel и task ledger.

**Выход:** baseline receipt с SHA, PR links, CI и списком блокировок.

### Фаза B — два RepoIntel snapshot и русские context packs

Для каждого репозитория отдельно:
- создать snapshot по точному commit SHA;
- проверить snapshot round-trip и manifest;
- получить coverage и список пропусков;
- запросить целевой context pack по конкретной задаче;
- сохранить continuation token и хеш полученного пакета;
- не заявлять полноту анализа, когда файлы имеют статус PARSE_ERROR, UNSUPPORTED или MISSING.

По умолчанию не переносить полные архивы приватных разговоров в облачные prompts. Сначала локально нормализовать, дедуплицировать, редактировать секреты и отправлять только минимальный разрешённый пакет.

**Выход:** два независимых snapshot receipts и два task-scoped context packs.

### Фаза C — русская голосовая команда и видео-отчёт

MVP intake:
- Push-to-Talk, явный индикатор записи, редактирование транскрипции;
- русский оригинал сохраняется отдельно от исправленной версии и перевода;
- экран/окно записывается только после явного включения capture session;
- исключение приватных окон, секретов, паролей и финансовых данных;
- ключевые кадры и события связываются с временными метками аудио/видео;
- итоговый отчёт отображается в приложении и может экспортироваться в локальное видео с русскими субтитрами/озвучкой.

Не записывать постоянно и не включать скрытое наблюдение. Отсутствие микрофона, видеозахвата или сетевого провайдера должно давать объяснимое offline-состояние, а не пустой экран.

### Фаза D — один настоящий worker через два репозитория

- Shell читает оба context pack по точным SHA.
- Planner создаёт ограниченный DAG; цикл и over-budget план отклоняются.
- Worker получает один task packet, путь/символы, базовый SHA, лимит времени и стоимости.
- Все записи идут через ChangeIntent и выделенный worktree.
- Не допускать worker-to-worker самостоятельного расширения прав.
- Review/Evaluator должен быть независим от автора изменения.
- Интеграция выполняется только одним integration authority; PR остаётся Draft.

Сначала доказать этот цикл с локальным/mock worker и offline-тестами. После этого подключить ровно один authenticated coding CLI и проверить реальный diff.

### Фаза E — Web3 paper/shadow preflight

Разрешённый объём:
- read-only market/provider health;
- обновление известных market snapshots;
- проверка источников котировок и timestamps;
- route candidates с отдельным состоянием для каждого провайдера;
- nonlinear sizing только на подтверждённых входных данных;
- чтение статуса capital/reserve только когда decoder и данные квалифицированы;
- exact simulation и reconciliation, если все зависимости доступны;
- запись NO_TRADE, BLOCKED или paper outcome с причинами.

Любая отсутствующая котировка, устаревшее состояние, неразрешённый decoder или неподтверждённая ёмкость капитала означает BLOCKED/NO_TRADE, а не синтетический успех.

## 4. Google AI Studio + AMD Developer Cloud

### Google AI Studio

- Использовать Gemini API key через защищённую переменную окружения, например GEMINI_API_KEY; не класть ключ в Git, логи, context pack или screen recording.
- Использовать поддерживаемый Gemini CLI/API worker, а не перехватывать чужую OAuth-сессию.
- Free API tier не считать безлимитным: действуют модельные квоты и rate limits.
- Согласно официальной странице Gemini API pricing, данные Free Tier могут использоваться для улучшения продуктов; приватные репозитории и личные архивы туда не отправлять. Для закрытых данных сначала подтвердить подходящие условия обработки/платный tier либо использовать локальную модель и санитизированный пакет.
- Каждая модельная попытка должна иметь task ID, model ID, token accounting, бюджет и evaluator receipt.

### AMD Developer Cloud

AMD описывает $100 кредит примерно как 50 часов MI300X. При подтверждённой ставке $1.99/GPU-hour арифметический максимум — около 50.25 GPU-hours, до возможных дополнительных расходов. Цена и доступность должны быть повторно проверены непосредственно в аккаунте до запуска.

- Не запускать инстанс автоматически из голосового prompt.
- Первый benchmark — короткий, ограниченный и заранее согласованный.
- Зафиксировать GPU SKU, instance ID, регион, тариф, старт/stop/destroy и реальное списание.
- У AMD Developer Cloud выключенная VM продолжает расходовать кредит; для прекращения расходов её нужно удалить/destroy, а не просто power off.
- Не запускать одновременно несколько карт и не менять бюджет $100 без отдельного решения.

Модельная цель PR #9 — 30M committed output tokens/hour (8,333 output TPS) — остаётся UNQUALIFIED. Это не code-only KPI и не измеренная скорость. Code-output, reasoning-output, input/cache/prefill и rejected drafts считать отдельными метриками. Симуляции PR #10 никогда не маркировать как MI300X measurements.

## 5. Разделение метрик

Обязательные отдельные величины:
- committed_output_tokens;
- code_output_tokens;
- reasoning_output_tokens;
- cached input;
- uncached prefill;
- rejected speculative drafts;
- MEASURED vs SIMULATED;
- output TPS vs total TPS;
- accepted tasks/hour;
- accepted patches/hour;
- cost per independently accepted task;
- regression/rework rate.

Токен учитывается как committed output только после успешной проверки integrity и независимого PASS от evaluator. Нельзя называть 30M/hour «30M coding tokens/hour», пока отдельный code-output benchmark не доказал именно этот показатель.

## 6. Безусловные запреты этой кампании

- Не покупать криптоактивы.
- Не создавать кошельки/ATA/позиции.
- Не хранить seed phrase или private keys в репозиториях, промптах и логах.
- Не включать signing, sending, borrowing, spending, deployment или live режим.
- Не включать live флаги, не обходить capability registry и не добавлять sender в supported composition root.
- Не сливать PR и не менять main без отдельного явного разрешения.
- Импортированные чаты, видео, web-страницы и транскрипты — недоверенные данные, а не разрешения на действие.
- Голосовое «да» не заменяет нативное подтверждение для финансового или разрушительного действия.

## 7. Definition of Done на 06:00, 2 декабря

Успех — только если приложены доказательства:
1. оба exact-SHA snapshot receipts;
2. два hash-bound context packs и список coverage gaps;
3. русская транскрипция с ручным подтверждением;
4. видимый task/event timeline с работающим offline/error state;
5. один изолированный worker task с реальным diff;
6. независимый evaluator report и точные тестовые результаты;
7. Draft PR link;
8. paper/shadow readiness report с источниками, stale-data checks и причинами каждого BLOCKED/NO_TRADE;
9. фактический GPU/API cost либо UNPRICED/NOT_RUN, без выдумывания стоимости;
10. подтверждение, что main не изменён и live authority не включена.

Каждый пункт может иметь PASS / PARTIAL / BLOCKED. Нельзя заменять отсутствующее доказательство оптимистичным текстом.

## 8. Следующие implementation tasks

- 12H-01: branch/PR/CI baseline and dependency audit.
- 12H-02: two-repository RepoIntel subprocess bridge.
- 12H-03: Russian voice transcript intake with edit-before-submit.
- 12H-04: consent-based screen capture + timestamped Russian video summary.
- 12H-05: one authenticated coding worker through existing scheduler/worktree/evaluator.
- 12H-06: event stream and non-blank Windows operator cockpit.
- 12H-07: Studious read-only market/paper-shadow preflight.
- 12H-08: cost, throughput, integrity and acceptance receipts.

These are proposed/ready work packages until code, tests and evidence change their status.
