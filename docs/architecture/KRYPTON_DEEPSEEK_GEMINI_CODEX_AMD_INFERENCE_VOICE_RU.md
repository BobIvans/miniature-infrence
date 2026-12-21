# Krypton — DeepSeek, Gemini, Codex, AMD MI300X и голосовая разработка (RU)

> **Дата среза:** 21 декабря 2026 года (Europe/Riga).
> **Тип:** архитектурное продолжение handoff; research/design, не запущенная инфраструктура.
> **Portfolio repo:** BobIvans/miniature-infrence.
> **Родительская ветка:** docs/unified-side-project-blocker-review-2026-12-21, родительский Draft PR #131.
> **Предыдущие handoff/product документы:** PR #136 и PR #137.
> **Безопасность:** документ не разрешает оплачиваемый compute, запуск GPU, workers, API billing, deployments, запись, wallet actions или mainnet execution. Перед реальными расходами требуется явный GoalContract и approval.

---

## 0. Цель и контекст этой беседы

Пользователь хочет получить самую быструю и экономичную инфраструктуру для разработки Krypton с помощью большого числа специализированных AI coding agents, используя:
- DeepSeek-V4.1-Flash-1214 как основной дешёвый coding model;
- AMD Instinct MI300X и ROCm для локального/облачного inference;
- Google AI Studio / Gemini API для контекстной работы, дополнительного анализа и model routing;
- ChatGPT / Codex Go как отдельный coding/review исполнитель в пределах плановых лимитов;
- Chrome One Click Context для сохранения prompts, кодовых фрагментов, ответов, вкладок и контекста;
- Miniature Inference как единый control plane;
- Hermes, DeepSeek Harness, Cloudroom и другие runtime/harnesses как заменяемые адаптеры;
- голосовой PC control, screen/camera capture, transcription и воспроизводимые workflows.

Нужно достичь не максимума сырого количества токенов, а максимально высокого **accepted engineering throughput**: проверенный diff, passing tests, reproducible artifact, низкая стоимость и малая задержка.

### Главная рекомендация

Не ждать аренды MI300X, чтобы начать разработку. Самый быстрый route:

1. Немедленно использовать DeepSeek API alias deepseek-flash (сейчас V4.1-Flash-1214) как основной bulk coding endpoint.
2. Интегрировать Google Gemini через официальный Interactions API, а не автоматическое scraping/clicking AI Studio UI.
3. Использовать ChatGPT Codex Go через поддерживаемый локальный Codex CLI/app для отдельных задач, review и multi-agent worktrees; не считать подписку общим API-токен-пулом.
4. Создать в Miniature Inference единый Model/Harness Router и Task DAG.
5. Параллельно запросить AMD Developer Cloud credits и подготовить single-node MI300X TP4 benchmark.
6. Переключать нагрузку с API на self-hosted AMD только после сравнения cost/task, latency, throughput, reliability и GPU utilization.

---

## 1. DeepSeek-V4.1-Flash-1214: API route сейчас

### 1.1 Текущая модель и интерфейс

DeepSeek API pricing documentation на 21.12.2026 указывает:

- API model alias: deepseek-flash.
- Current served checkpoint: **DeepSeek-V4.1-Flash-1214**.
- Context length: **1M tokens**.
- Maximum output: **384K tokens**.
- Tool calls: supported.
- JSON output: supported.
- Responses API: supported.
- OpenAI-compatible base URL: https://api.deepseek.com.
- Anthropic-compatible base URL: https://api.deepseek.com/anthropic.
- Legacy V4 Flash aliases are routed to the current Flash checkpoint and billed at the Flash rate.

Official model change log says 1214 was made live on 14.12.2026 and API call method/pricing did not change; use the alias deepseek-flash.

Sources:
- https://api-docs.deepseek.com/quick_start/pricing/
- https://api-docs.deepseek.com/updates/

### 1.2 Текущий API pricing (per 1M tokens)

| Usage | Off-peak | Peak |
|---|---:|---:|
| Input, cache hit | $0.003 | $0.006 |
| Input, cache miss | $0.15 | $0.30 |
| Output | $0.60 | $1.20 |

