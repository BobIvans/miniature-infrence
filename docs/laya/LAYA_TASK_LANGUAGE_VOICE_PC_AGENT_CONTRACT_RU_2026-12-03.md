# Laya Task Language — Voice, PC, Memory and Governed AI Agents

**Статус:** PROPOSED / документационный контракт / Draft PR.  
**Дата:** 2026-12-03.  
**Владелец:** Miniature Inference — Laya UX и единственный Task DAG/control plane.  
**Потребители:** Notion Memory Adapter, Studious Pancake read-only RepoIntel, существующие Miniature EventStore/AgentScheduler/worker/evaluator.

## 1. Цель продукта

Laya — голосовой и настольный интерфейс оператора Krypton. Пользователь говорит по-русски, английски или латышски, выбирает файл, окно или репозиторий и поручает AI-агентам исследование, программирование, тестирование, подготовку PR или отчёта.

Пример команды:

> «Лая, проверь два репозитория, найди блокеры по открытым PR, подготовь следующий Draft PR, обнови Notion и запиши короткий видеоотчёт. Ничего не сливай, не публикуй и не подписывай».

Laya превращает запрос в структурированный **Laya Task Contract (LTC)**. Голос и текст — только способы ввода. Каноническая задача — типизированный документ с целью, контекстом, ограничениями, бюджетом, агентами, выходными артефактами и approval gates.

Laya не является универсальным shell-исполнителем, а транскрипт не является разрешением на побочное действие.

## 2. Канонические владельцы — без дублирования систем

| Система | Единственный владелец | Ответственность |
|---|---|---|
| Laya Desk | Miniature #32 | UI, голос, task preview, результаты |
| Windows capture / local STT | Miniature #72 | Видимый захват выбранного источника и локальная транскрипция |
| Выбранный импорт | Miniature #70 | Явно выбранные файлы и ограниченный импорт Chrome History |
| Universal Memory | Существующий Miniature Memory #25 | Каноническая память, provenance и approved decisions |
| Notion | Notion Adapter в Miniature | Читаемая база знаний, решения, задачи и ссылки |
| Repository graph / RepoIntel | Studious #700/#702/#703/#723 | Read-only graph, retrieval и SHA-bound capsules |
| Task DAG / scheduler / ledger | Miniature Task 001 / EventStore / AgentScheduler | Единственный control plane, leases, budgets, worktrees, cancellation |
| Independent evaluation | Miniature evaluator | Проверка actual diff, tests, acceptance и evidence |
| Video report | Miniature Laya media/report adapter | Рендеринг отчёта из выбранных материалов и проверенных событий |
| Signing/payment authority | Отдельный human-controlled provider | Подпись и финансовое подтверждение вне AI worker |

Notion не становится второй execution database. GitHub остаётся источником актуального состояния PR, веток, commits и checks. Studious не становится вторым scheduler. Laya не создаёт параллельный task ledger.

## 3. Laya Task Language (LTL) v1

LTL — небольшой декларативный язык задач. Это не Python, PowerShell и не произвольный код. Голосовая команда никогда не исполняется напрямую.

### 3.1 Типы действий

| Операция | Назначение | Политика по умолчанию |
|---|---|---|
| CAPTURE | Запустить видимую запись или выбрать готовое медиа | Только явное действие пользователя |
| TRANSCRIBE | Получить текст с таймкодами | Только выбранный источник |
| RECALL | Найти утверждённые записи памяти и точный SHA-контекст | Read-only |
| PLAN | Построить план и DAG | Можно подготовить автоматически |
| INSPECT | Читать файлы, PR, CI, issues и evidence | Read-only |
| PROPOSE | Подготовить Notion draft, patch или Draft PR | Ограниченный scope/worktree |
| TEST | Запустить разрешённые тесты | Изолированный worker |
| RENDER | Создать preview-видео и отчёт | Только утверждённые артефакты |
| PUBLISH | Опубликовать внешний материал | Отдельное подтверждение |
| SIGN | Подготовить пакет на электронную подпись | Подписание выполняет сам пользователь у провайдера |
| MERGE | Слить GitHub PR | Human approval; выключено по умолчанию |
| PAY | Инициировать платёж/транзакцию | Запрещено AI worker; отдельный signer и human approval |
| BORROW | Задействовать заём/flashloan | Только research/paper/shadow в текущем scope |
| STOP | Отменить задачу и отозвать временные разрешения | Доступно оператору всегда |

