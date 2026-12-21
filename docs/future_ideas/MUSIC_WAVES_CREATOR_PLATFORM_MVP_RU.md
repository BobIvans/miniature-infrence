# Music Waves — AI Remix & Creator Platform

**Статус:** FUTURE / DISCOVERY ONLY  
**Родительский репозиторий:** Miniature Inference  
**Граница:** этот документ сохраняет выбранное продуктовое направление; он НЕ включает dispatch, не создаёт активные задачи в замороженном backlog и не разрешает GPU/cloud spend.

## 1. Краткое резюме разговора

Владелец хочет использовать будущую AI-swarm платформу и её вычислительную инфраструктуру для музыкального продукта:

- AI-assisted remixes и короткие музыкальные версии для TikTok / Reels / Shorts;
- генерация нескольких музыкальных вариаций и тестирование «music waves» — волн звучания, настроений, ритмов и форматов;
- creator workflow, где агентная система готовит аудио и вертикальные видеопакеты;
- постепенный переход к собственной музыкальной ленте, каталогу и в долгосрочной перспективе — самостоятельному streaming-продукту, способному конкурировать с Spotify.

**Самая быстрая реалистичная стратегия:** не начинать с копии Spotify. Сначала решить одну узкую задачу создателя контента — превратить оригинальную или лицензированную музыку в качественные короткие, loopable и готовые к публикации аудио/видео-версии. Затем добавить собственную ленту открытий и каталог артистов. Полноценный streaming — отдельная поздняя стадия с самостоятельными лицензиями и royalty accounting.

## 2. Продуктовая последовательность

### Stage A — Creator Remix Studio (первый MVP)

Один пользовательский путь:

1. Пользователь загружает собственный оригинальный трек / stems либо выбирает материал, на который у него есть необходимые права.
2. Система сохраняет provenance: автор/правообладатель, источник, подтверждение прав, территории, срок, разрешённые платформы, коммерческое использование и право на производные версии.
3. Audio-analysis worker определяет длительность, BPM, тональность, структуру, сильные доли и подходящие фрагменты.
4. Generation workers предлагают несколько коротких вариантов: alternate arrangement, intro/outro, loop, energy edit, clean cut и варианты длительности.
5. Audio-QA проверяет клиппинг, тишину, обрывы, длительность, loudness/peak и целостность loop. Отдельная human approval стадия принимает финальный вариант.
6. Video worker создаёт вертикальный 9:16 визуальный шаблон/visualizer, субтитры или текстовые overlays только из пользовательских материалов и разрешённых assets.
7. Пользователь получает экспортируемый audio/video package, caption draft и metadata. Публикация на внешнюю платформу — через разрешённый официальный путь или вручную; никаких обещаний несуществующего TikTok auto-publish API.

**Первый продуктовый wedge:** сделать один хороший клип/ремикс за один короткий workflow, а не запускать сразу полноценную социальную сеть.

### Stage B — Music Waves / discovery feed

После подтверждения спроса:

- лента оригинальных треков, creator edits и разрешённых remix variants;
- подборки по настроению, темпу, жанровым признакам и контексту ролика;
- профили артистов/создателей, версии треков, credits и понятная цепочка происхождения;
- creator challenges и opt-in remix permissions;
- ранжирование по реальным сигналам качества и выбора пользователей, без накрутки прослушиваний или scraping чужих платформ.

Музыкальные «волны» должны быть самостоятельной пользовательской ценностью: обнаружение новых звуков и авторов, а не просто копирование Spotify UI.

### Stage C — Independent streaming catalogue

Только после проверки спроса, каталога и юридической модели:

- прямые договоры с артистами, лейблами, издателями и/или лицензирующими организациями;
- отдельные права на музыкальное произведение и на конкретную звукозапись/master;
- территория, срок, тип использования, право на remix/derivative works, синхронизацию с видео, streaming и коммерческое использование;
- учёт прослушиваний, отчётность, выплаты, жалобы/takedown, geo-rights и moderation;
- собственная лицензированная доставка аудио и система доступа.

Не использовать Spotify как backend музыкального каталога или источник аудио для Remix Studio. Spotify API не является лицензией на создание конкурирующего музыкального сервиса.

## 3. Агентная архитектура — переиспользовать, не дублировать

Miniature Inference остаётся возможным control/inference substrate, а музыкальное приложение — отдельным product layer.

Будущие роли (логические роли, не обещание уже работающих агентов):

- **Goal / Coordinator:** один ограниченный Goal и DAG; назначает задачи workers.
- **Rights & Provenance:** проверка обязательных полей прав и происхождения; fail-closed при отсутствии разрешения.
- **Audio Intake / Analysis:** импорт, проверка формата, анализ структуры и метаданных.
- **Arrangement / Generation:** создаёт разрешённые варианты, используя оригинальные или лицензированные материалы.
- **Audio QA:** независимая техническая проверка каждого результата.
- **Video / Packaging:** формирует vertical assets и экспорт.
- **Discovery / Ranking:** позднее предлагает «music waves» на основе собственных opt-in данных.
- **Evaluator:** независимая проверка качества и acceptance criteria.
- **Integrator:** один владелец интеграции; один обзорный PR на законченный workstream.

