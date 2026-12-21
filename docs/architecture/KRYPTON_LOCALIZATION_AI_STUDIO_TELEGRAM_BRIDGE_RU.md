# Krypton: RU/EN localization, Google AI Studio bridge, ChatGPT API and Telegram relay

**Дата:** 21 декабря 2026  
**Статус:** PROPOSED / ДОКУМЕНТАЦИЯ  
**Wave:** 006  
**Родитель:** PR #145  
**Исполнение:** PARKED. Репозиторий FROZEN; dispatch=false, workers=0, spend=$0.

## 1. Цель

Создать управляемый конвейер, который:
1. переводит PR, архитектуру, технические задания и отчёты RU ↔ EN с сохранением идентификаторов, путей, API-полей и кодовых блоков;
2. передаёт разрешённые задачи и минимальные контекстные пакеты в Google Gemini через официальный API;
3. принимает сгенерированные патчи и код как непроверенные артефакты;
4. проверяет diff, запускает офлайн-тесты в изолированной среде и просит отдельного evaluator;
5. показывает результат в Krypton UI и отправляет выбранные статусы/ссылки в личный Telegram-чат через официального бота;
6. позволяет человеку отправить одобренный пакет в ChatGPT API или другой подключённый model provider, не копируя логины, cookies или историю consumer-аккаунтов.

Главное правило: **один канонический артефакт в Git/Vault, много контролируемых provider adapters**. Переводы и ответы моделей не создают новую истину автоматически.

## 2. Что означает Google AI Studio integration

Google AI Studio — интерфейс для разработки промптов и экспериментов с Gemini. В нём можно получить пример API-кода через «Get code» / «View code». Это не означает, что весь код, созданный в Studio, можно автоматически и безопасно экспортировать в другие аккаунты.

Для продукта использовать официальный Gemini API / Interactions API и SDK. Сохранить:
- provider/model/version;
- project/task ID;
- prompt template ID и revision;
- input artifact hashes и data classification;
- API response ID и usage metadata;
- generated patch / output hash;
- test/evaluator receipt.

API key хранится в secret manager или локальном защищённом хранилище, не в Git, Telegram, PR description или model prompt.

Официальные источники:
- Google AI Studio / Interactions API: https://aistudio.google.com/docs/get-started
- Google Gemini platform Studio quickstart / code sample export: https://docs.cloud.google.com/gemini/platform/studio/quickstart

## 3. Мост к ChatGPT и другим моделям

Не автоматизировать вход в consumer ChatGPT-аккаунты, чтение браузерных cookies, паролей, session databases или скрытую отправку текстов между аккаунтами.

Для программного обмена использовать отдельные официальные API и отдельные API credentials:
- Gemini API adapter;
- OpenAI API adapter;
- локальный OpenAI-compatible inference adapter;
- будущие провайдеры за единым интерфейсом.

Важно: ChatGPT consumer subscription / веб-аккаунт и OpenAI API — разные каналы доступа и биллинга. Нельзя считать, что подписка ChatGPT автоматически оплачивает API-вызовы или разрешает автоматизировать consumer UI.

Если нужно передать результат в конкретный ChatGPT web conversation, MVP выдаёт безопасный export bundle (Markdown/patch/JSON + hashes), а пользователь вручную помещает его в нужную беседу. Не обещать автоматическое управление несколькими consumer-аккаунтами.

## 4. Контракт передачи кода

Вход задачи:
- Goal ID, Task ID, owner, exact base SHA;
- allowlisted files and paths;
- задача, expected output schema и acceptance tests;
- source artifact IDs и hashes;
- разрешённые provider/model/tool capabilities;
- бюджет и лимиты;
- data classification и retention instruction.

Выход модели:
- patch / unified diff;
- объяснение и список изменённых файлов;
- source/model/prompt manifest;
- test instructions;
- unresolved questions;
- output hash и usage receipt.

Обязательные ворота:
1. Сохранить оригинальный ответ модели неизменным.
2. Проверить, что diff не выходит за разрешённые пути.
3. Выполнить secret scan и dependency/license scan.
4. Запустить offline tests в disposable sandbox без production credentials и без произвольного внешнего egress.
5. Передать отдельному evaluator.
6. Создать ветку/PR с TaskReceipt.
7. Только человек решает, объединять ли PR и отправлять ли результат дальше.

Никакая модель не должна автоматически заменять канонические файлы или запускать полученный код на машине пользователя.

## 5. Перевод PR и документации