### 3.2 Канонический контракт

Пример ниже — предлагаемый формат LTL v1, а не утверждение о существующем parser/runtime.

~~~yaml
api_version: laya.task/v1
kind: TaskContract
id: generated-by-control-plane
locale: ru-RU
request:
  text: "Проверь два репозитория, обнови Notion, подготовь Draft PR и видеоотчёт"
  source:
    type: voice_or_text
    transcript_ref: artifact://source-transcript
    source_sha256: "<sha256>"
goal:
  outcome: "Проверяемая сводка, план зависимостей и Draft PR"
  acceptance:
    - "Каждый факт имеет URL, commit SHA или evidence receipt"
    - "Изменения ограничены разрешёнными путями"
    - "Видео показывает проверенные действия и не содержит секретов"
repositories:
  - name: BobIvans/miniature-infrence
    base_sha: "<exact-sha>"
    mode: propose
  - name: BobIvans/studious-pancake
    base_sha: "<exact-sha>"
    mode: read_only
memory:
  notion:
    mode: read_and_propose
    save_approved_decisions: true
  retrieval:
    strategy: hybrid_keyword_vector_graph
    max_context_tokens: 12000
agents:
  team:
    - coordinator
    - repo_researcher
    - implementer
    - test_engineer
    - independent_reviewer
    - video_producer
  max_parallel_workers: 3
  max_retries: 1
limits:
  max_runtime_minutes: 45
  max_cost_eur: 0
  allowed_paths:
    - "docs/laya/**"
    - "docs/krypton/**"
  denied_capabilities:
    - arbitrary_shell
    - host_admin
    - secret_access
    - wallet_signing
    - payment
    - trading
    - borrowing
    - deployment
    - auto_merge
    - legal_signature
outputs:
  - evidence_report
  - notion_proposal
  - draft_pull_request
  - video_preview
approval:
  plan_review: required
  branch_write: after_plan_preview
  external_publish: human_required
  merge: human_required
  payment: deny
  electronic_signature: human_only
  on_ambiguity: stop_and_ask
~~~

### 3.3 Compilation pipeline

1. Capture the user's exact utterance or selected text and source metadata.
2. Preserve original language; derive translations without overwriting the original.
3. Parse intent into an editable TaskContract; mark inferred fields as PROPOSED.
4. Resolve project/repository/branch identity and fetch exact current SHAs.
5. Retrieve a bounded context packet containing exact file ranges, Notion pages and RepoIntel references.
6. Show plan, agents, allowed files, outputs, budget, external effects and uncertainty.
7. Obtain the required approval for branch writes or other gated effects.
8. Dispatch through the existing Task DAG; never let a transcript grant new capabilities.
9. Evaluate the actual diff and artifacts independently; publish a Draft PR and evidence report.
10. Offer reusable learnings to canonical Memory; do not automatically persist every transcript as a durable fact.

Unknown values remain UNKNOWN, not zero. Every task has an expiry, cancellation path, idempotency key and immutable source/evidence references.

## 4. Voice and PC workflow

### Voice input

- Push-to-talk or a clearly visible recording control.
- Show a visible recording indicator, elapsed time, selected input and Stop/Cancel.
- Support RU/EN/LV transcription while preserving the original transcript and time-aligned segments.
- Show low-confidence words, uncertain language and speaker overlap for user correction.
- Never treat speech from a video, browser page or imported transcript as a new operator command without a fresh, direct user action.

### PC and media input

- User chooses a file, folder, browser source, window or screen region.
- Permission is scoped to the selected source and current task; default capture is off.
- Preview source and destination, redact secrets and credentials, then ask before upload or durable retention.
- Capture only required screen intervals for a task; do not collect raw RAM, passwords, cookies, tokens or private browser session state.
- Always show recording state and provide Pause, Stop, Discard, Export and Delete controls.
- Preserve source hash, timestamps, app/source identifier, consent scope and retention policy.

### Windows-first practical order

1. Reuse #32 Laya Desk and #72 local STT bridge.
2. Validate selected-file audio/video import and transcript provenance.
3. Add task preview and structured task contract.
4. Add selected-window/screen evidence capture with explicit user start/stop.
5. Add agent dispatch only after the task contract is admitted.
6. Add report rendering after evidence collection works.

