# Аудит блокировок side-projects и объединённый продуктовый scope

**Дата аудита:** 2026-12-21  
**Родительское направление:** Krypton Personal Media & Intelligence OS  
**Статус:** PRODUCT DISCOVERY AUTHORISED / EXECUTION GATED  
**Связанные Draft PR:** #127 (заморозка inference), #130 (Music Waves)

## 1. Решение владельца, отражённое в этом аудите

Набор прежних «side-projects» больше не следует вести как несвязанные инициативы. Их нужно собрать под одним родительским продуктом с модульными workstreams и общими сервисами памяти, управления, безопасности, наблюдаемости и автоматизации.

Это снимает **организационный запрет на само направление и на подготовку единой архитектуры**. Это НЕ включает автоматическую диспетчеризацию, не выделяет вычислительный бюджет и не даёт разрешения публиковать контент, читать произвольные личные данные, отключать защиту ПК или выполнять финансовые операции.

## 2. Список текущих блокировок — точное состояние репозитория

Проверено в `AGENTS.md`, `README.md`, `docs/roadmap/ACTIVE_SCOPE.md`, `docs/roadmap/ACTIVE_EXECUTION_PROFILE.json` и `docs/REPO_EXECUTION_BRIEF_RU.md` на ветке замороженного scope.

| # | Блокировка до аудита | Что это означает сейчас | Решение |
|---|---|---|---|
| 1 | `REPOSITORY_STATE=FROZEN` | Нельзя считать старые backlog/PR разрешением на работу | **Оставить для inference runtime**; discovery новой продуктовой программы разрешён |
| 2 | `DISPATCH_ENABLED=false` | Swarm не запускает coding workers автоматически | **Оставить**, пока нет отдельного GoalContract и resource manifest |
| 3 | `ACTIVE_GOAL_ID=null` | Нет единой активной кампании | **Заменить** на родительскую цель Krypton Portfolio в статусе DISCOVERY; implementation goal ещё не активен |
| 4 | `max_active_workers=0` | Ноль активных workers | **Оставить для swarm execution** до измеренных лимитов и разрешения |
| 5 | `max_active_inference_requests=0` | Ноль запросов через будущий GPU inference gateway | **Оставить** до hardware/model/runtime manifest |
| 6 | `max_cloud_spend_usd=0` | Облачные траты запрещены | **Оставить**; для платных API/облака нужны отдельные лимиты и явное подтверждение |
| 7 | `paid_api_enabled=false` | Платные API нельзя включать по умолчанию | **Заменить blanket-запрет** на provider-by-provider approval, OAuth scopes, quotas и budget gate |
| 8 | `gpu_launch_enabled=false` | GPU нельзя запускать | **Оставить** до точного 4-accelerator manifest либо отдельного локального профиля |
| 9 | GPU SKU/topology TBD | Не известны точные 4 ускорителя и interconnect | **Оставить**; нельзя выдумывать железо и benchmark |
| 10 | CPU/RAM/NUMA/NVMe/network TBD | Нет полной host-конфигурации | **Оставить** для планирования GPU и нагрузок |
| 11 | model/checkpoint/tokenizer/license TBD | Нет выбранной и проверенной модели | **Оставить** для любой model-serving реализации |
| 12 | runtime/precision/kernel compatibility TBD | Не выбран рабочий стек инференса | **Оставить** до совместимости и воспроизводимого теста |
| 13 | workload/quality baseline TBD | Нет конкретного тестового набора и порогов качества | **Оставить**; задать acceptance criteria отдельно для каждого workstream |
| 14 | provider/region/pricing/credits/teardown TBD | Не определена цена и способ остановки облака | **Оставить** для любого облачного запуска |
| 15 | blanket-запрет создавать side-projects | Не позволяет даже оформить продуктовые направления | **Убрать как организационный запрет**: все идеи входят в один родительский продукт и общую архитектуру |
| 16 | запрет на UI/voice/browser/memory/product verticals | Блокирует спецификацию модулей | **Сузить**: discovery, схемы и offline/mock prototype можно планировать; реальные интеграции и запись требуют отдельного scope |
| 17 | нельзя брать задачи из старых backlog и PR | Риск повторного запуска устаревших задач | **Оставить**; старые PR/backlog не становятся активными автоматически |
| 18 | human approval для merge/денег/публичных действий | Защита от непреднамеренных последствий | **Оставить** |
| 19 | security sandbox, secret denial, egress controls, independent evaluator, out-of-band STOP | Защита ПК, аккаунтов, кода и данных | **Оставить обязательно** |
| 20 | platform API approvals, OAuth, quotas, music/data rights | Внешние сервисы не дают blanket access | **Оставить как отдельные connector gates**, а не как запрет на весь модуль |

