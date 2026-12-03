# Krypton Market-of-Markets — Federated Market Fabric and Android Companion

**Статус:** PROPOSED / documentation-only / Draft PR.  
**Дата:** 2026-12-03.  
**Владелец:** Miniature Inference — Krypton product, directory projection, device companion and task orchestration.  
**Web3 market-data owner:** Studious Pancake — existing source catalog, market identity, observations and read-only evidence.  
**Parent:** Miniature PR #73 — Laya Task Language, Memory and governed agents.

## 1. Product intent: a real Market-of-Markets

Krypton Market-of-Markets is one discovery, comparison and orchestration surface across independent markets. It is not a new exchange, broker, clearing house, universal orderbook or claim that all offers are executable or interchangeable.

The product should let a user discover and compare:

1. **AI inference markets:** hosted models, API providers, local models, routing and context limits.
2. **Compute markets:** GPU/CPU instances, accelerator-hours, bare metal, cloud credits and qualified local nodes.
3. **Storage and data markets:** databases, object storage, vector/search services, public datasets, licensed feeds and RPC providers.
4. **Developer markets:** coding agents, skills, MCP tools, IDE integrations, CI/test services and automation components.
5. **Web3 markets:** chains, DEX venues, pools, orderbooks, routers, lending/flash-capital protocols, assets and network fees.
6. **Creator/media markets:** audio/video tools, music production, editing, stock/licensed assets, distribution and creator services.
7. **Funding and capital programmes:** grants, vouchers, compute credits, accelerators, loans and equity opportunities, each with a separate legal/economic type.
8. **Customer-demand markets:** tasks, RFPs, bounties, service requests and customer workspaces.

The global interface may show all configured domains, but it must preserve the identity, rules, units, source quality, permissions and settlement model of every underlying market.

### Product promise

**Discover → verify → compare → plan → execute an approved task → evaluate → report.**

A listing is not a quote. A quote is not a fill. A market observation is not an executable route. A paper simulation is not live liquidity. A grant listing is not an award. A provider promo credit is not cash or revenue.

## 2. Federation, not duplicate registries

Krypton consumes canonical registries owned by their domain systems and produces a versioned cross-domain directory projection.

| Domain | Canonical owner | Krypton integration |
|---|---|---|
| LLM/API providers, inference endpoints and local models | Miniature provider/capability owners | Read provider manifests, price/availability receipts and model capabilities |
| GPU/CPU and node inventory | Miniature Compute OS / node admission | Read qualified device profiles, capacity and cost evidence |
| Usage, credits and internal budgets | Miniature cost/usage ledger | Separate paid cash, promotional credits, sponsored usage and internal limits |
| Storage/search services | Miniature capability/provider registry | Read capacity, price units, region, retention and API contracts |
| Web3 assets, chains, venues, pools and observations | Studious market/asset/provider owners | Read-only adapter over existing source catalog, market graph, observations and RepoIntel |
| Agent skills/MCP tools | Miniature capability registry and approved tool manifests | Read capability, permissions, version, tests and lifecycle state |
| Music/media inputs and creator services | Laya/media subsystem and licensed providers | Selected files and provider-authorized asset metadata |
| Grants/funding opportunities | Funding tracker owner | Opportunity records with eligibility, deadline, source and verification date |
| Customer offers/RFPs | Krypton workspace/marketplace owner | User-created listings with explicit terms and consent |

Do not create a second asset registry, market-state store, Web3 source catalog, quote engine, scheduler, task ledger, provider cost ledger or repository graph. The Market Fabric is a **federated index and policy-aware presentation/API layer** over existing owners.

## 3. Separate the four core record types

Different markets do not share one universal price or execution schema.

### 3.1 Directory entry

A relatively stable description of a provider, venue, dataset, model, device class, skill, grant programme or marketplace.

Suggested versioned contract fields:

~~~json
{
  "schema": "krypton.market-directory-entry.v1",
  "entry_id": "stable-domain-owned-id",
  "domain": "compute|inference|data|developer|web3|media|funding|demand",
  "entity_type": "provider|venue|product|service|dataset|model|skill|programme|marketplace",
  "canonical_owner": "miniature|studious|external-provider",
  "canonical_ref": "domain-owner-reference",
  "display_name": "Human-readable label",
  "regions": [],
  "access": {
    "state": "verified|limited|key-required|host-required|unverified|unavailable",
    "auth_type": "none|user-key|oauth|hosted-account|local-only|unknown",
    "quota_ref": null
  },
  "commercial_terms": {
    "pricing_model": "free|usage|subscription|quote|credit|grant|unknown",
    "currency": null,
    "unit": null,
    "price_ref": null
  },
  "rights": {
    "license_ref": null,
    "redistribution": "allowed|restricted|unknown",
    "commercial_use": "allowed|restricted|unknown"
  },
  "evidence": {
    "source_urls": [],
    "checked_at": null,
    "source_sha256": null,
    "verification_state": "unverified"
  },
  "lifecycle": "candidate|experimental|active|quarantined|dormant|archived"
}
~~~