Do not assume the desktop app can read private recordings or internal buffers from another application.

## 5. Notion and Universal Memory intelligence

### Canonical ownership

- The existing Miniature Memory owner remains canonical for approved episodic, semantic and procedural memory.
- Notion is the human-readable workspace and a versioned adapter for project briefs, decisions, tasks, runbooks and links.
- GitHub is authoritative for branches, PR states, commit SHAs, checks, reviews and repository files.
- Studious RepoIntel is authoritative for its read-only repository graph and exported SHA-bound context capsules.
- No silent duplication of Notion pages into a second editable memory authority.

### Retrieval and compression

Use a hybrid retrieval sequence:

1. Exact identifier lookup: repository, PR, commit SHA, issue, task ID, file path.
2. Keyword/BM25 retrieval for names, symbols, error messages and exact phrases.
3. Graph expansion to dependencies, callers, tests, owners and related PRs.
4. Semantic retrieval for paraphrased questions and multilingual concepts.
5. Token-aware context packing with exact source spans, citations and relevance order.
6. Conflict detection across time: preserve old and new facts with validity/observation times; do not use last-writer-wins for important decisions.

The canonical memory record should carry:

- memory_id, type, title, summary;
- source_uri, source_sha256, source_timestamp, captured_at;
- language_original, language_normalized, translation_ref;
- repo, branch, commit_sha, pr_number, task_id where applicable;
- confidence, verification_state, valid_from, observed_at;
- consent_scope, retention_class, redaction_state;
- supersedes and related_memory_ids.

Keep original text and media references separate from derived translations and compressed summaries. An LLM-generated summary is a pointer-bearing view, not a replacement for the source.

### Storage tiers

- Durable source/media: encrypted local disk or approved object storage, quota- and retention-controlled.
- Structured memory and task ledger: canonical database owned by Miniature.
- Search indexes: rebuildable local indexes; never the sole copy of a fact.
- RAM: active task context and hot retrieval cache.
- GPU HBM: model weights, activations, KV cache and in-flight inference buffers; ephemeral by default.
- Remote nodes: explicit artifact references and authorized storage interfaces; no claim of unlimited or zero-cost storage.

## 6. AI agent organization and task execution

Start with the smallest useful team and one coordinator:

| Agent role | Responsibility | Must not do |
|---|---|---|
| Coordinator | Decompose goal, assign bounded child tasks and track DAG | Grant new permissions |
| Repo researcher | Inspect PRs, docs, symbols, dependencies and provenance | Modify canonical code without a task |
| Notion librarian | Find and propose updates to knowledge pages | Treat Notion prose as execution authorization |
| Implementer | Make admitted changes in an isolated worktree | Expand paths/capabilities silently |
| Test engineer | Run allowlisted tests and collect logs | Mark own work independently accepted |
| Security reviewer | Review scopes, secrets, side effects and threat model | Approve its own implementation |
| Independent evaluator | Re-run acceptance checks and evaluate artifacts | Change candidate code |
| Video producer | Build a short evidence-based task summary | Invent events or claim unobserved work |

All agents inherit the parent task's limits. No child agent can increase budget, scope, parallelism or capability. Use a single serialized integration writer, leases/fencing tokens, bounded retries, cancellation and an out-of-band halt. Preserve the existing Task DAG, EventStore and AgentScheduler; do not add a competing orchestrator.

## 7. Video reports of work

The video feature is an evidence report, not a synthetic claim that the AI performed actions it did not perform.

### Inputs

- Selected screen recordings or user-imported clips.
- Task event timeline and verified GitHub/Notion links.
- Terminal/test output only from the isolated worker's approved artifact directory.
- Before/after diffs with secret redaction.
- Voice narration or captions generated from verified task events.

### Output

A 30–120 second preview by default, with:
1. objective and task ID;
2. source repositories and exact base/head SHAs;
3. work completed and work not completed;
4. tests actually run and exact outcomes;
5. blocked items, uncertainty and next steps;
6. PR and Notion links.

Every scene is linked to an evidence item. No fabricated terminal, fake passing tests, invented GPU telemetry, simulated signatures or false progress. The user reviews the preview before any external publication. Raw screen/audio retention is separately configured.

## 8. Electronic signature and identity

AI can prepare a document, fill a draft envelope from approved fields, validate that required sections exist, summarize obligations and open the selected e-sign provider.

