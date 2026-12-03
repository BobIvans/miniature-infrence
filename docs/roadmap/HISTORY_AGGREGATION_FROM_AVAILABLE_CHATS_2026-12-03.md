# Krypton / Laya — агрегированная история доступных разговоров и проектных решений

Дата сборки: 2026-12-03  
Главный PR: https://github.com/BobIvans/miniature-infrence/pull/85  
Главный продуктовый репозиторий: `BobIvans/miniature-infrence`  
Отдельный Web3 producer: `BobIvans/studious-pancake`

> Это производный индекс доступной проектной истории, а не публикация личных переписок и не полный экспорт ChatGPT/Gemini/Grok/DeepSeek. Исходные сообщения, приватные URL, персональные/финансовые детали и raw conversation files сюда не копируются.

## 1. Результат и точность покрытия

### Что фактически обнаружено в доступной Library

| Объект | Подтверждённое количество | Что это означает |
|---|---:|---|
| Исторические досье C01–C10 | 10 | 8 URL-identified conversation sources + 1 сохранённый фрагмент + 1 вторичная сводка нескольких чатов |
| URL-identified conversation sources | 8 | У источников сохранены отдельные conversation URL; это не доказывает полноту серверного диалога |
| Saved representations / snapshots | 19 | Представления/версии источников, а не 19 уникальных разговоров |
| Полные серверные транскрипты | 0 подтверждено | Не получен полный экспорт аккаунтов и не доказана полнота прокрутки/DOM-захвата |
| Selected history fragment groups | 15 в снимке HISTORY_COVERAGE | Фрагменты контекста; независимость и число уникальных разговоров не установлены |
| Последний выбранный fragment snapshot | 9 групп | Есть overlap и current-thread echo; это не дополнительные подтверждённые conversations |
| Запрос по истории | 33 chats | Запрошено 33, но выдача была non-exhaustive и не вернула URL |
| Historical candidate catalog | 2,000 CAND | Engineering candidates/requirement rows, не чаты и не подтверждённые missing-code defects |
| Capability catalog | 100 CAP, из них 72 source capabilities и 28 proposals в одном delivery receipt | Каталог с пересечениями и разными статусами; не 100 готовых функций |
| Historical PR census | 566 PR в снимке от 2026-10-01 | Старый census: 476 merged, 53 open, 37 closed-unmerged на дату того снимка; не current PR status |

**Точный вывод:** в одном историческом наборе есть 8 разных URL-идентифицированных conversation sources, но полных транскриптов этих серверных разговоров не подтверждено. C09 и C10 нельзя добавлять к числу восьми как два полных независимых чата. Точное число всех доступных и уникальных разговоров остаётся **UNKNOWN**.

В 2,000-кандидатном наборе исходная тысяча сохранена байт-в-байт; вторая тысяча расширяет грани тех же 100 CAP. У записей были `github_pr_number=null`, `owner_path=null`, `confirmed_missing_in_code=false`; следовательно, это предложения для owner audit, а не 2,000 GitHub PR, не 2,000 новых функций и не 2,000 доказанных gaps.

### Почему нельзя обещать «всю историю»

- Архив 2026-10-01 прямо отмечает, что Library search/Personal Context retrieval не были exhaustive.
- Тексты захвата содержат предупреждения DOM_CAPTURE_UNVERIFIED, возможные collapsed messages и отсутствие проверки серверной полноты.
- Selected fragments не содержат устойчивых conversation/message IDs во всех случаях; одинаковый текст сам по себе недостаточен для дедупликации.
- В найденных отчётах Gmail search завершился ошибкой; Telegram/Grok/Gemini/ChatGPT account-wide export не был выполнен.
- При metadata-поиске Library был просмотрен только ограниченный набор страниц; выдача не доказывает отсутствие других более старых/новых файлов.
- Старые ZIP/документы могут быть копиями одной и той же идеи. Копии сохраняют provenance, но не становятся независимыми подтверждениями.

## 2. Индекс архивных досье C01–C10

Ниже — безопасные названия и категории, без приватных URL и исходных текстов. SHA относится к сохранённому source snapshot из Library archive. Сами source files остаются в личной Library.

