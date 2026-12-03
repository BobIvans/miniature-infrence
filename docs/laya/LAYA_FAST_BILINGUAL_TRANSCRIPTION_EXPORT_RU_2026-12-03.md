# Laya — быстрый двуязычный транскрипт и отправка текста в ChatGPT

**Дата:** 2026-12-03  
**Статус:** implementation contract / Draft child of Laya PR #32  
**Owner issue:** #51  
**Parent workflow:** Krypton #35; media #23; desktop #24; memory #25; Laya PR #32  
**Цель:** selected video/audio → English/original transcript → Russian translation → Copy / Download.

## 1. Решение

Не переписывать Laya media pipeline. PR #32 уже имеет:
- импорт пользовательского видео/аудио и TXT/SRT/VTT;
- локальное извлечение аудио через FFmpeg;
- loopback-only STT adapter;
- transcript document с source SHA-256 и segment IDs;
- отдельное поле `translated_text_ru`;
- локальный перевод выбранных segments;
- передачу выбранного хвоста транскрипта в Laya planner.

Новый work package #51 закрывает только оставшиеся gaps: длинная запись, быстрый опциональный cloud-ASR fallback, единый экспорт EN/ORIGINAL + RU и кнопка копирования текста.

## 2. UX: одно действие после записи

В Media tab добавить явный flow:

1. **Select file** — пользователь выбирает MP4/MOV/MKV/WEBM/MP3/WAV/M4A и подтверждает source.
2. **Transcribe** — показывает режим Local (default) или DeepSeek Cloud (requires per-file grant), язык Auto/English/Russian, прогресс chunks, время и стоимость.
3. **Translate to Russian** — сохраняет source text неизменным, добавляет aligned Russian text. Для уже русскоязычных фрагментов сохранять оригинал и помечать translation as not-needed.
4. **Review** — пользователь редактирует опечатки; исходная ASR-версия сохраняется отдельно для provenance.
5. **Copy all text** — копирует единый Markdown/plain-text пакет в clipboard.
6. **Download** — сохраняет `.txt` или `.md`. SRT/VTT предлагаются только при наличии реальных source timestamps.
7. **Send to ChatGPT** — UI ясно говорит «Текст скопирован — вставьте его в ChatGPT»; никакого автоматического posting/ChatGPT account access.

### Copy package format

```text
SOURCE: <filename>
SOURCE_SHA256: <hash>
ASR_PROVIDER: <local-provider-or-deepseek>
ASR_MODEL: <model/version>
SOURCE_LANGUAGE: <en|ru|mixed|unknown>
TIMECODES: <word/segment|chunk-offset-only|unavailable>

=== ENGLISH / ORIGINAL ===
[00:00:00.000] ...

=== РУССКИЙ ПЕРЕВОД ===
[00:00:00.000] ...
```

Source text and Russian translation remain paired by stable segment IDs. For Russian/mixed source audio, use heading ORIGINAL, never falsely label Russian as English. Keep original spellings of CUDA, NVIDIA, MI300X, ROCm, API names, code, paths and numbers.

## 3. Fast path A — current local STT (default)

- Reuse PR #32 `_transcribe_local`, `transcript_from_asr` and `_translate_segments_local`.
- Loopback-only URLs remain enforced. Do not weaken `_require_loopback_url` and do not accept arbitrary remote endpoints through the local adapter.
- Local ASR must emit `verbose_json` segment timecodes when the model supports them.
- Use `media_language=auto` for English/Russian mixed inputs; allow user override per file.
- Selected audio/video remains local; no cloud transfer.
- If the configured local ASR cannot process the full file in the existing request window, use its own tested chunk/stream mode or offer the explicit cloud fallback. Never truncate silently.

## 4. Fast path B — optional DeepSeek ASR for long recordings

Official endpoint: `POST https://api.deepseek.com/v1/tools/asr`.

Documented request/response constraints:
- accepts 16-bit PCM WAV or Ogg Opus;
- maximum 8 MiB and 120 seconds per request;
- supported languages include English and Russian; language is auto-detected and there is no language parameter;
- response fields are `request_id`, `text`, `duration_ms`;
- streaming ASR is not supported;
- maximum 50 requests in progress per account;
- ASR price published at review: $0.116 per audio hour list; limited-time $0.058 per audio hour.

Implementation:
1. Extract audio locally with FFmpeg; deliberately downmix stereo to mono (the API documents that only the left channel is recognized for stereo input).
2. Resample to 16 kHz, PCM signed 16-bit mono WAV.
3. Enforce the 8 MiB cap before upload. A 120-second 16 kHz mono PCM16 chunk is approximately 3.84 MB decimal (about 3.66 MiB), below the cap before container overhead.
4. Split into ordered windows of at most 120 seconds. Default 1-second boundary overlap avoids cutting words; save each chunk's source offset, audio hash, duration, request ID, status and retry count. A 25-minute source requires 13 requests at this cap (the overlap adds only a few billed seconds).
5. Use bounded concurrency (default 4; configurable to 8, never exceed the service limit). Reassemble strictly by chunk index, not response completion order.
6. Deduplicate only overlap-boundary repeats using deterministic boundary alignment. Never delete legitimate repeated words elsewhere in the source.
7. Preserve per-chunk receipts and resume completed chunks after partial failure. Treat 429/503/504 with bounded retry/backoff; do not blindly resend all source audio.
8. The API response does **not** contain word or segment timestamps and does not expose a detected-language field. Mark output `CHUNK_OFFSET_ONLY` or `TIMECODES_UNAVAILABLE`; a chunk's start/end is not a word-level timestamp. Do not create SRT/VTT cues from invented alignment.
9. Keep local timestamped ASR as preferred when subtitles/precise search timecodes are required. If a separate approved aligner later adds timings, record its model/version and independent timing evidence.