Null and unknown are meaningful. Do not silently coerce them into zero, false or free.

### 3.2 Offer/listing

A commercial or capability offer from a provider or marketplace. It must state what is being offered, who offers it, where it is available, how it is priced and which terms apply.

Examples: one GPU SKU, a model API endpoint, a music distribution service, a data subscription, a grant call, a developer bounty or a customer request.

A listing may be stale or unverified. It is not a binding quote unless the provider issues a time-limited quote with terms.

### 3.3 Quote or observation

A time-bound price, capacity or market-state observation with source, timestamp, currency/asset, unit, quote ID, expiry, freshness and quality state.

Only compare compatible units and like-for-like scopes. Keep quoted price, estimated total cost, fees, tax, egress, storage, energy and settlement costs separate. Missing values stay UNKNOWN.

For Web3, keep discovery metadata, raw on-chain state, decoded observations, router quotes and amount-specific route evidence distinct.

### 3.4 Intent and execution receipt

An intent expresses what a user would like to do. An execution receipt records what an authorized system actually did.

- A TaskIntent may reserve a compute budget or submit a coding job.
- A SpendIntent may request a payment review.
- A TradeIntent or BorrowIntent is not allowed to become a signer action merely because a model emitted it.
- A result must include a verified external/provider receipt before being marked complete.

The Market Fabric itself does not hold user funds, sign transactions, clear trades, custody assets or lend money.

## 4. Discovery and comparison workflow

Every discovered entry follows a typed lifecycle:

**DISCOVERED → SOURCE_CHECKED → TERMS_CHECKED → SCHEMA_CHECKED → EVIDENCE_VERIFIED → COMPARABLE → AVAILABLE_FOR_APPROVED_USE**

Alternative states include UNVERIFIED, LIMITED, STALE, RESTRICTED, BLOCKED, DUPLICATE, QUARANTINED and ARCHIVED.

### Admission pipeline

1. Discover a candidate from an official/provider source or user-submitted listing.
2. Resolve canonical identity and reject aliases/duplicates.
3. Capture primary source URL, exact version, checked timestamp and evidence hash.
4. Verify access method, quotas, pricing, licence, terms and redistribution rights.
5. Validate its schema and typed units.
6. For quotes/observations, validate timestamp, generation, completeness and expiry.
7. Compare only with candidates in the same comparison class and unit.
8. Show missing evidence and incompatibilities to the user.
9. Expose eligible entries to task planning; actual side effects remain controlled by the relevant owner and approval policy.

### Ranking

Hard eligibility gates run before ranking. Then use category-specific metrics, for example:

- Inference: quality on the user's task class, latency, context limit, data policy and cost per accepted result.
- Compute: exact GPU/SKU, measured workload performance, availability, region, storage/egress, runtime and full landed cost.
- Data/API: freshness, completeness, schema stability, quota, retention, redistribution rights and outage rate.
- Agent skills: capability coverage, deterministic test evidence, permission scope, reliability and maintenance burden.
- Web3: verified identity, market/source completeness, freshness, fees, depth, unit semantics and explicit execution qualification.
- Funding: eligibility fit, deadline, eligible cost, co-financing, reimbursement timing and award status.
- Media: rights/territory, provider terms, output quality, render cost and accepted destination.

Do not assign a single cross-domain best-market score. Explain the decision criteria and show non-comparable fields separately.

## 5. Agent swarm for the Market Fabric

Use existing Miniature Task DAG, EventStore, scheduler, worker, memory and evaluator. No new swarm scheduler.

