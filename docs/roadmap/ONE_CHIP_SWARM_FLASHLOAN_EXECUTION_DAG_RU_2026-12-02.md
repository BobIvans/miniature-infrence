# ONE-CHIP SWARM → SOLANA FLASHLOAN PAPER: единый execution DAG
## Master coding-agent trigger для Miniature Inference + Studious Pancake — 2026-12-02

**Назначение:** один управляющий пакет задач, который направляет существующие coding-agent workers через один inference endpoint/физический accelerator, использует SHA-bound RepoIntel и последовательно квалифицирует один Solana flashloan route до воспроизводимого sender-free paper результата.

**Это НЕ один монолитный implementation PR и не команда на автоматический запуск mainnet.** GitHub PR ограничен одним репозиторием. Этот файл — единый campaign manifest и coordinator brief. Кодовые изменения остаются отдельными узкими PR под владельцами каждого репозитория.

---

## 0. Executive decision

Один MI300X может обслуживать общую очередь model inference для coordinator/planner, coding workers и evaluator agents. Количество логических агентов не равно количеству одновременных model generations. Использовать ограниченную очередь и выделять concurrency по фактической пропускной способности, задержке и качеству.

**Рабочая цель:** не «запустить flashloan бот в live», а получить:
1. воспроизводимый, защищённый offline coding-agent swarm;
2. подтверждённый inference unit economics на одном конкретном GPU;
3. один Solana CPMM market с достоверными identity/state/amount-specific quotes;
4. один квалифицированный lender resource с matching builder;
5. exact simulation и replayable sender-free paper outcome;
6. human-reviewed Draft PR и отчёт с явными blockers.

30M committed output tokens/hour остаётся UNQUALIFIED stretch target. Ни raw token target, ни число агентов не являются критерием Done.

## 1. Три независимых статуса RepoIntel — обязательная проверка

**Проверка GitHub выполнена 2026-12-02; это не RepoIntel MCP query.**

| Состояние | Результат | Основание |
|---|---|---|
| `GRAPH_IMPLEMENTED` | PARTIAL / YES ON OPEN PR BRANCHES; not in current main | PR #684 adds deterministic graph + task_context/expand_context; #700 adds polyglot/full coverage; #703 adds read-only MCP; #717 adds Web3 strategy tools. All are OPEN, not merged |
| `GRAPH_BUILT_AND_CURRENT` | UNKNOWN / NOT VERIFIED for current main SHA | Historical receipts exist for old graph generation/repo SHA, e.g. W4C receipt repo SHA `b8ae0b67b2972974125155bea9324ca3153ce333`, not current main `0a0c8ad9b58d866eab3e8dbac5e7b9d6c241fb54`. #723 exporter explicitly requires an already-built FRESH graph and does not auto-build |
| `MCP_CONNECTED_AND_USABLE_IN_THIS_CHAT` | NO | No Studious RepoIntel MCP tools were exposed/callable in this ChatGPT session. GitHub API/source retrieval was used as fallback |

### Verified baselines
- Studious Pancake main: `0a0c8ad9b58d866eab3e8dbac5e7b9d6c241fb54` (latest default-branch commit retrieved 2026-12-02).
- Miniature Inference main: `e8154a68b78229403dda95ef01f59974fa67220e` (latest default-branch commit retrieved 2026-12-02).
- Studious graph/MCP PR refs: #684 `8c80fd9726aa949cbe7e11b0d288967d5cb84850`; #700 `ac723b4e90dfe3ff3e29a549fd36d915034bca93`; #703 `5195ad4233c324bb7010b7c497be5c9d0b6180f1`; #717 `5e3022bd8ca4b752dc83d45d811e805fc2ee6988`; #723 exporter `577038d63bfe2b015ab680b686f921bf9d77051f`.
- Miniature current worker/benchmark PR refs: #16 `2968d4a8f2587c484c6fbf25072559e1b363c860`; #17 `d7b9b5b512468107be1b1317a5f00e54266e7e67`; #18 `1ff07bf916b0db1364ab3096eb4cf9dc00af511c`; #19 `33733ad11c68db981822acf5263a06d45a3407c2`.

