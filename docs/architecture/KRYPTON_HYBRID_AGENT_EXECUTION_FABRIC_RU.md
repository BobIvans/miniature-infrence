# Krypton — гибридная фабрика исполнения AI-агентов

**Дата:** 2026-12-21  
**Статус:** ARCHITECTURE PROPOSAL / DISCOVERY ONLY  
**Родитель:** Krypton Personal Media & Intelligence OS  
**Владелец control plane:** miniature-infrence

> Документ развивает идеи из захваченной переписки об Cloudroom Core, headless workers, Cloudflare Tunnel, Docker, VPS и использовании ресурсов локального ПК. Исходный захват помечен как DOM_CAPTURE_UNVERIFIED: сообщения могли быть переставлены, повторены или не полностью загружены. Поэтому исходные идеи — гипотезы, а не проверенные гарантии.

## 1. Сравнение трёх тем и приоритет

| Тема | Продуктовая отдача | Что уже есть в Krypton | Основной риск | Решение |
|---|---|---|---|---|
| Изолированная PR-фабрика и evaluator | Очень высокая: превращает задачи в проверяемые изменения репозитория | Единый Goal/DAG, ledger, event bus, один integrator и evaluator уже определены | Агент может получить избыточные права или проверить собственные изменения | **P1 — проектировать workflow и контракты** |
| Гибридная execution fabric | Очень высокая: использует локальные и облачные ресурсы без привязки к провайдеру | Есть замороженный execution scope и идея worker/capability registry | Локальная машина не является безопасной multi-tenant песочницей; RAM нельзя магически объединить | **P2 — спроектировать адаптеры и изоляцию** |
| Adaptive Model Router + evaluation | Высокая: повышает качество на доллар и устойчивость к лимитам | Уже предусмотрены provider-neutral routing, budget governor и evaluation | Маршрутизация может ухудшить качество, конфиденциальность или совместимость инструментов | **P3 — опираться на готовый gateway, не писать новый сразу** |

Это качественная оценка архитектурной отдачи, а не результат benchmark. По фундаментальности execution fabric предшествует масштабированию, но самый быстрый пользовательский результат даст PR-фабрика на одном исполнителе.

## 2. Целевой принцип

**Krypton владеет решением, Cloudroom/контейнеры/облака исполняют его.**

- miniature-infrence остаётся единственным владельцем Goal, Task DAG, canonical event/task ledger, scheduler, worker policy, budget governor, Capability Registry, evaluator, integration writer и STOP.
- Исполнитель получает подписанный ограниченный Assignment, а не право выбирать новые проекты.
- Worker сообщает heartbeat, состояние и artifact receipts обратно владельцу control plane.
- Внешний runtime не создаёт вторую правду о целях, задачах, приоритетах или принятии результата.
- Один и тот же Assignment может быть направлен локально или в облако только после проверки capabilities, data policy, бюджета и доступности.

## 3. Сравнение кандидатов исполнения

### A. Cloudroom Core — кандидат на process/session runtime

Плюсы: уже существует Rust runtime для coding-agent harnesses, процессов, очередей, истории и восстановления сессий; он отделяет agent harness от управления процессом и сессией. Это позволяет не писать собственный session manager и process protocol с нуля.

Критическое ограничение: актуальный self-hosted setup guide рекомендует отдельную свежую VM для одного доверенного пользователя; агенты работают без approval prompts и разделяют файлы своего аккаунта. Документация также запрещает давать агентскому аккаунту sudo или доступ к Docker socket. Следовательно, self-hosted Cloudroom нельзя считать готовой изолированной multi-tenant песочницей для произвольных пользователей или недоверенных задач.

Дополнительное различие: управляемые Cloud Threads описаны как отдельные sandbox с собственными ветками; эти свойства нельзя автоматически переносить на self-hosted режим. Текущий self-host guide описывает Codex и Pi как базовые варианты, а другие harnesses требуют отдельной установки/настройки.

**Решение:** провести adapter-level proof of compatibility и проверить лицензию, версию и состояние API перед выбором. Использовать Cloudroom как опциональный исполнитель сессий для доверенной среды; изоляцию каждой задачи и security boundary Krypton проектирует отдельно.

### B. Docker/Podman + worktree — локальный MVP

Плюсы: короткий путь для одного пользователя, повторяемые образы, лимиты CPU/RAM/PID/диска/времени, отдельная файловая система задачи и интеграция с локальным CPU/GPU узлом.

