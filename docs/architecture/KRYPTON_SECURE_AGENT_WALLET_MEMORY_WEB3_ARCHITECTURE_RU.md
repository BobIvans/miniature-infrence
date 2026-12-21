# Krypton — Secure Agent, Wallet, Memory & Web3 Architecture

**Дата:** 2026-12-21  
**Статус:** ARCHITECTURE PROPOSAL / DESIGN ONLY  
**Родитель:** Krypton Personal Media & Intelligence OS  
**Репозитории:** `miniature-infrence` — agent/control/inference plane; `studious-pancake` — Web3 market intelligence and flashloan research/evidence plane.  
**Важно:** документ не запускает workers, GPU, wallet transactions, flashloans, paid APIs или production services.

## 1. Продуктовая ставка

Не строить одновременно клон Phantom, новую L1 chain, Dropbox, Spotify и X Ads.

Строить **Krypton — безопасный агентный operating layer для личных данных, кошельков, платежей и финансовых/creator workflows**.

Пользователь соединяет свой существующий Phantom wallet, импортирует выбранные данные в зашифрованную память и разрешает агентам выполнять строго ограниченные задачи. Система:
- понимает контекст пользователя через выбранную память;
- маршрутизирует задачи к доступным моделям и compute;
- готовит транзакции, но не получает root private key;
- показывает, что именно будет подписано и кому уйдут средства;
- использует Solana/USDC и поддерживаемые cross-chain rails для глобальных переводов;
- использует отдельный Web3 research/evaluation engine для flashloan/DeFi strategies;
- позднее добавляет creator campaigns, Music Waves и advertising marketplace.

**Главное отличие:** не просто хранить seed phrase или отправлять токены, а дать пользователю единый безопасный способ управлять своими данными, агентами и денежными действиями между приложениями.

## 2. Пять архитектурных плоскостей

### Plane A — Identity, wallet connection & transaction authority

**Первый wallet — существующий Phantom пользователя.**

- Подключение через официальную Phantom integration / Solana Wallet Adapter / Wallet Standard.
- Phantom остаётся владельцем ключей и финальным signer для личного основного аккаунта.
- Krypton получает только публичный адрес, разрешённые данные подключения и ответы на конкретные wallet requests.
- Агентам запрещено получать seed phrase, private key, recovery phrase, экспортируемый wallet key или доступ к локальному vault с ключами.
- Агент создаёт только unsigned transaction proposal.
- Deterministic Transaction Policy Engine проверяет decoded instructions, chain, program IDs, mint addresses, destination, amount, fee, slippage, expiry, nonce, account changes и simulation receipt.
- UI показывает понятное человеку резюме: asset, amount, recipient, network, fee, application/program, allowances и последствия. Пользователь подтверждает транзакцию в Phantom.
- Для автоматизаций в будущем допускается только отдельный ограниченный agent wallet / smart account с независимым лимитом и revoke path — никогда не основной пользовательский Phantom account.

**ActionIntent contract (предлагаемый):**
`goal_id, task_id, actor_id, wallet_pubkey, chain_id, allowed_programs, allowed_mints, recipient, max_debit, max_fee, slippage_cap, expires_at, nonce, simulation_hash, approval_id`.

Любое изменение полей после approval инвалидирует подпись/approval. Неизвестный program, token mint, destination или instruction — deny by default.

Phantom уже документирует dApp integration и transaction signing; также опубликована отдельная KMS/agent-wallet архитектура с policy engine и TEE. Это полезный candidate для исследования, но не повод предполагать, что KMS уже включён в текущий личный wallet пользователя. См. ссылки в разделе 10.

### Plane B — Global money movement

Начать не с собственной blockchain, а с интеграции существующих settlement rails:

1. **Solana-native USDC** как первый low-cost transfer rail для совместимых кошельков/получателей.
2. Phantom подключается и подписывает transfer transaction.
3. Для межсетевых маршрутов — официальный CCTP burn-and-mint flow, только для поддерживаемых source/destination/token combinations.
4. Перед подписью маршрутный движок сравнивает доступные пути, fee, expected settlement/finality, slippage, token/mint identity и destination support.
5. Для recipient address нужна независимая проверка/allowlist; для нового получателя — пробный малый перевод по решению пользователя.
6. Fiat on/off-ramp — отдельные лицензированные payment-provider adapters; не обещать, что любой USDC wallet transfer превращается в локальные EUR на любом банковском счёте.