### Retrieval policy
1. If a RepoIntel MCP is later connected, verify server initialization and exact tool exposure, then call `repo_overview` first, followed by `task_context` and only necessary `expand_context`. For Web3 tasks, use `strategy_research` and `web3_data_trace` if exposed.
2. Check requested SHA equals indexed SHA, graph generation, freshness, per-file coverage/parser states and provenance. Do not accept an older receipt as current.
3. If MCP unavailable/stale, retrieve files through authorized GitHub/source access and state that fallback explicitly.
4. Unknown coverage, unsupported parsers, static-only edges and absent runtime evidence stay explicit. Do not convert UNKNOWN to PASS.

## 2. Canonical ownership — no duplicate system

### Miniature Inference (sole execution-plane owner)
- Goal/Task DAG, scheduler, task/event ledger, leases/fencing, ChangeIntent.
- worker lifecycle, Hermes adapter, isolation, inference admission, provider routing and budgets.
- independent evaluator, benchmark harness, cost/quality receipts, operator cockpit and visible stop/halt.
- Laya intent routing, consent UX, Telegram/video/memory intake adapters.

### Studious Pancake (sole Web3/repository-intelligence owner)
- RepoIntel code graph/snapshot/context packs and SHA-bound retrieval.
- provider/data contracts, public market intake, asset identity, discovery, venue state, quote comparison and all-in route economics.
- lender/capital evidence, matching builders, exact simulation, replay and sender-free paper lifecycle.

### One shared inference endpoint
- One physically attested accelerator where approved; scheduler admits bounded model requests.
- Multiple logical workers use queueing, batching and per-task quotas; do not launch one model server per agent.
- CPU/offline tests and GitHub CI work without a GPU.
- Gemini/Google AI Studio and Perplexity are optional replaceable adapters. They do not become another scheduler or source of truth.
- Perplexity is public-web retrieval/research; it is not direct Solana state, lender capacity or transaction simulation evidence.
- Gemini video understanding is a selected-media analysis adapter; video capture and PC control remain separately permissioned.
- Hermes remains a scoped coding worker. The current runner's toolset is file-only; it does not provide unrestricted shell, browser, wallet, signing or sending tools.

---

## 3. PR dependency graph — don't rebuild existing work

### A. Miniature: execution shell and single-chip inference

```text
#10 control plane (Draft)
 ├─ #11 INF-094 CLI/context bridge (Draft)
 ├─ #16 Studious capsule consumer (Draft)
 │   └─ #17 Hermes bounded runner (Draft)
 │       └─ #18 Hermes scheduler/lease lifecycle (Draft)
 │           └─ #19 MI300X approval-gated benchmark (Draft)
 └─ #12 context seed → #13 visible Voice AgentOS → #14 Russian voice-to-paper
                                                 └─ #21 Laya/multimodal + one-chip campaign
```

All listed PRs were observed OPEN and unmerged at the checked audit. Exact base/head must be refreshed before work; a PR base pointing at another open PR is not a merged dependency.

**Important blockers:**
- #19 says the Hermes runner requires at least 64K verified context, but the earlier `seekr_fp8_rocm_v1` profile is set to 33,280 tokens. Resolve with an exact qualified 64K+ serving profile or an explicitly compatible task profile; do not weaken the runner's evidence gate.
- #19 requires physically qualified MI300X evidence, a verified context window, server-enforced output cap and approval reference. No card/VM is launched by this campaign plan.
- Inkling-2-Mini on MI300X/gfx942 is UNQUALIFIED. The 30M/hour target is not a runtime fact.
- #17/#18 Hermes runs are bounded, file-tool-only attempts; independent test/evaluator steps must be provided by the canonical control plane, not by giving Hermes unrestricted tools.

### B. Studious: flashloan qualification

```text
#679 campaign start + Windows readiness
 ├─ #691 CAM-01/CAM-02 security gate
 │   └─ #694 CAM-04 durable global budgets (stacked; mergeability currently false)
 └─ #683 readiness contract
     ├─ #714 DATA-01 durable intake
     ├─ #715 ASSET-01 hard-bound identity
     └─ #716 DISC-01 source receipts
          ↓
RPC-01 / venue-specific market-state & quote qualification
          ↓
one exact Solana CPMM market + amount-specific direct quotes
          ↓
one R02 capital resource + matching R03 builder
          ↓
ROUTE-01 → SIM-01 → OBS-01 → PAPER-01 → QPR/R06
          ↓
replayable sender-free PAPER PASS
```