Peak windows in the current pricing page: Monday–Friday, 01:00–04:00 UTC and 06:00–10:00 UTC, excluding Chinese public holidays. All other hours are off-peak.

Примеры без кэширования:
- 1M input + 100K output: about **$0.21 off-peak**, about $0.42 peak.
- 10M input + 1M output: about **$2.10 off-peak**, about $4.20 peak.

Actual bill depends on cache hits, context, output, tool usage and model rates at execution time. Do not treat these examples as a fixed cost per task.

### 1.3 Как снизить стоимость для coding agents

- Keep the system/developer prefix stable to maximize prompt-cache reuse.
- Keep tool schema and codebase conventions stable across runs.
- Send only the relevant repository files and symbols, not the entire repository on every task.
- Build a Context Compiler that supplies a compact verified task context.
- Use incremental diffs and tests rather than full-file rewrites.
- Use low-cost Flash for bulk code generation; route only difficult tasks to a more capable/expensive model.
- Store usage per task: input/output/cache tokens, latency, success, retries and final evaluation.

**Immediate route:** DeepSeek API first; this is likely much cheaper and faster to activate than bootstrapping a 4-GPU serving node for small/irregular development loads.

---

## 2. AMD MI300X: self-hosted V4.1 Flash serving

### 2.1 Что подтверждает официальный vLLM recipe

Текущий vLLM model recipe:
- marks mi300x: verified;
- lists V4.1 Flash architecture with 552B total parameters and 8–16B active parameters;
- lists context length 1,048,576;
- declares a minimum vLLM version of 0.31.0;
- specifies the AMD ROCm image vllm/vllm-openai-rocm:nightly-rocm100;
- uses tokenizer mode deepseek_v41;
- sets a long engine-ready timeout;
- uses single-node tensor parallel configuration with TP=4 as the MI300X path;
- requires Engram host offload on MI300X;
- sets full-decode-only graph capture and disables breakable CUDA graphs for gfx942.

Для MI300X рецепт отмечает:
- каждая карта имеет 192 GB HBM;
- TP2 не предлагается, поскольку resident footprint не оставляет KV cache (в одном измеренном запуске было −13.51 GiB available KV);
- TP4 занимает примерно 81 GiB resident weights на rank и оставляет место для KV pool;
- Engram offload выполняется в pinned host memory.

Sources:
- https://github.com/vllm-project/vllm/blob/main/recipes/models/deepseek-ai/DeepSeek-V4.1-Flash.yaml

### 2.2 Форма конфигурации запуска

Следующее — **эскиз конфигурации**, а не гарантированная production-команда. Перед запуском сверить flags с pinned vLLM recipe и точным ROCm image digest.

~~~bash
export VLLM_USE_BREAKABLE_CUDAGRAPH=0
export VLLM_ENGINE_READY_TIMEOUT_S=3600

# Recipe-specific MI300X configuration:
#   --tokenizer-mode deepseek_v41
#   --tensor-parallel-size 4
#   --engram-config '{"cpu_offload":true}'
#   --compilation-config '{"cudagraph_mode":"FULL_DECODE_ONLY"}'

# AMD image validated by the current recipe:
#   vllm/vllm-openai-rocm:nightly-rocm100
~~~

Важные условия:
- Использовать одну машину с четырьмя взаимно связанными MI300X GPU для одной TP4 model replica.
- Проверить ROCm version, container digest, vLLM commit, GPU topology, host RAM, pinned-memory capacity и storage throughput.
- Зарезервировать существенную host DRAM для Engram offload; не предполагать, что у любого cloud VM достаточно RAM только потому, что GPU memory подходит.
- Recipe подтверждает конфигурационную поддержку, а не гарантированную latency/tokens-per-second для любого prompt, context length, concurrency или provider.
- Для воспроизводимости закрепить image digest/commit. Mutable nightly tag может измениться.
- Перед обслуживанием coding agents сделать короткие correctness и load tests.

### 2.3 Масштабирование выше одной TP4 replica

Не объединять несвязанные cloud GPUs через обычные интернет-соединения и не рассчитывать получить единую low-latency HBM pool.