**Transfer safety:** не подписывать через blind approval; показывать полную инструкцию, network, exact mint, amount, destination, bridge/provider, fees и irreversibility. Проверять canonical mint/program IDs, а не только тикер или название.

CCTP — cross-chain settlement primitive, а не гарантия доставки без риска. Fast Transfer имеет собственные fee/finality assumptions; Standard Transfer ждёт более строгую finality. Маршрут должен показывать различие, а не прятать его ради кнопки «fast».

### Plane C — Encrypted Personal Memory & Data Vault

**Крупные файлы не хранить в blockchain.** Chain не является дешёвым масштабируемым blob store; публичное постоянное хранение личных данных создаёт необратимые privacy-риск и метаданные.

Предлагаемая схема:

- Files/audio/video are chunked locally before upload.
- Each file or independently authenticated chunk gets a fresh random data-encryption key (DEK).
- Encrypt content client-side using a well-reviewed authenticated-encryption library/protocol.
- Wrap DEKs under a user-controlled root key or a separately governed KEK; store encrypted DEK with the ciphertext.
- Keep the root key outside worker containers and ordinary app databases. Prefer hardware/passkey-backed unlock plus offline recovery material with clear recovery ceremony.
- Encrypt filenames, folder names, semantic indexes, embeddings, thumbnails and transcript metadata where privacy requires it; object-store paths should be opaque IDs.
- Use immutable manifests with version, checksum, chunk order, algorithm/version, key-envelope ID, source provenance and retention policy.
- Maintain at least two independently administered storage copies plus a geographically separate backup; use restore drills and integrity audits.
- Use hot / warm / cold tiers for frequently retrieved context, recent files and long-term archives.
- Optional IPFS/Filecoin/Arweave adapters are additional storage/retrieval backends after a reliability and economics bake-off, not the only copy.
- IPFS does not encrypt content by default; CIDs and DHT metadata can be public. Encrypt before adding content to a public content-addressed network.
- Blockchain holds only optional hash/Merkle-root timestamp receipts, public rights attestations or settlement state — never private media, transcripts, embeddings, keys or personal memory.

**AI retrieval boundary:** search/indexing happens in an encrypted user-controlled domain. Only the exact selected chunks are decrypted for an authorized inference task, ideally in a short-lived isolated process or local device. Plaintext context is minimized, logged only by reference/hash, and erased from transient memory after use. Conventional vector search/LLM inference over ciphertext is not automatically possible; do not promise perfect encrypted semantic search without a specified cryptographic construction and measured performance.

**Storage priority:** confidentiality, recoverability and verified restore > headline storage capacity. A single 100 PB vendor claim is not a recovery plan.

### Plane D — Inference & Agent Fabric

Reuse one common agent control plane; do not create a second scheduler or memory graph.

- Goal Authority: user-approved parent goal and bounded workstream DAG.
- Event ledger: append-only task/event/decision records with source, timestamp, actor and integrity hash.
- Scheduler: bounded queue, leases, fencing, retries, deadlines, cancellation and backpressure.
- Capability broker: short-lived, task-bound permissions; least privilege; revoke support.
- Inference gateway: provider-neutral model routing, local/private/cloud lanes, quotas, model provenance and cost limits.
- Context compiler: retrieves only source-linked chunks required for a task.
- Worker sandbox: isolated filesystems, process/network limits, no host secrets, allowlisted egress.
- Independent evaluator: separate workspace and test authority.
- Integrator: one serialized writer and a small number of summary PRs.
- Out-of-band STOP supervisor: independent from models/agents and capable of revoking credentials, stopping dispatch and denying egress.

**Agent roles (logical roles, not a claim that they already run):**
1. Wallet & transaction-intent builder — no signing key.
2. Policy/risk reviewer — decodes and evaluates proposed transactions.
3. Solana/CCTP route researcher — reads supported assets, networks, fees and finality.
4. Flashloan strategy researcher — read-only venue/lender/market evidence.
5. Exact simulation/economic evaluator — independently rejects non-atomic or uneconomic routes.
6. Memory ingestion/indexing worker — only user-selected content and scoped read rights.
7. Encryption/storage auditor — key lifecycle, restore tests, metadata leakage.
8. Inference optimizer — route and benchmark approved model/runtime combinations.
9. Product/media/ads workers — operate only on licensed assets and approved accounts.
10. Security evaluator — adversarial tests, prompt injection, key and permission boundaries.