#679/#691/#694 remain open; #714/#715/#716 remain open. The most recent recorded #691 test receipts show 32 targeted tests passed on its branch, but the task backlog still marks independent review, CI/ancestry and native Windows evidence as blockers. #694 was reported mergeable=false on the latest inspection. #714's recorded dependency note says it was not rebased onto #694. Reconcile ancestry rather than assuming these are integrated.

Do not open a market source request until the approved pre-capture manifest/gate allows the specific bounded read. Do not equate `CAPTURE_AUTHORIZED` with campaign qualification, exact market, paper or live authority.

---

## 4. One-chip swarm topology and task admission

Use the existing Miniature scheduler and one model-serving backend.

| Logical role | Work | Admission |
|---|---|---|
| Coordinator / Laya | Decompose goal, dependency validation, status and approvals | Low-token model or deterministic planner; never grants permissions |
| RepoIntel retriever | Pull source refs, symbols, tests and history | CPU/read-only; pin exact SHA |
| Strategy researcher | Read official protocols/providers and Web3 strategy cards | Gemini/Perplexity optional; cite source/date; no direct execution |
| Coding worker | Edit only owned paths in an isolated worktree | Hermes file-only, one task/lease per worker |
| Test/evidence worker | Run offline tests, replay, schema and budget checks | Deterministic tooling/CI; distinct from implementation |
| Independent reviewer | Review exact patch and evidence on pinned base/head | Separate agent/model or human; cannot modify the patch it accepts |
| Integration writer | Reconcile accepted patch series and create Draft PR updates | One serialized writer only |

**Admission defaults:** start with 1 coding worker, 1 independent review queue and bounded research requests. Increase parallel workers only when matched-task results show more independently accepted work per dollar without conflict/rework/quality loss. A large number of agents without a throughput/quality advantage is rejected.

Budget on each task: input/output tokens, wall time, max turns, model calls, GPU time, API price state, retry cap and stop condition. Reserve capacity for evaluator/recovery. UNPRICED provider use cannot be reported as zero cost.

---

## 5. Fastest execution sequence

### Phase 0 — audit and freeze (no GPU/API spend)
- Refresh both main SHAs, open PR/base/head, ancestry, CI and review status.
- Read both repositories' AGENTS.md/start instructions.
- Check whether RepoIntel MCP is actually exposed in the executing environment; if not, use source/GitHub fallback with exact SHA.
- Produce machine-readable DAG status: MERGED / OPEN / BLOCKED / UNKNOWN / PASS_OFFLINE / PASS_CAPTURE / PASS_PAPER.
- Select one file owner and one task at a time for canonical shared interfaces.

**Exit:** no stale SHA assumptions, no duplicate owner, and all dependencies enumerated.

### Phase 1 — finish the offline agent shell
- Reconcile #10 control plane with #16 context consumer and #17/#18 Hermes worker lifecycle.
- Validate capsule checksum, source SHA and FRESH status; fail closed if stale or absent.
- Resolve 64K context mismatch with verified serving profile evidence.
- Use one local/mock OpenAI-compatible endpoint for replay; no paid Gemini/Perplexity/API call required.
- Run tests/evaluator using deterministic local fixtures and pinned repo tasks.
- Produce a candidate PR diff and receipt; never merge.

**Exit:** one real bounded worker task → isolated patch → independent test/evaluator → durable receipt, with no external spend.

### Phase 2 — qualify one inference chip
- First determine whether a physical MI300X is actually available; this user's Windows PC does not contain one.
- Verify AMD SMI device identity/gfx942, model checkpoint, tokenizer, runtime, ROCm, container digest, memory fit and verified context.
- Resolve Inkling-2-Mini compatibility before selecting it. Do not infer MI300X support from MI350X/MI355X results.
- Use #19's dry-run/preflight first. A real benchmark needs a separate exact approval reference and provider cap/TTL/destroy plan.
- Measure committed output tokens, code subset, latency, throughput, quality, concurrency, failures and dollars per accepted task.
- Report `UNQUALIFIED` until the exact physical setup completes the prescribed run.

