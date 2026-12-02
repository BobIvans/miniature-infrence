# Consent-First Wearable Input: Low-Cost Hardware and Data Contract

**Дата:** 2026-12-02  
**Статус:** Draft design / исследовательская спецификация; железо не закуплено, сенсоры не квалифицированы, runtime не реализован  
**Владелец:** miniature-infrence — desktop/workflow integration, consent gates, sensor adapters and evaluation  
**Владелец repository context:** BobIvans/studious-pancake — RepoIntel, snapshots and exact-SHA context capsules  
**Связанные работы:** Miniature Inference PR #13 (Voice AgentOS workspace), #16 (Studious capsule consumer), #17–#18 (Hermes worker), #19 (MI300X live benchmark); Studious Pancake PR #720–#723 (voice/context intake and read-only handoff)

## 1. Цель

Спроектировать самую дешёвую проверяемую версию персонального hands-free помощника: голос, визуальный ввод, взгляд, явные пользовательские действия, выбранный контекст собственного ПК и импортированные пользователем прошлые диалоги.

Это не проект скрытого наблюдения. Система не должна незаметно записывать других людей, перехватывать чужие устройства или пытаться выводить мысли/эмоции из радиосигналов. Запись окружающего звука или изображения допускается только в явно активированной сессии с понятным уведомлением и необходимыми разрешениями участников.

Главный принцип экономики: **сначала переиспользовать уже имеющиеся устройства и программные компоненты; покупать отдельное железо только после измерения конкретного ограничения**.

## 2. Самый дешёвый BOM по фазам

| Фаза | Устройства / компоненты | Дополнительная стоимость | Решение |
|---|---|---:|---|
| V0 — сегодня | Имеющийся Windows PC, веб-камера, телефон, микрофон/гарнитура | €0 при наличии устройств | P0, начать здесь |
| V0.1 — управление | Кнопка push-to-talk или клавиша, видимый экранный индикатор, локальный интерфейс | €0–минимум | P0, без записи в фоне |
| V1 — взгляд | Сначала встроенная веб-камера и бесплатное ПО; калибровка только для текущего пользователя | €0 при наличии камеры | P1, проверить качество |
| V1-W — очки | USB eye-camera, оправа/крепление и кабель; открытый прототип Eye-Tracking Glasses Frame оценивает конструкцию примерно в €30 | Около €30 как опубликованный ориентир, без гарантии полной цены комплекта | Только lab prototype; не daily-use |
| V2 — сенсоры | Переиспользовать имеющиеся часы/браслет с PPG/HRV/IMU, если есть доступный экспорт | €0 при наличии устройства | Только после проверки качества данных |
| V3 — EEG/BCI | Отдельный неинвазивный EEG-комплект и отдельный экспериментальный адаптер | Не оценивать до технического задания и quote | Deferred research |

Публичная конструкция eye-tracking glasses использует направленную на глаз USB IR-камеру, оправу/держатель, USB-подключение к компьютеру и свободные компоненты Pupil, Miranda и OptiKey. В опубликованном руководстве указана ориентировочная стоимость оправы/конструкции около €30. Но авторы отдельно предупреждают, что безопасность инфракрасного излучения около глаз пока не установлена. Поэтому эта конструкция **не разрешена к повседневному использованию** до независимой оптической/электрической оценки, безопасной спецификации подсветки и документированного теста. Не изготавливать или размещать самодельный IR-излучатель около глаза без такой оценки.

Источник конструкции и оговорки по безопасности:  
https://eyes-on-disabilities.org/03-the-eye-tracking-guide/05-eye-tracking-glasses.html

Для V0–V1 отдельные smart glasses покупать не требуется. Телефон остаётся внешней камерой/локальным хабом, а монитор, встроенная webcam и обычная гарнитура обеспечивают проверяемый первый вертикальный срез. Внешняя камера очков — будущий модуль, а не обязательный P0 компонент.

## 3. Архитектура и канонические владельцы

Пользователь: голос / физическая кнопка / взгляд / жест  
→ Local Capture & Consent Gateway  
→ Typed Sensor Event Adapter  
→ Local Redaction & Provenance  
→ Existing Voice AgentOS / Task API  
→ Existing Studious Pancake RepoIntel  
→ Existing Miniature AgentScheduler  
→ независимая оценка и Draft artifact / PR.

Не создавать второй scheduler, второй event ledger, второй RepoIntel graph, отдельную систему долговременной памяти или второй источник истины о задаче. Использовать текущие владельцы из Voice AgentOS и существующий read-only Studious Pancake handoff.

## 4. Sensor contract

### 4.1 Взгляд и глаза

Разрешённая цель: локально определять направление взгляда, приблизительные фиксации, моргания и жесты самого пользователя для управления интерфейсом.