Do not deploy 1000 concurrent agents first. Begin with a small bounded worker wave, benchmark tasks against solo execution, then increase concurrency only where accepted useful work improves.

### Plane E — DeFi, flashloan & strategy network

**Reuse `studious-pancake`. Do not start a parallel flashloan repository.**

The current `studious-pancake` README and `config/capabilities.json` report:
- supported runtime is disabled/sender-free shadow/paper; the repo is not production-ready;
- live mode is hard-denied and sender/settlement are not connected to the supported entrypoint;
- Jupiter supports sender-free discovery, not execution admission;
- MarginFi provider is fixture-only/evidence-blocked until deployed-account vectors, flashloan metas, Token-2022 behavior, IDL/source identity and human review are proven;
- circular arbitrage is shadow-ready, while other strategy paths are disabled or fixture-only.

This status is the starting truth. A flashloan opportunity graph or code file is not proof of borrow capacity, executable instructions, repayment or profit.

**Flashloan is not an ordinary personal loan.** It is an atomic transaction primitive: borrowed assets must be repaid within the same transaction, otherwise the transaction reverts. It is suitable for arbitrage, liquidation, refinance/rebalance and builder integrations — not handing a person spendable cash for days or weeks.

Proposed product:
- **DeFi Strategy Lab:** users inspect strategy candidates, simulations, risks and expected fees.
- **Verified route marketplace:** publish strategy specifications with lender, pool, mint, route, state hash, exact simulation, code revision and evaluator receipts.
- **Atomic execution adapter:** only after protocol-specific deployed-code/IDL proof, exact simulation, independent audit, safe signer separation and explicit user approval.
- **Retail capital products:** separate product/legal track; use conventional collateralized/underwritten products and licensed partners where required. Do not label ordinary credit as flashloans.

Stages: offline fixtures → sender-free data discovery → paper/shadow → exact program/IDL/account proof → local-fork adversarial simulation → devnet/testnet conformance → independent audit → limited mainnet canary with hard caps and manual approval. Current repo is not at live stage.

### Plane F — Creator Ads / X Ads competition

Do not start by cloning X Ads or scraping its audience.

**Potential differentiator:** privacy-first creator campaign network:
- advertiser defines campaign objective, budget, allowed regions and brand constraints;
- AI creates creative variants from licensed/original media;
- creators opt in to sponsor placements and attach performance evidence;
- audience measurement starts from first-party, consented events and aggregate reporting;
- optional USDC settlement for creator payouts after approved deliverables;
- fraud controls detect fake views/clicks and duplicated attribution;
- campaign budget and payout rules are transparent and auditable.

Start as a campaign operating tool for a small creator cohort, not a global open ad exchange. X Ads already has campaign management, line items, budgets, targeting and analytics APIs; its API access requires application and approval. Compete on creator supply, privacy, cross-channel workflow and transparent payout — not by copying its core system or acquiring data without consent.

### Plane G — Music & social media product

Music Waves remains downstream of the rights and creator infrastructure:
- only original, user-owned or licensed audio/stems;
- provenance and derivative-use rights recorded before generation;
- audio QA, creative preview and user approval;
- official platform upload APIs and their scopes/quotas;
- independent catalog licensing and royalty accounting before an independent streaming service.

## 3. Which repo owns what

| Repository | Canonical responsibilities | Must not become |
|---|---|---|
| `miniature-infrence` | Goal control, agent runtime, inference gateway, context/memory interfaces, policy/evaluator, encrypted-vault orchestration and product shell | A duplicate market/trading graph or second financial execution authority |
| `studious-pancake` | Solana/DeFi market research, RepoIntel, venue/lender evidence, flashloan planning, simulation and paper/shadow strategy lifecycle | The general user memory store, media platform, general-purpose agent scheduler or unrestricted custody signer |
| External adapters | Phantom, CCTP, storage providers, SoundCloud/YouTube/TikTok/X Ads | Directly trusted authorities; every adapter is versioned, permissioned and replaceable |

Use stable APIs and immutable evidence receipts between repos. Do not copy entire graphs or introduce another universal event/task/memory store.

## 4. Priority order — maximize reuse and reduce risk

### P0 — Trust foundation
1. Define one identity, capability-grant and audit schema shared by all modules.
2. Define TransactionIntent and wallet-policy interface; test decode/simulation/approval without sending.
3. Define encrypted blob + key-envelope + chunk manifest contract and recovery/restore test.
4. Define event/task ledger and bounded worker scheduler interface.
5. Preserve out-of-band STOP and human approval for high-impact actions.