**Exit:** device/model/engine-qualified run with independent quality and cost evidence. The target 30M/hour need not be achieved to qualify a smaller useful workflow.

### Phase 3 — finish flashloan prerequisite gates (no borrow/sign/send)
- Resolve #679/#691 security findings, independent review, CI and #694 global budget ancestry.
- Reconcile #714/#715/#716 with the actual current canonical owners and branch ancestry.
- Close Windows/native qualification or declare environment blocker.
- Verify actual data source permissions/terms/quotas and campaign capture gates.
- Qualify asset/mint/program/decimals/extensions and canonical pool/vault identity.
- If rooted state is required, prove independent coherent rooted RPC observations under RPC-01; a discovery-only source is not a rooted-state verdict.

**Exit:** real non-synthetic captured evidence; exact identity; allowed read-only state; typed blockers for all missing capabilities.

### Phase 4 — one exact market/route
- Choose one Solana CPMM pool with HARD_BOUND mint/pool/vault identity.
- Capture fresh coherent state with source slot/context and hash provenance.
- Quote each raw input amount directly from the selected venue/provider. No interpolation, scaling from one snapshot or extrapolation.
- Deduplicate physical pool/resource identity. Aggregator routes are comparators, not new independent liquidity.
- Calculate complete route economics: swap fees, flash fees, token behavior, priority/tip/compute/rent/provider/failure costs where applicable. Unknown cost blocks admission.
- Verify one resource-specific R02 capital resource and matching R03 builder. TVL/advertised liquidity/borrow capacity is not proof.
- Run exact unsigned transaction-message simulation on the same state and reconcile account closure/fees/repayment.

**Exit:** deterministic, exact, same-state simulation and independent replay with all-in economics.

### Phase 5 — sender-free paper acceptance
- Require exact-market PASS, one qualified capital path + matching builder, route/simulation/observability/paper/QPR gates.
- Run paper/shadow only. Produce successful and losing candidate receipts, NO_TRADE and BLOCKED cases.
- A paper result is a software qualification, not a financial return or permission to transact.
- Keep live disabled, signing disabled, sending disabled and execution authority NONE.

**Exit:** one reproducible sender-free PAPER PASS, otherwise a precise BLOCKED/NO_TRADE report.

---

## 6. Google AI Studio + Perplexity + Hermes: routing contract

- **Google AI Studio/Gemini:** optional planner, video understanding and public-doc synthesis. Use only a model whose current quota/price/data terms have been checked. The public free tier must not receive private repositories/ChatGPT exports or confidential customer data where the terms do not support that use.
- **Perplexity Search API:** optional dated public-web retrieval. Compare its recall, source-date correctness, citations, price per successful request and latency with Gemini Search grounding and direct official sources. It never substitutes for direct on-chain observations.
- **Hermes:** implementation worker only. Current runner uses file toolset and a restricted one-shot command. It does not have terminal/browser/MCP/signer/sender permissions.
- **MI300X endpoint:** single hardware resource; task scheduler and inference admission remain distinct. Do not pretend Windows CPU/mock data are MI300X results.
- **Laya:** explains the video, turns selected Telegram voice into an editable transcript, retrieves relevant imported memory, previews computer actions and dispatches approved tasks. Raw recording/screen capture and PC control are explicit task-scoped permissions. No hidden recording or universal PC control.

---

## 7. Definition of Done

A campaign is not complete because an agent says it is complete or because a PR is green.

Required final evidence:
- exact SHAs, branch ancestry and PR links for both repos;
- RepoIntel three-state verdict and source/coverage/parser freshness receipts;
- agent task receipts, ChangeIntent, lease/fencing, budgets and artifact hashes;
- physical GPU attestation and exact model/runtime pins, if a GPU run was approved;
- benchmark usage, quality and cost per accepted task;
- flashloan data/asset/discovery/capital/builder/exact-market/simulation/paper receipts;
- positive, negative, corruption, stale-source, retry, halt and replay test results;
- independent evaluator decision and unresolved blockers.