| ID | Источник / тема | Тип | SHA-256 исходного snapshot |
|---|---|---|---|
| C01 | Grok — repository library, Notion, MCP и Laya | URL-identified conversation | `51aa778d676a0b9913de0c5cc8bd1e95a96e73a9d3b9f89a6f2f02acdcf0620e` |
| C02 | Grok — пропадающая история и общая библиотека | URL-identified conversation | `84a04434cc2faa7c3e8f171364a5c34b9fed0ef2655c2d9712abb7057c511112` |
| C03 | Gemini — mixed personal context и автоматизация контента | URL-identified conversation with derived excerpts | `3ca0a14ab5bdf5ee785e035a654b263684cc7334672c08493a9458d364b02eef` |
| C04 | ChatGPT — OCC browser tools и qualification campaign | URL-identified conversation | `f7c771a932b72b855a1bd78d87f36e0cdf493cdaac82a6ac2862708b9eecc54e` |
| C05 | ChatGPT — Solana discovery, economic layer и routes | URL-identified conversation | `f14e0cb3364c84bb8e5519caf765328d8495bf55d3de3ff61ae1503a2f976059` |
| C06 | DeepSeek — широкий архив, Web3 и small-capital discussion | URL-identified conversation | `1c9cc49f6f85f9411c21c3b95e2023a0daa46f14585434baceda7fc3319d5ff2` |
| C07 | ChatGPT — от наблюдаемой аномалии к проверяемому PR | URL-identified conversation | `1d0a3b15e12467f5cf854076cacf15bb68509864209e9fff4a4efea01d6bc66b` |
| C08 | DeepSeek — statistical arbitrage и self-improving system | URL-identified conversation | `e71383fd5d367138d326f38245120864f35c61817cdaa25e5cd3b6f119e64067` |
| C09 | OCC-03 — сохранённый фрагмент создания TXT и local Codex | Fragment, no canonical conversation URL | `9d8cdac28e872821ecf4cb2dfae5632b91bbb0aef0b873fa11dc70aafc3f64e3` |
| C10 | AI Coding Factory — secondary compilation of multiple tracks | Secondary multi-chat compilation, no canonical URL | `98cb075d22614437cfcf7b5c141ff23f322e24d21702e2ec2c1344849290be9d` |

### Privacy boundary

- C03 has mixed personal context; C06 discusses financial/private capital matters. No personal details, health details, identities, or account-level data are copied into this public repository.
- C09 contains many unrelated and speculative ideas. Only project-relevant content may be used, and only after checking against current user instructions.
- C10 is a secondary synthesis. Its statements are leads, not independent evidence.
- Raw conversations must remain private. Any future public output must be newly authored, data-minimized and source-linked without exposing private chat URLs or original message content.

## 3. Historical decisions and user requirements — IDs preserved

The following 32 requirements were transcribed in `MASTER_CONTEXT_FOR_ANY_AI_V3_RU.md`. This table preserves their original IDs. It does not claim that every requirement is implemented.

