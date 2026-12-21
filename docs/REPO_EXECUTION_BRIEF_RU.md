# Краткий исполнительный бриф — Miniature Inference

**Состояние репозитория:** FROZEN / DISPATCH DISABLED  
**Редакция:** 2026-12-15  
**Будущая целевая среда:** 4 физических ускорителя; точные SKU, interconnect, память, хост и провайдер пока НЕ УТВЕРЖДЕНЫ.  
**Модель и runtime:** НЕ ВЫБРАНЫ. В активных документах не фиксировать конкретные model ID или checkpoint.

## 1. Единственная цель верхнего уровня

Построить управляемую фабрику инженерной работы, которая принимает цель владельца, раскладывает её на ограниченный граф задач, запускает специализированных работников в изолированных средах, проверяет результаты независимым evaluator и выпускает небольшое число качественных интеграционных PR.

**Оптимизируем:** принятые и проверенные изменения на единицу времени/стоимости. Не количество запущенных агентов, токенов, веток или PR.

## 2. Что разрешено сейчас

Только чтение, аудит и подготовка архитектуры. Пока владелец не утвердил новый hardware/model/runtime manifest:

- не запускать coding/research swarm;
- не выбирать задачи из backlog или открытых PR;
- не устанавливать новые inference engines и не скачивать checkpoints;
- не запускать GPU, облачные инстансы, benchmark или оплачиваемые API;
- не создавать несвязанные side-projects; единая Krypton Personal Media & Intelligence OS разрешена к discovery/design, но не к автоматическому исполнению;
- не менять main и не сливать PR без отдельного разрешения владельца.

Продуктовая цель верхнего уровня теперь — Krypton Personal Media & Intelligence OS. Разрешены архитектура, требования, исследование API, threat models, схемы данных и offline/mock prototypes. Применение модулей к реальным аккаунтам, записям, PC files, платным API и облакам требует отдельного GoalContract и permission/budget gates. Inference/GPU runtime остаётся FROZEN.

## 3. Родительская продуктовая программа

Ранее отдельные идеи объединяются в одну модульную программу: Media Studio (SoundCloud/YouTube/TikTok/Music Waves), Universal Memory Vault (ChatGPT export + разрешённые папки PC + библиотека файлов), Voice Studio/Desktop Automation, Secure Automation/Endpoint Protection, Secure Data Delivery (CDN/cache/compression для собственных сервисов), Optional Web3 Trust и Real-Time Agent Control Plane. Полный scope и решения по блокировкам находятся в [аудите](reviews/UNIFIED_SIDE_PROJECT_BLOCKER_AUDIT_2026-12-21_RU.md).

Не создавать параллельные task ledgers, schedulers, RepoIntel graphs или memory stores. Модули используют общие платформенные сервисы, а внешние адаптеры изолированы по OAuth scopes, permissions, quotas и budget.

## 4. Будущая архитектура inference/runtime — после утверждения спецификации

1. **Goal / Task Authority** — одна цель, дерево задач, зависимости, приоритеты, acceptance criteria.
2. **Agent Runtime** — изолированные worktrees/containers, capability registry, task leases, fencing и bounded retries.
3. **Inference Gateway** — один выбранный runtime adapter, очередь запросов, admission control, batching/cache и измеряемое распределение нагрузки.
4. **Repo Intelligence** — повторное использование существующего canonical RepoIntel; второй граф/индекс не создавать.
5. **Evaluator + Integration** — независимые тесты, воспроизводимый replay, ChangeIntent, один интегратор и контролируемый merge.
6. **Operator Control + Evidence** — команды остановки/паузы, dashboard, audit trail, метрики, бюджет и аварийный halt.

## 5. Обязательные входы для разблокировки

Владелец должен утвердить один версионированный manifest:

- 4 точных GPU/ускорителя, память каждого, interconnect/topology;
- CPU, RAM, NUMA, local NVMe, сеть и хостовая ОС;
- провайдер/регион, доступность, цена, кредит, лимит расходов и teardown;
- exact model/checkpoint/revision/tokenizer и лицензия;
- runtime/precision/kernel compatibility и образ контейнера;
- workload: coding, reasoning, context size, desired concurrency;
- quality floor, benchmark dataset, acceptance criteria;
- maximum workers, maximum active inference requests и stop conditions.

Пока любое обязательное поле отсутствует — `dispatch_enabled=false`.

## 6. Первый будущий implementation sequence

После утверждения manifest выполнять по одному этапу, а не все параллельно:

- **P0:** capability fingerprint, manifest resolver, бюджетный и safety gate;
- **P0:** единый task ledger, leases/fencing, worktrees, cancellation;
- **P0:** independent evaluator и воспроизводимый offline replay;
- **P1:** подключение выбранного inference runtime и профилирование четырёх ускорителей;
- **P1:** bounded worker pool, integration queue, один сжатый PR на законченный workstream;
- **P1:** operator inbox, телеметрия, pause/resume/stop;
- **P2:** контекстное сжатие, RepoIntel retrieval, tool adapters, cache/optimization experiments;
- **P2:** память навыков, distillation, formal verification, multimodal UI и прочие идеи — только при отдельном доказанном спросе.

## 7. Правило масштаба

1000 логических задач или сессий — это возможный размер очереди, а не разрешение одновременно запускать 1000 генераций. Фактический active worker/inference limit выводится из измеренного CPU/RAM/GPU/IO/evaluator capacity и бюджета. Начинать с малого, расширять ступенями и иметь global pause/kill switch.

## 8. Источники истины

- [Инструкция агентам](../AGENTS.md)
- [Реестр будущих идей](FUTURE_IDEAS_REGISTER_RU.md)
- [Протокол управления через GitHub](OPERATOR_AND_GITHUB_SWARM_PROTOCOL_RU.md)
- [Замороженный backlog](roadmap/WORK_PACKAGE_BACKLOG.json)
- [Замороженные MVP-workstreams](roadmap/MVP_WORKSTREAMS.json)

**Это архитектурная рамка, не команда на запуск. Пока статус FROZEN — никакой агент не должен самостоятельно выбирать следующую задачу.**