| Agent | Job | Access |
|---|---|---|
| Market coordinator | Convert goal into bounded market-specific subtasks | Plan only |
| Discovery agent | Search approved sources and user-selected providers | Read-only |
| Identity resolver | Deduplicate provider/venue/product/market identities | Read-only; propose changes |
| Terms and rights reviewer | Inspect pricing, licence, region, quotas and redistribution | Read-only |
| Quote/data verifier | Validate schema, timestamp, unit, completeness and expiry | Read-only |
| Comparator | Compare within typed domains and expose trade-offs | Read-only |
| Music/media analyst | Analyze only user-selected audio/video or an explicitly started visible capture | Selected media only |
| Implementer | Add admitted code/docs changes in isolated worktree | Scoped paths |
| Independent evaluator | Re-run tests and verify receipts | Read-only candidate artifacts |

Every child task inherits its parent budget, permissions and expiry. Workers cannot grant permissions, create external accounts, purchase services, trade, borrow, publish or merge. One serialized integration writer remains authoritative.

## 6. Android Companion Node — role and limits

The Android phone is an **edge companion**, not the central server, not a shared-memory motherboard and not a GPU cluster node.

### Phone responsibilities

- Voice/text task intake and task status.
- User-selected audio/video file import.
- User-initiated visible microphone capture where supported.
- Local preview, redaction and transcript correction.
- Small encrypted queue of approved task artifacts and metadata.
- Sync of hashes, summaries, embeddings and selected file chunks to the user's authorized storage.
- Optional playback controls and media-analysis task submission.
- User-visible network/data/battery usage and pause/stop/delete controls.

### Server responsibilities

- Central Memory and task ledger.
- RepoIntel graph retrieval and PR aggregation.
- AI agent orchestration, coding and independent evaluation.
- Large-model inference and video rendering.
- Market adapters, provider comparison and evidence collection.
- Long-term encrypted storage and policy enforcement.

Do not dispatch a large agent swarm onto Android 6. The phone submits small tasks and selected artifacts; the server or qualified compute nodes run the agents.

## 7. Android 6 / Chrome compatibility

**Important platform fact, checked 2026-12-03:** Google's current Chrome help lists Android 10+ for Chrome installation/update. Chrome 106 was the last Chrome release supporting Android 6; Chrome 107 moved the minimum to Android 7.0. Android 6 therefore cannot be treated as a current, security-supported Chrome client.

### Compatibility policy

- **Modern production companion:** target a currently supported Android platform and current browser/app security baseline.
- **Android 6 lab compatibility:** optional best-effort, isolated prototype for non-sensitive, user-selected media import and a read-only status screen only.
- **No wallet/payment/signing/auth secrets:** never store seed phrases, private keys, payment credentials, passkeys, recovery codes, provider API keys or customer secrets on Android 6.
- **No privileged browser automation:** do not rely on outdated Chrome extensions, injected JavaScript bridges, private browser stores or untrusted WebViews.
- **No production OAuth session:** do not use Android 6 as the authentication authority for high-value accounts.
- **No claim of support** until the exact handset model, CPU/ABI, RAM, storage, patch level, browser version, TLS behavior and app package have been tested.

A modern native client may be engineered with an older minimum API only if dependency and cryptographic compatibility are independently proven; this does not restore OS/browser security support. Prefer a new or maintained device for account, wallet and business operations.

Android security references:
- https://support.google.com/chrome/answer/95346
- https://support.google.com/chrome/answer/95414
- https://developer.android.com/privacy-and-security/security-best-practices

## 8. Shared memory is encrypted synchronization, not shared RAM

Physical RAM cannot simply be pooled across an Android handset and remote servers as one coherent, low-latency memory space. The phone OS also sandboxes application memory. A mobile device may contribute **data and cache**, not arbitrary addressable RAM.

### Memory synchronization model

- Canonical records remain in Miniature's existing Memory owner.
- Android keeps a bounded local cache of records the user is authorized to access.
- Each artifact is content-addressed with SHA-256 and has a schema/version, source, timestamp, language, retention class and consent scope.
- Sync uses encrypted chunks over authenticated outbound TLS; index/vector updates are rebuildable.
- Offline writes are queued with idempotency IDs and reconcile against current server versions.
- Conflicts are versioned and surfaced, not silently overwritten.
- User can inspect what is cached/synced and clear local copies.
- Keys are not embedded in APK, transcript, log or model prompt.
- Raw media retention is separate from transcripts, embeddings and compressed summaries.

The phone may share approved context packets, file chunks and cache artifacts with the server. It must not expose arbitrary process memory, browser storage, clipboard history or device-wide files.

## 9. Music and audio agent workflow

Music agents should listen only to the track or input the user selects, or to a visibly started and explicitly permitted recording session.

### Allowed workflow

