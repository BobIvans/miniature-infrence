# Krypton + Laya — единая карта интеграции

Дата фиксации: 2026-12-03  
Репозиторий-владелец control plane: BobIvans/miniature-infrence  
Подтверждённая база Miniature main: e8154a68b78229403dda95ef01f59974fa67220e  
Подтверждённая база Studious main: 0a0c8ad9b58d866eab3e8dbac5e7b9d6c241fb54

## 1. Решение: один продукт и один control plane, но не один неразличимый runtime

Krypton — единый продукт и операторский интерфейс; Laya — мультимодальный intake/voice/workbench. Под ними используется один канонический Miniature control plane: API facade, Task DAG, scheduler/leases, workspaces/worktrees, EventStore, cost/budget ledger, memory, evaluator, artifact provenance и run receipts.

Функции подключаются как ограниченные capabilities/adapters. Это не означает один общий секрет, один unrestricted agent, одну очередь для всех сторонних API или право выполнять любые команды.

**Ожидаемый сквозной путь:**

1. Пользователь явно выбирает запрос, репозиторий, файл, вкладку, микрофон или окно.
2. Laya сохраняет оригинал, язык, источник, timestamp/timecode и hash; показывает RU/EN (и LV, где поддержано) отдельно от оригинала.
3. Typed router формирует FACT / DECISION / CONSTRAINT / TASK / QUESTION / RISK / CLAIM с provenance и уровнем уверенности.
4. Context builder использует существующие Memory, GitHub, Knowledge Studio и разрешённый SHA-bound Studious read-only контекст.
5. Canonical Task DAG строит WorkAssignment с одним владельцем, exact base SHA, разрешёнными путями, тестами, budget ceiling, deadline, permission profile и cancel/rollback.
6. Worker исполняется только в изолированном worktree/sandbox; внешние provider/GPU вызовы требуют отдельного budget grant.
7. Независимый evaluator проверяет diff, tests, security, source lineage и cost receipt.
8. Krypton создаёт Draft PR и отчёт с точным SHA. Только человек выполняет approve/merge, публикацию или финансовое подтверждение.

PR/issue — записи и доказательства работы, но не worker runtime и не очередь исполнения.

## 2. Канонические владельцы — повторно использовать, не дублировать

| Capability | Канонический владелец | Интеграционное правило |
|---|---|---|
| Product/API facade, Task DAG, scheduler, leases, ledger | Miniature issue #36 / Task 001 | Единственный control plane |
| Resumable work packages, exact-SHA PR campaigns | Miniature issue #62 | Checkpoint + immutable receipts; не использовать PR comments как исполнителя |
| Worker runtime / Hermes | Miniature PR #17, #18 | Lease + isolated worktree + capability grant; worker не self-approves |
| Quality/security/benchmark arena | Miniature issue #28 | Независимая оценка, holdout и качество на стоимость |
| Spend/payment intents | Miniature issue #31 | Единый типизированный gateway; отдельные provider credentials и approval |
| Canonical memory / source library | Miniature issue #25 и PR #82 | EventStore/artifacts и bounded retrieval; не создавать вторую memory DB |
| Media capture / FFmpeg / video jobs | Miniature issues #23, #35 | Один source pipeline, resumable segments и artifact hashes |
| PC visual control | Miniature issue #24 | Selected window/session, allowlist, visible pause/stop |
| Laya browser workbench / local ASR | Miniature PR #32 | Базовый voice/media intake и editable TaskSpec |
| Windows capture / local Whisper bridge | Miniature PR #72 | Явная one-shot запись; не always-on |
| Knowledge Studio | Miniature PR #82 | Выбранные файлы/export-и, lexical retrieval, bounded context |
| Task Language / voice intent | Miniature PR #73 | Typed task contract и permission preview |
| Selected-tab audio / song history / sign-off | Miniature PR #74; implementation issue #78 | Mic commands и tab-audio analysis — раздельные каналы |
| RU/EN/LV typed intelligence router | Miniature issue #83 | Использовать #32/#73/#74/#82 и существующий Task DAG |
| PC recording → Playbook → evidence video | Miniature issue #84 | Наблюдение не становится разрешением на повтор действий |
| Voice-controlled compute operations | Miniature issue #79 | Только поверх существующего compute scheduler |
| MI300X qualification | Miniature PR #19 | Один GPU qualification path, approval gated; не считать GPU запущенной |
| CUDA/ROCm, compute/capital governance | Miniature PR #64 and issue #61 | Профили и измерения; не выдавать дизайн за аренду/доступ к GPU |
| Repo → agent swarm | Miniature PR #57 | Coordinator для подключённого пользователем repo |
| Federated Market-of-Markets UI/projection | Miniature PR #75; issue #76 | Только discovery/comparison/evidence; не quote/execute engine |
| Android companion | Miniature PR #75; issue #77 | Телефон — consent-first input/display node, не inference/security host |
| Local Connect / Laya bridge | Miniature PR #34 | Reuse canonical API, auth and Task DAG |
| Product claims, campaign and funding material | Miniature issues #27, #54; PR #21/#38 | Только проверенные capability/evidence claims; реклама и траты draft-only |

