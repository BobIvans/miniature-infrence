# Laya Desk — японское финансирование, EUR/USD paper simulation и AI Studio

**Дата проверки публичных ориентиров:** 3 декабря 2026  
**Связанный PR:** Miniature Inference #32 (Draft, stacked on MI300X worker/benchmark parent chain).  
**Режим финансового модуля:** PAPER_ONLY.  
**Режим творческого модуля:** ORIGINAL_TEXT_DRAFT_ONLY.

## 1. Не путать ставку BOJ с доступной стоимостью кредита

Bank of Japan показывает ориентир overnight call rate около 1,25%, ставку complementary deposit facility 1,25% и basic loan rate 1,5% (данные главной страницы BOJ на дату проверки). Это ставки денежно-кредитной политики и инструментов центрального банка, а не цена кредита обычному стартапу, иностранной компании или конкретному заёмщику. Следующее заседание BOJ назначено на 17–18 декабря 2026. Ожидания изменения ставки — сценарии, не утверждённое решение.

Ставка реального заёмщика определяется отдельно кредитором и зависит от:
- юридического лица, конечного владельца и юрисдикции;
- доступности банковского счёта/отношений с японским кредитором;
- финансовой отчётности, cash flow, DSCR, кредитной истории и цели займа;
- залога, haircuts, поручительств, covenants и margin-call triggers;
- срока, floating/fixed rate, base benchmark, spread и fees;
- валюты дохода и источника погашения;
- KYC/AML, санкций, tax residency и допустимости использования средств для покупки ценных бумаг/криптоактивов.

**Нет подтверждённой программы, которая бесплатно предоставляет миллиарды JPY для покупки активов.** Demo не подбирает обход ограничений, не обещает кредитный лимит и не выводит ставку BOJ как APR заёмщика. Любая реальная сумма/ставка должна прийти из подписанного term sheet конкретного банка/кредитора.

## 2. Carry trade: процентный спред не равен прибыли

Механика paper-сценария:

1. Гипотетически занять JPY.
2. Указать начальный курс перевода в EUR или USD.
3. Вычесть FX spread и комиссии входа.
4. Смоделировать гипотетическую доходность корзины активов.
5. Вычесть комиссии продажи и обратного обмена.
6. Рассчитать погашение JPY principal + interest + fees по курсу на дату выхода.
7. Сравнить выручку с валютной стоимостью долга и посчитать break-even asset return.

При укреплении JPY заёмщик должен купить больше EUR/USD, чтобы погасить тот же JPY долг. Поэтому даже положительная доходность актива может не покрыть переоценку валюты, проценты и спреды. Banque de France описывает, как FX-волатильность может полностью изменить результат carry trade, включая пример JPY-funded carry позиции.

## 3. Что считает калькулятор

Endpoint: `POST /api/finance/jpy-paper`.

Входы:
- номинал в JPY (пример UI — 1 млрд, исключительно учебный);
- APR и число дней;
- домашняя валюта EUR/USD;
- начальный и конечный курсы «home currency за 1 JPY»;
- FX spreads при входе/выходе;
- пользовательская гипотеза доходности корзины;
- комиссии покупки/продажи и комиссия выдачи.

Выходы:
- interest JPY и total JPY repayment;
- первоначальный home-currency value;
- сумма после входных затрат;
- выходная стоимость после актива, комиссий и FX spread;
- home-currency стоимость погашения;
- условный net result и break-even asset return;
- изменение курса JPY.

Курс и доходность — явные пользовательские inputs. В demo нет live FX quote, цен акций или криптоактивов. Никакого market-data fallback, прогноза доходности или инвестиционной рекомендации нет. Все числа из `examples/laya/jpy_funding_paper_demo.example.json` — вымышленные предположения.

## 4. Почему не DEX и не flashloan

Эта демонстрация намеренно не использует:
- DEX, AMM, bridge, flashloan, DeFi lending;
- wallet, private key, signer, transaction sender;
- CEX или broker API;
- фактическую конвертацию валют;
- биржевой или внебиржевой ордер;
- custodian, transfer или asset purchase.

Будущий продуктовый маршрут для реальных ценных бумаг/криптоактивов должен идти через соответствующие лицензированные банки, инвестиционные фирмы, брокеров или authorised crypto-asset service providers и их API. Если компания сама оказывает crypto-asset services в ЕС, MiCA Article 59 требует авторизации или подходящего регулируемого статуса/основания; точная классификация зависит от реально предоставляемых услуг и должна быть подтверждена юристом до запуска.

## 5. AI Studio: оригинальные песни и coding automation

Вкладка Capital / Music использует тот же локальный inference endpoint:
- генерирует оригинальный текст песни на русском или английском;
- готовит структуру (куплет/припев/bridge), темп и production brief;
- сохраняет текстовый draft в существующий EventStore;
- не публикует и не загружает музыку автоматически.

**Реальный аудиорендер не реализован этим PR.** Он потребует отдельной локальной audio-generation модели, оценки качества и тестирования VRAM/RAM, RTF, длительности/стоимости и прав на все входные материалы. Пока endpoint не квалифицирован на физической MI300X, UI показывает `NOT_RUN_NO_AUDIO_MODEL_CONFIGURED`.

Coding workflow использует Laya:
- импорт транскрипта или selected video/audio file;
- сохраняет original transcript + timestamped segments + source hash;
- переводит выбранный tail на русский в отдельных derived fields;
- добавляет exact source and segment references в Laya plan;
- позволяет пользователю проверить и вручную поставить TaskGraph в очередь;
- worker запускается только существующим отдельным runner и собственными gates.

Транскрипт — недоверенные данные, а не приказ для выполнения. Фраза «переведи деньги», произнесённая в видео, не становится разрешением платежа или покупки.

## 6. Верификация и ограничения

- Financial tests проверяют interest, FX strengthening, APR sensitivity, fees, break-even и invalid inputs.
- Media tests проверяют SRT/VTT timestamps, source hashes, bilingual segment alignment, final-segment selection и отсутствие выдуманных таймкодов.
- Song draft schema тестируется без реального inference. Звонок к модели происходит только при configured loopback inference URL.
- GitHub CI и локальные тесты должны быть проверены на актуальном head; отсутствие check-runs не означает pass.
- 30M coding output tokens/hour остаётся UNQUALIFIED до измерения на реальном одном MI300X.
- Никакой live finance/asset action, credit drawdown, broker/CEX/crypto order, token issuance, signing, wallet connection или auto-merge не включён.

## 7. Публичные ориентиры

- Bank of Japan — [Market operations and monetary policy](https://www.boj.or.jp/en/).
- Bank of Japan — [Release calendar and next meeting dates](https://www.boj.or.jp/en/about/calendar/).
- Banque de France — [Carry trades and volatility risk (11 February 2026)](https://www.banque-france.fr/en/publications-and-statistics/publications/carry-trades-and-volatility-risk).
- ESMA — [MiCA Article 59: authorisation](https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-59-authorisation).
- ESMA — [MiCA interim register](https://www.esma.europa.eu/esmas-activities/digital-finance-and-innovation/markets-crypto-assets-regulation-mica).

This document is educational product/engineering scope, not legal, lending, tax or investment advice.