### P1 — First useful end-to-end product
1. Connect the existing Phantom wallet through official dApp integration in a local prototype; read public address only after user permission.
2. Prepare a small USDC/SOL transfer on devnet first; display all details, require Phantom signature, and verify confirmation.
3. Build local encrypted Memory Vault import for a user-selected folder and ChatGPT export; no broad disk crawl.
4. Retrieve selected encrypted memory chunks into a controlled inference request; prove deletion/retention behavior.
5. Add route comparison and CCTP devnet/test harness only for currently supported exact routes.

### P2 — Web3 evidence and agent-assisted finance
1. Reconcile current `studious-pancake` main/PR state and capability contract.
2. Promote one lender integration only when deployed program identity, IDL, accounts, callback/repayment semantics and simulation evidence pass.
3. Build an adversarial paper/shadow strategy lab, never assuming positive profit.
4. Add separate capped agent wallet only after wallet policy, signer isolation and audit pass.

### P3 — Growth and business
1. Creator campaign manager with original/licensed assets.
2. SoundCloud/YouTube/TikTok connectors with OAuth and required app approvals.
3. Creator rewards/payouts over supported stablecoin rails.
4. Music Waves discovery feed and artist onboarding.
5. Privacy-first ads marketplace, beginning with opted-in first-party audiences.
6. Independent catalog/streaming only after music licensing and royalty accounting.

## 5. Non-negotiable acceptance gates

- No secret phrase/private key ever enters ChatGPT, model context, repository, log, analytics or agent environment.
- All wallet transactions are unsigned until decoded, simulated, policy-approved and signed in the user's wallet or separately approved policy-limited signer.
- Exact token mint and program identity are allowlisted; token display name/symbol is never sufficient.
- A recipient, chain or asset change invalidates prior approval.
- Cross-chain routes show finality mode, supported chain/token pair, fee and irreversible failure modes.
- Memory files are encrypted before leaving the user's trusted device/domain.
- Root key recovery is tested, but the platform cannot silently recover or exfiltrate it.
- Public blockchain stores no private plaintext or personal transcript.
- Every agent is sandboxed and has short-lived capability grants, resource/network limits and revocation.
- Evaluator is independent from implementation workers.
- STOP works even if the LLM, coordinator, browser or task queue is compromised.
- All real asset transactions, account modifications, public publishing and cloud spend require explicit action-specific approval.
- Security review includes malicious files, prompt injection, compromised connector, malicious dependency, RPC spoofing, phishing and transaction simulation mismatch.

## 6. Important technical truths

1. **A blockchain does not encrypt files.** Use client-side authenticated encryption and store ciphertext off-chain.
2. **IPFS is not private by default.** Content may be fetched by anyone who knows its CID; public DHT metadata can expose CIDs/providers. Encrypt before upload.
3. **No single storage provider is a disaster-recovery strategy.** Keep independent copies and regularly test full restore.
4. **Full semantic search over ciphertext is not free.** Use client-side/local indexes or controlled decryption of selected chunks; advanced encrypted computation requires a separate protocol and performance evaluation.
5. **Phantom is a signer, not a universal cross-border bank.** On/off-ramp, supported network, recipient wallet and legal availability are distinct.
6. **Fast cross-chain is not identical to strongest finality.** Show the trade-off per route.
7. **Flashloans are same-transaction capital, not consumer personal credit.**
8. **Token count and number of agents are not product value.** Optimize approved successful tasks, safe transfers, recovered data and creator outcomes.

## 7. Decisions still required before implementation

- Which exact first use-case gets implementation priority: wallet/payment assistant or encrypted Memory Vault. Both can share P0.
- Which chains/assets are in first transfer scope (initial candidate: Solana USDC only, then supported CCTP routes).
- Local-first versus selected cloud storage providers and the chosen key/recovery model.
- Local inference baseline versus approved remote model providers and actual compute budget.
- One permitted sandbox, operating system, and worker concurrency cap.
- For DeFi: which one lender/strategy receives evidence qualification; no blanket promotion of all providers.

**Recommendation:** begin with the shared Trust Foundation, then the Phantom-connected, user-signed Solana USDC payment flow and encrypted Memory Vault. Keep `studious-pancake` sender-free while independently qualifying one flashloan path. Ads/creator economy becomes the growth layer after wallet, identity and rights controls work.

## 8. Operational status

