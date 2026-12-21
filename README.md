# Miniature Inference — управляемая инженерная фабрика

<aside>
**Состояние: FROZEN / DISPATCH DISABLED.** Это репозиторий архитектуры и подготовки будущей инженерной фабрики, а не очередь бесконечных задач.
</aside>

## Единственная будущая цель

Создать безопасную, бюджетно-ограниченную систему, которая координирует инженерных агентов, распределяет задачи по **четырём физическим ускорителям** и собирает проверенные результаты в небольшое число интеграционных PR.

**Пока не утверждены:** точные ускорители/SKU, межсоединение, CPU/RAM/storage, провайдер, модель/checkpoint, runtime, precision, бюджет и acceptance suite. Не подставлять старые значения из исторических документов.

## Сейчас

1. Прочитать [краткий исполнительный бриф](docs/REPO_EXECUTION_BRIEF_RU.md).
2. Прочитать [инструкцию агентам](AGENTS.md).
3. Все 25 INF- и 15 MVP-пакетов находятся в parked. Из прежних 69 открытых PR 68 закрыты как FROZEN (ветки сохранены); открыт только PR очистки #126. Не диспетчеризировать старые ветки и backlog.
4. Единое направление Krypton Personal Media & Intelligence OS разрешено к product discovery и документационному проектированию. Не создавать разрозненные side-projects: Media Studio, Memory Vault, Voice Studio, Security, Network Delivery и Web3 — модули одной программы. Реальные интеграции, agent dispatch, GPU/cloud launches, model downloads, paid APIs и публикации остаются gated отдельными scope/permission/budget approvals. См. [аудит блокировок](docs/reviews/UNIFIED_SIDE_PROJECT_BLOCKER_AUDIT_2026-12-21_RU.md).

## Источники управления

- [Будущие идеи — без диспетчеризации](docs/FUTURE_IDEAS_REGISTER_RU.md)
- [Управление через GitHub и ChatGPT](docs/OPERATOR_AND_GITHUB_SWARM_PROTOCOL_RU.md)
- [Замороженный INF backlog](docs/roadmap/WORK_PACKAGE_BACKLOG.json)
- [Замороженные MVP workstreams](docs/roadmap/MVP_WORKSTREAMS.json)
- [Текущий active scope](docs/roadmap/ACTIVE_SCOPE.md)
- [Нейтральный execution profile](docs/roadmap/ACTIVE_EXECUTION_PROFILE.json)

## Правила результата

- Один Goal → один bounded DAG → изолированные workers → независимый evaluator → один integrator.
- Не создавать PR на каждую мелочь; выпускать один сжатый PR на завершённый workstream.
- 1000 логических задач не означают 1000 одновременных inference streams.
- Любые действия с облаком, секретами, публичными endpoints и расходами требуют явного owner approval.
- Никакой агент не может самостоятельно расширять родительскую цель, включать новые модули в implementation scope или менять execution limits.

Исторические ветки и Draft PR сохранены как архив идей, пока владелец не выберет и не утвердит новую ограниченную кампанию.