- Внутренняя камера направлена только на глаза владельца устройства.
- Наружная сцена не должна попадать в кадр внутренней камеры по умолчанию.
- Сырые eye-video frames обрабатываются локально и не добавляются в LLM-контекст без отдельной необходимости и согласия.
- По умолчанию сохраняются только минимальные события: калибровка, timestamp, gaze target, duration, confidence и версия алгоритма.
- Eye tracking не является надёжным детектором настроения, намерения, лжи или внимания.
- Eye camera не активируется незаметно; у пользователя есть явный статус и физический/программный stop.

### 4.2 Внешняя камера и визуальные действия

Для V0 использовать камеру собственного телефона или выбранное окно/камеру компьютера. Захват кадра начинается только после явного действия пользователя.

Если позже появится наружная камера в оправе:
- физический shutter/кнопка и очевидный световой сигнал должны соответствовать реальному состоянию датчика;
- сигнал нельзя отключить обычной настройкой приложения;
- постоянная запись и автоматическая выгрузка отключены;
- сохранять кадры только по явной команде и в заданной задаче;
- применять локальное размытие/исключение посторонних лиц, когда это возможно;
- не добавлять распознавание личности прохожих и скрытый сбор окружения.

### 4.3 Голос и разговоры

- Push-to-talk — режим по умолчанию.
- Постоянное прослушивание может быть только локальным wake-word без сохранения фонового аудио; MVP не нуждается и в этом.
- Сохранение audio-файла — отдельное opt-in действие.
- Запись общего разговора активируется только после уведомления участников и получения необходимого согласия.
- UI показывает активную сессию, длительность, получателей/направление передачи и кнопку остановки.
- Автоматический сбор чужих голосов, скрытая запись и идентификация говорящих не входят в scope.

### 4.4 ПК и приложения

Разрешён только собственный авторизованный пользовательский сеанс и явно выбранный target:
- пользователь выбирает окно/приложение или вручную запускает screen context;
- индикатор записи видим в desktop UI всё время активности;
- захват содержимого выполняется по задаче и с коротким TTL;
- clipboard, filesystem, browser и внешние коммуникации требуют раздельных task-scoped grants;
- не реализовывать скрытый keylogger, сбор паролей, фоновые screenshots или мониторинг чужих профилей;
- голосовая команда сама по себе не даёт разрешения на действие.

### 4.5 Самочувствие, EMF и EEG

**EMF не является датчиком настроения или мыслей.** Не использовать ambient EMF/RF measurements для классификации эмоционального состояния.

Путь V0 для самочувствия:
1. Короткий добровольный check-in: mood, energy, stress — по шкале, которую выбрал пользователь.
2. При наличии устройства — отдельно показать наблюдаемые PPG/heart-rate/HRV/temperature/activity измерения.
3. Сравнивать только с индивидуальной базовой линией при достаточном количестве наблюдений.
4. Не выдавать диагнозы, психиатрические выводы или уверенные emotion labels.

EEG/BCI — только отдельный исследовательский workstream после review устройства, точности, электробезопасности, данных и согласия. Не декодировать предполагаемые мысли и не использовать непроверенный EEG classifier как управляющую команду или основание для consequential action.

Обзор исследований emotion recognition по wearable physiological signals указывает на потенциал, но также на слабую переносимость лабораторных результатов в повседневные условия и проблемы воспроизводимости:  
https://doi.org/10.1109/TAFFC.2022.3176135

## 5. Импорт прошлых чатов и русский язык

Не предполагать, что приложение имеет прямой доступ к закрытой истории ChatGPT или приватной памяти аккаунта.

Поддержать только:
- экспорт диалогов, который пользователь сам загрузил/предоставил;
- документы и заметки, доступ к которым пользователь явно разрешил;
- текущие файлы, доступные через подключённый file connector.

Для каждого сообщения сохранить исходный язык, timestamp (если есть), conversation/source ID из экспорта, порядок, хеш исходного файла и неопределённости парсинга. Русская версия должна быть удобным представлением, но перевод не заменяет оригинал. Не заявлять, что восстановлена полная история, если источник неполный или порядок сообщений сомнителен.

Повторно использовать Miniature PR #11–#12 (portable context seed/CLI bridge) и Studious Pancake PR #720–#723 (voice/context intake, two-repo handoff, SHA-bound capsule). Не создавать отдельную базу для копирования всех чатов.

## 6. Минимальный event schema

Каждое наблюдение, передаваемое в Task API, должно иметь:

| Поле | Смысл |
|---|---|
| event_id | Уникальный идентификатор события |
| task_id | Задача, для которой пользователь включил источник |
| source_kind | voice, gaze, image, selected_window, physiology или eeg |
| device_id / source_ref | Источник, без секретов и лишней идентификации |
| captured_at / expires_at | Время и срок допустимости |
| activation | push_to_talk, physical_button, explicit_window_select и т.п. |
| consent_scope | Разрешённые данные, назначение и срок |
| raw_data_policy | discard, ephemeral или explicit_saved |
| provenance_hash | Хеш артефакта/пакета, если он сохранён |
| calibration_version | Версия калибровки для сенсорных данных |
| quality/confidence | Измеренное качество, не вывод о человеке |
| redaction_status | Состояние минимизации/редактирования |

