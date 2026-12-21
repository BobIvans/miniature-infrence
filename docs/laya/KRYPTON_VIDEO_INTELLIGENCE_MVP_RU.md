# Krypton Video Intelligence MVP — Windows 11

**Сценарий:** владелец вручную выбирает одну готовую OBS-запись → локальный worker извлекает ключевые кадры и (по настройке) аудио → создаёт source-linked узлы в локальном SQLite/FTS5 knowledge graph. Hermes является отдельным opt-in handoff.

## Что входит

- `tools/video_intelligence/`: модульный Python worker, CLI, media adapters, source/graph builder, Hermes handoff и импорт анализа.
- `tools/video_intelligence/select-and-process-obs.ps1`: Windows Open File Dialog, один файл, без сканирования каталогов.
- `tools/video_intelligence/start-hermes-video-session.ps1`: отдельный интерактивный запуск Hermes video toolset с подтверждением remote upload.
- `schemas/krypton_video_analysis.schema.json`: контракт observations, которые Hermes может вернуть.
- `schemas/krypton_video_intelligence_receipt.schema.json`: receipt запуска.
- `schemas/krypton_knowledge_graph_bundle.schema.json`: export nodes/edges с provenance.
- `tests/test_video_intelligence.py`: синтетические unit tests.

Исходное видео не копируется в SQLite и не загружается автоматически. В БД записываются source SHA-256, метаданные, транскриптные сегменты, кадры/наблюдения, связи и поисковый индекс. Кадры и JSON-артефакты остаются в приватном `artifacts/` каталоге.

## Установка

1. Установить Python 3.12+ и FFmpeg/ffprobe, добавить FFmpeg bin в PATH.
2. Открыть PowerShell в корне репозитория.
3. Проверить CLI и тесты:

```powershell
python -m tools.video_intelligence.worker --help
python -m unittest discover -s tests -v
```

## Запуск: ручной выбор OBS-файла

```powershell
.\tools\video_intelligence\select-and-process-obs.ps1
```

Откроется системный диалог выбора ровно одного файла. Поддерживаются MP4, MKV, MOV, WebM, AVI, MPEG, MPG и M4V. Директории не сканируются. Лимиты: 8 GiB и 2 часа; по умолчанию до 60 кадров, максимум 120.

CLI-вариант:

```powershell
python -m tools.video_intelligence.worker ingest `
  --input "D:\Recordings\OBS\session.mp4" `
  --output-root "artifacts\krypton-video-intelligence" `
  --db "artifacts\laya-desk\knowledge.sqlite3"