| ID | Normalized requirement | Current owner / disposition |
|---|---|---|
| REQ-001 | Local-first personal application on Windows 11; SaaS is optional, not mandatory | Miniature Laya Desk / local mode |
| REQ-002 | Voice and text produce the same typed IntentSpec; background audio is not a command | PR #32/#73/#74 |
| REQ-003 | Provider-neutral context packet and adapters; memory must not belong to one model vendor | Miniature provider gateway; PR #36 |
| REQ-004 | Preserve original bytes, source IDs, time and provenance; derived summaries never replace originals | EventStore / Knowledge Studio #82 |
| REQ-005 | No arbitrary global 20-document cap; use bounded batches/cursors and expose the tail | Knowledge Studio #82 / issue #25 |
| REQ-006 | Semantic repository context: maps, symbols, dependencies, tests and history | Miniature consumer; Studious/RepoIntel producer |
| REQ-007 | Multiple selected sources: ChatGPT/Grok exports, Google Docs exports, permitted Telegram exports, Git | User-selected import only; #82 |
| REQ-008 | Library UI with search, tags, goal graph, timeline, source selection and omissions | #82 + future Knowledge Studio slices |
| REQ-009 | Terminal and VS Code interaction only through registered operations and explicit file scopes | Task DAG / worker capability policy |
| REQ-010 | AI handoff includes WHY_THIS_PACKET, evidence links and expected patch/test response | PR #85 integration map |
| REQ-011 | Continue Studious qualification/evidence/patch triage without treating a plan as a running bot | Studious remains owner |
| REQ-012 | Old proposal is not a new command; retain decision lineage and supersedes relationships | Issue #83 / canonical memory |
| REQ-013 | Voice → context → AutomationSpec → coding agent → branch → tests → review → skill update | #36 / #62 / #73 |
| REQ-014 | Parallel alternative paths are allowed, but conflicting effects have a single scoped owner | Worktrees/leases + independent evaluator |
| REQ-015 | Fast path, delayed hedges, caching and budgets; do not run every model by default | Provider router / cost ledger |
| REQ-016 | Prefetch read-only context while speech is being captured only when permission and intent stability allow | Laya intake design |
| REQ-017 | Measure verified completion versus attempts and false-success; never promise 100% arbitrary GUI success | Evaluator / receipts |
| REQ-018 | Safe routes for publish/merge/delete/trading; unknown external effect requires reconciliation | Capability gates |
| REQ-019 | LLM intent/plan cannot grant permission or widen scope; secrets stay outside prompts | Security policy |
| REQ-020 | Accessibility-first UX: stop, undo, correction, clear status and user priority over agent | Laya/desktop control room #24 |
| REQ-021 | Local capture opt-in; public/private/sensitive classification and field-level cloud export approval | #32/#72/#74/#84 |
| REQ-022 | Explicit provider budget; credentials referenced by secret store, never embedded in ZIPs | #31 / provider adapters |
| REQ-023 | Distinguish source fact, model claim, implementation, tests, installed qualification and real market evidence | Evidence registry |
| REQ-024 | Desktop is the main surface; Chrome extension is optional, not a mandatory app dependency | Miniature Laya Desk |
| REQ-025 | Repeatable daily workflows, plans and receipts; importing a schedule must not start execution | #36/#62 / Automations |
| REQ-026 | Current technology research through primary GitHub/Hugging Face/X sources and local comparison | Research work packages |
| REQ-027 | Optional ChatGPT app directory/catalog publishing path; not a prerequisite for the product | Commercial backlog only |
| REQ-028 | AI continuation packet must include documents, JSON work items and workflow contracts | PR #85 + this history index |
| REQ-029 | Preserve 18 prior R&D areas and 129 legacy function entries with provenance/status; do not erase them | Legacy archive, owner audit required |
| REQ-030 | Do not claim access to unavailable data, full archives or inaccessible account content | Coverage ledger |
| REQ-031 | One canonical runtime owner; historical SCE/Core ownership is not permission to create a second scheduler | Miniature #36/#62 |
| REQ-032 | Progressive completeness: inventory, cursor, coverage and explicit exclusions; retrieval budget is not a storage cap | Knowledge Studio / history ingestion |

### Higher-order historical architecture decisions

1. **Many observers, isolated workers, one owner per conflicting effect.** Audio, DOM, accessibility, Git and terminal collectors may run in parallel when they observe different sources. The rule “one writer” applies to the same non-idempotent effect target, not the whole machine.
2. **Five explicit execution/retrieval modes:** COMPLEMENTARY_UNION, REQUIRED_EVIDENCE_JOIN, FIRST_VERIFIED, PARTITIONED_MAP and PREPARE_COMMIT.
3. **Raw history is append-only from the model's perspective.** Corrections/summaries/translations become derived versions; the user can still delete data under the retention policy.
4. **ZIPs and chat messages are not independent confirmations.** A duplicated idea retains one lineage with several representations.
5. **Status and availability are explicit.** AVAILABLE, PARTIAL, NOT_CAPTURED, UNSUPPORTED, DENIED, MISSING_DEPENDENCY, STALE and ERROR are distinct; absent evidence is not false and unknown is not zero.
6. **Parallel preparation, scoped commit.** Research and isolated patch candidates can run concurrently; publication, deployment, payments, signing and other external effects require a scoped approval/commit gate.
7. **Reference labs are not production.** Synthetic tests, offline code validation and paper/shadow research must not be relabelled as installed, live or profitable.