This is a design document only. No swarm workers were launched, no transaction was created/signed/submitted, no wallet was connected, no memory files were read, no model/GPU started, no flashloan executed and no paid API or cloud resource used.

## 9. Repository evidence checked

- `BobIvans/studious-pancake` main README at review time: product explicitly not production-ready; supported launcher is disabled/sender-free paper/shadow; live hard-denied.
- `config/capabilities.json`: Jupiter is sender-free discovery; MarginFi is fixture-only; strategy status is explicit by capability.
- `docs/web3-market-scale/design-input/29_FLASHLOAN_FUNDING_AND_CAPACITY_RU.md`: lender reserve capacity is not inferred from TVL; exact amount-specific net economics and atomic debt closure required.
- `BobIvans/miniature-infrence` PR #127/#131: inference dispatch remains disabled; design-only control architecture and explicit owner approval.

## 10. Official documentation starting points

- Phantom dApp integration: https://docs.phantom.com/solana/integrating-phantom
- Phantom transaction signing: https://github.com/phantom/docs/blob/master/getting-started-with-solana/sending-a-transaction.md
- Phantom wallet security guidance: https://help.phantom.com/articles/security-tips-for-phantom-users-13515761228051
- Phantom KMS and agent wallets: https://docs.phantom.com/phantom-mcp-server/how-kms-works
- Solana transaction mechanics and atomicity: https://solana.com/developers/docs/core/transactions
- Solana wallet signatures: https://solana.com/developers/docs/core/wallets
- Solana verify-address guidance: https://solana.com/developers/docs/tools/security
- Circle CCTP supported chains: https://developers.circle.com/crosschain-transfers/supported-blockchains
- Circle CCTP finality/attestation timing: https://developers.circle.com/cctp/concepts/finality-and-block-confirmations
- IPFS privacy and encryption: https://docs.ipfs.tech/concepts/privacy-and-encryption/
- AWS S3 client-side encryption: https://docs.aws.amazon.com/amazon-s3-encryption-client/latest/developerguide/client-server-side.html
- AWS KMS data keys/envelope encryption: https://docs.aws.amazon.com/kms/latest/developerguide/data-keys.html
- X Ads API access: https://docs.x.com/x-ads-api/getting-started/step-by-step-guide
- X Ads campaign management: https://docs.x.com/x-ads-api/campaign-management

External documentation and protocol support must be rechecked at implementation time. The links do not constitute a security audit, legal opinion or guarantee of availability.


## 11. Wealth custody, tax residency and creator economy

See [Wealth Custody, Tax Residency & Creator Economy](../finance/WEALTH_CUSTODY_TAX_AND_CREATOR_ECONOMY_RU.md) for a fact-checked comparison of UAE/Latvia/Singapore/Switzerland, Phantom custody separation, DAC8/CARF and the rights-first Russian-language creator-enterprise concept.

## 12. Reusable X and memory prompts

See [Krypton — X Growth & Universal Memory Prompt Pack](../prompts/X_AND_MEMORY_PROMPTS_RU.md) for source-grounded memory ingestion, architecture reconciliation, X growth and creator campaign prompts.


## 13. Voice-first accessibility, Smart Pillow and Pure Steel Water/Coffee

Three connected product specifications have been added:
- [Voice-First Accessibility & Inclusive Advertisement](../accessibility/VOICE_FIRST_ACCESSIBILITY_ADS_WORKFLOW_RU.md) — voice-to-intent, safe desktop automation, recording controls and consent-based ad production.
- [Smart Pillow & Sleep / Oral Microbiome Research](../health/SMART_PILLOW_SLEEP_ORAL_MICROBIOME_RND_RU.md) — separate sleep sensing, hygiene proxies and saliva sampling/assay.
- [Pure Steel Water & Coffee Station](../products/PURE_STEEL_WATER_COFFEE_STATION_RU.md) — modular filtration/coffee circuit, full wetted BOM and material/particle testing.


## 14. Multi-device capture, creator studio and AI assignment bridge

The unified workflow for Phantom, Spotify/TikTok boundaries, synchronized multi-device recording, encrypted media storage, transcription/translation, English learning, Google AI Studio, Gemini, DeepSeek, ChatGPT export and GitHub assignments is specified in [KRYPTON_MULTIDEVICE_CAPTURE_CREATOR_AI_WORKFLOW_RU.md](KRYPTON_MULTIDEVICE_CAPTURE_CREATOR_AI_WORKFLOW_RU.md).