Предпочтительная последовательность:
1. Одна TP4 replica на одном узле.
2. Вторая независимая TP4 replica за request router (data parallel/request-level scaling), если capacity/network позволяет.
3. Multi-node/disaggregated prefill/decode проверять только при наличии high-speed RDMA/InfiniBand и явной поддержки соответствующим vLLM recipe.
4. Хранить task/session state в Miniature Inference и Context Vault; model workers по возможности stateless.

Для MI300X начальный вариант — TP4. Не выбирать TP2 на этой SKU: официальный recipe говорит, что он не fit. Не использовать tensor parallel over WAN.

### 2.4 AMD Developer Cloud credits и стоимость аренды

Текущие материалы AMD содержат несколько предложений:
- Страница AMD AI Developer Program рекламирует **$100 complimentary AMD Developer Cloud credit** для eligible members, subject to terms; срок действия зависит от условий redemption.
- FAQ AMD Developer Cloud также описывает initial **25 GPU-hours (около $50 на single MI300X instance)** для eligible developers, с ограниченным сроком активации.
- Эти предложения нельзя складывать автоматически, если конкретный аккаунт не подтверждает оба. Проверить entitlement, expiry, GPU-hour accounting и attached storage charges в аккаунте.

Официальные источники:
- https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html
- https://developer.amd.com/resources/
- https://www.amd.com/en/developer/resources/technical-articles/2025/how-to-get-started-on-the-amd-developer-cloud-.html

В официальных материалах AMD перечислены:
- Small instance: 1× MI300X, 192 GB GPU memory, 240 GB system RAM.
- Large instance: 8× MI300X, 1.5 TB aggregate GPU memory, approximately 1.92 TB system RAM.
- На 8-GPU instance один wall-clock hour расходует восемь GPU-hours/credit-hours.
- Powered-off VMs могут продолжать списывать деньги за reserved CPU/RAM/storage/IP; ненужную VM следует destroy.
- Storage и backups могут не входить в complimentary GPU credits.

Срез стороннего агрегатора, не официальный прайс AMD:
- Конфигурация 4× MI300X показывалась примерно по $2.99 за GPU-hour, но была отмечена как out of stock на момент проверки.
- Конфигурация 8× MI300X у одного провайдера показывалась примерно по $3.39 за GPU-hour.
- Конфигурация 1× MI300X около $2.39 за GPU-hour была отмечена как out of stock.
- До provision проверить availability, system RAM, disk, region, interconnect и billing у провайдера.

Источник:
- https://getdeploying.com/gpus/amd-mi300x

**Практическая рекомендация:** использовать AMD credits для ограниченного acceptance test официального MI300X TP4 recipe. Не резервировать много-GPU node круглосуточно, пока реальные workload measurements не покажут, что self-hosting дешевле API.

---

## 3. Google AI Studio / Gemini: автоматизация контекста без scraping UI

### 3.1 Предпочитать официальный Gemini Interactions API

Google AI Studio сейчас документирует Interactions API через Python, JavaScript, Java, Go, C# SDKs и REST. Поддерживаются text/multimodal requests, structured outputs, tools/function calling, agent flows и streaming.

Самая важная для Krypton возможность — **stateful multi-turn interactions**:
- Создать interaction.
- Сохранить возвращённый interaction ID.
- Продолжить следующий turn с previous_interaction_id.
- Google управляет server-side conversation history и рекомендует этот путь для chat/agent workflows и caching optimization.

Sources:
- https://aistudio.google.com/docs/get-started
- https://aistudio.google.com/docs/interactions-overview
- https://aistudio.google.com/docs/coding-agents

### 3.2 Что One Click Context должен сохранять

Для API-driven Gemini session сохранять:
- provider и project alias (никогда не API key);
- model ID;
- interaction ID и previous interaction ID;
- request content и selected context references;
- response text и output artifact references;
- tool calls/results и provenance;
- timestamps, usage/token counts и errors;
- generation settings и model capability snapshot.

Расширение может также дать явную кнопку **Save current AI Studio selection** для вручную используемых UI-сессий, но DOM-only capture помечать как partial/unverified. Нельзя считать browser scrape полным скрытым разговором или всем содержимым context window.

### 3.3 Автоматический выбор model settings