## 4. Consolidated project themes extracted from the archived discussions

These themes are an editorial normalization of the ten dossiers and the 32 REQ records. They are not independent confirmations of each other.

### A. Universal context, history and memory
- Import user-selected official exports and local files from supported formats.
- Preserve original message/file bytes or exact source hash, source URI/ref, account namespace where available, message IDs, timestamps, role, attachments and import method.
- Separate original, normalized text, transcript, translation, summary, model annotation and user correction.
- Deduplicate by stable source/message IDs and hashes; identical text without source identity is an ambiguous duplicate, not a confirmed merge.
- Keep a source catalog, cursor, completeness/omissions, retention/deletion policy and provenance.
- Search history by project, repo, PR, goal, decision, owner, status, date, language and source kind.
- Do not silently import every private account or Telegram channel; require explicit selected export/connection and data-policy approval.

### B. Laya voice, intent and multilingual operation
- Voice and typed input share one structured task contract.
- RU/EN are primary working languages; LV is an explicit supported locale where the current pipeline has been validated.
- Preserve original transcript and timecodes; show machine translation separately and label it DRAFT until reviewed.
- Extract FACT / DECISION / CONSTRAINT / PREFERENCE / TASK / QUESTION / IDEA / RISK / CLAIM, each anchored to source spans and confidence.
- The user must be able to pause/stop/cancel, correct the last command, view the proposed action and approve the exact payload.
- Voice recognition is an intake mechanism, not authentication for money, signatures, publication or destructive actions.

### C. Coding agents and PR lifecycle
- User goal → current repo/SHA and relevant history → bounded work package → one owner → isolated worktree → patch → focused tests → independent evaluation → Draft PR → human review/merge.
- Each task carries base SHA, changed path/symbol scope, tests, dependencies, budget, deadline, retry limit, cancellation and rollback.
- Several agents may research independent slices or create isolated candidates; they must not concurrently publish conflicting changes to the same branch/files.
- Preserve historical candidate IDs; audit owners/overlap before creating new PRs.
- PR comments and roadmap cards are records, not an execution queue.

### D. Media, voice recordings and creator workflow
- User-selected audio/video/PC capture, explicit microphone/system-audio source, visible recording state, pause/stop, retention and deletion.
- Local ASR first; transcript remains editable and linked to source SHA/timecodes.
- Separate voice-command audio from selected-tab/music-recognition audio.
- Music history should store justified metadata and fingerprints rather than unrestricted recording/copying.
- Recording-derived actions remain proposed until checked against direct event telemetry and current UI state.
- Convert verified demonstrations into typed Playbooks, replay them in mock/sandbox environments and produce truthful tutorial/evidence video drafts.
- Rights/consent/redaction are required before public video, voice, music, B-roll or training-dataset export.

### E. Studious / Web3 / flashloan R&D
- Studious remains owner of chain-specific market data, source catalog, asset/pool/lender identity, observations, graph and Web3 research.
- Separate discovery hints, market observations, normalized quotes, executable quotes, shadow graph edges and live execution authority.
- Every candidate needs chain/protocol/contract identity, exact state/time, source freshness, token decimals, fee, slippage, capacity, callback/repayment and source-dependence checks.
- Replay against pinned state snapshots, then paper/shadow qualification. No profitability claim without measured costs, fills, adverse selection and execution evidence.
- Cross-chain/bridged flows are not automatically atomic flashloan routes; bridge movement can be asynchronous.
- Aggregator or indexer data is a radar/hypothesis; canonical state and independent provider evidence are required before stronger claims.
- The prior strategic emphasis was lender-neutral and sender-free qualification before any capital-at-risk.

### F. AI compute, model/provider routing and inference business
- Provider-neutral router and adapters; distinguish coding agents, hosted inference APIs, self-hosted model servers and connector apps.
- Local deterministic filtering/FTS/context first; heavier models only when the evidence gap justifies them.
- Use explicit per-task provider, data destination, retention policy, model version, rate/usage ceiling, retries and USD budget.
- MI300X is a benchmark/qualification path, not assumed live capacity. Raw tokens/sec is not accepted coding output or customer value.
- Commercial SKUs should be based on measured useful throughput, utilization, cost, reliability and provider terms; BYO compute and separately contracted managed inference are distinct offers.
- Free/research credits and promotional quotas are not a resale licence.