AI must not:
- imitate handwriting or forge an electronic signature;
- store or replay a user's PIN, OTP, passkey recovery code or private key;
- click the final Sign/Accept button on behalf of the user;
- certify that a legal signature occurred without a provider receipt;
- sign a contract, loan, grant, payment or wallet transaction from a voice recording alone.

The signing ceremony remains in the provider-controlled UI. The person reviews the final document and signs directly. Krypton stores only the provider's permitted document reference, event receipt, timestamp and verification status; it never stores the signing secret.

A local four-digit PIN, if offered, is only a local UI unlock convenience and is not payment authorization or wallet key material. Prefer a passkey/device biometric for account access. Wallet signing requires a separate hardware/MPC policy and explicit transaction review.

## 9. Web3 payments, flashloans and financial safety

The initial Laya agent contract is research and paper/shadow only.

- AI may read public chain data, explain a proposed route, estimate fees with timestamped quotes, build simulations and generate a reviewable transaction intent.
- Every unknown/stale fee, balance, nonce, quote or protocol state remains typed UNKNOWN; never substitute zero.
- No AI worker receives seed phrases, private keys, wallet session secrets or signer credentials.
- No hidden payment, transfer, swap, bridge, borrowing, flashloan, leverage, deployment or collateral pledge.
- A future signing gateway must be an isolated service with transaction decoding, destination/chain/asset allowlists, expiry, nonce/replay protection, idempotency, slippage/fee limits, velocity caps, daily limits and an emergency revoke/stop path.
- The user must see the exact chain, asset, amount, recipient, fees, protocol, repayment amount and worst-case failure costs before signing.
- A flashloan is not risk-free: failed atomic execution can still incur transaction/gas costs; a successful simulation is not proof of live liquidity or profitability.
- Any future real-money capability requires a separate threat model, independent review, explicit activation decision and appropriate legal/provider review. It is not enabled by this PR.

## 10. One operator control room for PCs and accelerator nodes

Krypton should be one application/control plane above the operating systems and hardware drivers, not a replacement kernel and not an unrestricted machine-control agent.

- Windows desktop: Laya operator UI, microphone, selected screen/media, local CPU inference and desktop notifications.
- Linux compute worker: isolated jobs, containers/process limits, filesystem scopes and approved network access.
- AMD ROCm / NVIDIA CUDA: vendor-specific drivers and runtimes stay installed and version-pinned; Krypton selects qualified workers and records native telemetry.
- GPU admission: model compatibility, device identity, memory headroom, queue depth, task budget and workload priority.
- Observability: model/runtime versions, tokens/sec, TTFT/TPOT, latency, memory, GPU utilization, energy/cost where measured, task quality and accepted outputs.
- Storage: durable NVMe/object store for artifacts; RAM for indexes/hot state; HBM for inference working set. Cache eviction and retention are explicit.
- No arbitrary BIOS/BMC/firmware, clock, voltage, fan, power-limit or host-root mutation in the initial Compute OS scope.

The OS kernel, device drivers and GPU runtime remain responsible for hardware control. Krypton provides scheduling, policy, telemetry and user experience across those systems.

## 11. SaaS modules and productization

| Module | Product capability | Initial customer value |
|---|---|---|
| Laya Desk | Voice/PC-to-task workbench | Turn conversations and selected work context into actionable tasks |
| Universal Memory | Source-linked knowledge retrieval | Recall prior decisions without re-explaining context |
| Repo-to-Agent Swarm | Isolated coding/research/test agents | Draft PRs with independent evidence |
| PR Intelligence | Multi-repository PR/dependency dashboard | Understand blockers and safe execution order |
| Compute Router | Local/remote CPU/GPU admission | Route work to qualified available compute |
| Creator Reports | Video and transcript reports | Demonstrate completed work and produce customer updates |
| Usage Ledger | Token/GPU/API/storage accounting | Transparent cost per accepted task |
| Web3 Research | Read-only chain intelligence and paper simulations | Research without exposing signer authority |

Multi-tenant billing, team roles, customer data isolation, retention controls, provider terms and production SLAs are later gates. Do not market unverified throughput, unlimited memory, free compute, guaranteed returns or autonomous financial execution.

## 12. Implementation sequence