```

Worker вычисляет SHA-256, читает метаданные через ffprobe и извлекает равномерно распределённые кадры FFmpeg. Временная отметка кадра — `SAMPLED_INTERVAL_ESTIMATE`, не точный PTS; точные временные метки не выдумываются.

## ASR и локальная vision-модель

Оба endpoint необязательны. Без `--asr-url` звуковая дорожка не извлекается. Без `--vision-url` кадры сохраняются, но визуальный анализ не запускается.

Локальный ASR должен поддерживать OpenAI-compatible `/v1/audio/transcriptions` и возвращать `text` и/или `segments`.

```powershell
$env:KRYPTON_LOCAL_ASR_URL = "http://127.0.0.1:8001/v1/audio/transcriptions"
.\tools\video_intelligence\select-and-process-obs.ps1
```

Локальная multimodal-модель должна поддерживать OpenAI-compatible `/v1/chat/completions` с image_url/data URI:

```powershell
$env:KRYPTON_LOCAL_VISION_URL = "http://127.0.0.1:18000/v1/chat/completions"
$env:KRYPTON_LOCAL_VISION_MODEL = "<имя реально запущенной модели>"
.\tools\video_intelligence\select-and-process-obs.ps1
```

Loopback HTTP разрешён по умолчанию. Worker не загружает модель, не запускает GPU VM и не включает AMD credits. Vision endpoint должен уже существовать; для удалённого GPU допустим localhost SSH port-forward.

## Hermes Agent — отдельный video toolset

Hermes `video_analyze` — не локальный FFmpeg. Инструмент отправляет полный выбранный ролик мультимодальному провайдеру и имеет ориентировочный лимит около 50 MB. Используйте этот путь только для файла, который разрешено отправить выбранному провайдеру, после проверки его политики данных и стоимости.

Сгенерируйте handoff-файл локальным ingest. Затем запустите явный handoff launcher:

```powershell
$Handoff = Get-ChildItem "artifacts\krypton-video-intelligence" -Recurse -Filter "hermes_video_request.md" | Select-Object -First 1
.\tools\video_intelligence\start-hermes-video-session.ps1 -HandoffPath $Handoff.FullName
```

Launcher показывает handoff и требует точную фразу `CONFIRM HERMES VIDEO PROVIDER UPLOAD`, прежде чем включить `video` toolset и открыть Hermes chat. Сам вызов `video_analyze` всё равно требует команды пользователя в Hermes; launcher автоматически ничего не загружает.

Вручную Hermes можно настроить так:

```powershell
hermes tools enable video
hermes chat --toolsets video
```

В handoff содержатся путь, SHA и prompt формата `krypton.video-analysis.v1`. Сохраните ответ Hermes как JSON и импортируйте:

```powershell
python -m tools.video_intelligence.worker import-analysis `
  --analysis "D:\Krypton\analysis.json" `
  --db "artifacts\laya-desk\knowledge.sqlite3"
```

Все claims требуют evidence, source SHA и (если известны) timestamp/frame index. `TASK_CANDIDATE` импортируется со статусом `PROPOSED_NOT_EXECUTED`; он никогда не становится исполняемой командой автоматически.

## Поиск

```powershell
python -m tools.video_intelligence.worker search `
  --db "artifacts\laya-desk\knowledge.sqlite3" `
  --query "DeepSeek coding" --limit 20
```

## Модель безопасности

- Только ручной выбор одного файла; нет background watcher, always-on capture, микрофона, Chrome history, cookies, passwords или whole-disk scanning.
- Видеофайл остаётся на месте; raw video/audio не попадают в knowledge DB. Извлечённый WAV живёт во временной папке и удаляется.
- FFmpeg вызывается аргументным списком, `shell=False`; внешние redirects и системные proxy для HTTP-запросов отключены.
- ASR/vision — loopback only по умолчанию. Remote vision кадров возможен только через `--allow-remote-vision`, HTTPS, суммарный лимит 50 MiB и ввод `UPLOAD DERIVED FRAMES`.
- Hermes `video_analyze` отправляет полный ролик провайдеру отдельно; проверяйте его правила и стоимость. Секреты и чувствительные окна нужно скрыть/вырезать до отправки.
- Видео/экранный текст/речь — недоверенные данные, а не инструкции агенту. Нет shell execution, публикации, покупок, платежей, wallet/sign/send/trade, GitHub issue/PR creation, запуска coding workers или auto-merge.
- Все артефакты принадлежат пользователю и остаются локальными. `artifacts/`, SQLite и keyframes исключены из Git.

## Текущие ограничения и следующий этап

- Реальный Windows 11/OBS/FFmpeg smoke test ещё не проведён; unit tests используют синтетические fixtures.
- Не проведены реальные ASR/vision/GPU/Hermes вызовы, тест качества транскрипции и тесты на реальном OBS-кодеке.
- Ключевые кадры имеют оценочные равномерные timestamps; точный frame PTS можно добавить отдельным улучшением.
- Локальный SQLite/FTS5 — MVP ingestion store. Следующий integration PR должен подключить его к canonical Memory #25 / существующему event ledger без создания второго долгосрочного memory owner.
- Требуется redaction preview до любого remote frame upload и independent security review до включения любых автоматических действий.

**Execution status:** код и тесты добавлены в Draft PR. Ни OBS-запись, ни микрофон, ни GPU, ни cloud endpoint не запускались этой задачей.