### G. Market data, FX and commercial finance
- Classify FX sources as reference rates, macro series, delayed quotes, executable broker bid/ask and licensed tick history.
- Market-data rights, freshness, timestamps, venue coverage, redistribution and retention terms matter as much as data point count.
- Public Web3 market data remains read-only, with rate-limit and data-rights compliance.
- Private-share borrowing, corporate borrowing, fund leverage and financial assistance for own-share acquisition are different legal/financial structures. No amount/LTV/rate is inferred without issuer documents, collateral rights and a real lender term sheet.
- Marketing, valuation and fundraising claims must point to evidence. Draft campaigns do not equal published campaigns or verified traction.

## 5. Historical Web3 strategy map — hypotheses, not current market verification

The file `FROM_PRIOR_CHATS_STRATEGY_DELTA.md` preserved these R&D families. They are retained for lineage and owner audit only. None of the following is thereby confirmed live, currently available, atomic, profitable or executable.

| Historical research family | Main question to preserve | Important caveat |
|---|---|---|
| Multi-DEX 2-hop | SOL/USDC or WHYPE/USDC across independent venues | Must verify current pool identity/state and fees |
| Same-chain 3–5-hop cycles | Closed loops with shared amount propagation | Requote each leg and amount; do not assume a profitable cycle |
| AMM vs CLOB | Phoenix/OpenBook/DeepBook/Kuru vs AMM pools | CLOB fill and settlement must be atomic or risk-bounded |
| LST relative value | JitoSOL/JupSOL/INF/mSOL vs native SOL | NAV and delayed unstaking are not instant exits |
| Pool migration / bin shocks | PumpSwap/Raydium/Meteora events | Dynamic fee, event timing and adverse selection |
| ERC-4626 vault NAV | sUSDe/USDe, sfrxUSD/frxUSD, mETH/cmETH | Convert/redeem constraints and async withdrawal matter |
| Pendle PT/YT | PT maturity and immediate unwind | Expiry/maturity is non-atomic; do not call later redemption instant |
| Stablecoin PSM / mint-redeem | USDG/USDC, USDS/USDC, GHO/USDT0 | Issuer permissions, min lot, fee and asynchronous redemption |
| RWA reference window | Tokenised equities / NAV / FX reference | Reference NAV is not a swap or executable local price |
| Gold wrappers | XAUT0 / XAUm vs XAU/USD | Oracle and representation identity need verification |
| BTC wrappers | cbBTC/WBTC/xBTC/tBTC/cirBTC/UBTC | Contract/bridge identity and current pool required |
| Interchain flow as local heat | USDT0/OFT/CCTP events | Bridge movement itself is not a same-transaction route |
| Lender fee comparison | Morpho/Aave/DODO/ERC-3156 | Same-block liquidity, callback and lender implementation checks |
| Lending-aware AMM depth | EulerSwap, vault utilization | Source-specific solver/model required |
| Uniswap V4 accounting | PoolManager/hooks/transient accounting | Hook and deployment-specific audit; not free capital by default |
| Balancer V3 accounting | Vault settlement/hooks | Contract and hook settlement must be proven |
| DODO flash liquidity | DVM/DPP | Active pool and source-specific callback/fee verification |
| ERC-3156 lenders | maxFlashLoan/flashFee/onFlashLoan | Interface support does not prove a trusted lender |
| Ekubo/Starknet | Cairo state/flash accounting | Research-only until exact protocol proof |
| Prediction complete sets | Split/merge complementary positions | Orderbook fill/settlement may not be atomic |
| Intent / solver residual | CoW auctions, Across, LI.FI | RfQ/bridge settlement often differs from local atomic execution |
| Lending carry / looping | Supply-borrow yield strategies | Yield across time is not instant flash PnL |
| Liquidations / OEV | Aave/Compound/Morpho | Separate latency/competition risk family |
| CEX lead/lag | Binance/Hyperliquid vs DEX | CEX order cannot be included in a local atomic transaction by assumption |
| Cross-chain inventory rebalance | Prefunded inventory plus later bridge | Requires capital and separate inventory risk budget |