## 3. Единая продуктовая карта вместо россыпи side-projects

### A. Media Studio & Publishing
- SoundCloud connector: авторизация, импорт/загрузка и воспроизведение там, где разрешает API/аккаунт.
- YouTube connector: видео upload, metadata, channel workflow, статус публикации и analytics в пределах официального API.
- TikTok connector: подготовка видео, Draft Upload и Direct Post после app audit/approval и пользовательского consent.
- Music Waves: оригинальные треки, разрешённые stems/remixes, вертикальные клипы, captions, rights/provenance receipts.
- Не использовать потоки/превью Spotify или чужие защищённые треки как сырьё для ремикса; собственный каталог требует собственных лицензий.

### B. Universal Memory Vault
- ChatGPT: импорт пользовательского экспорта ZIP/JSON; не предполагать скрытый автоматический доступ ко всем чатам.
- PC memory: выбранные пользователем папки и файлы, локальный индекс, хеши, даты, source links, поиск и версии.
- Conversation/library ingestion: поддерживаемые экспортированные файлы и разрешённые подключения; сохранять источник и права.
- Deduplication, chunking, OCR только по необходимости, summaries с цитатами на оригинальные фрагменты.
- Шифрование перед облачной отправкой и отдельные правила retention/deletion.

### C. Voice Studio & Desktop Automation
- Раздельные дорожки: mic, desktop audio, camera/video и внешние input devices.
- Синхронизация по timestamps, уровни/peak, noise cleanup, preview, export и project manifests.
- Голос → transcript → intent → task proposal → approval → действие.
- Видимый индикатор записи, явные Start/Pause/Stop, отдельные разрешения для микрофона/экрана/камеры/desktop audio.
- Сначала безопасные действия; удаление файлов, платежи, публикации, изменение аккаунтов и системных настроек — только после подтверждения.

### D. Secure Automation & Endpoint Protection
- Не заменять Defender собственным неподписанным «антивирусом» и не отключать системную защиту.
- Собственные плагины/скрипты: подпись, происхождение, hash, sandbox, allowlist, least privilege, egress limits.
- Интеграция с Windows Security/Defender, SmartScreen и средствами application control; собственный слой — для политик, аудита, карантина и безопасного запуска.
- Не выполнять неизвестный код из документов, чатов, комментариев, субтитров или результатов агентов.

### E. Secure Data Delivery & Network Acceleration
- Цель — ускорять **наши приложения и собственные разрешённые файлы**, а не «ускорить весь интернет».
- Проверяемые инструменты: CDN/edge caching, cache hierarchy, connection reuse, compression, prefetch и оптимизация media transcoding.
- Не собирать чужой сетевой трафик и не превращать пользовательские устройства в proxy/botnet.
- Любая телеметрия — opt-in, минимизированная, с понятным сроком хранения и возможностью отключения.

### F. Cryptographic Trust / Optional Web3
- Шифрование выполняется стандартными криптографическими протоколами и библиотеками, а не блокчейном.
- Персональные файлы и аудио держать off-chain в зашифрованном хранилище.
- Подписи и hash/Merkle receipts могут подтверждать целостность/происхождение; публичное anchoring в блокчейне — только при доказанной необходимости.
- Не помещать личные данные, ключи, приватные транскрипты или аудио в публичную цепочку.
- On-chain identity, reputation, escrow или payments — поздний независимый модуль с отдельным threat model и аудитом.

### G. Real-Time Agent Control Plane
- Один Goal/Task Authority, один canonical ledger/event log, один scheduler, один RepoIntel owner и один independent evaluator.
- Event-driven orchestration, bounded queues, leases, cancellation, replay, approvals и out-of-band STOP.
- Реальное время означает измеряемые latency/SLO и события от webhook/локального companion; ChatGPT/GitHub не становятся постоянным watcher сами по себе.

## 4. Что реально можно «удалить» сейчас

1. Убрать формулировку «никаких side-projects» как запрет на продуктовые идеи.
2. Убрать требование рассматривать SoundCloud, YouTube, TikTok, Memory, Voice, Security и Web3 как несвязанные проекты.
3. Разрешить общий product discovery, требования, API research, data schemas, mock UI и offline tests без платных вызовов.
4. Запретить создание дублирующих schedulers, task ledgers, memory graphs и control planes: все модули используют общую платформу.
5. Заменить общий запрет paid APIs на отдельные разрешения по провайдеру, стоимости, scope и квотам.

## 5. Что нельзя безопасно удалять

