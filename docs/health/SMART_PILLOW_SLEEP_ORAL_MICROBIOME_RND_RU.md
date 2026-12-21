# Smart Pillow & Sleep / Oral Microbiome Research Programme

**Статус:** RESEARCH PROTOTYPE / WELLNESS-FIRST  
**Дата:** 2026-12-21  
**Цель:** объединить комфортный мониторинг сна, гигиену спального места и отдельное исследование слюны без ложных медицинских обещаний.

## 1. Архитектурное разделение

Не пытаться одним датчиком на подушке измерять всё. У проекта три измерительных контура:

1. **Sleep sensing:** сон/движение/положение/микроклимат.
2. **Pillow hygiene:** влажность, температура, история очистки и плановые проверки поверхности.
3. **Oral microbiome:** отдельный образец слюны и валидированный лабораторный/биосенсорный анализ.

Датчики сна не измеряют автоматически микробиом. Влажность подушки не равна микробной загрязнённости. Показатель чистоты не должен отображаться как "стерильно" без микробиологического испытания.

## 2. Smart Pillow functions

### SP-01 — Sleep movement and posture
- Съёмный pressure/force sensing layer или датчики в основании/матрасе.
- Оценка движений, смены положения и периодов покоя.
- Опциональный датчик дыхательных движений только после отдельной валидации.
- Микрофон не включать по умолчанию; если нужен snore/audio feature, отдельное opt-in и локальная обработка.

### SP-02 — Microclimate
- Температура поверхности/окружающей зоны.
- Относительная влажность.
- Длительность и условия высыхания после стирки/намокания.
- Уведомления о необходимости просушки и чистки.

### SP-03 — Hygiene care log
- Съёмный чехол с документированным циклом стирки.
- Съёмный электронный модуль, который нельзя стирать вместе с чехлом.
- История смены чехла, сушки и обслуживания.
- Дополнительная проверка поверхности с лабораторным swab или валидированным ATP/микробиологическим методом.
- ATP-метод сам по себе не идентифицирует конкретные патогены и не является доказательством стерильности.

### SP-04 — Sleep report
- Время нахождения в кровати и приблизительная продолжительность сна.
- Движения/положение и общие тенденции.
- Не выдавать REM/deep sleep, апноэ, диагнозы или медицинскую оценку как достоверные без соответствующей клинической валидации и regulatory pathway.

## 3. Saliva / microbiome research kit — отдельный модуль

Предлагается не встраивать слюну внутрь подушки.

Функции:
- одноразовый стерильный сборный комплект;
- timestamp и контролируемые условия сбора;
- образец в герметичном маркированном контейнере;
- отправка в лабораторию либо проверенный assay;
- результат с описанием метода, ограничений, даты и confidence;
- сравнение серийных результатов только для одного стандартизированного метода.

Не обещать real-time measurement, пока не выбран конкретный analyte, assay, limit of detection, specificity и cross-reactivity validation.

Состав слюны меняется в зависимости от времени суток, скорости секреции, еды, напитков, стимуляции, курения, лекарств, гидратации и ухода за полостью рта. Сбор и анализ должны быть стандартизированы.

## 4. Prototype architecture

- Washable outer cover.
- Removable sealed sensor pod.
- Thin replaceable pressure/force layer or base pad.
- Temperature/humidity sensor.
- Local low-power data logger; no cloud by default.
- Companion app with consent, sync, trend charts and deletion.
- Separate saliva sampling kit / lab service; no saliva reservoir inside the pillow.

## 5. Validation plan

### Sleep signal
- Compare against a validated reference such as polysomnography for sleep-stage claims, or suitable actigraphy/reference protocol for simpler sleep/wake metrics.
- Test multiple body positions, pillow types, users and night-to-night variation.
- Report sensitivity/specificity, agreement, missing data and signal quality.
- A 2025 rapid review of 29 consumer sleep technology studies found moderate accuracy for total sleep time/time in bed, but weaker precision for sleep efficiency, wake-after-sleep-onset and stage classification, particularly REM/deep sleep estimates. Use this as a caution, not as the performance claim for our prototype.

### Hygiene
- Measure humidity/temperature and dry-down time.
- Compare proxy indicators against periodic swab/culture or another validated microbial method.
- Separate dust/allergen/humidity claims from microbial reduction claims.
- Verify material compatibility with washing, drying, sweat and cleaning agents.

### Saliva
- Fix collection time and fasting/food/toothbrushing constraints according to the chosen assay's validated protocol.
- Compare repeat samples and lab replicates.
- Specify sample stability, transport temperature, storage medium, assay reproducibility and detection limits.
- Do not provide disease diagnosis or therapy recommendation from an unvalidated consumer assay.

## 6. Privacy / regulatory boundaries

Sleep and saliva results can reveal health information. Treat as special-category personal data under GDPR where applicable; minimize collection, use explicit/appropriate legal basis, encrypt locally and provide export/delete controls.

If product claims diagnosis, prediction, monitoring or treatment of disease/disability, or gives medically actionable physiological outputs, assess EU MDR qualification and classification before market placement. Keep first prototype as non-diagnostic wellness/comfort research and avoid medical promises.

References:
- https://journal.chestnet.org/article/S0012-3692%2825%2905673-9/pdf
- https://pmc.ncbi.nlm.nih.gov/articles/PMC11885870/
- https://iopscience.iop.org/article/10.1088/1361-6528/ae9d2c
- https://eur-lex.europa.eu/eli/reg/2016/679/eng
- https://eur-lex.europa.eu/eli/reg/2017/745/oj/eng

## 7. Acceptance criteria

- Electronics module fully removable before washing.
- No water ingress into sensor pod under defined use/cleaning tests.
- Sleep/wake estimates benchmarked against reference.
- Microclimate readings calibrated.
- Hygiene notifications labelled as proxy/maintenance reminders, not bacterial counts.
- Saliva results trace to method, sample timestamp and lab/assay batch.
- User can inspect/export/delete records and disable cloud sync.