Historical source notes also required revalidation of Jupiter API versions, deprecated/superseded endpoints, MarginFi layout, Odos Solana support, Pyth authentication/quotas, and any free ShredStream assumptions. These are date-sensitive and must be checked against current official docs before code or provider configuration changes.

## 6. December 2–3, 2026 conversation delta

The following is a delta from visible recent conversation summaries in this chat, not a full transcript reconstruction. No canonical conversation URLs or message IDs were available for all these discussions. Preserve it as a dated, partial context update:

| Theme from recent discussions | Consolidated requirement | Current pointer |
|---|---|---|
| Krypton as one AI/Web3/Coding/Payments/Media SaaS | One product and control plane, not disconnected demos | Miniature PR #85 |
| Two-repository split | Miniature owns product/control plane; Studious owns Web3 evidence/market-data producer | PR #85; Studious #728/#729 |
| Gemini/Jules/Codex/Hermes and parallel agents | Plan-first, bounded specialist lanes, one orchestrator, independent evaluator, exact-SHA receipts | PR #85; issues #36/#62/#86 |
| AMD Developer/MI300X | Account entitlement and one-GPU qualification; no assumed GPU or commercial quota | Miniature #19, #64, issue #86 |
| Local voice and PC recording | Explicit selected capture, local transcription, timestamped editable transcript | Miniature #32/#72/#74 |
| Music tab history | Separate selected-tab audio from microphone commands; metadata-first history | Miniature #74; issue #78 |
| Recording-to-playbook/video | Source media → transcript → candidate actions → sandbox replay → reviewed video | Miniature issue #84 |
| Historical context / bilingual router | Preserve RU/EN/LV source text and typed decisions, route work to canonical owners | Miniature issue #83 |
| Android 6 companion / 5G | Legacy low-trust display/input client only; no secrets, inference host, proxy or shared physical RAM claim | Miniature #75, issue #77 |
| Market-of-Markets | Federated directory and comparison; not a quote/execution engine | Miniature #75/#76; Studious #728/#729 |
| Inference revenue and growth | Productize measured useful inference under separately permitted commercial terms | Miniature issue #86; #19/#28/#31/#54 |
| FX/Web3 reverse engineering | Licensed market data, read-only observation, provenance and paper replay | Miniature issue #86; Studious owners |
| Share-backed private-equity financing | Separate shareholder collateral, corporate debt, fund leverage and own-share assistance; feasibility memo only | Miniature issue #86 |
| Marketing and content generation | Draft-only B2B/X/TikTok/Pinterest plans; claims linked to verified capabilities | Miniature #27/#54/#67/#84 |

Unrelated personal/health discussions and garbled/non-project voice fragments are deliberately excluded from this public software PR. They are not converted into code requirements without a clear, current project intent.

## 7. Current implementation owners — do not reopen as duplicate projects

The December integration is tracked through the current Miniature map. Historical source IDs are aliases/provenance, not new implementation owners.

- **One Task DAG / API / scheduler / event ledger / cost owner:** Miniature issue #36 and #62.
- **Laya workbench / capture / ASR:** PRs #32 and #72.
- **Knowledge import and retrieval:** PR #82, reusing issue #25 and the existing EventStore.
- **Typed language and workflow contract:** PR #73.
- **Voice, selected-tab audio, music history and human sign-off:** PR #74 and issue #78.
- **Bilingual extraction and task routing:** issue #83.
- **Video recording → verified playbooks:** issue #84.
- **Worker runtime:** PR #17/#18; no duplicate worker or scheduler.
- **Single-GPU qualification and agent evaluation:** PR #19, issue #28.
- **Provider/spend intents:** issue #31.
- **Compute governance:** PR #64 and issue #61.
- **Repo-to-agent-swarm:** PR #57.
- **Market Fabric/Android companion:** PR #75, issues #76/#77.
- **Product claims and draft marketing:** issues #27/#54.
- **FX/Web3/finance research:** issue #86.
- **Studious Web3 producer:** PR #728 and issue #729; Miniature remains consumer.