All of these remain fail-closed:
`live_enabled=false`
`sign_enabled=false`
`send_enabled=false`
`execution_authority=NONE`

No wallet/account creation, borrowing, funds spending, signing, transaction sending, deployment, token issuance, price support, market making, provider activation or merge is permitted by this plan.

---

## 8. Copy-ready coordinator prompt

```text
Ты — координатор одной multi-repo campaign для:
- BobIvans/miniature-infrence (единственный scheduler, DAG, workers, budgets, evaluator, Laya)
- BobIvans/studious-pancake (RepoIntel, Solana market/data/capital/builder/simulation/paper)

Mission:
1. Использовать один квалифицированный inference endpoint/MI300X как общую очередь для coding workers.
2. Восстановить актуальный SHA-bound контекст обоих репозиториев.
3. Продолжить существующие PR без дублирования canonical owners.
4. Довести один Solana CPMM candidate до точного sender-free paper PASS либо BLOCKED/NO_TRADE.
5. Все изменения — отдельные reviewable Draft PR; никакого merge.

Сначала:
- fetch current main SHA, open PR, CI, branch ancestry;
- прочитать AGENTS.md / CODEX_START_HERE в обоих repo;
- проверить RepoIntel MCP availability in THIS environment and exact graph freshness;
- если недоступен/устарел — GitHub fallback, указать UNKNOWN и source refs;
- проверить #10/#16/#17/#18/#19 и Studious #679/#691/#694/#714/#715/#716, а также graph chain #684/#700/#702/#703/#717/#723.

Исполнение:
- один coordinator, ограниченный worker fan-out, один integration writer, независимый evaluator;
- сначала offline/CPU/replay без spend;
- resolve 64K context profile mismatch before Hermes+MI300X;
- реальный GPU run только после physical attestation + exact profile + explicit approval;
- Solana path строго по gates: campaign → intake → identity → discovery → exact market/quotes → capital+builder → simulation → replay → sender-free paper.

Платные API/GPU, credentials, recording, PC control, Telegram import and all external writes require their own task-scoped permission.
Never sign, send, borrow, spend, deploy or trade.
Unknown != zero. Fixture != live evidence. TVL != flash capacity.
Do not merge. Return exact SHAs, evidence, test counts, costs, and blockers.
```

## 9. Cross-repository coordination links

- Studious master / flashloan product: https://github.com/BobIvans/studious-pancake/pull/724
- Studious repo graph / universal context: https://github.com/BobIvans/studious-pancake/pull/684
- Studious polyglot graph: https://github.com/BobIvans/studious-pancake/pull/700
- Studious read-only MCP: https://github.com/BobIvans/studious-pancake/pull/703
- Studious Web3 strategy MCP: https://github.com/BobIvans/studious-pancake/pull/717
- Studious context exporter: https://github.com/BobIvans/studious-pancake/pull/723
- Studious campaign start/security: https://github.com/BobIvans/studious-pancake/pull/679 and https://github.com/BobIvans/studious-pancake/pull/691
- Studious durable global budgets: https://github.com/BobIvans/studious-pancake/pull/694
- Studious data/asset/discovery: https://github.com/BobIvans/studious-pancake/pull/714, https://github.com/BobIvans/studious-pancake/pull/715, https://github.com/BobIvans/studious-pancake/pull/716
- Miniature control plane: https://github.com/BobIvans/miniature-infrence/pull/10
- Miniature SHA-bound consumer + Hermes + benchmark: https://github.com/BobIvans/miniature-infrence/pull/16, https://github.com/BobIvans/miniature-infrence/pull/17, https://github.com/BobIvans/miniature-infrence/pull/18, https://github.com/BobIvans/miniature-infrence/pull/19
- Miniature Laya/Voice AgentOS and this campaign trigger: https://github.com/BobIvans/miniature-infrence/pull/21

**Status:** documentation/campaign definition only. No worker was dispatched, no repo-intel MCP query was claimed, no GPU/API spend, chain request, borrowing, signing, sending or merge occurred.