1. User chooses a local music file or presses Start listening with a visible status indicator.
2. Laya explains what is captured, where processing occurs and whether upload is required.
3. Audio is segmented and assigned an artifact hash and timestamps.
4. Separate agents may analyze:
   - speech versus music regions;
   - tempo/BPM, beat grid and broad structure where the selected model supports it;
   - language and speech transcript where speech is present;
   - mood/instrumentation descriptors as uncertain model outputs;
   - mix/master quality signals and clipping/noise checks;
   - licensing/provenance metadata supplied by the user.
5. Results remain attributed to model/version and confidence; the user reviews them.
6. Optional outputs: song brief, timestamped chapter markers, lyric draft from the user's own text, video storyboard, subtitles and creator export draft.

### Prohibited defaults

- No continuous hidden microphone or ambient recording.
- No recording bystanders without an appropriate legal basis and informed consent.
- No silent upload of the phone's music library or DRM-protected streams.
- No copying/rebroadcasting a track or removing DRM.
- No claim that an AI-generated music description identifies a song with certainty.
- No automatic public posting or ad spend.

The first version can analyze user-owned or licensed files and generate original derivative production briefs. Any music-identification provider or commercial catalogue integration needs its own API, licence and privacy review.

## 10. Residential 5G network connector

The phone may use its own mobile 5G connection for its own authorized Krypton traffic:

- outbound HTTPS/WebSocket or a private authenticated tunnel from the phone to the user's own control plane;
- mutual authentication, device revocation, per-device scope and short-lived credentials;
- bandwidth/data caps, retry limits, offline queue and user-visible metering;
- allowlisted destinations, DNS/TLS validation and no arbitrary inbound listener;
- no secrets in URLs, logs or task transcripts.

**Not included:** an open proxy, residential proxy pool, IP rotation service, third-party traffic relay, traffic resale or hiding other users' traffic behind the subscriber's mobile IP. This protects the user from unknown traffic and abuse attributed to their connection.

A mobile carrier may use CGNAT or change the device address, so inbound port forwarding to the handset is not a reliable design. The phone should initiate an outbound authenticated connection. The fact that a request exits through the phone's 5G IP does not authorize relaying unrelated customer or agent traffic through it.

If the product later needs provider egress in multiple regions, use contracted cloud/provider egress and comply with provider terms; do not disguise it as a phone memory-sharing feature.

## 11. Edge node API sketch

The following is a proposed contract, not an implemented API:

~~~json
{
  "schema": "krypton.edge-node.v1",
  "device_id": "revocable-random-id",
  "platform": {
    "os": "android",
    "api_level": 23,
    "browser": "legacy-or-current",
    "app_version": "0.1.0"
  },
  "capabilities": {
    "voice_capture": "user_initiated_only",
    "selected_media_import": true,
    "music_analysis": "server_assisted",
    "local_llm": false,
    "gpu_compute": false,
    "memory_cache_bytes": 0
  },
  "network": {
    "transport": "outbound_tls",
    "network_type": "5g|wifi|unknown",
    "proxy_relay": false,
    "third_party_egress": false
  },
  "policy": {
    "capture_visible": true,
    "consent_scope": "per_task",
    "remote_control": false,
    "wallet_access": false,
    "payment_access": false,
    "signing_access": false
  }
}
~~~

Never trust client-reported platform/capability values without server-side attestation or measured compatibility. Treat API level 23 as a legacy compatibility signal, not a security certification.

### Minimal endpoint model

- POST /edge/v1/enroll-intent — create a revocable enrollment proposal; no secrets are returned in a task prompt.
- POST /edge/v1/artifacts/manifest — submit metadata/hash for explicitly selected artifacts.
- PUT /edge/v1/artifacts/chunk/{artifact_id} — upload authorized encrypted chunks.
- GET /edge/v1/tasks/assigned — retrieve tasks within the device's capability and user scope.
- POST /edge/v1/tasks/{task_id}/receipt — send status and artifact references.
- POST /edge/v1/device/revoke — revoke device credentials and stop sync.

No endpoint returns wallet keys, private account data or arbitrary shell commands. Authentication and device revocation are server-owned.

## 12. Implementation sequence

### P0 — Market Fabric contracts

1. Freeze MarketDirectoryEntry, Listing, Quote/Observation and Intent/Evidence schemas.
2. Inventory existing Miniature provider/capability/cost owners and Studious market/source/observation owners.
3. Build read-only federated directory projection; no duplicate source catalog or data plane.
4. Implement typed category comparisons and explicit UNKNOWN/stale/limited states.
5. Add provenance and source-terms review to every listing.