## 3. Два репозитория — два владельца и два PR-потока

**Miniature Inference** владеет Krypton/Laya product surface, global task orchestration, customer-facing directory projection, provider/cost adapters, memory/workbench, agents, compute control plane and approval UI.

**Studious Pancake** остаётся владельцем Web3 market-data/RepoIntel producer: source catalog, discovery, observations, watermarks, shadow graph и chain-specific research. Miniature потребляет только явно разрешённый read-only контракт. Не копировать в Miniature graph/index/parser/quote logic Studious.

Подтверждённые межрепозиторные точки на дату фиксации:

- Studious main SHA: 0a0c8ad9b58d866eab3e8dbac5e7b9d6c241fb54.
- Studious PR #728 — Draft, контракт read-only Market Fabric export; head f4178554a90e46778ca861052cf1b73be652154b. Его описание прямо указывает, что runtime export API и Miniature consumer integration ещё не реализованы.
- Studious issue #729 — будущий bounded read-only Web3 evidence adapter с exact producer SHA, schema, payload hash, watermark/completeness и UNKNOWN preservation.
- Miniature PR #75 и issue #76 — consumer/UI work package.

Правило интеграции: producer changes идут отдельным PR в Studious; consumer changes — отдельным PR в Miniature. Ни один сводный PR не может атомарно менять два репозитория. До принятого producer contract/receipt и проверок exact SHA Miniature использует fixtures либо показывает REPOINTEL_UNAVAILABLE; никаких вымышленных live graph/MCP данных.

## 4. Статус фактической реализации на подтверждённых HEAD

Статусы ниже намеренно разделяют наличие кода, дизайн и успешную валидацию.

| PR / work item | Подтверждённый HEAD / состояние | Что честно можно утверждать |
|---|---|---|
| Miniature #19 | 33733ad11c68db981822acf5263a06d45a3407c2, Draft | Код для gated single-MI300X qualification; фактический запуск GPU/throughput не подтверждён |
| Miniature #17 | d7b9b5b512468107be1b1317a5f00e54266e7e67, Draft | Gated Hermes runner; не доказательство работающего production swarm |
| Miniature #18 | 1ff07bf916b0db1364ab3096eb4cf9dc00af511c, Draft | Worker lease/worktree integration; требует тестов и review |
| Miniature #32 | 050ce425a884ef84d578750b9033b6fca9eef9c9, Draft | Реальный код Laya workbench; exact-head Actions workflow runs не вернулись в текущей проверке |
| Miniature #72 | b6c7f0e458526f67775def1bb645649a14020f12, Draft | Реальный Windows capture/STT код; tests/hardware capture не считаются пройденными |
| Miniature #82 | c0cb0a64d917b7dde4d3b83b65e6ff340212e194, Draft | Реальный Knowledge Studio код (8 файлов); описание PR говорит, что тесты в этой сессии ещё не запускались |
| Miniature #73/#74 | 0283621af154068584e3c2c2ba482ab7c563ddf8 / a895a7a07fd6dc27a86760c54918787300086650, Draft | Архитектурные/продуктовые контракты; не утверждать runtime completion |
| Miniature #75 | 47292a3b64f24476d69bad325b9b866e1f43451d, Draft | Market-of-Markets + Android companion design; не реализованные marketplace или Android APK |
| Miniature #57 | 4732e8b71700cf96a9152d729012a6bc15f61659, Draft | Repo-to-swarm SaaS contract; не подключённый GitHub App или исполненный agent job |
| Miniature #71/#80 | 09ebf4498a4dc0973e974c83e2aa395c9aef06bd / 3dff812f02cc178681e0343c06e3409540c10d50, Draft | Integration/compute architecture docs; не provisioned GPU, satellite/edge deployment или продажи |
| Miniature #83/#84 | Open issues | Задачи для router и recording-to-playbook pipeline; PR/реализация ещё не подтверждены |
| Studious #728 | f4178554a90e46778ca861052cf1b73be652154b, Draft | Producer contract docs; не runtime export/consumer integration |