Old `scaling-chrome-extensions` OCC PR IDs, old Studious PR #543–#547 references and 2026-10-01 SHA snapshots are historical anchors only. Do not copy their states into a current status report. Current code/PR state must be fetched from GitHub by exact head SHA.

## 8. Decision ledger: what is preserved, superseded or still unknown

### Preserved decisions

- Source originals stay distinct from summaries, translations, model annotations and derived task cards.
- Existing canonical runtime owners are reused; do not create a second scheduler, memory DB, evidence ledger, provider-cost ledger or RepoIntel graph.
- Historical plans and assistant suggestions are not active permissions.
- Independent read/research work may run in parallel; the same external effect has one permissioned owner and one commit gate.
- Cross-repository work is split into separate PRs, linked by exact producer/consumer SHA.
- Local-first and free-first are preferences, but no provider quota is assumed or bypassed.
- Production/live/sign/send defaults remain off.

### Current supersession / reconciliation

- Historical OCC architecture was centered on `scaling-chrome-extensions`; the current product/control-plane repository is `miniature-infrence`. Keep the old implementation trail as provenance; do not create a third competing owner.
- Historical Laya/MCP proposals do not establish that MCP is connected in this ChatGPT session.
- Historical PR numbers, old main SHAs, model availability, API endpoints, credit balances and free-tier terms must be revalidated before use.
- Old candidate/PR counts are not current implementation or market evidence.

### Unknown / not retrieved

- All-account full ChatGPT export and canonical IDs for every conversation.
- Full server histories for Gemini, Grok and DeepSeek.
- Full private Telegram history and a verified authorized export for every channel.
- A complete Gmail/Google Drive/Notion sweep; failed/disabled connectors remain uncovered.
- Actual uniqueness count for the selected 15 fragment groups and the whole Library.
- Missing conversation ranges, deleted chats, collapsed messages and attachments not present in the Library.
- Current account-level AMD entitlements/credit balance until a user-side read-only account receipt exists.
- Any real commercial cloud price, real-time FX tick entitlement, lender term sheet or share-backed loan approval.

## 9. Next ingestion and reconciliation waves

### Wave H0 — Source inventory and integrity
1. Enumerate Library entries by stable file ID/version/hash.
2. Deduplicate identical files by hash but preserve all source paths and original capture metadata.
3. Record duplicate/derived/copied-from links; do not count ZIP, TXT and DOCX copies as separate chats.
4. Keep source inventory separate from conversation inventory.

### Wave H1 — Official history exports
1. Import only user-selected official exports from ChatGPT, Gemini, Grok, DeepSeek and other chosen services.
2. Recover stable account/conversation/message IDs where supplied by the official export.
3. Record timezone, source account alias, export date, capture method, export completeness and attachments.
4. Keep a per-provider coverage cursor, known gaps and retry state.

### Wave H2 — Typed decisions and contradiction handling
1. Extract facts/decisions/requirements/tasks/claims with source spans and author roles.
2. Preserve original language; translate in separate records.
3. Link superseded decisions instead of overwriting.
4. Detect repeated proposals and merge only after source identity/provenance is retained.

### Wave H3 — Repository and PR reconciliation
1. Resolve each historical repo/PR/issue reference against current GitHub.
2. Compare the current main SHA, head/base SHA, actual diff, test runs and merge status.
3. Map every requirement to one canonical owner and a current state: COVERED / PARTIAL / CONFIRMED_GAP / BLOCKED / UNKNOWN / SUPERSEDED.
4. Do not create a new PR when the function already exists or belongs to an existing owner.

### Wave H4 — Bounded implementation
1. Select one evidence-backed gap from the merged decision graph.
2. Prepare a bounded task with exact base SHA, paths, dependencies, budget and acceptance tests.
3. Use isolated branches/worktrees per independent worker.
4. Verify tests and evaluator receipts before the Draft PR is presented for human review.

## 10. Acceptance criteria for a true history-to-PR pipeline