**P0 — verify existing building blocks**
- Re-fetch current PR head/base SHA and dependency chain for #32, #70, #72 and #71.
- Inspect actual changed files, focused CI and Windows-specific test evidence.
- Check Notion Memory schema and canonical Miniature Memory #25 implementation before adapter design.
- Revalidate Studious #700/#702/#703/#723 ancestry, capsule schema and CI before consuming it.

**P1 — working Laya vertical**
- One selected audio/video file or visible recording.
- Local transcription with timestamps and SHA provenance.
- Transcript preview/edit and structured TaskContract draft.
- Notion retrieval and exact-SHA RepoIntel retrieval in read-only mode.
- Exportable evidence report.

**P2 — governed agent execution**
- TaskContract parser/schema validation.
- Reuse canonical Task DAG, EventStore and AgentScheduler.
- Capability registry, scoped worktrees, leases, budget ceilings, cancellation and independent evaluator.
- Draft PR only; no auto-merge.

**P3 — visual work evidence**
- User-selected screen recording, redaction and event timeline.
- Short report-video renderer linked to actual evidence.
- Preview, review and export; external publishing remains approval-gated.

**P4 — signing and Web3 adapters**
- Prepare e-sign packets but keep final ceremony human-operated.
- Read-only fee/quote and paper/shadow transaction intent.
- Separate security review before considering any real-money signer integration.

**P5 — SaaS and Compute OS**
- Workspace/role isolation, task usage ledger and customer portal.
- Node enrollment, GPU admission, vendor telemetry and measured routing.
- Benchmark on actual hardware before making performance or cost claims.

## 13. Acceptance criteria

- The original user utterance/transcript is immutable and separately linked to any translation or summary.
- Ambiguous commands produce a plan or a clarification, never an irreversible side effect.
- Every task is bound to an exact repository SHA, allowed paths, budget, expiry and policy version.
- Read-only research cannot write; workers cannot read secrets; evaluator cannot modify candidate code.
- A transcript, webpage, PR body or Notion page cannot grant capabilities.
- Source/capture scope and retention are visible and user-controlled.
- Agent results include actual diffs, logs, test command, exit code, timestamps and artifact hashes.
- A failed or unrun test is never represented as passing.
- Video scenes map to verified events and artifacts; user approves external publication.
- Electronic signature requires direct action in the provider's own ceremony and a verifiable receipt.
- Payment, wallet signing, live trading, borrowing and flashloan execution remain denied in this workstream.
- STOP cancels pending tasks and revokes temporary worker capabilities.
- No second task ledger, scheduler, memory database or repository graph is introduced.

## 14. Existing work and dependencies

- Miniature [#32 — Laya Desk](https://github.com/BobIvans/miniature-infrence/pull/32): existing Chrome/voice/video workbench; revalidate actual implementation and STT configuration.
- Miniature [#72 — Windows PC capture and local transcription](https://github.com/BobIvans/miniature-infrence/pull/72): local STT and explicit audio capture bridge; verify current head and focused tests.
- Miniature [#70 — Chrome History and selected media import](https://github.com/BobIvans/miniature-infrence/pull/70): selected import design; verify stack and current status.
- Miniature [#25 — Memory](https://github.com/BobIvans/miniature-infrence/issues/25): canonical memory owner to reuse.
- Miniature [#71 — Krypton integration hub](https://github.com/BobIvans/miniature-infrence/pull/71): parent architecture for this documentation PR.
- Studious [#700 — repository graph](https://github.com/BobIvans/studious-pancake/pull/700), [#702 — token-aware retrieval](https://github.com/BobIvans/studious-pancake/pull/702), [#703 — read-only MCP](https://github.com/BobIvans/studious-pancake/pull/703), [#723 — SHA-bound capsules](https://github.com/BobIvans/studious-pancake/pull/723): producer-side dependencies; verify exact ancestry, schema and CI before integration.

## 15. Non-goals of this PR

This PR defines contracts and product sequencing only. It does not claim that the LTL parser, screen recorder, video renderer, Notion synchronizer, agent dispatch integration, signing provider, wallet gateway, flashloan executor, multi-tenant SaaS or Compute OS is implemented.

No account, key, card, wallet or signing credential is created or stored. No payment, borrow, flashloan, trade, deployment, external publication, legal signature, GPU rental, provider spend or merge is performed. Keep this PR Draft until implementation tasks and evidence gates are independently reviewed.