Создать versioned Model Capability Registry:
- supported modalities;
- context window и output ceiling;
- tool/function calling support;
- structured output support;
- streaming/batch/background support;
- price и billing mode;
- per-project rate limits/quota;
- measured latency/quality на нашем benchmark set;
- privacy/data-processing mode;
- model version и deprecation status.

Создать Task Profiler, который выбирает модель/настройки под задачу:
- planning/architecture;
- code generation;
- repository analysis;
- refactoring;
- tests/debugging;
- multimodal screenshot/video understanding;
- transcription;
- independent review.

Автоматически задавать только поддерживаемые API parameters: temperature, top-p, max output, response schema, tool declarations и thinking controls, если модель их поддерживает. Не применять одинаковые параметры ко всем моделям.

### 3.4 Rate limits и безопасная автоматизация

Квоты Gemini API зависят от проекта/модели/tier; точные RPM/TPM/RPD нужно проверять в AI Studio Rate Limits и Usage Dashboard. Создание новых API keys не превращает один проект в unlimited. Billing может повысить rate limits, но не удаляет автоматически все per-minute/per-day limits.

Для автоматизации использовать provider-supported SDK/API. AI Studio web UI — ручная среда для prompt/model testing, а не объект для repeated UI clicks/copying с целью обхода квот или ограничений продукта.

API keys хранить в environment variables/secret manager/server-side config. Не внедрять их в Chrome extension JavaScript или публичный код.

---

## 4. ChatGPT Go / Codex: как использовать плановые лимиты

Актуальная документация OpenAI указывает:
- Codex включён в ChatGPT plans, включая Go, но у Go доступ ограничен и usage limits зависят от плана.
- Codex Cloud не включён в Free или Go; доступен для eligible Plus и higher tiers.
- Codex CLI может авторизоваться через ChatGPT account.
- Обновлённый CLI включает agent view, multi-agent tools, worktrees, voice и usage status.
- API-key sessions оплачиваются отдельно от ChatGPT plan usage.
- В активном Codex CLI использовать /status, а в ChatGPT смотреть Settings → Usage.

Sources:
- https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan
- https://chatgpt.com/codex/pricing/

**Что Go может дать:**
- supervised local Codex CLI coding/review;
- отдельные задачи, где Codex behavior/tools полезны;
- второе мнение/reviewer;
- local worktrees и user-visible agent tracking, где доступны.

**Чем Go не является:**
- generic API key с произвольно повторно используемым token allowance;
- cloud GPU resource;
- способом маршрутизировать ChatGPT subscription allowance в DeepSeek API или vLLM;
- unlimited fleet entitlement для большого количества unattended external agents.

Local CLI исполняет инструменты на PC пользователя, но model inference Codex всё равно подчиняется OpenAI account limits, если не используется отдельно оплачиваемый API mode. Это отдельно от MI300X serving.

---

## 5. Miniature Inference Model/Harness Router

### 5.1 Один control plane, несколько providers

Miniature Inference остаётся единственным владельцем:
- GoalContract и Task DAG;
- task/event ledger;
- permission policy;
- routing и resource budget;
- worker/session leases;
- evaluator;
- approval requirements;
- kill switch / STOP.

Не создавать отдельный orchestrator внутри Chrome, Gemini, DeepSeek Harness, Hermes или Cloudroom.

### 5.2 Матрица execution providers

| Executor | Начальный профиль | Billing / limit |
|---|---|---|
| DeepSeek API deepseek-flash | Default bulk coding, repo explanation, refactor proposals | Per-token API pricing; cache-aware |
| Gemini Interactions API | Secondary planner/reviewer, multimodal, tool orchestration | Project/model-specific quotas and API billing |
| ChatGPT Codex CLI (Go) | Supervised local coding, review and worktree tasks | Plan quota/guardrails; API-key usage separate |
| Self-hosted vLLM on MI300X TP4 | Private/steady/high-volume inference after acceptance benchmark | GPU-hour + host RAM/storage/network/ops |
| Smaller local model | Classification, routing, summaries, low-risk transforms | Local compute and quality limits |

### 5.3 Примеры routing по задачам