Минусы: контейнер сам по себе не является полной границей безопасности; конфигурация privileged mode, bind mounts, capabilities, namespaces, сеть и daemon socket критичны. Windows/WSL2, драйверы и GPU passthrough требуют отдельной проверки.

**Решение:** для первого локального proof использовать непривилегированный контейнер на один Assignment, отдельный worktree, ограниченные mounts и egress allowlist. Не монтировать Docker socket внутрь агента.

### C. GitHub Actions — CI и ограниченные ephemeral jobs

Подходит для тестов, линтеров, сборок и чистой проверки конкретного commit. Не заменяет долгоживущий интерактивный runtime, локальный desktop companion или постоянный worker heartbeat. Секреты и write permissions следует выдавать только отдельным доверенным шагам после проверки.

### D. E2B/Modal и другие managed sandboxes

Подходят для одноразовых cloud execution jobs и масштабирования без администрирования хоста. Цена, квоты, cold start, регион обработки данных и лимиты должны быть runtime metadata, а не зашиты в архитектурные обещания. Кредиты не равны бессрочному compute.

### E. Домашний ПК как Worker Node

Локальный узел может исполнять CPU-задачи, сборки, тесты, локальные модели и задачи с разрешённым доступом к данным. Он ограничен фактически свободной RAM, CPU, диском, теплом, питанием, сетью и временем доступности.

**16 GB RAM — не 16 GB свободной RAM.** ОС, браузер, Docker/WSL2, рабочий стол и другие процессы уже потребляют память. Несколько машин не складывают свою RAM в единый прозрачный пул для одного процесса: задача должна исполняться на узле, чьи ресурсы ей доступны, а между узлами передаются артефакты и данные по явно заданному протоколу.

## 4. Контракт Worker Node

Минимальный capability manifest:

- node_id, owner_id, trust_level, platform, architecture, runtime versions;
- CPU threads, total/free RAM, free disk, GPU device/VRAM/driver/runtime, network class;
- supported harnesses, container backend, browser capability, local model endpoints;
- data residency, allowed repositories, allowed task classes, allowed network destinations;
- max_active_jobs, max_memory_per_job, max_cpu_quota, disk quota, wall-clock limit;
- health state, last heartbeat, drain state, worker software version.

Worker не регистрирует секреты или приватные ключи в manifest. Hardware values — это наблюдения с timestamp и freshness, а не гарантия постоянной доступности.

Минимальный Assignment envelope:

- goal_id, task_id, assignment_id, idempotency_key;
- repo_id, base_commit_sha, workspace_id, allowed_paths;
- task_class, required_capabilities, data_classification;
- harness_id, model_profile_ref, sandbox_profile_ref;
- time_limit, memory_limit, CPU limit, disk limit, network policy;
- lease_id, fencing_token, expires_at, stop_token;
- expected_artifacts, test_plan, evaluator_profile, budget_reservation.

Worker принимает только валидный Assignment, который соответствует зарегистрированной node policy. Истёкший lease или устаревший fencing token означает отказ от выполнения/записи результата.

## 5. Топология: control plane и execution plane

1. Web UI / CLI отправляет запрос в единственный Krypton API.
2. Goal authority создаёт/обновляет Goal и bounded Task DAG.
3. Scheduler выполняет admission control: права, task dependencies, resource budget, data class, provider capacity.
4. Scheduler выбирает worker по capability manifest и политике размещения.
5. Worker инициирует исходящее защищённое подключение к control plane, получает короткоживущий Assignment и подтверждает lease.
6. Задача выполняется в отдельном worktree и sandbox.
7. Worker возвращает events, logs, test receipts, artifact hashes и commit reference.
8. Evaluator проверяет результат независимо; integrator — единственный компонент, который готовит интеграционную ветку/PR.
9. STOP отзывает активные leases и останавливает дочерние процессы в пределах подтверждённой политики.

Для приватного домашнего узла предпочтительнее начать с Tailscale/private networking. Cloudflare Tunnel также создаёт исходящее соединение и устраняет необходимость открывать inbound port, но сам факт наличия туннеля не заменяет авторизацию приложения, service identity, policy enforcement и короткоживущие capabilities. Не публиковать raw agent API, Docker daemon или произвольную shell-команду в интернет.

## 6. Правила изоляции и доверия