Не создавать второй task ledger, отдельный universal agent graph, собственный дублирующий scheduler или параллельную inference control plane. Использовать текущие канонические компоненты только после отдельного scope approval и соответствующей проверки совместимости.

## 4. Минимальный технический контур MVP

- Web UI: upload / rights declaration / preview / approve / export.
- API: media job, track/version metadata, job status, signed artifact references.
- Object storage: исходники, stems, preview и output, с checksum и retention policy.
- Job orchestration: один bounded task DAG, leases, retries, cancellation и audit events.
- Audio workers: изолированные контейнеры, лимиты длительности/размера, проверка MIME и декодирования.
- Model adapter: нейтральный интерфейс для выбранного audio-generation / separation / transformation backend. Не выбирать checkpoint, лицензии и runtime до проверки и утверждения.
- Evaluator: технические audio checks плюс слепая человеческая оценка музыкального качества.
- Export: WAV/MP3 для разрешённого аудио и MP4 9:16 для video package; codec/quality профили уточнить при реализации.

На первом срезе лучше использовать один end-to-end pipeline и небольшой измеренный worker pool, а не пытаться запускать сотни агентов. Масштабировать только по метрикам successful outputs, latency, quality и cost.

## 5. Важные права и границы платформ

- Не скачивать, не извлекать и не использовать Spotify streams/previews как исходный материал для ремикса, обучения или каталога.
- Не копировать основную Spotify UX и не выдавать себя за связанный со Spotify продукт.
- TikTok Commercial Music Library предназначена для разрешённого использования внутри TikTok; её треки нельзя считать нашим экспортируемым или переиспользуемым музыкальным каталогом.
- Для коммерческих роликов проверять отдельные права на конкретный трек и платформу назначения. Наличие трека в обычной библиотеке одной платформы не означает право экспортировать его в другой сервис.
- Ремикс/сэмплирование может затрагивать и права на композицию, и права на исходную запись (master/neighbouring rights). Не запускать генерацию производной версии, пока нужные разрешения не подтверждены.
- Не клонировать узнаваемый голос или личность артиста без согласия и соответствующих прав.
- Для каждого asset хранить rights receipt, территорию, срок, allowed uses, источник и checksum; при неопределённости блокировать экспорт.

Ссылки для проверки на этапе product/legal discovery:
- [TikTok Intellectual Property Policy](https://t.tiktok.com/legal/page/global/copyright-policy/en)
- [TikTok Commercial Music Library](https://ads.tiktok.com/resources/help/article/commercial-music-library?lang=en)
- [TikTok guidance for creator collaborations and commercial music](https://ads.tiktok.com/resources/help/article/about-music-copyright-for-tiktok-one-creator-collaborations?lang=en)
- [Spotify Developer Policy](https://developer.spotify.com/policy)
- [Spotify Developer Terms](https://developer.spotify.com/terms)
- [BumaStemra: arrangements, covers, sampling and remixes](https://bumastemra.nl/en/everything-for-music-creators/bumastemra-and-your-copyright/your-arrangements-covers-and-remixes/)

Эти страницы — стартовые источники, а не юридическое заключение по Латвии/ЕС. Перед коммерческим запуском проверить местные требования и договоры с правообладателями.

## 6. Самый быстрый путь реализации

1. **Discovery gate:** определить первый сегмент (TikTok creators или independent artists), проверить 5–10 реальных creator workflows и подтвердить, что людям нужен именно remix/clip workflow.
2. **Rights gate:** выбрать только оригинальную музыку и/или предоставить rights-cleared stems; оформить короткую модель согласия и provenance.
3. **Prototype:** одна страница upload → preview variants → approve → export. Пока без публичной ленты, social graph, billing и Spotify integration.
4. **Quality gate:** сравнить варианты с ручным baseline; измерить технические ошибки, оценку создателя и долю экспортов.
5. **Small pilot:** ограниченная группа создателей; ручная публикация и сбор feedback. Ни автоматической массовой публикации, ни накрутки просмотров.
6. **Music Waves:** добавить собственную feed/discovery механику только после доказанного повторного использования.
7. **Streaming discovery:** отдельный бизнес- и licensing-case; не блокировать MVP этой сложностью.

## 7. Acceptance metrics (предложение, baseline ещё не измерен)

- time-to-first-preview;
- доля jobs, завершившихся валидным preview/export;
- доля экспортов, одобренных создателем;
- повторное создание в течение 7/30 дней;
- cost per approved export;
- техническая частота clipping / broken loops / failed renders;
- полнота rights provenance и число заблокированных неразрешённых assets.

Нельзя объявлять успех по количеству сгенерированных файлов или токенов. Главная метрика — качественные, разрешённые и реально используемые создателями результаты.

## 8. Что остаётся НЕ УТВЕРЖДЕНО

- целевой первый пользователь и география пилота;
- стартуем ли только с original generation или также с user-owned/licensed stems;
- точные аудио-модели, checkpoint, лицензии и runtime;
- выбранные GPU/provider, hardware profile и бюджет;
- хранение/retention пользовательских аудиофайлов и согласие на обработку;
- коммерческая лицензия для каждого канала распространения;
- streaming business model, artist payout и каталожные договоры.

**Текущий статус:** сохранить направление в реестре будущих идей. Не включать dispatch, не запускать GPU/cloud, не обращаться к платным API и не менять active scope до отдельного утверждённого GoalContract и resource manifest.