- Отдельное включение dispatch и ограничение concurrency.
- Бюджетные лимиты и запрет непредусмотренных cloud/API расходов.
- Sandbox, least privilege, запрет доступа к секретам по умолчанию и сетевой egress policy.
- Независимую проверку, protected tests, audit trail и неизменяемые receipt.
- Отзыв токенов/разрешений, cancellation и независимый аварийный STOP.
- Human approval для публикации, удаления/изменения пользовательских данных, финансовых операций, production deployment и доступа к аккаунтам.
- Rights/provenance checks для музыки, видео, пользовательских файлов и внешних платформ.

Удаление этих пунктов не ускорит систему — оно превратит ошибки агента, prompt injection или вредоносный файл в риск для ПК, аккаунтов, данных и денег.

## 6. Платформенные зависимости и факты для интеграций

- SoundCloud API предоставляет OAuth 2.1/PKCE и endpoints для tracks, uploads, playback и search; конкретный доступ зависит от приложения, аккаунта и действующих условий.
- YouTube Data API поддерживает загрузку видео и metadata; действуют quota buckets, audit и policy requirements.
- TikTok Content Posting API имеет Draft Upload и Direct Post; direct publishing зависит от app review/approval, scopes и авторизации пользователя. Неаудированные приложения ограничены private visibility.
- ChatGPT export — пользовательский flow через Data Controls/Privacy Portal; экспорт включает history/JSON, но не означает realtime API sync всех диалогов.
- Windows 11 уже включает Microsoft Defender Antivirus; SmartScreen и application-control механизмы нужно дополнять, а не выключать.
- CDN/edge cache уменьшает latency и нагрузку на собственный origin; это не универсальный способ ускорить произвольный интернет-трафик.
- Spotify developer policy содержит ограничения против использования Spotify content для remix/AI ingestion и против продуктов, копирующих core experience без разрешения. Строить собственный независимый каталог на собственных/лицензированных правах.

## 7. Definition of Ready для реализации

Для каждого модуля достаточно отдельного Task GoalContract, не обязательно ждать выбора inference GPU, если модуль может работать без него:

- точный пользовательский сценарий и разрешённые data sources;
- допустимые файлы/аккаунты/папки и OAuth scopes;
- конкретные API provider, quota, pricing и sandbox permissions;
- latency/quality/functional acceptance tests;
- storage, retention, deletion, encryption/key ownership;
- budget cap, concurrency cap, timeout, rollback и STOP condition;
- независимый reviewer/evaluator.

GPU inference manifest требуется только тем задачам, которые действительно используют нашу GPU serving plane. Не блокировать локальный/offline prototype отсутствием GPU; не делать вид, что модель или GPU уже выбраны.

## 8. Рекомендуемая очередность

1. **P0 — Platform foundation:** one control plane, event ledger, identity/capability grants, sandbox, audit receipts, STOP.
2. **P0 — Memory Vault:** импорт ChatGPT export + выбранной папки PC; локальный encrypted index и provenance.
3. **P1 — Voice Studio:** явная запись нескольких источников, transcript, voice command proposals, approval.
4. **P1 — Media Studio:** original/licensed audio workflow + video packaging, затем SoundCloud/YouTube/TikTok connectors по отдельным approvals.
5. **P1 — Security layer:** Defender/SmartScreen integration, malware scanning, plugin signing, quarantine and rollback.
6. **P2 — Delivery acceleration:** CDN/cache/prefetch/compression с реальными latency benchmarks.
7. **P2 — Web3 trust:** hash receipts/optional anchoring; не переносить private data on-chain.
8. **P3 — Music Waves / independent streaming:** discovery feed, creator catalogue и licensing/royalty infrastructure.

**Итог:** организационный запрет на product discovery снят и идеи объединены. Runtime остаётся закрытым до отдельных технических/ресурсных разрешений; безопасность, права, приватность и STOP остаются обязательными.


## Стратегический архитектурный вывод

Подробная схема объединения wallet, глобальных платежей, encrypted memory, inference/agent fabric, flashloan research и privacy-first creator ads добавлена в [KRYPTON_SECURE_AGENT_WALLET_MEMORY_WEB3_ARCHITECTURE_RU.md](../architecture/KRYPTON_SECURE_AGENT_WALLET_MEMORY_WEB3_ARCHITECTURE_RU.md).

Ключевые решения:
- сначала подключать существующий Phantom как non-custodial signer; не создавать новую custody wallet и не просить seed phrase;
- сначала Solana USDC, затем точные поддерживаемые Circle CCTP routes;
- большие данные — client-side encrypted off-chain; blockchain только для необязательных hash/Merkle receipts;
- Miniature Inference — общий control/inference plane; Studious Pancake — отдельный Web3 research/evidence/paper-shadow owner;
- flashloan не является потребительским кредитом и требует atomic repayment;
- X Ads competition — позднее через privacy-first creator campaign/payout marketplace, не через scraping чужой аудитории.