Для exact HEAD PR #19, #32, #72 и #82 текущая проверка не вернула workflow-run receipts. Это означает «CI evidence не подтверждён этой проверкой», а не «CI точно не запускался». Никакой PASS из отсутствующего результата не выводится.

## 5. Единый продуктовый модульный контур

### Laya: voice, browser, music, PC and video
- Push-to-talk microphone is a command-intake channel; it does not continuously record by default.
- Chrome selected-tab audio for song recognition is a distinct, explicit user-gesture channel. Preserve the playing session; save local metadata/fingerprint and source URL rather than an unrestricted copy of music.
- Windows system-loopback captures the full default output mix, not only one browser tab. Show the capture source; require visible start/pause/stop, retention and deletion.
- User-selected video/file import → local ASR → editable transcript → separate translation → action timeline → proposed Playbook → sandbox replay → human-reviewed video export.
- A recording proves what may have happened in a past session; it does not authorise the agent to repeat actions. All inferred actions remain PROPOSED until checked.
- Public videos, generated voice/B-roll, music, samples and datasets require rights/consent checks and clear labels.

### Coding agents and local/cloud compute
- One canonical Task DAG dispatches bounded roles: planner, implementer/researcher, test engineer and independent evaluator.
- Start with local deterministic routing and selected fixtures; use cloud model/compute only with per-task destination, data-policy, price ceiling, deadline and approval visible.
- Benchmark accepted task quality, security, latency, throughput, memory, GPU utilization and total cost. Token rate alone does not demonstrate useful output.
- MI300X target is a qualification experiment, not an already rented/connected service. Complimentary research credit is not an entitlement to resell inference.
- No universal free quota pooling, user RAM pooling, hidden residential-IP relay, quota evasion or customer inference on a provider's non-commercial/free research allowance.

### Market Fabric, Web3 and payments
- Federated directory may compare AI models/providers, compute, data/storage, developer tools, media and Web3 data using source, freshness, rights, geography, terms and evidence quality.
- Discovery is not a quote; an observation is not a guaranteed price; a shadow graph edge is not an executable route.
- Studious inputs stay read-only. No wallet access, custody, borrowing, flashloan, DEX trading, signing, transaction sending or deployment is enabled by this PR.
- SIM/5G is connectivity, not a generic bank rail, wallet or signing key. Any future EUR payment and crypto-asset service requires the appropriate authorised payment/CASP partners and a separately approved product/legal design.
- Private-share financing, pledging/borrowing against equity, token issuance and investment claims remain paper research until independently reviewed and legally approved.

## 6. Privacy, security, permissions and operating defaults

Preserve project-wide safety defaults:

- production-ready-default-off
- live_enabled=false
- sign_enabled=false
- send_enabled=false
- execution_authority=NONE