Сырые видео, аудио и биометрические данные не входят в prompt автоматически. По умолчанию сохраняются короткие структурированные observations, а raw media удаляется после локальной обработки. Persistent storage включается отдельно для конкретной задачи.

## 7. Privacy, security and hardware acceptance

Проверки до включения любого нового датчика:
- реальная физическая/видимая индикация соответствует активности сенсора;
- приложение не может незаметно включить внешний audio/video capture;
- stop/kill switch немедленно прекращает сбор;
- отрицательные тесты запрещают capture при отсутствии task grant, истечении срока или отзыве согласия;
- raw media не покидает устройство по умолчанию;
- подтверждены local encryption, retention, deletion и export;
- измерены питание, нагрев, USB/Bluetooth reliability и потеря данных;
- проверены калибровка, false activation, качество данных в движении и воспроизводимость;
- для eye IR setup получен отдельный safety review и документированная оценка риска;
- независимый reviewer проверяет права доступа, event provenance и отсутствие фоновых каналов записи.

Применимые ориентиры для smart glasses: заявление EDPB Statement 01/2026 от 13 октября 2026 года подчёркивает прозрачность записи, data minimisation и защиту окружающих. Это не заменяет отдельную юридическую оценку конкретного использования в Латвии/ЕС.  
https://www.edpb.europa.eu/news/edpb-publishes-statement-on-the-data-protection-challenges-of-smart-glasses_en

## 8. Самый быстрый порядок реализации

| Порядок | Deliverable | Owner | Acceptance |
|---|---|---|---|
| 0 | Desktop consent/capture state model на существующих UI/task owners | Miniature | Offline state-machine tests; deny-by-default |
| 1 | User-selected window + push-to-talk transcript + explicit image capture | Miniature | Positive/negative/revoke/expiry tests |
| 2 | Import user-provided conversation export in Russian with source provenance | Reuse PR #11–#12 and Studious RepoIntel | No completeness claim; deterministic hashes |
| 3 | Webcam-based wearer-only gaze input, no wearable purchase | Miniature | Calibration/error report; no emotion inference |
| 4 | Optional USB eye-tracking glasses prototype | Research/evaluation | Cost, comfort, optical safety and privacy qualification |
| 5 | Physiology/EEG adapters | Deferred research | Separate safety, accuracy and consent review |

У каждого implementation task должны быть отдельный base SHA, ChangeIntent, path ownership, budget, test command, rollback plan и независимый evaluator. Этот документ не создаёт новый Task DAG или runtime implementation.

## 9. Связь с целью одного MI300X

Wearable capture и inference qualification — отдельные вертикали. Они соединяются только через локальный task/context interface; сенсорная система не должна отправлять сырое видео/аудио в inference server автоматически.

30,000,000 generated output tokens/hour = 8,333.33 sustained output tokens/second. Это исследовательская цель, не доказанная производительность. Miniature PR #19 уже задаёт approval-gated measurement path для одной физической MI300X и отделяет численный output throughput от verified coding output и committed useful work. Не создавать второй benchmark harness.

Метрики остаются раздельными:
- generated output tokens/s and tokens/hour;
- code-specific output tokens, если engine даёт надёжный счётчик;
- independently accepted tasks/hour;
- verified/committed useful output;
- regression/defect rate;
- cost per accepted task and per useful output.

Нельзя масштабировать синтетические TPS, prefill, cached input или speculative draft counters до заявления о 30M принятых coding tokens/hour.

## 10. Scope / non-goals / rollout

**В scope:** consent-first wearable input contract, минимальная стоимость, own-device interaction, русский импорт истории, локальная обработка, provenance, fail-closed permissions.

**Не в scope:** скрытая съёмка, незаметная запись разговоров, мониторинг чужих ПК, facial/speaker identity recognition, EMF mind-reading, emotion diagnosis, medical claims, always-on neural decoding, autonomous public posting, покупка hardware, GPU provisioning или paid provider activation.

**Rollout:** Draft design → reviewer validation → small V0 using existing devices → offline acceptance suite → optional separately approved sensor prototype. No merge or hardware spend is requested by this document.

## References

1. EDPB, Statement 01/2026 / smart-glasses data-protection statement, 13 October 2026: https://www.edpb.europa.eu/news/edpb-publishes-statement-on-the-data-protection-challenges-of-smart-glasses_en
2. Eyes on Disabilities, Eye-Tracking Glasses Frame (open design, approximate €30 build and IR safety caveat): https://eyes-on-disabilities.org/03-the-eye-tracking-guide/05-eye-tracking-glasses.html
3. Emotion recognition from wearable physiological signals, systematic literature review: https://doi.org/10.1109/TAFFC.2022.3176135
4. AMD MI300X official specifications (for separate inference qualification): https://www.amd.com/en/products/accelerators/instinct/mi300x.html