Localization adapter может использовать выбранный пользователем переводчик (название «Laya» пока трактуется как внешний/заменяемый provider; конкретный API и коммерческие условия не подтверждены).

Требования:
- сохранить PR number, Goal ID, Task ID, SHA, JSON keys, symbol names, code blocks, URLs и файловые пути буквально;
- переводить prose, заголовки, комментарии, onboarding и user-facing copy;
- не переводить identifiers, stack traces, CLI flags и API field names;
- прикладывать исходную и переведённую версии, translation provider/model, glossary version и reviewer status;
- сохранять ссылки на источники и не переводить цитаты так, чтобы менялся юридический смысл;
- помечать автоматический перевод как draft до проверки.

Канонический язык документа выбирает владелец проекта. Для текущих PR хранить английский технический источник и русскую локализованную версию, если так удобнее review.

## 6. Telegram Bot relay

Использовать официальный Telegram Bot API, а не userbot-сессию и не экспорт приватных чатов:
- пользователь сам запускает бота и связывает свой Telegram ID;
- бот отправляет статусы, GitHub PR links, короткие отчёты и уведомления;
- пользовательские команды могут создать новый TaskContract или запросить статус;
- приватность Telegram bot включена по умолчанию в группах; не добавлять бота администратором, если это не нужно;
- не читать каналы/группы, где пользователь не дал явного согласия;
- не пересылать приватные сообщения третьих лиц и не использовать бот для спама;
- токен бота хранится как секрет и никогда не попадает в Git/LLM prompts;
- пользователь может отключить связку, отозвать токен и запросить удаление сохранённых данных.

Telegram Bot API:
- https://core.telegram.org/bots/api
- https://core.telegram.org/bots/features
- https://telegram.org/privacy

## 7. Музыка, SaaS и creator workflows

Тот же bridge может запускать отдельные разрешённые workflows:
- музыкальные идеи, lyrics drafts, rhyme coach и локальную запись;
- rights-aware remix / clip pipeline только для исходников с подтверждёнными правами;
- оригинальные AI-assisted assets с сохранением модели/лицензии;
- SaaS code generation с тестами и отдельным evaluator;
- Creator vlog pipeline: transcript → chapter markers → subtitles → translation → edit plan → draft export;
- Web3 contract research и статический анализ в read-only режиме.

Музыка и private source files остаются в приватном Vault. Публичный Git хранит код, схемы, manifests и sanitized receipts, а не чужие песни, сырые чаты или секреты.

## 8. Безопасность и приватность

Запретить:
- browser cookie/session extraction;
- автоматическое чтение чужих или несвязанных аккаунтов;
- API keys, bot tokens, wallet keys и passwords в prompts/logs/repo;
- отправку медицинских данных, private messages или raw conversations внешним моделям без явного выбора источника и data review;
- автоматический запуск model-generated code на production;
- публикацию, транзакции, ad spend или подписания без отдельного human approval.

Все external provider calls должны иметь data-classification check, redaction, tenant boundary, usage budget, retention setting и auditable receipt.

## 9. Wave 006 workstreams

| ID | Направление | Статус |
|---|---|---|
| W6-A | RU/EN localization adapter + glossary + preserved code identifiers | parked |
| W6-B | Gemini Interactions API adapter and output receipts | parked |
| W6-C | OpenAI API adapter with separate API billing boundary | parked |
| W6-D | Safe artifact relay: original output → diff → sandbox → evaluator | parked |
| W6-E | Telegram Bot API private status/command relay | parked |
| W6-F | Provider-neutral model router and per-task budgets | parked |
| W6-G | Creator/music/SaaS workflow templates | research_only |
| W6-H | Data classification, redaction and secret scanning | parked |
| W6-I | Export bundle for manual hand-off to consumer ChatGPT threads | parked |
| W6-J | End-to-end offline tests, approval and revoke controls | parked |

## 10. Условия запуска

- отдельный owner-approved GoalContract;
- PR #127 официально разморожен владельцем и новая versioned execution profile;
- подтверждённые provider API terms, model licenses and pricing;
- test credentials separated from production;
- sandbox, network egress allowlist and secret scanning;
- data protection review and retention/deletion policy;
- bot token and provider keys in secret storage;
- independent evaluator and human approval;
- no auto-merge.

**Состояние:** этот документ описывает архитектуру. Никакие аккаунты не подключались, никакой код не копировался в пользовательские ChatGPT беседы или Google AI Studio, Telegram сообщения не отправлялись, API не вызывались, расходы не создавались.