Required controls:
- User-selected sources only; no hidden microphone, browser, whole-screen, history or disk capture.
- Separate tenant/workspace, provider credentials and task permission scopes. Never put API keys, cookies, PATs, wallet keys, seed phrases or signing secrets in prompts, source files, recordings or receipts.
- Treat transcripts, imported documents, web pages, ads and repository text as untrusted input; prompt injection cannot expand permissions.
- Task-scoped worktrees, allowed paths, command/tool allowlists, resource budgets, TTL, cancellation and immutable audit receipts.
- Voice can prepare a typed command but is not sufficient authentication/approval for money, signatures, external publication, destructive operations, legal acts or PR merge.
- No automatic merge, publishing, ad activation/spend, paid API fallback, cloud provisioning, user-account changes or production deployment.
- Android 6 is an unsupported/legacy, low-trust companion display/input target only; do not make it the Hermes host, wallet authority or secret store. A secure remote bridge must be authenticated, scoped and revocable.

## 7. Dependency order and delivery gates

**Gate A — Source integrity:** confirm main/branch ancestry and exact SHAs; ensure no stale base; record immutable test/CI receipts.

**Gate B — Laya capture and knowledge:** validate #32 → #72 and #82 on clean Windows/Python 3.13; test permission UX, local ASR, file import, redaction, provenance, idempotency, transcript timing and bounded retrieval. Then implement #83 and #84 using the canonical EventStore/Task DAG.

**Gate C — Orchestration and worker:** validate #17 → #18 and issue #36/#62; fake-only tests must demonstrate lease lifecycle, isolation, duplicate prevention, retries, cancellation, evaluator receipts and cost limits. Worker cannot approve/merge its own PR.

**Gate D — One-GPU qualification:** run #19 only after explicit node/provider, SKU, rate, time, data and USD ceilings are approved. Report measured results; do not infer 30M/100M/1B tokens per hour from a target.

**Gate E — Web3 producer/consumer:** review Studious #728; implement #729 only if a measured contract gap exists; separately implement Miniature #76. Add tests for source SHA/schema mismatch, expiry, watermarks, corrections, duplicate IDs and UNKNOWN. Start fixture-only/read-only.

**Gate F — Commercial surface:** integrate #31 SpendIntent, #27 claims, #54 campaign drafts and approved providers. Do not publish, charge, accept customer funds or market unverified capacity before commercial/legal gates.

A gate advances only with evidence, not because an issue or PR exists. Keep all component PRs Draft until their own tests, review and parent ancestry are green. Do not stack a universal mega-merge on top of unvalidated branches.

## 8. Acceptance criteria for this integration map

1. One product/API surface and exactly one canonical scheduler, task ledger, memory owner, cost ledger and evaluator.
2. Every capability has one canonical owner, typed interface, permission profile, provenance and acceptance test.
3. Every WorkAssignment pins an exact repo/base SHA, paths, dependency, worker role, test plan, budget and human approver.
4. RU/EN/LV source text and translations are separate; claims and decisions cite source spans and confidence.
5. Media/music capture is explicit and revocable; song history stores only the metadata/fingerprint justified by the selected workflow.
6. Recording-derived Playbooks require operator review and safe sandbox replay.
7. Cross-repo Web3 context is read-only and exact-SHA-bound; Miniature never copies Studious's graph/index.
8. No API/provider/GPU/payment/Web3 side effect occurs in fixture-only or documentation tests.
9. Every work package ends in an immutable success/failure/cancel receipt with outputs, tests, hashes and measured cost.
10. No capability is called production-ready until implementation and clean-checkout tests prove it.

## 9. Non-goals of this PR

This is a documentation-only integration map on Miniature main. It does not merge any component branch, activate the worker runtime, connect RepoIntel MCP, provision MI300X, issue an APK, pool device RAM, run always-on capture, sell provider quotas, launch a marketplace, create a payment institution/CASP, open wallets, trade, borrow, sign, send transactions, publish ads/videos, issue equity/tokens or deploy to production.

The purpose is to make the existing workstreams compose into one coherent Krypton/Laya product without claiming that the planned integrations are already operational.
