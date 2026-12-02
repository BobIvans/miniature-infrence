# Однокарточная квалификация MI300X — live benchmark

## Назначение

Команда \`infctl mi300x-benchmark\` добавляет реальный замер поверх существующего \`OpenAICompatibleBackend\` и точных accounting counters. Существующий \`infctl replay\` остаётся CPU/mock и не считается доказательством производительности GPU.

Команда по умолчанию выполняет **только preflight**. Для живого замера нужны отдельный флаг \`--execute\`, \`--approval-ref\`, уже запущенный serving endpoint и AMD SMI, подтверждающий ровно одну физическую MI300X/gfx942.

## Недорогой сценарий

- Одна физическая MI300X / gfx942.
- Serving runtime и модель уже установлены оператором.
- OpenAI-compatible endpoint слушает только loopback: \`127.0.0.1\`.
- Model revision, tokenizer SHA-256, engine commit, container digest и ROCm version закреплены.
- Concurrency sweep: 1, 2, 4, 8; три замера на уровень; затем 30-минутный soak на лучшем уровне.
- Метрики берутся из engine usage chunks. Входные, cached input и generated output считаются раздельно.
- Используется фиксированный синтетический coding prompt. Исходники обоих репозиториев и пользовательские данные не отправляются.

## Сначала preflight (без обращения к GPU или endpoint)

На MI300X-машине или в окружении, где позже будет работать локальный endpoint, задать адрес и выполнить:

\`\`\`powershell
$env:MI300X_API_BASE_URL = "http://127.0.0.1:8000"

infctl mi300x-benchmark \`
  --model "model-id-reported-by-the-server" \`
  --profile-id "operator-profile-v1" \`
  --model-revision "<full-model-revision>" \`
  --tokenizer-sha256 "<64-hex-tokenizer-hash>" \`
  --engine "vllm" \`
  --engine-commit "<full-engine-commit>" \`
  --container-digest "sha256:<64-hex-image-digest>" \`
  --rocm-version "<exact-rocm-version>" \`
  --gpu-hourly-rate-usd 2.39 \`
  --gpu-price-evidence-ref "provider quote captured 2026-12-02" \`
  --max-cost-usd 2.00 \`
  --out .\mi300x-preflight.json
\`\`\`

Ожидаемый статус — \`PREFLIGHT_ONLY\`. Этот вызов не проверяет GPU, не обращается к endpoint, не скачивает модель и не создаёт облачную машину.

## Живой замер — только после явного одобрения владельца

Serving engine должен быть заранее запущен на локальной MI300X. Ключ gateway передавать только через переменную среды, не через CLI-аргумент:

\`\`\`powershell
$env:MI300X_API_BASE_URL = "http://127.0.0.1:8000"
$env:MI300X_API_KEY = "<local-gateway-key>"

infctl mi300x-benchmark \`
  --execute \`
  --approval-ref "<explicit-owner-approval-reference>" \`
  --model "model-id-reported-by-the-server" \`
  --profile-id "operator-profile-v1" \`
  --model-revision "<full-model-revision>" \`
  --tokenizer-sha256 "<64-hex-tokenizer-hash>" \`
  --engine "vllm" \`
  --engine-commit "<full-engine-commit>" \`
  --container-digest "sha256:<64-hex-image-digest>" \`
  --rocm-version "<exact-rocm-version>" \`
  --gpu-hourly-rate-usd 2.39 \`
  --gpu-price-evidence-ref "provider quote captured 2026-12-02" \`
  --max-cost-usd 2.00 \`
  --out .\mi300x-live-receipt.json
\`\`\`

The runner rejects non-loopback endpoints, missing approval, missing exact model/runtime pins, an incorrect GPU count/model/architecture, absent exact usage counters, or a workload exceeding the time/price envelope.

**The software time/cost envelope is not a cloud-provider kill switch.** The owner must set a hard maximum instance runtime/TTL in the GPU provider console or API and verify storage, egress, regional pricing, taxes, and billing minimums separately. No cloud instance is started by this CLI.

## What 30M means

\[
30{,}000{,}000 \div 3{,}600 = 8{,}333.33
\]

The target requires **8,333.33 committed generated output tokens per second**. This is a research target, not a forecast. The receipt excludes cached input and prefill from output. Code-specific output counters remain \`UNAVAILABLE\` unless the serving engine provides a trustworthy classification. Throughput alone does not establish coding quality or accepted code per hour; the separate evaluator must grade real repository tasks.

## Compatibility blocker

The existing \`seekr_fp8_rocm_v1\` profile records a 33,280-token maximum context, while the Hermes worker in PR #17/#18 requires a verified 64K context. This benchmark does not make those profiles compatible. A separate model/context profile must be qualified before Hermes coding automation can use it.

## Hardware identity and price evidence

The benchmark uses the AMD SMI Python API to record the GPU count, product, gfx architecture, VRAM and device UUID. It does not change clocks, power limits or device settings. Price inputs must cite a dated provider quote. A sample $2.39/GPU-hour figure is only an indicative quote snapshot; actual price and availability depend on region, stock, storage, egress, taxes and provider minimums.

## Safety and output

- No wallets, signing, transactions, borrowing, trading, sender or deploy API.
- No repository source or personal data in benchmark prompts.
- No model downloads, GPU provisioning, cloud API calls, commit, push or PR actions.
- Output is a JSON benchmark receipt; raw generation text is not retained.
- A numeric throughput target result still needs quality, recovery, latency and independent code evaluation before any profile promotion.