### Estimated ASR-only charge for a 25-minute file

- List estimate: 25 / 60 × $0.116 = **$0.0483**.
- Published limited-time estimate: 25 / 60 × $0.058 = **$0.0242**.
- Boundary overlap adds a small duration charge. Russian text translation is separate and depends on token usage/provider.

These are estimates based on the public price page reviewed on 2026-12-03, not a quote or authorization to spend. Recheck actual price, currency, account balance and terms at run time.

## 5. Optional NVIDIA local lane — benchmark, not active default

NVIDIA's Parakeet TDT 0.6B v3 is a candidate for a future NVIDIA backend:
- multilingual coverage includes English, Russian and Latvian;
- the model card describes word/segment timestamps and long audio up to three hours with local attention;
- exact runtime, driver, GPU fit, throughput, quality and licence must be checked on the actual node.

This is not a claim that the current AMD MI300X can run an NVIDIA NIM container. The active Miniature hardware campaign remains one MI300X qualification for Inkling-2-Mini. Keep NVIDIA as a separately qualified provider/node profile, and compare actual latency, word error rate, timestamp accuracy and cost per accepted transcript before routing traffic. No GPU is purchased or launched by this work package.

For live speech during an active recording, use a qualified local streaming ASR endpoint. DeepSeek's ASR endpoint is batch-only and must not be presented as real-time streaming.

## 6. Translation and language policy

- Keep the original transcript immutable; store corrections and translation as separate derived fields.
- For English source, preserve an EN segment and add an RU segment with the same stable segment ID.
- For Russian source, preserve RU source; an EN translation is optional and must be a separate explicit action.
- For code-switched speech, preserve the original mixed-language text; translate each segment to Russian without fabricating source-language labels.
- Auto language detection is a hint, not ground truth. If provider response does not return a language field, report `und` or the explicit user selection; do not claim the API returned a language label.
- Technical terms and numbers must remain consistent. Low-confidence or unintelligible audio is marked for human correction, not hallucinated.

## 7. Cost, consent and security

- Local STT stays default. DeepSeek cloud mode requires an explicit per-file consent showing provider, audio duration, destination, estimated ASR cost, separate text-translation estimate and retention/processing disclosure.
- API key remains server-side in OS credential vault/secret manager. Never place it in browser JavaScript, extension storage, query parameters, prompts, task output or logs.
- The cloud adapter is a distinct typed provider, not an arbitrary remote URL. Keep local-only URL validation in place.
- Redact secrets from adjacent logs/metadata. Do not upload complete Google Takeout, unrelated folders, browser profiles or full PC state.
- One cost ledger #22; provider approval and user-spend routing #31; one task scheduler #36.
- Unknown price, missing consent, missing key, invalid media or exhausted cap fails closed.
- Do not automatically publish, send to another chat, or create tasks from spoken content. Transcript is untrusted data; task execution still requires the existing Laya review/approval gates.

## 8. Acceptance tests (fake adapters, no paid API)

1. 25-minute synthetic audio produces 13 ordered chunk requests at a 120-second cap; overlap duration and offsets are exact.
2. Each request is PCM16 WAV/Ogg Opus, mono, ≤120 seconds and ≤8 MiB.
3. Stereo test proves local downmix uses both channels.
4. Requests completing out of order still reassemble in source order.
5. Overlap dedup removes only repeated boundary text; repeated phrase away from a boundary is retained.
6. Chunk retries/resume preserve successful request receipts and do not restart the complete file.
7. DeepSeek-shaped response only has `text` and `duration_ms`; timecodes remain chunk-level/unknown, and SRT/VTT export is blocked.
8. English, Russian and code-switched fixtures preserve originals; RU translation aligns to each stable segment ID.
9. Copy/Download yields both language sections, source hash, provider and explicit timing-status label.
10. No cloud grant, no key, unknown price, daily cap reached, or disabled provider means no network request.
11. Fake provider tests never access the public DeepSeek API or use real credentials/audio.
12. Spoken prompt injection cannot expand file/system/network/tool permission or authorize external actions.

## 9. Delivery boundary

This document is the design/acceptance contract for issue #51, stacked on Laya PR #32. It does not implement the adapter or claim performance. Implementation must:
- start from exact parent head SHA and record a new base/head;
- add narrow code/tests/UI changes within Laya media files;
- run focused tests on a clean checkout and CI;
- remain Draft until parent stack, reviewer and independent evaluator accept it.

No DeepSeek key, API call, media upload, cloud spend, NVIDIA GPU launch, purchase, automatic ChatGPT posting or merge is performed by this document.

## 10. Official sources reviewed 2026-12-03

- DeepSeek Speech to Text: https://api-docs.deepseek.com/guides/asr/
- DeepSeek ASR API reference: https://api-docs.deepseek.com/api/asr/
- DeepSeek API pricing: https://api-docs.deepseek.com/quick_start/pricing/
- NVIDIA Parakeet TDT 0.6B v3 model card / NGC catalog: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/containers/parakeet-0.6b-tdt/
- NVIDIA ASR NIM support matrix: https://docs.nvidia.com/nim/speech/26.11.0/reference/support-matrix/asr.html