- Simple code search, small helper, routine doc: smaller model or DeepSeek Flash.
- Multi-file coding task: DeepSeek Flash with concise RepoIntel pack and isolated worktree.
- Hard architecture decision: one planner (Gemini or ChatGPT) plus one independent challenger; не рассылать весь vault каждой модели.
- Multimodal screenshot/video analysis: модель выбирать по текущей vision support и cost.
- Critical code review: independent model/harness плюс реальные test/security results.
- Sensitive project data: prefer local/private runtime; no community worker with plaintext secrets.
- Agent orchestration and merging: Miniature Inference, not model itself.

### 5.4 Context packing

Для каждого GoalContract передавать только:
- цель задачи и acceptance criteria;
- релевантные файлы/symbols/diffs;
- действующие решения с evidence;
- нужные tests and commands;
- constraints/allowed paths;
- references на artifacts.

Не вставлять весь raw conversation в каждый запрос. Полная история остаётся в vault; retrieval отдаёт нужные фрагменты. Использовать стабильный порядок prefix для prompt caching. Raw transcript, derived summary и code recipe хранить отдельно.

### 5.5 Parallelism

Использовать параллельных агентов только для независимых подзадач:
- один исследует browser capture code;
- второй проектирует recording/upload pipeline;
- третий исследует inference runtime compatibility;
- четвёртый обновляет tests;
- evaluator проверяет outputs.

Избегать нескольких агентов, которые одновременно правят одинаковые файлы, либо получают один гигантский неограниченный prompt. У каждого worker отдельный worktree и bounded GoalContract.

---

## 6. Google AI Studio ↔ ChatGPT/Codex ↔ Miniature Inference workflow

Рекомендуемый поток:

1. Пользователь сохраняет prompt/response Google AI Studio или начинает Gemini interaction через API.
2. Krypton сохраняет request/response, interaction ID, model ID, usage, settings и relevant code blocks.
3. Context Compiler создаёт компактный TaskSpec со ссылками на полный контекст.
4. Planner (Gemini или ChatGPT/Codex) разбивает его на atomic GoalContracts.
5. Miniature Inference выбирает для каждой задачи DeepSeek API, local MI300X vLLM, Codex CLI или Gemini.
6. Каждый worker возвращает artifact, diff, tests, logs, token usage, cost и timing.
7. Independent Evaluator проверяет acceptance criteria и regressions.
8. Пользователь подтверждает интеграцию/PR или любое внешнее side effect.
9. Успешная задача может стать versioned reusable Recipe после отдельной оценки.

Не копировать скрытую browser memory, не извлекать cookies, не вращать API keys/accounts для обхода квот и не использовать UI scraping как backend автоматизации.

---

## 7. Voice-first PC operation без перебиваний

Пользователь хочет произносить длинную мысль, закончить её и отправить на обработку без того, чтобы ассистент перебивал или говорил поверх; также пользователь должен независимо слушать музыку или выключать TTS ассистента.

### 7.1 UX state machine

IDLE → RECORDING → TRANSCRIBING → READY_TO_SEND → PROCESSING → RESULT_READY → PLAYBACK.

Режимы:
- **Push-to-talk:** удерживать hotkey/button для записи; безопасно и предсказуемо.
- **Record thought:** click once to start, click again to finish; assistant silent while recording.
- **Live transcript preview:** local/streaming text shown as draft; no model response until explicit Send.
- **Voice send command:** optional "done/send" phrase, но всегда доступно ручное управление.
- **Assistant muted:** no TTS, text responses remain.
- **Headphones:** отдельные controls для music, system audio и assistant TTS.
- **Listen to music:** assistant audio disabled/ducked while music plays.
- **Replay response:** пользователь явно просит TTS playback.
- **Hard mic mute and emergency stop:** всегда видимы/доступны.

Не запускать assistant TTS, пока состояние RECORDING. Не считать, что пользователь закончил, только по короткой паузе. По умолчанию отправлять по явному Send.

### 7.2 Audio routing

Раздельные логические audio buses:
- microphone input;
- system/PC loopback audio;
- music playback;
- assistant TTS;
- optional camera/mic channels.