### P1 — real data, narrow vertical

1. Begin with public/approved AI-provider, GPU SKU, storage and data-source listings.
2. Attach official price/terms timestamps and region/availability evidence.
3. Connect Studious Web3 export only after its existing CI/contract gates and current SHA are verified.
4. Display discovery vs verified quote vs executable evidence as distinct states.
5. No automated trade/payment/borrow.

### P2 — Android companion

1. Build modern supported Android client first.
2. Create a legacy Android 6 capability test matrix; keep it non-sensitive and read-only.
3. Implement local selected-media intake and upload preview.
4. Implement memory cache/sync with hashes, encryption, quota and user delete controls.
5. Add outbound device connection and per-device revocation.
6. Measure CPU, RAM, thermal, battery, mobile data and offline recovery.

### P3 — audio/music workflow

1. Selected file import and visible capture.
2. Audio segmentation and metadata extraction.
3. Music/speech analysis agents with confidence and model provenance.
4. Evidence-linked media timeline and private preview.
5. Human approval for export/publication.

### P4 — SaaS product

1. Multi-tenant workspaces and role-based permissions.
2. Per-customer market lists and saved comparisons.
3. Usage ledger with tokens, GPU, storage, transfer and provider fees.
4. Customer-submitted offers and RFPs with anti-fraud moderation.
5. Vendor API and licensing agreements before commercial redistribution.
6. Service-level, support, retention, data residency and incident response policies.

## 13. Acceptance and stop conditions

- No duplicate canonical registry, quote engine, scheduler, memory database, Web3 market graph or financial ledger.
- All directory records include canonical owner/ref, source, timestamp and typed access/rights state.
- Comparisons show only comparable units and scopes.
- Stale/missing/unknown data remains visible and never becomes zero/free/verified.
- Web3 discovery data never becomes an executable edge without the existing market-specific qualification process.
- Android 6 is clearly marked legacy and cannot hold high-value credentials or receive privileged production actions.
- Audio capture is selected or visible, user initiated, scoped and deletable.
- Android memory sharing transfers authorized encrypted artifacts, not physical RAM or arbitrary process memory.
- 5G connector only makes outbound authenticated connections for the user's own tasks; no residential proxy/relay/rotation/resale.
- Server agents have bounded task scope, budgets, leases, stop controls and independent evaluation.
- Payments, wallet signing, live trading, loans, flashloans, publishing and account creation remain outside this PR.
- A customer-visible offer cannot be published without rights, price, service scope and terms evidence.
- No claim of a live marketplace, production Android support, music recognition, measured memory pooling, 5G proxy service or runtime execution until independently implemented and verified.

## 14. Existing canonical source references

Miniature:
- PR #71 — Krypton unified architecture: https://github.com/BobIvans/miniature-infrence/pull/71
- PR #73 — Laya Task Language: https://github.com/BobIvans/miniature-infrence/pull/73
- PR #32 — Laya Desk: https://github.com/BobIvans/miniature-infrence/pull/32
- PR #72 — Windows PC capture/local STT: https://github.com/BobIvans/miniature-infrence/pull/72
- PR #70 — selected Chrome/media import: https://github.com/BobIvans/miniature-infrence/pull/70
- Agent shell design: https://github.com/BobIvans/miniature-infrence/blob/main/docs/architecture/MVP_SHELL_DESIGN.md

Studious:
- Existing Web3 source catalog: https://github.com/BobIvans/studious-pancake/blob/main/src/market/source_catalog.py
- Existing market observations/watermarks: https://github.com/BobIvans/studious-pancake/blob/main/src/market/observations.py
- Market source/orderbook guide: https://github.com/BobIvans/studious-pancake/blob/main/docs/web3-market-scale/design-input/03_DATA_AND_ORDERBOOKS_RU.md
- Read-only RepoIntel/MCP producer work: PR #700/#702/#703/#723
- Web3 strategy intelligence: PR #717

## 15. Non-goals of this PR

This is a product/architecture and data-contract proposal. It does not implement a live marketplace, exchange, broker, payment processor, residential proxy, Android APK, current Chrome support for Android 6, cross-device physical RAM pooling, always-on listener, music recognition system, wallet/signer, flashloan executor, provider account, customer billing or automatic publication.

No user traffic is relayed through the Android 5G IP, no secrets are stored on the handset, and no market transaction is sent. Keep Draft until narrow implementation slices are separately assigned, tested and reviewed.