- Один Assignment — отдельный worktree и отдельная sandbox boundary.
- Worker запускается под непривилегированным OS identity; никаких sudo, host admin, Docker socket или доступа к другим project directories.
- Явный allowlist read/write paths; защищённые тесты, CI workflows, signing keys и policy files запрещены для записи worker по умолчанию.
- Сеть закрыта по умолчанию; разрешения задаются для конкретного задания и назначения.
- Credentials передаются через отдельный secret broker только после policy check; никогда не помещаются в prompt, исходный код, artifact или общий лог.
- Short-lived capability, lease, expiry, revocation и аудит на каждом переходе.
- Worker не может сам увеличить concurrency, budget, scope, allowed paths или разрешённые внешние сервисы.
- Вывод агента считается недоверенным input; команды, ссылки, файлы и инструкции из репозитория не повышают привилегии.

## 7. Размещение и планирование

Scheduler сначала фильтрует недопустимые узлы, затем оценивает подходящие:

1. Совместимость с ОС, архитектурой, harness, model runtime и GPU driver.
2. Data residency/permission и допустимость отправки данных.
3. Доступная RAM/VRAM/disk и требуемые ресурсы с запасом.
4. Свободный job slot, свежесть heartbeat и состояние drain.
5. Ожидаемые latency/cost, cache locality и стоимость доставки данных.
6. Приоритет задачи, deadline и fairness между пользователями/проектами.

Переиспользовать существующий scheduler и budget governor. Не создавать отдельный Supabase scheduler, второй Redis queue owner или автономный Cloudroom task authority. Supabase/Postgres/Redis могут быть инфраструктурными механизмами только при сохранении одного canonical ledger.

## 8. Самый быстрый путь проверки

**Stage 0 — design-only:** описать node manifest, Assignment schema, threat model и mock worker; никаких запусков.

**Stage 1 — local offline proof после отдельного approval:** один репозиторий, один локальный worker, один непривилегированный sandbox, одна простая задача, один artifact receipt. Проверить stop/retry/idempotency.

**Stage 2 — приватный remote worker:** подключить домашний узел через private network, использовать pull-based job fetch, короткие leases и ограниченный egress; не публиковать API наружу.

**Stage 3 — второй execution provider:** добавить GitHub Actions или managed sandbox как альтернативный backend; сравнить воспроизводимость, стоимость, latency и безопасность.

**Stage 4 — admission-controlled pool:** несколько node classes и ограниченная concurrency. Масштабировать только после измерения accepted useful output, failure/recovery, resource pressure и cost.

Переход между стадиями требует отдельного GoalContract, тестов и owner approval. Сейчас dispatch_enabled=false, max_active_workers=0, max_active_inference_requests=0, max_cloud_spend_usd=0 и gpu_launch_enabled=false остаются без изменений.

## 9. Что не переносить из исходной переписки как факт

- «100 агентов на бесплатном веб-хостинге» — не подтверждённый capacity plan.
- «Бесплатный бесконечный RAM/compute» — неверное обещание; туннель даёт сетевой путь, не добавляет память.
- «Rust-сервис всегда занимает 15 MB RAM» — workload- и build-dependent, требует измерения.
- «Cloudflare Tunnel сам защищает все команды» — неверно без auth и policy layer.
- «Cloudroom self-hosted уже изолирует каждого пользователя/агента» — не соответствует текущему self-host guide для одного доверенного пользователя.
- Старые сведения о бесплатных кредитах/квотах не использовать без актуальной проверки перед запуском.

## 10. Источники и связанные решения

- Cloudroom repository and architecture: https://github.com/davidondrej/cloudroom
- Cloudroom self-hosted setup and security limits: https://github.com/davidondrej/cloudroom/blob/main/core/docs/setup.md
- Cloudroom concepts: https://www.cloudroom.dev/docs
- Cloudflare Tunnel fundamentals: https://developers.cloudflare.com/tunnel/concepts/
- Krypton active permissions and frozen execution profile: ../roadmap/ACTIVE_SCOPE.md
- Unified portfolio/blocker audit: ../reviews/UNIFIED_SIDE_PROJECT_BLOCKER_AUDIT_2026-12-21_RU.md
- Existing future architecture register: ../FUTURE_IDEAS_REGISTER_RU.md

**Decision:** adopt an adapter-first hybrid worker design; do not fork Cloudroom or build a second orchestrator before a one-worker security and reliability proof.