1. Every imported item has a stable source ID, raw hash, source revision and capture method.
2. Every imported conversation has provider/account namespace and a canonical conversation ID when the source provides one.
3. The system never invents conversation IDs or promotes source fragments to full conversations.
4. Dedupe is idempotent and keeps alternate representations and lineage.
5. Search returns original source spans and an explicit coverage/omissions block.
6. Typed decisions cite exact messages/spans and retain author role.
7. Translation and model-generated summaries never overwrite originals.
8. User corrections create superseding records with the prior state retained.
9. Every work package maps to one current repository owner and one exact base SHA.
10. No new PR duplicates a current owner; a PR is created only for a confirmed gap.
11. Parallel workers do not overwrite the same branch/file/effect target; all patches are independently evaluated.
12. No private raw conversation, sensitive personal detail, credential or account data is placed in public GitHub.
13. Missing connector/export/access is reported as UNKNOWN or BLOCKED, never silently skipped or treated as complete.
14. PR/CI/code statuses are refreshed from current GitHub, not inherited from historical summaries.
15. Production-ready-default-off, live_enabled=false, sign_enabled=false, send_enabled=false and execution_authority=NONE remain unchanged.

## 11. Source artifact index used for this synthesis

Private Library sources inspected for this document:

- `01_AGGREGATION_RU(1).md` — scope and ten dossier catalogue.
- `01_10_SOURCE_COPIES_RU(1).txt` — ten selected source copies; not placed in GitHub.
- `HISTORY_COVERAGE_RU(1/2).json` and `HISTORY_FRAGMENT_RETRIEVAL_RU(1/2).json` — selected-history coverage and gaps.
- `SOURCE_REGISTER(1).json` — historical source register and dated repository/source references.
- `DELIVERY_VALIDATION(2).json` — 2,000 candidate / 100 capability package validation metadata.
- `01_HISTORY_2000_AND_FUNCTIONS_RU_2026-10-01(1).txt` — large historical corpus with embedded source assets.
- `02_STUDIOUS_LAYA_RUN_AND_ITERATE_RU_2026-10-01(1).txt` — source inventory and historical Studious/Laya iteration handoff.
- `MASTER_CONTEXT_FOR_ANY_AI_V3_RU.md` — 32 historical requirements and architecture contracts.
- `FROM_PRIOR_CHATS_STRATEGY_DELTA.md` — prior flashloan strategy map, explicitly not new on-chain verification.
- `MASTER_RND_RU.md`, `MASTER_CONTEXT.md`, `LAYA_QUESTION_LIBRARY.json`.
- `OCC_AGGREGATED_CONTEXT_RU_2026-10-01(1).txt`, `OCC_AGGREGATED_GRAPH_2026-10-01(1).json` and `OCC_AGGREGATED_TASK_GRAPH_2026-10-01(1).mmd`.
- Selected `OCC`, `LAYA`, `VOICE_AGENTOS` and `STUDIOUS_PANCAKE` dated archives from 2026-10-02 through 2026-10-08. Many are derivative ZIPs or repeated versions; they are not counted as conversations.

- `VOICE_AGENTOS_ALL_IDEAS_FUNCTIONS_MASTER_V4_RU_2026-10-03.zip` — private archive fingerprint SHA-256 `64feaf8f8456ef6645b661bf53f053be836f59b524430d3f1dd2c48869155dae`; 45 visible messages (16 user, 29 assistant) from one saved conversation snapshot, 86 normalized user-idea cards, 377 unique function names (273 inherited legacy records, 96 assistant-origin proposals, 8 roll-up-only entries), 78 R&D directions, 42 design-only workflow specs and 160 reference-code function definitions. The counts are archive inventory, not independent implemented features; function-name overlap against the 100 CAP keys is zero only by exact string, while semantic overlap remains unresolved. Raw chat and archive payloads remain private.


Private Library IDs, full private conversation URLs and raw source text are intentionally not embedded here. The exact source files remain in the user's Library, where they can be independently re-opened and reconciled.

## 12. Safety and status

This file is a documentation-only, privacy-filtered historical synthesis. It does not import account histories, connect private apps, activate any worker, run a market-data campaign, execute a flashloan, provision compute, borrow against shares, publish content, create paid API calls or change any repository permissions.

Keep `production-ready-default-off`, `live_enabled=false`, `sign_enabled=false`, `send_enabled=false`, `execution_authority=NONE`.

**No merge requested. The goal is to make the maximum accessible history usable without pretending that the inaccessible part has been recovered.**