Local audio session manager управляет gain, mute, monitoring, recording и playback. Recorder может сохранять отдельные дорожки для последующего alignment. UI показывает активные input/output devices и состояние записи.

### 7.3 Screen/camera/PC actions

- Recording/camera capture запускаются только явным действием пользователя с видимым индикатором.
- Browser capture — только user-selected/current content и granted origins.
- Desktop Companion даёт узкий action broker, а не произвольный shell access.
- Screen reading, keyboard/mouse actions, local terminal и code execution — отдельные capabilities.
- Dangerous actions (delete, purchase, publish, deploy, wallet signing, messages, external account changes) требуют нового approval.
- Не хранить passwords, session cookies или wallet private keys как memory.

---

## 8. AMD Developer Cloud benchmark plan

Первый AMD test должен ответить на ограниченный вопрос: сможет ли текущий V4.1 Flash recipe обслуживать coding-agent workload на MI300X с приемлемой стоимостью за accepted task?

### 8.1 До provision

- Apply for AMD AI Developer Program / eligible Developer Cloud credit.
- Прочитать точный award, expiry, GPU-hour accounting и payment-card terms.
- Подтвердить, предлагает ли выбранный cloud provider single MI300X или multi-GPU node с нужным interconnect.
- Проверить total system RAM и pinned-host-memory requirements.
- Проверить persistent volume и billing при powered-off VM.
- Не хранить production secrets или private user history на short-lived evaluation node.

### 8.2 Benchmark matrix

Проверить:
1. Model load/start time.
2. Short coding prompt, 8K/32K context.
3. Multi-file repository analysis.
4. 128K/256K context.
5. Concurrency 1, 4, 8, 16 where supported.
6. Prefill tokens/sec и time-to-first-token.
7. Decode tokens/sec per request и aggregate.
8. GPU utilization, HBM, CPU RAM/pinned memory.
9. Cache hit ratio.
10. OOM/restart/recovery.
11. Correctness на fixed coding-evaluation corpus.
12. Cost per accepted patch, not just tokens/sec.

Сравнивать одинаковые prompts, checkpoints, tool calls и evaluation set с DeepSeek API.

### 8.3 Go/no-go

Переходить к persistent MI300X serving pool только если измеренный workload демонстрирует:
- materially lower cost per accepted task при realistic utilization;
- sufficient latency and concurrency;
- stable ROCm/vLLM configuration;
- acceptable operations burden;
- no memory/runtime instability.

Если нет — оставить DeepSeek API основным inference, а MI300X использовать для специальных workloads, private data или sustained load.

---

## 9. Conversation continuity record for future chats

Этот файл — **архитектурный digest/addendum**, а не дословная стенограмма всех сообщений публичной беседы. Он сохраняет технический запрос и выводы, необходимые для продолжения работы.

### Последние требования пользователя — summary

- Найти самый быстрый недорогой route для DeepSeek V4.1 Flash 1214 inference через portfolio/super repo.
- Использовать Google AI Studio context и code pieces, сохранять prompts/responses и готовить задачи централизованным orchestrator.
- Использовать ChatGPT/Codex Go в рамках реальных account limits.
- Использовать AMD MI300X / ROCm cloud inference и, возможно, несколько GPU для throughput.
- Построить voice-first experience: записывать длинные мысли без перебивания, транскрибировать и отправлять только после завершения; отделить музыку/наушники от assistant TTS.
- Управлять и записывать PC/browser/camera actions с видимыми разрешениями и privacy boundaries.
- Сохранить обсуждение в repo handoffs, чтобы будущие чаты продолжались без повторного исследования.

### Установленные выводы этого addendum

- DeepSeek API сейчас предоставляет deepseek-flash как V4.1-Flash-1214; API pricing и alias проверены по официальной документации.
- Текущий vLLM recipe для V4.1 Flash отмечает MI300X verified, TP4, pinned-host Engram offload и gfx942 graph-capture workarounds.
- Recipe не является публичным benchmark для всех 1214 coding workloads.
- Gemini Interactions API поддерживает stateful multi-turn через previous_interaction_id и streaming; предпочитать его scraping AI Studio.
- Codex Go имеет ограниченный плановый usage; Codex Cloud не включён в Go; API-key sessions оплачиваются отдельно.
- AMD credit programs имеют разные актуальные offers/conditions; проверить account award/expiry. Multi-GPU instances расходуют GPU-hour credits по числу GPU.
- Использовать явную voice state machine: пользователь говорит без перебивания, transcript остаётся draft, отправляется только по явной команде, music и assistant TTS управляются отдельно.
- Miniature Inference остаётся единственным control plane.

