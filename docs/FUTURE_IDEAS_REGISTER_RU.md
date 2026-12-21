# Реестр будущих идей — НЕ ДИСПАТЧИТЬ

**Состояние:** FUTURE / HOLD  
**Дата среза:** 2026-12-15  
**Правило:** идеи сохраняются для последующего отбора, но не являются разрешением на реализацию.

## 1. Что есть в репозитории сейчас

- 25 INF work packages — все в статусе `proposed`.
- 15 MVP work packages — все в статусе `proposed`; часть пересекается с INF.
- 57 legacy packages в старом архивном backlog.
- До очистки было 69 открытых PR: 68 Draft и 1 обычный открытый PR. Все 68 прежних PR закрыты как FROZEN, ветки/коммиты сохранены; открыт только cleanup PR #126.
- 42 файла в `main`.

Эти числа описывают накопленные документы/предложения, а не 109 независимых готовых задач. PR и backlog могут описывать одни и те же функции. Ничего из этого не диспетчеризируется автоматически. Закрытые PR можно найти в [истории закрытых PR](https://github.com/BobIvans/miniature-infrence/pulls?q=is%3Apr+is%3Aclosed); их закрытие не удаляло ветки или коммиты.

## 2. Сжатая карта всех направлений

### A. Ядро агентной фабрики
- Единая цель и граф задач с зависимостями.
- Task ledger, event log, leases, heartbeats, fencing, retries и recovery.
- Capability registry, worker adapters и изолированные worktrees.
- ChangeIntent до записи, diff validation после записи.
- Budget governor, limits, rate/concurrency control, cancellation и emergency stop.
- Один интеграционный writer и один независимый evaluator.

### B. Инференс и вычислительная среда
- Универсальный hardware fingerprint и versioned capability manifest.
- Размещение и совместимость выбранной модели с четырьмя ускорителями.
- Один primary inference runtime; альтернативы — отдельные benchmark lanes.
- Scheduler, continuous batching, cache/prefix reuse, chunked prefill, KV management.
- Kernel profiling, graph capture, quantization/speculative decoding только при точной поддержке.
- Host RAM/NUMA/PCIe/NVMe и multi-accelerator communication.
- Cost-aware placement, workload queue и GPU admission.

### C. Измерение качества и эффективности
- Реальный coding-task corpus и deterministic replay.
- Метрики committed output отдельно от input/cache/prefill/rejected drafts.
- TTFT/ITL, p50/p95/p99, throughput, utilization, memory, cost.
- Тесты качества кода, reasoning, tool calls и многошаговой работы.
- Solo vs swarm сравнение; accepted patches/tasks per dollar.
- A/B ablations, profiler evidence, rollback и regression gates.

### D. Контекст, знания и инструменты
- RepoIntel retrieval из существующего canonical graph.
- Source-linked context packs и история решений.
- RAG/hybrid search/reranker для внешних фактов.
- Code-mode / programmatic tool calling, lazy tool discovery.
- Tool result caching с provenance и invalidation.
- Context compaction, observation masking и prefix alignment.
- Parser coverage и dependency/capability discovery.

### E. Самообучение и надёжность
- Verified skills/playbooks, memory provenance и retrieval.
- Извлечение успешных паттернов из проверенных задач.
- Синтетические задачи и distillation/adapter tuning — лишь после quality gate.
- Formal verification/SMT/property-based tests для подходящих задач.
- Supply-chain security, sandboxing, permissions, audit and data retention.
- Recovery, chaos/fault injection, evaluator independence.

### F. Операторский интерфейс и ввод
- Единый command center: задачи, статусы, PR, тесты, затраты.
- Голосовой ввод и RU/EN transcript-to-task.
- Browser/Chrome observation только с явным consent и видимыми границами.
- Импорт выбранных документов/экспортов и персональный knowledge search.
- Local desktop companion, notifications и safe approval cards.
- Multimodal/media/wearable интерфейсы — отложенные продуктовые идеи.

### G. Compute sourcing и бизнес-направления
- Локальные и облачные compute nodes, provider adapters и scheduling.
- Grants, startup credits, institutional partnerships и cost runway.
- SaaS/agent-as-a-service, subscriptions, tenant isolation и billing.
- Creator/media automation, eSIM/connectivity, industrial knowledge products.
- Web3/DePIN/RWA и прочие регулируемые verticals — отдельный discovery track, не часть inference MVP.

## 3. Отбор из этого каталога

Идея может стать задачей только после того, как владелец укажет:

1. какую конкретную пользовательскую/техническую проблему она решает;
2. почему существующая функция или RepoIntel owner не покрывает её;
3. измеримый acceptance test;
4. зависимости, стоимость и срок/лимит;
5. разрешённые репозитории, файлы, инструменты и data boundaries;
6. ответственного evaluator и rollback.

Идеи с неясной выгодой, дублирующие функции или не имеющие теста остаются в FUTURE либо удаляются на следующем triage.

## 4. Что намеренно не является текущей целью

- Максимальное число агентов или бесконечная генерация.
- Одновременная реализация всех продуктовых вертикалей.
- Набор из нескольких competing task orchestrators, ledgers, memory stores или inference engines.
- Самостоятельный выбор агентами новых проектов из открытых PR.
- Автоматический merge, облачные траты или запуск GPU без owner approval.
- Сохранение старых model/hardware-specific recipes в active instructions.

**Ключевое правило:** одна утверждённая цель → один ограниченный DAG → один интегратор → один evaluator → один сжатый PR на workstream.


## Сохранённые первичные материалы

- [Исходный материал: мобилизация глобального капитала и финансирование AI-инфраструктуры](future_ideas/CAPITAL_MOBILIZATION_AI_INFRASTRUCTURE_SOURCE_2026-12-18_RU_ZH.txt) — полный текст сохранён без редактирования, сокращения, перевода или проверки содержащихся в нём утверждений. Это архив идей, а не утверждённое архитектурное решение или разрешение на реализацию.


## Дополнительный bull case

- [Open Intelligence Evolution Network — Bull Case (RU)](future_ideas/OPEN_INTELLIGENCE_EVOLUTION_NETWORK_BULL_CASE_RU.md) — сценарная модель дополнительного капитала, реальные ограничения гарантий, позиционирование продукта и путь к первым сделкам. FUTURE / RESEARCH ONLY.


## Music Waves — AI Remix & Creator Platform

**Статус:** FUTURE / DISCOVERY ONLY; не диспетчеризировать.
- Узкий первый продукт: AI Remix Studio для оригинальной или rights-cleared музыки → несколько коротких audio variants → vertical-video export → human approval.
- Следующая стадия: собственная Music Waves discovery feed и creator/artist catalogue.
- Долгосрочно: отдельный independent streaming product только после каталоговых лицензий, royalty accounting и geo-rights.
- Архитектуру, роли агентов, пошаговый MVP, права платформ и acceptance metrics см. в [MUSIC_WAVES_CREATOR_PLATFORM_MVP_RU.md](future_ideas/MUSIC_WAVES_CREATOR_PLATFORM_MVP_RU.md).
- Никакого dispatch, GPU/cloud spend или изменения active scope без отдельного GoalContract и resource manifest.


## Krypton Personal Media & Intelligence OS — unified portfolio

**Решение аудита 2026-12-21:** прежние side-project directions объединяются под одной родительской продуктовой целью. Не создавать дублирующие control planes, schedulers, task ledgers или memory graphs.

- Media Studio & Publishing: SoundCloud / YouTube / TikTok adapters, Music Waves and original/licensed media.
- Universal Memory Vault: ChatGPT export, user-selected PC directories and supported conversation/file library imports.
- Voice Studio & Desktop Automation: consent-based recording, synchronized audio/video tracks, transcription and approval-based commands.
- Secure Automation & Endpoint Protection: Defender/SmartScreen integration, malware scanning, sandboxing, signed plugins and rollback.
- Secure Data Delivery: CDN, caching, compression and prefetch for owned/authorized content; no proxying of third-party traffic.
- Cryptographic Trust / Optional Web3: off-chain encrypted data, signed/hash receipts and optional public anchoring; blockchain is not encryption.
- Real-Time Agent Control Plane: one event-driven coordinator, bounded workers, evaluator, approvals and independent STOP.

Discovery/design is authorised; runtime, paid connectors, account actions, recordings, broad PC indexing, deployments and on-chain financial actions remain separately permissioned. See [unified blocker audit](reviews/UNIFIED_SIDE_PROJECT_BLOCKER_AUDIT_2026-12-21_RU.md) and [Music Waves plan](future_ideas/MUSIC_WAVES_CREATOR_PLATFORM_MVP_RU.md).