### Предыдущие handoff/product docs

- [Conversation Handoff PR #136](https://github.com/BobIvans/miniature-infrence/pull/136)
- [Persistent Agent Factory / Pricing / IP / Ads PR #137](https://github.com/BobIvans/miniature-infrence/pull/137)
- [Unified portfolio parent PR #131](https://github.com/BobIvans/miniature-infrence/pull/131)
- [Money System 2.0 brainstorm in Studious Pancake](https://github.com/BobIvans/studious-pancake/blob/b37533024b147cf407545c28e13e4af53c353366/docs/strategy/us-technology-capital-mobilization-financial-democracy-2027-2040.md)

### Prompt to resume in a new chat

> Продолжаем Krypton. Сначала прочитай docs/handoffs/KRYPTON_CONVERSATION_HANDOFF_2026-12-21_RU.md и docs/architecture/KRYPTON_DEEPSEEK_GEMINI_CODEX_AMD_INFERENCE_VOICE_RU.md, затем проверь актуальные GitHub PR/ветки и текущую vLLM DeepSeek-V4.1-Flash recipe. Первый маршрут для кодогенерации — DeepSeek API deepseek-flash; Gemini — через Interactions API с previous_interaction_id; Codex Go — только через поддерживаемый CLI/app и реальные лимиты аккаунта; MI300X — эксперимент TP4 по официальной ROCm recipe. Miniature Inference остаётся единственным control plane. Следующая задача: определить минимальную реализацию Model Registry + DeepSeek/Gemini adapters + task/evaluation ledger и создать один маленький documentation/code PR после проверки repo state. Сохранить voice state machine: пользователь говорит без перебивания, транскрипт остаётся draft, отправляется только по явной команде, музыка и assistant TTS управляются отдельно. Не запускать paid APIs/GPU/workers/deployments без явного GoalContract и approval.

---

## 10. Источники и дата проверки

### DeepSeek
- Official model pricing and current deepseek-flash alias: https://api-docs.deepseek.com/quick_start/pricing/
- Official 14 Dec 2026 update: https://api-docs.deepseek.com/updates/

### AMD / vLLM
- vLLM recipe for DeepSeek-V4.1-Flash: https://github.com/vllm-project/vllm/blob/main/recipes/models/deepseek-ai/DeepSeek-V4.1-Flash.yaml
- AMD Developer Cloud / $100 member credit: https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html
- AMD Developer Program resources/credit terms: https://developer.amd.com/resources/
- AMD Developer Cloud setup and GPU-hour accounting: https://www.amd.com/en/developer/resources/technical-articles/2025/how-to-get-started-on-the-amd-developer-cloud-.html
- Third-party MI300X price snapshot: https://getdeploying.com/gpus/amd-mi300x

### Gemini
- AI Studio / Gemini API get started: https://aistudio.google.com/docs/get-started
- Gemini Interactions API: https://aistudio.google.com/docs/interactions-overview
- Coding-agent integration and Docs MCP: https://aistudio.google.com/docs/coding-agents

### OpenAI Codex
- Codex plan availability/limits and CLI: https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan
- Codex pricing: https://chatgpt.com/codex/pricing/

All provider pricing, model aliases, quotas, cloud instance availability, versions and licenses are time-sensitive. Recheck before real provisioning or billing.

---

## 11. Final decision

**Start cheap with DeepSeek API, orchestrate Gemini via its official API, use Codex Go only within supported limits, and benchmark one MI300X TP4 node with AMD credits.**

The winning Krypton architecture is not a single model or a giant GPU pool. It is a provider-neutral control plane that keeps complete provenance and reusable task history, routes each task to the most suitable approved executor, checks the output independently and gives the user uninterrupted voice-first control.
