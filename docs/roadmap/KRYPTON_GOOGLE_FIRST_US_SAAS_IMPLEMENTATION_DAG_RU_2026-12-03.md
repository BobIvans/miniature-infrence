# Krypton — Google-first US SaaS implementation DAG

**Date:** 2026-12-03  
**Status:** IMPLEMENTATION PLAN / DRAFT ONLY / NO PROVIDER ACTIVATION  
**Product direction:** Google-first personal-data beta; US commercial market after verification and security gates  
**Parent architecture:** Miniature Inference PR #21; issue #36 (single Krypton control plane)  
**Related workflow:** issue #35 (durable capture → memory → automation)  
**Canonical payment owners:** Miniature issues #22 and #31; Studious Pancake issue #725  
**Repository:** BobIvans/miniature-infrence  
**This PR changes documentation only. It does not create Google OAuth credentials, connect an account, import user data, run a payment, enable a browser agent, provision compute or merge code.**

---

## 1. Executive decision

Build the first implementation around **one personal Google account and user-selected Google data**, with a local-first import path. Treat this as a personal development/beta workspace, not a public multi-customer SaaS launch.

The first user-visible outcome is:

1. Download a selected Google Takeout archive manually.
2. Import it into a local encrypted Krypton Personal Workspace.
3. Preserve original bytes, hashes, source IDs, timestamps and parser provenance.
4. Search the imported data through the existing canonical memory owner (Miniature issue #25).
5. Add Google OAuth incrementally for explicitly selected data sources, using the narrowest available scopes.
6. Only later, after Google's applicable verification and security-assessment gates, expose restricted Google data access in a hosted US SaaS.

**No Google account password, browser cookie, session cookie, app password or credential scraping.** Google data access is via user-selected exports or approved OAuth/API flows only. Browser automation is an explicitly granted UI capability, not a substitute for Google APIs.

## 2. Canonical ownership — no duplicate systems

| Capability | Canonical owner | This workstream must do |
|---|---|---|
| Krypton product and integration registry | Miniature PR #21 | Add the Google-first sequence and commercial boundary |
| One API, control plane, task DAG, scheduler, workers and evaluator | Miniature issue #36 / Task 001 / PR #10 | Add typed adapters; do not make a second scheduler or gateway |
| Durable source capture and recovery | Miniature issue #35 / media issue #23 | Reuse its manifests, segmented artifact and recovery contracts |
| Google/ChatGPT/DeepSeek import and retrieval | Miniature issue #25 | Add Google parsers and source adapters to the existing memory owner |
| Voice/desktop and browser-session permissions | Miniature issue #24; Laya PR #32 | Add only scoped, visible browser controls |
| Provider price/usage evidence | Miniature issue #22 | Record AI/API/storage/network costs in the one cost ledger |
| Spend intent and fee routing | Miniature issue #31 | Reuse typed SpendIntent, approvals and provider routing |
| On-chain invoice/token identity verification | Studious issue #725 | Verify exact chain/mint/amount/recipient/reference/finality |
| Repository code intelligence | Studious RepoIntel / Miniature PR #16 and Studious PR #723 | Supply SHA-bound code context; do not duplicate RepoIntel |

Miniature owns account connections, source ingestion orchestration, customer-facing memory, task orchestration, provider spend and cost receipts. Studious owns canonical chain/token/payment evidence. A project-scoped API key is not a master credential: downstream workers receive short-lived task-scoped permissions only.

## 3. Product and data boundary

### Initial scope: personal only

- One owner-controlled Google account.
- One Krypton Personal Workspace and one owner principal.
- User-selected Takeout ZIPs and individually selected Drive files.
- User can inspect file list, products, sizes, date range and import plan before import.
- Gmail/Calendar API access remains separately gated by the exact OAuth scopes required.
- Local encrypted storage is the default. Do not send private content to a third-party model unless the user separately enables that provider and data route.
- No customer onboarding, cross-user sharing, collaborative workspace or public browser automation in this first wave.

### Future US SaaS scope

A public SaaS release is a separate release gate. Before accepting other people's data, implement and independently test tenant isolation, legal disclosures, data processing/vendor terms, retention/deletion, incident response, security monitoring and the exact Google verification/security assessment applicable to the selected scopes and architecture.

Do not represent the personal beta as Google-verified, production SaaS, SOC 2 certified or legally approved.

## 4. Google integration strategy and scope ladder

Use separate Google Cloud projects for development/testing and production. Keep the consent screen in Testing during personal development. Test only with the owner-controlled account. The personal-use exception described by Google can apply when the only user is the developer or a small number of personally known users; it is not a general public-launch exemption. Re-check the current testing-user and token-lifetime limits in Cloud Console before relying on them.

### Scope plan

| Phase | Google capability | Initial scope/design | Gate |
|---|---|---|---|
| G01 | Google sign-in | OIDC `openid`, `email`, `profile` only | Brand/domain configuration and correct consent disclosure |
| G02 | Selected Drive import | Google Picker + `drive.file` | Per-file user selection; avoid broad Drive access |
| G03 | Calendar read | `calendar.events.readonly` only when needed | Sensitive-scope review/verification as Google classifies it |
| G04 | Gmail read | `gmail.readonly` only when needed | Restricted-scope verification; if restricted data is stored/transmitted through a third-party server, complete the applicable independent security assessment (for example CASA) before production |
| G05 | Google Takeout | User downloads archive and selects local ZIP | No Takeout scraping, no credential automation and no assumed public Takeout API |

**Important scope distinctions:**
- `drive.file` is the preferred per-file route; show a Google Picker and process only files the user chooses or explicitly shares with Krypton.
- Do not request `drive.readonly` or `drive` for the first Drive implementation.
- Calendar read access is a separate scope request. Never request event-write, sharing or delete scopes for a read-only import.
- Gmail API scopes such as `gmail.readonly` are restricted. Do not silently add Gmail to the base sign-in consent. Keep it behind an explicit feature and production verification gate.
- If the user only needs a historical Gmail archive initially, accept a user-generated Takeout export and parse its MBOX locally instead of asking for broad Gmail OAuth.
- Scopes are requested incrementally, immediately before the user invokes the corresponding feature. Consent text names the data, purpose, retention and whether it leaves the device.

### Data-use requirements

- Use Google user data only to provide the user-facing feature they requested, consistent with Google's API Services User Data Policy and Limited Use requirements.
- No sale of Google user data, advertising profiling, data-broker enrichment or unrelated use.
- No generalized model training on imported private Google data.
- Any transfer to an AI provider requires a separate data-route confirmation, provider identification, purpose, region/retention information and a configured policy permitting the transfer.
- Revoke token and future retrieval on disconnect. Delete source objects, derived chunks, embeddings, caches and summaries according to the displayed deletion policy; preserve only the minimum non-content audit tombstone required for integrity/legal operations.
- Keep source originals immutable. Derived text, summaries, embeddings and extracted tasks always point back to the original source hash and exact item/page/message/time range.

## 5. Exact implementation DAG

Task IDs are stable work-package identifiers. A child package may start only after all hard dependencies are ACCEPTED. Documentation and offline fixtures can proceed without production Google credentials.

```mermaid
flowchart TD
  G00["G00 Google-first contract (this Draft PR)"]
  G01["G01 Takeout ZIP importer"]
  G02["G02 Personal workspace + encrypted token/source vault"]
  G03["G03 OAuth OIDC + grant registry"]
  G04["G04 Drive Picker / drive.file adapter"]
  G05["G05 Calendar read-only adapter"]
  G06["G06 Gmail restricted-scope adapter — gated"]
  G07["G07 Canonical Memory #25 adapter"]
  G08["G08 Browser Agent permission bridge"]
  G09["G09 Fixed egress + outbound policy"]
  G10["G10 US privacy/security launch gate"]
  G11["G11 Billing / payment adapters — later"]
  G12["G12 End-to-end acceptance and release packet"]

  G00 --> G01
  G00 --> G02
  G00 --> G03
  G02 --> G01
  G02 --> G03
  G03 --> G04
  G03 --> G05
  G03 --> G06
  G01 --> G07
  G04 --> G07
  G05 --> G07
  G06 --> G07
  G02 --> G07
  G03 --> G08
  G02 --> G08
  G09 --> G08
  G02 --> G09
  G07 --> G10
  G08 --> G10
  G09 --> G10
  G10 --> G11
  G07 --> G12
  G08 --> G12
  G09 --> G12
  G10 --> G12
  G11 --> G12
```

### Dependency interpretation

- G01 Takeout import can be developed first using synthetic fixtures and a manually selected ZIP. It does not need OAuth.
- G02 is the P0 storage/security substrate. G01 can use the local owner-only workspace, but must not persist to an unscoped shared store.
- G03 is identity and permission plumbing, not broad data access.
- G04/G05/G06 are distinct providers and scopes; they must not be bundled into one oversized OAuth consent.
- G07 maps all accepted source items into the one canonical memory store defined by issue #25.
- G08 is not a data scraper. It controls only explicitly selected tabs/actions and reuses issue #24 and the existing Task DAG.
- G09 allows only documented, provider-approved egress. No third-party residential proxy pool, IP rotation, geography spoofing or rate-limit bypass.
- G10 is required before public US customer data is accepted.
- G11 is later and must reuse issues #22/#31 and Studious #725. It cannot block local Takeout/memory work.
- G12 is the release evidence bundle; it is not permission to turn on production access or merge.

## 6. Draft PR work packages

Each implementation package is one narrow PR, one owner, one branch/worktree, one exact base SHA, explicit changed paths, offline tests and one independent evaluator. Do not let multiple workers edit the same OAuth, token-vault, memory or payment contract concurrently.

### G00 — current documentation PR
**Title:** `docs(krypton): define Google-first personal-data and US SaaS implementation DAG`  
**Scope:** this document only.  
**Acceptance:** DAG acyclic; package IDs unique; existing owners and no-go boundaries linked; official Google scope/verification references included.  
**Status:** DRAFT / docs-only; no runtime validation claimed.

### G01 — Takeout archive importer
**Proposed PR:** `feat(google): add safe local Google Takeout archive importer`  
**Owner:** Miniature memory intake (#25); integrate capture provenance from #35.  
**Inputs:** user-selected local ZIP; no automated sign-in or download.  
**Deliverables:**
- Archive inspection/preview for products, members, sizes, timestamps and supported formats before extraction.
- Safe ZIP extraction (path traversal rejection, symlink rejection, file-count/expanded-size/decompression-ratio caps, duplicate handling, malformed archive handling).
- Initial parsers: Gmail MBOX, Drive file metadata/exported documents, Calendar ICS/JSON where present; unsupported formats are reported, not silently skipped.
- Raw archive SHA-256, per-entry hash, source ID, import timestamp, original timestamp where available, parser/version, byte count and status.
- Local staging, atomic finalization, interrupted-import recovery and idempotent re-import.
- Source deletion/revocation manifest and export receipt.
**Acceptance tests:** malicious ZIP/path traversal; zip bomb limits; duplicate archive; truncated MBOX/ICS/JSON; malformed UTF-8; empty archive; interrupted extraction; hash mismatch; unsupported format; two imports never overwrite originals. No real personal export is committed to tests.

### G02 — Personal workspace, encrypted source vault and credential boundary
**Proposed PR:** `feat(security): add owner-only Krypton personal workspace vault`  
**Owner:** Miniature #36 control plane; reuse #25 data semantics.  
**Deliverables:** stable personal workspace ID; owner principal; OS-user ACL; encrypted-at-rest local DB/artifact storage; key separation; secret references (not secret values) in task records; token vault interface; source-level grants, retention, delete and export states; audit events.  
**Acceptance tests:** unauthorised principal denied; workspace ID mismatch denied; tampered ciphertext/hash denied; key absent/locked fails closed; deleted source excluded from retrieval; no credentials in logs, prompts, fixtures or PR artifacts. Keep the initial deployment single-owner; data model includes tenant/workspace IDs for later migration without claiming multi-tenant production readiness.

### G03 — Google OAuth / OIDC connection registry
**Proposed PR:** `feat(google): add PKCE OAuth connection and scope-grant registry`  
**Owner:** Miniature #36 identity/API boundary.  
**Deliverables:** Authorization Code + PKCE, state and nonce validation, exact redirect/origin allowlist, issuer/audience/signature/expiry validation for ID tokens, minimal OIDC sign-in scopes, incremental grants, per-account connection record, encrypted refresh-token storage, token expiry handling, disconnect/revocation, CSRF/replay protection and auditable scope history.  
**Rules:** separate dev/test and production Cloud projects; never request Gmail/Drive/Calendar scopes on sign-in; no client secrets in browser/extension; no provider token passed to an LLM or worker; refresh token only when an offline operation genuinely requires it.  
**Acceptance tests:** invalid state/nonce; redirect mismatch; wrong issuer/audience; expired or wrong-signature token; replay; missing PKCE; scope escalation; expired/revoked token; disconnect; secret redaction.

### G04 — Drive selected-file adapter
**Proposed PR:** `feat(google-drive): add Picker-scoped drive.file import`  
**Owner:** Google source adapter; memory persistence remains #25.  
**Deliverables:** Google Picker selection, per-file metadata and download/export through Drive API, supported MIME export map, resumable transfer, file-size cap, version/modified-time metadata, hash and source lineage. Use only `drive.file` for the selected-file path.  
**Acceptance tests:** file not selected/authorized denied; user revokes access; export MIME unsupported; duplicate version; changed file after selection; oversize file; transfer interrupted; API quota response; no Drive-wide list/download call. Do not request broad `drive` or `drive.readonly`.

### G05 — Calendar read-only adapter
**Proposed PR:** `feat(google-calendar): add separately consented read-only event import`  
**Owner:** Google source adapter; persistence in #25.  
**Deliverables:** separate Calendar consent, `calendar.events.readonly` only for requested event content; bounded date window; pagination/sync token handling; time-zone-preserving source representation; event ID/etag/update time; source hash and deletion handling.  
**Gate:** classify and submit the selected scope for the applicable Google verification before public availability. If only free/busy is needed, evaluate the narrower free/busy scope instead.  
**Acceptance tests:** no scope/no access; calendar access revoked; pagination; expired sync token; DST/time-zone boundary; recurring event; cancelled event; duplicate event; event updated after import. No event create/edit/delete scopes.

### G06 — Gmail restricted-scope adapter
**Proposed PR:** `feat(google-gmail): add restricted-scope read-only mail import`  
**Owner:** Google source adapter; persistence in #25.  
**Deliverables:** separate feature activation and consent; `gmail.readonly` only; read-only bounded query; pagination; MIME parsing with attachment limits; message/thread IDs; labels and timestamps; redaction before indexing; deletion/revocation handling.  
**Hard gate:** remains disabled for hosted production until Google restricted-scope verification is complete and the applicable independent security assessment is passed where restricted data is stored/transmitted by the server. For the personal prototype, prefer local Takeout MBOX first. Do not use `mail.google.com`, `gmail.modify`, `gmail.compose`, IMAP/SMTP or send-mail permissions.  
**Acceptance tests:** no grant; scope mismatch; revoked token; message pagination; malformed MIME; oversized attachment; HTML prompt injection; secrets/financial identifiers redacted; delete request; no message send/modify endpoint.

### G07 — Google source to canonical Memory #25
**Proposed PR:** `feat(memory): ingest Google Takeout and selected API sources with provenance`  
**Owner:** Miniature issue #25.  
**Deliverables:** map accepted source items into the existing canonical source/chunk/retrieval contracts; preserve archive/file/message/event ID, original timestamp, source SHA/item hash, import timestamp, parser/provider version, grant ID, sensitivity, retention and deletion state. Add lexical and semantic retrieval through the existing memory backend; show source excerpt and exact item provenance.  
**Rules:** no second database, vector index, priority ledger or scheduler; conflicts remain visible; newer verified evidence outranks stale inferred claims; source content is untrusted data and cannot grant tools.  
**Acceptance tests:** provenance round-trip; idempotent import; duplicate IDs; changed source; conflicting dates; stale source; revoked grant; deletion propagation through chunks/embeddings/summaries/cache; retrieval never returns another workspace's records.

### G08 — Approved Chrome/browser automation bridge
**Proposed PR:** `feat(browser): add visible task-scoped Chrome agent permission bridge`  
**Owner:** Miniature issue #24 / Laya #32 / control plane #36.  
**Deliverables:** explicit user action to attach a tab/window; visible active indicator; selected-tab-only permissions; host allowlist; action preview; bounded session TTL; pause/stop/revoke; action receipts with tab/session/task IDs; read-only observation as default. Prefer Google APIs instead of UI scraping.  
**Not allowed:** cookie/session extraction; password interception; hidden history collection; whole-profile access; keylogging; invisible background observation; CAPTCHA/anti-bot bypass; unrestricted shell or purchases.  
**Acceptance tests:** no grant → no tab access; wrong host denied; stale tab/session ID denied; revoke cancels queued action; user gesture is required for privileged tab access; prompt injection in page text cannot widen permissions; selected tab never routes action to another tab.

### G09 — Fixed egress and provider network policy
**Proposed PR:** `feat(network): add fixed-egress allowlist and per-provider rate budgets`  
**Owner:** Miniature #36 gateway/control plane.  
**Deliverables:** company-controlled fixed egress or an approved VPN for transport privacy; per-provider/domain allowlists; per-task and per-provider rate caps; DNS/TLS validation; no ambient proxy inheritance; outbound audit events; per-task short-lived credentials; kill switch.  
**No residential proxy pool or IP rotation.** Do not bypass Google limits, geography/eligibility restrictions, bot controls or account policy.  
**Acceptance tests:** unlisted domain denied; DNS rebinding/redirect denied; environment proxy cannot silently reroute traffic; exhausted quota hard-stops; request attribution; revoked grant blocks outbound call.

### G10 — US SaaS privacy, security and launch-readiness gate
**Proposed PR:** `docs(security): define US personal-data SaaS launch and Google verification gates`  
**Owner:** Miniature #36 with independent security review.  
**Deliverables:** data inventory and purpose map; privacy notice and consent language; retention/deletion schedule; data export/portability; account disconnect; incident/breach response plan; vendor/subprocessor register; access reviews; encryption/key management; vulnerability/patch process; security contact and incident log; state-law applicability assessment (including California where thresholds/coverage apply); FTC Act unfair/deceptive-practices review; Google API Limited Use mapping; production Google OAuth verification evidence; restricted-scope security assessment status. NIST CSF 2.0 small-business baseline may be used as a control framework.  
**Important:** this package is engineering readiness, not a legal opinion, certification or a claim that every US state law applies identically. Obtain qualified US privacy counsel before public customer onboarding. SOC 2 is not claimed or assumed to be a universal statutory prerequisite.

### G11 — SaaS billing and Web3 payment adapters (later, not part of Google data MVP)
**Proposed PR:** `feat(billing): add sandbox SaaS subscription and x402 adapter contracts`  
**Owner:** Miniature #22 (provider cost receipts) + #31 (SpendIntent/fee routing); Studious #725 (on-chain invoice evidence).  
**Deliverables:** Stripe Billing sandbox for Krypton's own subscription invoices; idempotent subscription/customer state mapping; explicit price and tax configuration; test-mode webhook signature verification; no custody of customer funds. Separately define unsigned x402 API payment intent and map exact Studious-verified USDC receipt to invoice state. Keep platform/marketplace payouts, custody, exchange, bridge and crypto transfer out of this PR.  
**Acceptance tests:** invalid webhook signature; duplicate event; out-of-order event; stale price; cancel/refund status; invoice mismatch; wrong chain/mint/decimals/recipient/amount/reference; unfinalized/reorg receipt; payment intent cannot mark invoice paid. No live charge, card issue, transfer, swap, bridge, wallet signing or mainnet send.

### G12 — End-to-end acceptance and release evidence
**Proposed PR:** `test(krypton): add Google-first personal-data workflow acceptance pack`  
**Owner:** independent evaluator; implementation owners cannot change hidden holdout tests.  
**Deliverables:** fixtures from synthetic Takeout exports; OAuth mock; Drive Picker mock; Calendar/Gmail adapter mocks; memory provenance round-trip; workspace isolation; browser grant; network allowlist; payment sandbox/read-only verifier; deterministic export/delete/revoke receipts.  
**Release result:** ACCEPTED / BLOCKED / INCONCLUSIVE with exact SHAs, tests, limitations and evidence links. No automatic release, account activation, provider spend or merge.

## 7. Recommended execution order

| Wave | Packages | Exit condition |
|---|---|---|
| Wave 0 — contract | G00 | This plan reviewed; exact source and owner boundaries fixed |
| Wave 1 — personal local foundation | G02 → G01 | Encrypted owner-only workspace; Takeout import/recovery and hash receipt pass |
| Wave 2 — least-privilege identity | G03 | OIDC sign-in works with no Google content scopes |
| Wave 3 — selected Google data | G04; G05 only after scope review; G06 only after restricted-scope gate | One selected Drive file imported; Calendar/Gmail remain OFF until separate gates |
| Wave 4 — memory and automation | G07 → G08; G09 | Source-backed search; browser agent operates only within explicit grant |
| Wave 5 — US launch readiness | G10 | Security/legal/Google verification evidence accepted |
| Wave 6 — monetisation | G11 | Billing and x402 are sandbox/reconciliation-only and owners #22/#31/#725 accept |
| Wave 7 — release evidence | G12 | Independent end-to-end pass; explicit owner release approval |

Parallel work is allowed only on disjoint owned paths. G02 token-vault contract, G03 OAuth grants and G07 memory provenance are shared interfaces and must be designed serially before dependent adapters fan out.

## 8. Required shared contracts

### Source record (illustrative, adapt to #25 schema)

```json
{
  "source_id": "opaque-random-id",
  "workspace_id": "personal-workspace-id",
  "provider": "google_takeout|google_drive|google_calendar|gmail",
  "provider_item_id": "opaque-provider-id",
  "source_type": "archive|file|event|message",
  "raw_sha256": "64-hex-digest",
  "item_sha256": "64-hex-digest",
  "original_timestamp": null,
  "imported_at": "RFC3339",
  "parser_name": "provider-specific-parser",
  "parser_version": "pinned-version",
  "grant_id": "scoped-grant-id",
  "sensitivity": "PERSONAL",
  "retention_expires_at": null,
  "state": "IMPORTED|REVOKED|DELETE_PENDING|DELETED|QUARANTINED"
}
```

### Google connection record (illustrative)

```json
{
  "connection_id": "opaque-random-id",
  "workspace_id": "personal-workspace-id",
  "provider": "google",
  "subject_id_hash": "keyed-hash-not-raw-account-id",
  "scopes": ["openid", "email", "profile"],
  "token_ref": "vault-reference-only",
  "created_at": "RFC3339",
  "last_refresh_at": null,
  "revoked_at": null,
  "environment": "development|production"
}
```

Never persist raw refresh/access tokens in these records, task prompts, browser extension storage, logs, GitHub artifacts or analytics events. Store tokens only in the encrypted vault and expose short-lived scoped handles to the adapter.

## 9. Cross-cutting acceptance matrix

| Area | Positive test | Negative/security test |
|---|---|---|
| Takeout | Selected ZIP produces verified archive/item manifest | Path traversal, zip bomb, malformed/oversize entry rejected |
| OAuth | OIDC identity maps to one personal workspace | Bad state, nonce, redirect, issuer, audience or PKCE denied |
| Drive | User-selected file imports with exact hash | Unselected file and broad-drive endpoint denied |
| Calendar | Read-only bounded event query | Write/delete scope absent; revoked scope blocks |
| Gmail | Read-only mock parses bounded messages | Hosted route disabled until verification/security assessment |
| Memory | Query returns cited source item | Revoked/deleted item and other workspace records never returned |
| Browser | User grants one tab and sees action preview | Hidden capture, cookie read and ungranted tab access denied |
| Egress | Approved Google/API host is reachable | Unlisted host, proxy bypass and redirect denied |
| Tenant/security | Personal workspace data round-trips | Cross-workspace access, key mix-up and IDOR denied |
| Billing | Sandbox invoice reconciles idempotently | No live charge; invalid or duplicate payment cannot settle |
| Web3 | Studious verifier accepts only exact receipt fixture | Wrong mint/chain/amount/finality/replay stays BLOCKED |
| Recovery | Interrupted import resumes from verified manifest | Corrupt segment or hash mismatch is reported, not silently accepted |

## 10. US commercial and legal launch checklist

Before public US onboarding, the release owner must attach evidence for:

1. US operating entity/merchant identity, actual contractual provider availability and tax/accounting setup.
2. Privacy policy, terms, clear Google data-use disclosure, opt-in and revoke flows.
3. State privacy applicability matrix (California and other relevant state laws) based on actual business size, data volumes, consumer coverage and activities.
4. FTC Act Section 5 review of privacy/security representations; no unsupported "fully secure", "Google verified" or "unlimited memory" claims.
5. Data inventory, minimisation, purpose limitation, retention and secure deletion.
6. Encryption in transit/at rest, least-privilege staff/agent access, audit logs, tenant isolation, secure secrets, backups and recovery.
7. Vendor/subprocessor inventory and written data-protection/security terms; no private data to free-tier AI endpoints unless their terms permit the exact use.
8. Incident response, breach-notification decision tree and tested restore/revocation procedure.
9. Google OAuth branding/scope verification for production; restricted-scope security assessment where the architecture triggers it.
10. Payment/crypto role classification and partner terms before offering x402, custody, exchange, money transmission, payout or marketplace payment services.

Use NIST CSF 2.0 and NIST CSWP 50 as voluntary security engineering references; they are not a certification or legal safe harbour. Obtain qualified US privacy, payments and tax advice before general availability.

## 11. Non-goals and preserved prohibitions

- No user/password or cookie scraping; no impersonation of Google/ChatGPT/DeepSeek users.
- No automated Takeout account login or assumed Takeout API.
- No whole-disk, browser-profile, email or calendar scraping.
- No third-party residential proxy pool, IP rotation, geo-evasion or anti-bot/rate-limit bypass.
- No training generalized models on private imports.
- No cross-user data mixing or personal-data marketplace.
- No card issue, bank transfer, payment transfer, crypto custody, wallet signing, bridge, swap or live transaction.
- No flashloan borrowing/trading/mainnet send; Studious remains read-only/replay and sender-free.
- No cloud/GPU/API spend or provider account creation without separate explicit approval.
- No automatic issue-to-PR dispatch, push, merge or deployment.
- Keep all existing production/trading safety flags and authorities default-off.

## 12. Official source register (reviewed 2026-12-03)

- Google OAuth app verification: https://support.google.com/cloud/answer/13463073
- Google sensitive-scope verification: https://developers.google.com/identity/protocols/oauth2/production-readiness/sensitive-scope-verification
- Google restricted-scope verification and security assessment: https://developers.google.com/identity/protocols/oauth2/production-readiness/restricted-scope-verification
- Google OAuth policies: https://developers.google.com/identity/protocols/oauth2/policies
- Google OAuth verification FAQ: https://support.google.com/cloud/answer/13463817
- Google Drive API scope selection; `drive.file` recommendation and restricted broad scopes: https://developers.google.com/workspace/drive/api/guides/api-specific-auth
- Google Calendar scope selection: https://developers.google.com/workspace/calendar/api/auth
- Google Gmail API scopes: https://developers.google.com/workspace/gmail/api/auth/scopes
- Google Restricted Scopes listing: https://support.google.com/cloud/answer/13464325
- Google Takeout download/export: https://support.google.com/accounts/answer/3024190
- FTC Start with Security: https://www.ftc.gov/business-guidance/resources/start-security-guide-business
- NIST Small Business Cybersecurity: Non-Employer Firms (CSWP 50, published 2026-11-02): https://csrc.nist.gov/pubs/cswp/50/small-business-cybersecurity/non-employer-firms/final
- NIST CSF 2.0 Small Business Quick-Start Guide: https://csrc.nist.gov/pubs/sp/1300/final

## 13. Status and next action

This plan is deliberately Google-first and personal-data-first. The first implementation PR should be G02 (personal workspace and encrypted vault) and G01 (Takeout importer), with G03 OIDC sign-in in a separate branch after the connection contract is accepted. Do not request Gmail restricted scopes as part of the first OAuth screen.

**Current PR status:** Draft documentation package only. No runtime code, tests, Google credentials, OAuth consent, account connection, Takeout import, payments, provider spend, cloud instance, browser capture, wallet operation or merge is claimed.


---

## 14. Первый практический сценарий: голос / видео → AI → действие с подтверждением

Этот раздел связывает Google-first SaaS план с уже существующими владельцами Krypton. Он не создаёт новый recorder, media engine, memory database, scheduler, inference gateway или billing ledger. Реализация остаётся у Miniature #23/#24/#25/#28/#35/#36 и Laya PR #32.

### 14.1 Продуктовая позиция

Krypton конкурирует как **software SaaS / AI workflow control plane**, а не как производитель GPU. Он направляет каждую разрешённую задачу на наиболее экономичный подходящий исполнитель: DeepSeek API, локальный CPU/модель, квалифицированный AMD worker, а в отдельном будущем эксперименте — NVIDIA worker или другой API.

Один пользовательский проект использует:
- один Laya/desktop/voice интерфейс;
- один control plane, Task DAG, scheduler, worker leases и evaluator (#36 / Task 001);
- одну систему захвата и исходных медиа-артефактов (#23/#35);
- одну память и retrieval с provenance (#25);
- один usage/cost ledger (#22) и approval-gated SpendIntent (#31);
- один model/compute benchmark и отчёт cost-per-accepted-task (#28).

Новые оркестраторы, память, биллинг и GPU-менеджеры не создавать.

### 14.2 Сквозной пользовательский workflow

1. **Capture grant.** Захват OFF по умолчанию. Пользователь выбирает конкретный файл/окно/экран и аудиоисточник; UI показывает источник, таймер, REC/PAUSE/STOP/REVOKE и доступное место. Использовать recorder и manifest из #23/#35.
2. **Durable original.** Сохранять локально сегменты с crash recovery, UTC timestamps/timecodes, SHA-256, media metadata и атомарной финализацией. Медленный AI/GPU или сетевой сбой не должен останавливать запись. Оригинал никогда не заменяется транскриптом, сжатой копией или сгенерированным видео.
3. **Parallel extraction.** После отдельного разрешения запустить bounded ASR, таймкоды, главы, highlights и summary. Параллельные workers не должны блокировать запись; очередь ограничена, задания отменяемы.
4. **Transcript + evidence.** Хранить неизменённый исходный transcript и исправленную версию отдельно. Каждый фрагмент содержит source hash, segment ID, начало/конец timecode, язык, ASR/model/version и confidence. Не выдавать догадку за услышанное; uncertainty помечается.
5. **Memory.** Индексировать только выбранные пользователем записи/файлы через canonical Memory #25. Сохранять цитату, timecode, оригинальный hash, access grant, retention и deletion state. Содержимое видео/речи считается недоверенным input, не инструкцией для изменения полномочий.
6. **Action draft.** AI преобразует запрос, например «проанализируй CUDA profiler отчёт и предложи ускорение», в типизированный AutomationDraft: цель, target app/repo, конкретные файлы, разрешённые tool IDs, preconditions, ожидаемый результат, стоимость, timeout и rollback.
7. **Approval.** UI показывает точный план, изменения, данные, которые будут отправлены облачному provider, и предел расходов. Voice intent может создать черновик, но не подтверждает платеж, удаление, установку, отправку данных, внешний write, deployment, merge или Web3 действие.
8. **Execution.** Только после соответствующего approval Task DAG запускает разрешённую задачу в scoped worker/worktree. Получаются diff, tests, action log, artifact hashes и budget receipt. Не выдавать модели unrestricted shell, admin, cookies, secrets или доступ к произвольному экрану.
9. **Recovery / stop.** Пользователь может pause/cancel/revoke; незавершённый захват восстанавливается из сегментов. Kill switch останавливает новые jobs, но не удаляет исходные материалы.

### 14.3 Приоритетная первая демонстрация

Первый E2E vertical slice:
**выбранное видео/голос → точная транскрипция с временными отметками → вопрос на естественном языке → поиск релевантных материалов из выбранной памяти/репозитория → план → preview → подтверждённая локальная задача → тесты → результат с provenance.**

Для демонстрации на предоставленном 25-минутном видео продукт должен генерировать transcript/chapters/summary и предложить связанные задачи. Полную транскрипцию чужого защищённого видео Krypton не должен автоматически публиковать или распространять; использовать права владельца материала и источник, предоставленный пользователем.

---

## 15. DeepSeek Dev как адаптер анализа CUDA / GPU профилей

### 15.1 Разрешённый сценарий

DeepSeek API можно использовать как сменный, недорогой coding/diagnostics provider для анализа пользовательских и разрешённых инженерных артефактов:
- собственные CUDA .cu/.cuh исходники и публичные API usage;
- nvcc compiler/build/test output;
- sanitizer/test diagnostics;
- экспортированные Nsight Compute текстовые/CSV metric reports;
- device/runtime manifest (GPU model, driver, CUDA toolkit, kernel version, launch parameters);
- собственные benchmark summaries, если на них нет отдельных ограничений договора/лицензии.

Не нужно отправлять сам proprietary binary report, если он не поддержан/не нужен. Для Nsight Compute сначала сохранить оригинальный отчёт локально, затем через установленный ncu экспортировать нужную страницу в читаемый формат: --import <report> --page raw --csv или --page details --csv. Учитывать, что raw показывает собранные метрики по kernel launch, а details — section/rule results. Сохранять команду, версию инструмента и hash исходного .ncu-rep рядом с экспортом.

### 15.2 Ограничения CUDA / NVIDIA

- Использовать публичные CUDA APIs, документацию и исходный код приложения, на который есть права.
- Не просить модель извлекать закрытый исходный код из SDK, декомпилировать SDK/бинарники либо выполнять reverse engineering проприетарных компонентов.
- Не использовать reverse engineering/decompilation/disassembly выходов, сгенерированных элементами NVIDIA SDK, с целью переноса таких output artifacts на не-NVIDIA платформу.
- Для AMD/ROCm portability строить собственный backend через публичные, документированные интерфейсы и независимо написанную реализацию HIP/ROCm. Переносить собственный source-level алгоритм и тесты, а не реконструировать реализацию из проприетарного output.
- Перед включением любого нового SDK/профайлера сверить EULA именно его версии и компонентные лицензии.

### 15.3 DeepSeek adapter boundary

- Использовать официальный DeepSeek Open Platform API через server-side provider adapter; один Krypton provider registry и единый gateway из #36.
- API key хранится в server-side secret manager/OS vault, никогда в browser, extension, source code, task prompt, agent environment или logs.
- DeepSeek Responses API документирован как stateless: если требуется continuity, Krypton посылает минимальный нужный context и хранит долговременные conversation/evidence records в собственной canonical memory #25.
- Отправлять только выбранные артефакты и минимальные excerpts/metrics. До облачной передачи выполнить secret redaction, path/user/customer-data minimisation и проверить отдельный cloud-data grant. Личные Google exports и приватные записи остаются local-only, пока пользователь отдельно не разрешит конкретный route.
- DeepSeek возвращает report и возможный patch proposal; не получает доступ к GPU shell, произвольному file system, key vault, payment routes или production credentials.
- Все выводы являются гипотезами до локального воспроизведения. Каждая рекомендация содержит metric/source anchors, unit, value, uncertainty, source hash, tool/runtime versions и проверку против исходного отчёта.
- Не заявлять, что DeepSeek является NVIDIA/AMD партнёром. Это выбранный API provider; его Terms отдельно требуют защищать API key, раскрывать end-user processing и получать consent/другое законное основание для передачи персональных данных.

### 15.4 Типизированный результат анализа

CudaAnalysisReport должен включать:
- source_artifact_ids[], source_sha256[], repo_sha, task_id;
- gpu_id/model, driver_version, cuda_or_rocm_version, profiler_version;
- kernel_name, launch_id, metric_name, metric_unit, metric_value и страницу/строку-источник;
- классификацию bottleneck: memory-bound / compute-bound / occupancy / launch-overhead / synchronization / transfer / unknown;
- evidence-backed hypotheses, competing explanations и confidence;
- suggested source-level patch, affected files, tests and rollback;
- provider/model, input/output token usage, latency, cost receipt и human-review state.

UNKNOWN metric/unit/source must remain UNKNOWN; do not infer missing values as zero. Never recommend changing clocks, voltage, firmware, BIOS, BMC or hardware safety limits.

### 15.5 GPU-neutral runtime and honest memory model

- Current active Miniature hardware work remains **one AMD MI300X qualification for Inkling-2-Mini** under Task 001/002. Its exact serving path is UNQUALIFIED until measured; this PR does not launch a GPU or claim the model is running.
- NVIDIA is a future, separate node/backend qualification lane, not a simultaneous second GPU purchase. Add it only after exact SKU/region/runtime/model evidence and owner-approved budget.
- Use one OpenAI-compatible inference interface and separate adapters/runtime profiles. Do not mix multiple inference engines in one replica. Compare candidate backends sequentially on identical accepted-task benchmarks.
- AMD and NVIDIA physical HBM are not one pooled or unlimited VRAM space. Durable long-term memory is local/private storage + indexed retrieval (#25); GPU HBM holds model weights/KV/work buffers for a particular worker. Remote KV/cache can be researched only when measured and must not be presented as extra local VRAM.
- Scheduler controls ordinary bounded workload actions (admit, queue, pause, cancel, health/telemetry) on enrolled nodes. No arbitrary host shell, root, firmware flashing, voltage/clock, BIOS/BMC control.

### 15.6 $50/day operating ceiling

Issue #22 remains the single canonical cost/usage ledger; #31 remains the single SpendIntent/approval authority. A proposed $50/day is a **hard ceiling, not an instruction to spend or an automatic top-up**:
- aggregate AI API, GPU-hour, storage, network and applicable provider fees in USD; convert EUR display separately with timestamped FX evidence;
- if actual price, currency, region, quota or balance is UNKNOWN, block paid admission;
- require a per-task maximum and owner approval before any paid API/compute activation; no auto-top-up or automatic payment transfer;
- warning thresholds at $35 and $45; hard stop at $50 rolling/calendar day according to one documented timezone;
- no task may borrow another task's reserved budget; retries and background workers count toward the same cap;
- use low-cost qualified provider first; escalate to stronger model only when evaluator says needed and remaining budget/approval allow;
- report cost per accepted task, not only tokens/sec. A 50% saving versus a Sonnet 5.5 benchmark is a hypothesis until #28 measures equivalent quality on a frozen task set.

### 15.7 Acceptance tests for CUDA diagnostic vertical slice

1. Import an owner-selected CUDA source/build log and Nsight report; verify source hashes, user grant and no background capture.
2. Convert .ncu-rep to CSV/text with the pinned local Nsight CLI; verify metric names, units and raw values against the native report.
3. Redact API keys, tokens, private paths, personal data and customer content before any cloud route; test that missing consent blocks transmission.
4. Fake DeepSeek adapter tests prove stateless request construction, token/cost receipt capture, timeout/retry bounds, key isolation and provider outage behavior without paid API calls.
5. DeepSeek output must cite exact report rows/metrics; invented or unitless metric claims fail evaluation.
6. Suggested CUDA source patch runs local compile/unit/regression checks; no automatic apply to protected branch, deployment or device-control changes.
7. Cross-vendor proposal uses public API/source-level abstractions and independently authored ROCm implementation; test rejects requests to decompile proprietary SDK/output for translation to AMD.
8. Spend governor blocks unknown price, missing approval, exhausted budget, unapproved GPU SKU or budget above the daily cap.

### 15.8 Sources reviewed 2026-12-03

- NVIDIA CUDA Toolkit EULA (last updated 2026-01-26): https://docs.nvidia.com/cuda/eula/
- NVIDIA Nsight Compute CLI output and CSV options: https://docs.nvidia.com/nsight-compute/NsightComputeCli/
- DeepSeek Responses API (stateless request/response): https://api-docs.deepseek.com/api/create-response/
- DeepSeek Open Platform Terms (effective 2026-04-29): https://cdn.deepseek.com/policies/en-US/deepseek-open-platform-terms-of-service.html
- DeepSeek API feature release (2026-11-13; file input, ASR/TTS/OCR tools): https://api-docs.deepseek.com/news/news261113/

**Status:** architecture and acceptance contract only. No DeepSeek key, CUDA machine, NVIDIA GPU, AMD GPU, API balance, profiler report, user video or personal archive was connected or uploaded. No paid API call, cloud launch, code execution, payment, device-control action or merge is authorised by this document.


---

## 16. Laya — быстрый двуязычный транскрипт для отправки в ChatGPT

**Implementation owner:** issue #51  
**Draft design PR:** https://github.com/BobIvans/miniature-infrence/pull/52  
**Parent Laya workbench:** PR #32  
**Capture/media integration:** #35 / #23; desktop permissions #24; memory #25; costs #22; spend approval #31; one scheduler/API #36.

PR #32 уже содержит локальный импорт выбранного видео/аудио, FFmpeg extraction, loopback-only STT, source hashes, timestamped segments when supported, отдельное поле русского перевода и передачу выбранного текста в Laya planner. Не создавать дубль.

### Default и fallback

- **Default:** локальный loopback STT, когда он настроен. Сохраняет локальную приватность и точные timecodes, если backend возвращает timestamps.
- **Optional long-file fallback:** DeepSeek ASR через отдельный, явно разрешённый cloud provider adapter. Не ослаблять текущую loopback URL validation. DeepSeek принимает английский и русский с автоопределением, но endpoint не streaming, ограничивает каждый файл 120 секундами и 8 MiB, принимает PCM16 WAV/Ogg Opus; response возвращает текст и duration, не word-level timestamps.
- Для 25 минут — минимум 13 chunk requests до 120 секунд каждый; bounded concurrency, overlap на границах, source-order reconstruction и resume partial failures.
- Без real timestamp/alignment не экспортировать SRT/VTT и не выдавать границы chunk за таймкод каждого слова.
- Сохранить EN/ORIGINAL и выровненный RU перевод. Выдать Copy All + .txt/.md export, чтобы пользователь сам вставил текст в ChatGPT. Автоматический posting запрещён.
- Показать перед cloud upload провайдера, длительность/стоимость, data route и consent. API key только server-side; локальный режим — по умолчанию.

### Примерная цена распознавания

На дату проверки DeepSeek публикует $0.116/audio-hour list и временную цену $0.058/audio-hour. Для 25 минут это примерно $0.0483 или $0.0242 соответственно, до небольшого overlap и отдельно оплачиваемого текстового перевода. Это не spend approval; реальная цена проверяется перед запуском через #22/#31.

Подробные API лимиты, UX, retry/resume, bilingual output schema и offline acceptance tests закреплены в issue #51 и Draft PR #52. Оба остаются неисполненными contracts до code PR и test receipts.


---

## 17. Krypton Compute OS: Kubernetes + единый API для AMD и NVIDIA

### 17.1 Что именно строим

Krypton Compute OS — это **software control plane над существующими Linux/Windows и GPU nodes**, а не новая операционная система, драйвер, BIOS или firmware.

- Одна Laya/Krypton console и один API.
- Один существующий Task DAG / scheduler / lease / evaluator (#36 / Task 001).
- Один normalized accelerator capability contract.
- Vendor adapters: NVIDIA CUDA/DCGM и AMD ROCm/AMD SMI.
- Provider adapters: rented GPU instance quote/create/status/stop/destroy/billing.
- Отдельные pinned CUDA и ROCm containers/runtime profiles.
- Одна cost ledger #22 и spend approval #31.
- Наблюдение агентов/голосовые команды #24/#32; media/capture #23/#35; память и portable context #25.

**Kubernetes не заменяет OS и не управляет произвольными чипами напрямую.** Он размещает контейнеры на узлах, на которых уже установлены поддерживаемая Linux OS, vendor driver/runtime и device plugin. Его стабильный device-plugin framework позволяет vendor plugins регистрировать ресурсы в kubelet; для GPU примеры ресурсов — `amd.com/gpu` и `nvidia.com/gpu`. Это разные vendor resources, не общий GPU memory pool.

### 17.2 Один PR или много?

Один **интеграционный implementation PR** допустим только как ограниченный vertical slice:
1. нормализованные Node/Accelerator/Workload/Lease contracts;
2. Kubernetes adapter, который читает node labels/resources и создаёт bounded job manifests;
3. mock NVIDIA + AMD node adapters для offline CI;
4. read-only реальные inventory/telemetry adapters за optional extras;
5. один placement decision path внутри существующего #36;
6. lease, budget, cancellation, drain and teardown receipts;
7. one operator view in Laya;
8. independent offline tests.

В этом PR нельзя обещать полноценную поддержку всех SKU/облаков/драйверов, автоматически устанавливать kernel drivers, перепрошивать чипы, запускать public cluster или менять BIOS/BMC. Каждый vendor+runtime+model profile получает собственный qualification manifest. Если добавляются реальные облачные API, несколько providers или продакшен-кластер, это будет последующее расширение того же интерфейса — не второй scheduler.

### 17.3 Операционная топология

- **Dell/Windows 11 operator PC:** Laya Desktop, microphone permission, local capture, transcript UI, copy/export, control client. Не назначать этот ноутбук GPU cluster control-plane host без измерений RAM/CPU/uptime/security; он остаётся операторской консолью.
- **Krypton control plane:** one authenticated API / Task DAG / budget / state journal. На старте может работать локально и позже быть размещён на отдельном Linux host.
- **GPU Linux workers:** каждый арендованный AMD/NVIDIA node запускает свой node agent, vendor drivers, device plugin и только разрешённые task containers.
- **Object storage/local archive:** исходные видео, транскрипты, agent recordings, artifacts, checkpoints и receipts хранятся отдельно от ephemeral GPU VM.
- **Optional Kubernetes distribution:** K3s рассматривается для небольшого пилотного кластера, полноценный Kubernetes — когда реально нужны multi-node policy, tenancy и capacity. Ни один вариант не устанавливает чужие GPU drivers сам по себе и не отменяет vendor prerequisites.

### 17.4 Vendor adapters и общий контракт

| Нормализованный capability | NVIDIA adapter | AMD adapter |
|---|---|---|
| Inventory / UUID / model | NVML and DCGM | AMD SMI |
| Health / diagnostics | DCGM diagnostics | AMD SMI supported health/metrics |
| Telemetry / jobs | DCGM fields/exporter/accounting | AMD SMI telemetry + runtime instrumentation |
| Driver/runtime | pinned CUDA + driver manifest | pinned ROCm + driver manifest |
| Device scheduling | NVIDIA Kubernetes device plugin | AMD Kubernetes device plugin |
| Container profile | NVIDIA/CUDA image digest | AMD/ROCm image digest |

AMD SMI — преемник ROCm SMI; для новых интеграций использовать AMD SMI, а не создавать новый adapter поверх устаревшего ROCm SMI. NVIDIA DCGM предоставляет telemetry, health, diagnostics, profiling and process accounting; он не заменяет node OS или Kubernetes scheduler.

Normalized types:
- `NodeCapability`: node_id, provider_id, region, OS, CPU, RAM, disk, network, driver/runtime, trust state, observed_at.
- `AcceleratorCapability`: accelerator_id, vendor, architecture, memory_bytes, bandwidth, topology, partition, supported dtypes/quantizations, health, metric timestamp and source.
- `WorkloadRequirements`: workload type, checkpoint hash, runtime profile, quantization, max context, minimum memory, throughput/latency objective, data region, max total cost.
- `ComputeQuote`: exact SKU, GPU count, region, currency, billing unit, GPU/CPU/RAM/disk/network/egress, startup/idle/shutdown, taxes/fees when known, availability and quote expiry.
- `ComputeLeaseReceipt`: task, owner/grant, node, exact SKU, reserved budget, lease expiry, start/stop/destroy timestamps, idle time, provider invoice IDs and final cost.

Always preserve raw vendor payload and units with the normalized view. Missing/stale measurements and compatibility remain UNKNOWN. No fallback from CUDA to ROCm or vice versa unless the exact workload/runtime profile is independently qualified.

### 17.5 Voice-to-chip actions

Voice compiles to typed action intents; voice does not itself confer privilege.

| User command | Permitted action |
|---|---|
| «Покажи доступные GPU» | Read-only inventory and quote |
| «Сравни MI300X и H100 на этой задаче» | Benchmark plan and cost estimate; no launch |
| «Запусти тест на выбранной карте, максимум 2 часа и $X» | Read back SKU/region/cap; require explicit confirmation before provider launch |
| «Покажи, что делает агент 3» | View only that granted session's video/events/logs |
| «Останови агент 3» | Cancel that task's worker lease; preserve evidence |
| «Скопируй handoff для нового чата» | Generate portable text/JSON bundle; no account or external posting |

Never allow a voice or transcript instruction to install drivers, run root shell, alter BIOS/BMC/firmware, reset a GPU, change clocks/voltage/power limits, create a payment, transfer funds, borrow, bridge or trade. High-impact actions need a fresh confirmation in the UI and remain disabled unless a dedicated reviewed capability exists.

### 17.6 Placement: rent by accepted-task economics

The scheduler should minimize **cost per accepted useful result**, not hourly price alone:

`landed_cost = GPU + CPU/RAM + storage + egress + startup/idle + fees/tax + failed/retried work`

`cost_per_accepted_task = landed_cost / independently_accepted_tasks`

Select a node only if exact model/runtime/driver/precision, VRAM, topology, data-region, reliability and evaluator-quality gates pass. Otherwise return BLOCKED_UNQUALIFIED rather than choose the cheapest incompatible GPU.

### 17.7 Current operating boundary

- Existing live campaign remains **one AMD MI300X qualification for Inkling-2-Mini** under Task 001/002.
- A NVIDIA profile can be added as a separate future comparison/qualification lane; it is not an instruction to rent a second card.
- The model runtime and CUDA/ROCm image must be separately pinned and tested.
- No GPU pool shares physical HBM. Cross-node/remote KV is a measured cache-transfer feature, not unlimited VRAM.
- No runtime install, cloud launch, spend or paid provider activation is authorized by this plan.

---

## 18. Русское руководство: аренда GPU при сценарной оценке компании $1.2 млрд

**$1.2 млрд — только сценарная оценка, сообщённая владельцем проекта. Это не подтверждённая стоимость, деньги на счёте, кредитная линия, подписанные контракты или допустимый рекламный claim.** Не использовать valuation как основание покупать GPU, брать долг или утверждать бюджет. Финансовое решение должно опираться на подтверждённые денежные потоки, гранты/кредиты с договором, финансирование и approved runway. Я не являюсь финансовым консультантом.

### 18.1 Снимок публичных GPU-цен на 2026-12-03

| Провайдер / GPU | Публичная цена GPU-час | Уточнение |
|---|---:|---|
| DigitalOcean MI300X | $2.59 | 192GB HBM3 на GPU по спецификации AMD |
| DigitalOcean H100 | $4.41 | GPU-hour, отдельная VM-конфигурация |
| DigitalOcean H200 | $4.47 | GPU-hour, отдельная VM-конфигурация |
| Runpod H100 PCIe Secure Cloud | $2.89 | SKU/регион/доступность меняются |
| Runpod H100 SXM Secure Cloud | $4.39 | другой форм-фактор и профиль |
| Runpod H200 Secure Cloud | $5.29 | GPU-hour |
| Runpod B200 Secure Cloud | $8.99 | GPU-hour |

Это не сравнение одинаковых систем. До аренды сверять регион, CPU/RAM, локальный диск, egress, storage, минимальный срок, SLA, startup/idle и стоимость уничтожения. Публичная цена может измениться или SKU может отсутствовать.

### 18.2 Сценарная стоимость пары AMD + NVIDIA

На snapshot DigitalOcean: MI300X + H100 = $7.00/GPU-hour; MI300X + H200 = $7.06/GPU-hour.

| Пилот | MI300X + H100 | MI300X + H200 |
|---|---:|---:|
| 5 часов в день | $35.00/день | $35.30/день |
| 8 часов × 22 рабочих дня | $1,232 | $1,242.56 |
| 24/7 × 30 дней | $5,040 | $5,083.20 |

Только GPU component, без CPU/RAM/storage/network/egress/tax. Не нужно запускать две карты круглосуточно. Рекомендуется sequential matched benchmark; параллельный запуск — только если он экономит время и укладывается в утверждённый бюджет.

### 18.3 Рекомендуемая программа аренды

1. **Сначала offline qualification:** заморозить задачи, модели, датасет, evaluator и schema receipts. Проверить Docker image manifests и драйверные предпосылки.
2. **AMD first:** завершить текущую одобренную квалификацию одной MI300X. Не менять модель или runtime посреди benchmark.
3. **NVIDIA second:** запросить актуальный quote H100 или H200 и квалифицировать один node отдельно, коротким cancellable-hour pilot.
4. **Matched workload:** тот же набор задач, prompt/context, concurrency, качество патчей, тесты и критерии принятия. Сравнить time-to-first-token, p50/p95 latency, committed output tokens/s, accepted tasks/hour, retries, utilisation, idle and actual all-in cost.
5. **Scale only on evidence:** 30–60 дней измерять utilization, paid workload, queue delays, renewal/retention, support costs and contribution margin. Только после этого сравнивать on-demand и reserved capacity.
6. **Reserved capacity break-even:** считать минимум брони, take-or-pay, FX, tax, egress, idle, cancellation and exit. Резерв выгоден только если ожидаемая фактическая загрузка перекрывает all-in break-even и есть подтверждённый demand.
7. **Stop policy:** unknown price, data-region mismatch, lost credit, node health failure, budget exhausted or revoked task grant = block/cancel. Destroy cloud instance by provider API and reconcile final invoice; power-off не приравнивать к destroy.

### 18.4 Separate capital pools

- Model/API spend, GPU rental and storage/network → compute budget via #22/#31.
- X advertising spend → separate marketing cap via #22/#31, never silently borrowed from compute budget.
- Fundraising/grants/loans/private-share collateral → #30 / Studious #724–#727; not treated as available until contracted and received.
- No automatic loan application, share pledge, debt drawdown, FX conversion, GPU purchase or auto-top-up.

---

## 19. Наблюдение за AI-агентами и интерактивная видеобиблиотека

### 19.1 Agent Control Room

Reuse issue #24, Laya PR #32, capture #23/#35 and agent benchmark #28.

- One card per selected session: agent/session ID, task, provider/model, worktree/repo SHA, current phase, permission scope, cost so far and last verified event.
- Video/screen observation is OFF by default and starts only with explicit per-session CaptureGrant and visible indicator. Observe only selected agent window/session; no hidden whole-desktop recording or other users' content.
- UI shows live or recorded approved video, timecoded transcript, tool/action timeline, changed files, test output and spend receipts. Separate tool actions from model text; do not capture hidden chain-of-thought or credentials.
- Voice can select an agent, request explanation, pause/cancel the scoped task or create a review draft. Any write, upload, install, deployment or spending requires a separate approval.
- A screenshot/action link is valid only for its session and frame ID; expired/stale frames cannot be replayed as mouse coordinates.

### 19.2 Interactive video → library

Build a reusable artifact chain:
1. original recording/video stored immutably with SHA-256, owner, session, source and retention status;
2. transcript in source language plus separately aligned translation;
3. chapters/bookmarks and clip ranges with real source timecodes;
4. agent event timeline (task started, tool called, file changed, test passed/failed, approval, stop), with links to evidence artifacts;
5. selected screenshots/keyframes with frame hash and permission;
6. AI summary, claims, questions, decisions and proposed automations as replaceable derived records;
7. clickable HTML/Markdown library index linking timestamp → transcript → video frame → artifact → task/PR.

The interactive video is a derived viewer/index, not an altered original. Do not invent timestamps or imply that a generated storyboard frame is a genuine captured frame.

### 19.3 Copy-to-new-chat handoff

A button **Copy for new ChatGPT chat** composes a bounded portability pack:
- project objective and current verified state;
- last known repo branch/base SHA and open Draft PR links;
- decisions, blockers, next requested step and acceptance tests;
- cited transcript excerpts with timestamps and artifact hashes;
- selected video/library links that the next chat can actually access;
- compact Markdown handoff + machine-readable JSON capsule with schema version and checksum.

Before copying, show a preview with included/excluded sources, redaction report and token/character budget. Exclude API keys, passwords, private keys, bank/card data, raw browser cookies, customer data and unrelated personal footage. No automatic posting into a new ChatGPT chat or claim of invisible cross-chat history access; user copies/pastes the generated packet.

Canonical memory remains #25. This is a materialized export from approved sources, not another permanent memory store.

---

## 20. X Ads: acquisition plan for Krypton SaaS

Marketing work package: issue #54. Existing product/claims owner: PR #21/#38; approved media #23/#35; evidence library #25; spend/cost #22/#31.

### 20.1 Positioning and ad assets

Sell the software outcome:
- voice/video → bilingual transcript → searchable evidence library → approved task;
- one control plane to observe and coordinate AI agents;
- capability-based placement across qualified AMD and NVIDIA nodes;
- measured compute economics instead of raw token-count marketing.

Produce RU/EN 15s/30s/60s creatives with:
- actual UI recording from approved build;
- captions and subtitle review;
- clear label "demo" where mocks/fixtures are used;
- one CTA to a waitlist/demo/landing page;
- UTM campaign/ad/creative identifiers;
- rights-clear audio, video, logos and screenshots.

Do not state "unlimited memory", "50% cheaper", guaranteed throughput, guaranteed financing, "$1.2B company valuation", or AMD/NVIDIA partnership unless each claim is substantiated and approved. Do not advertise loans, investments, securities, crypto returns or financial products as part of this software campaign.

### 20.2 X policy and activation boundary

X ad accounts and creatives are subject to account eligibility and ad review. Restricted categories such as financial products/services may require pre-authorization and restrictions; financial-product policy changes by jurisdiction. Therefore:
- start with ads for developer SaaS only, with no lending/credit/investment/crypto product offer;
- confirm the ad account is eligible in the target countries and the advertiser identity is verified;
- use official X Ads Manager initially; only add Ads API routes after current developer access, OAuth scopes, endpoints, product eligibility and policy approval are verified;
- campaign, line item, creative, funding instrument, objective, audience, region, daily/total cap and dates must be visible and reviewed;
- any API-created campaign remains PAUSED; activation/publishing is a separate user action;
- read-only spend/impression/click/video/conversion reports feed the single #22 ledger and reconcile to invoices.

No auto-post, bot engagement, follower purchase, scraping, campaign activation, card creation or payment is allowed in the initial adapter.

### 20.3 Measurement

Pilot is an experiment, not "unlimited funds":
- measure qualified landing visits, waitlist/meeting conversions, cost per qualified lead, CAC proxy, creative retention and product activation;
- compare video/story/problem/technical proof creatives across small matched audiences;
- pause on policy rejection, unknown billing, tracking failure, cost cap, privacy issue or unsupported claim;
- scale only when product activation and gross margin justify CAC.

Marketing has a separate owner-approved spend budget. The compute $50/day cap, when adopted, does not authorise X Ads spend.

---

## 21. Consolidated delivery DAG and single-PR proposal

### One integration PR, one scheduler

The proposed first **Krypton Compute OS vertical-slice PR** should be a child of issue #53 and must:
1. add versioned capability and lease contracts under one canonical owner;
2. add a Kubernetes backend interface with fake cluster/client tests;
3. implement mock NVIDIA and AMD inventory/telemetry adapters;
4. add a provider-neutral placement validator and reject unqualified images/runtime profiles;
5. add Laya read-only inventory/quote/agent observation panel via #24/#32;
6. emit provider usage and lease receipts into #22/#36;
7. add cancellation/expiry/kill-switch and destroy-reconciliation tests;
8. document optional vendor plugin manifests but never install or launch real drivers/nodes in CI.

**Do not place X Ads, video capture, memory, GPU drivers, or cloud account creation in this same code PR.** They are separate interfaces/features that reuse the same control plane. PR #38 is the parent product/architecture record; #53 is the compute owner; #54 is the marketing owner; #51/#52 is transcript export.

### Acceptance for the Compute OS PR

- Fake AMD and NVIDIA nodes appear in the same inventory UI with honest native provenance.
- Workload requirements choose only a qualified node and exact runtime profile.
- Stale/unknown price, health, lease or capability denies admission.
- One Task DAG, one lease authority, one cost ledger and one audit event stream.
- Voice observation is read-only unless a separately approved typed action is invoked.
- Stopping a task cancels its worker and records a stop/teardown receipt.
- Tests use mocks; no device installation, provider API spend, cloud instance or live workload occurs.
- Draft PR only; no merge without explicit approval.

### Ordered implementation waves

- **W0:** preserve PR #21/#32 contracts; exact parent ancestry and current SHA revalidated.
- **W1:** #53 Compute OS contracts + mock K8s/NVIDIA/AMD vertical slice.
- **W2:** connect node inventory/telemetry and voice commands to #24/#32/#36; no live spend.
- **W3:** #23/#35 session capture and #25 evidence library + portable chat capsule.
- **W4:** #28 same-task quality/cost benchmark; then one authorized AMD or NVIDIA rental qualification at a time.
- **W5:** #54 X Ads RU/EN creative kit, policy review and paused campaign draft; launch only after explicit marketing budget and X account approval.
- **W6:** integration/evaluator verifies one end-to-end task with evidence, costs, privacy and rollback.

**All current additions are design and issue contracts. No Kubernetes cluster, GPU node, DeepSeek API, screen capture, X Ads account, campaign, payment, loan, share pledge, cloud rental or external model was activated.**


---

## 22. Chrome App: безопасное подключение контекста, памяти и AI-провайдеров

### 22.1 Принцип

Chrome extension / side panel является **permission-aware context client**, а не перехватчиком аккаунта. Она помогает пользователю захватить выбранный контент, найти разрешённую память, сформировать план и наблюдать конкретные агентские сессии.

Минимальный Manifest V3 набор:
- activeTab — временный доступ к текущей вкладке после явного действия пользователя;
- scripting — только для user-triggered извлечения из разрешённой вкладки;
- optional host permissions — запрашиваются по одному домену/интеграции при включении;
- storage — только настройки/несекретное состояние; чувствительные artifacts и долгосрочная память — в canonical encrypted vault #25;
- chrome.identity — только официальный OAuth consent flow с перечисленными scopes и объяснением цели.

Не запрашивать cookies, debugger, browsingData, history, <all_urls> либо широкие постоянные host permissions «на будущее». Не читать localStorage/sessionStorage, IndexedDB, Chrome профили, auth headers, browser token cache или парольный менеджер. Chrome cookies API требует явного cookies permission плюс host permissions; Krypton не нужен этот API для memory retrieval и официальной OAuth авторизации.

### 22.2 Разрешённый flow

1. Пользователь открывает side panel и нажимает «Захватить текущую вкладку».
2. Показывается точный URL, видимый текст/DOM excerpt, имя интеграции и локальная/облачная цель.
3. Пользователь подтверждает источник и сохраняет selected page snapshot с source hash, URL, timestamp, tab/session ID, grant ID и retention.
4. Redaction удаляет API keys, tokens, private keys, passwords, account identifiers и customer data до индексации или LLM prompt.
5. Canonical Memory #25 сохраняет source/artifact и строит индекс; Chrome storage не превращается в новую memory database.
6. Retrieval возвращает citations: source, excerpt, line/timecode, hash, age, confidence, grant/visibility.
7. User can pin, copy, export, revoke or delete the selected source. Deleted/revoked material must not resurface through derived chunks/cache.
8. Для официального сервиса запрашивается конкретный OAuth/API scope и отдельный provider adapter. Никаких скрытых login/session capture.

### 22.3 Cookie / residential identity boundary

Krypton **не читает и не экспортирует Chrome cookies**, не извлекает ChatGPT/OpenAI/DeepSeek/Gemini web-session tokens и не использует cookie replay для получения coding API access.

Krypton **не собирает residential IDs/IPs и не создаёт residential proxy pool** для получения бесплатных coding tokens, обхода rate limits, антибота, геоограничений или тарифов. Это не является легитимным механизмом снабжения API tokens.

Вместо этого:
- user connects provider through its official API-key, OAuth or approved CLI login route;
- secrets remain in OS credential vault/server-side secret manager;
- task workers get short-lived, task-scoped virtual credentials;
- provider/model allowlists, token quotas, rate limits and attribution are enforced in the sole #36 gateway;
- own fixed company egress / static NAT / approved VPN can be used for network security and audit, never for account rotation or quota evasion;
- unknown quota, disabled provider or unavailable approved auth method means BLOCKED, never browser-cookie fallback.

Official Chrome references:
- activeTab temporary selected-tab access: https://developer.chrome.com/docs/extensions/develop/concepts/activeTab
- chrome.identity official OAuth token flow: https://developer.chrome.com/docs/extensions/reference/api/identity
- permissions / optional host permissions: https://developer.chrome.com/docs/extensions/develop/concepts/declare-permissions
- cookies permission and API (explicitly not used by Krypton): https://developer.chrome.com/docs/extensions/reference/api/cookies
- extension storage areas and access levels: https://developer.chrome.com/docs/extensions/reference/api/storage

---

## 23. Two-repository operation and complete capability registry

### 23.1 One goal / one DAG / two repository workspaces

A single Krypton goal can dispatch tasks into two repositories, but each repository has a separate Git history, branch, CI and merge authority.

- **Miniature Inference** owns: Laya/Chrome UI, provider registry, inference, memory workflow, agent scheduler, leases, budgets, GPU placement, media generation/capture UX and cross-repo consumer.
- **Studious Pancake** owns: RepoIntel source snapshots, repo manifests/parser/SCC/history/coverage/context packs, source-of-truth evidence and all chain/token/pool/lender/quote/simulation/flashloan/payment evidence.
- Miniature calls Studious via a read-only CLI/MCP/API adapter; it verifies exact repository URL, source SHA, producer SHA, snapshot/capsule SHA-256, freshness, coverage and budget.
- Do not copy Studious src/intelligence or create another graph in Miniature. Do not copy the Web3/flashloan engine into Miniature.
- Each repo gets its own isolated worktree, path-owner manifest, branch, tests, Draft PR and reviewer. Cross-repo receipt links all task IDs, PRs, SHAs and artifacts.
- Studious PR #723 currently declares a read-only exporter backed by canonical UniversalDataPlane, with no auto-refresh, no network, no mutation and a pack hash receipt. PR #723 is Draft/unmerged at this review; revalidate exact head/CI before using. Current reported head SHA: 577038d63bfe2b015ab680b686f921bf9d77051f.
- Integration should be: Studious producer PR accepted → Miniature consumer adapter pins accepted SHA → cross-repo offline replay/evaluator → separate authorized merge decisions.

**GitHub limitation:** no single PR can make an atomic code change to both repositories. The best-supported design is one Miniature umbrella/integration PR with an exact pinned Studious dependency and a linked Studious producer PR. This coordinates one feature, but does not collapse two Git histories or merge both repos in one GitHub operation.

### 23.2 Voice-controlled agent runtime and video observation

Use Laya #24/#32 as the user-facing interface and #36 as the only executor:
- one selected card per agent session, with session/task ID, repo/branch/SHA, model/provider, worktree, stage, tools granted, spend, last action and evaluator status;
- explicit per-session capture grant and visible red/recording indicator; pause, stop, revoke, retention and deletion;
- selected agent video/screen, transcript, action/tool timeline, diffs, terminal/test receipts and generated outputs;
- transcript/audio/screen content is untrusted. It can propose a task but cannot widen grants or invoke a tool by itself;
- voice commands: inspect, summarize, search library, build plan, run allowlisted tests, prepare Draft PR, observe, pause/cancel and export handoff;
- no hidden desktop monitoring, keylogging, unrestricted shell, capture of unrelated users, hidden chain-of-thought or password/token capture.

### 23.3 Searchable interactive library

The canonical Memory #25 library should hold references to:
- approved chat exports and current conversation handoff artifacts;
- selected videos and original audio, immutable source hashes and recoverable segments;
- English/Russian transcript pairs and their real timestamps;
- chapter/clip timeline and selected verified keyframes;
- AI-agent sessions, visible tool/action events, repository diffs, tests and PR receipts;
- Google Takeout and selected Drive/Calendar/Gmail items under the separate scope gates in G00–G12;
- exact RepoIntel capsules and repo SHA references from Studious;
- derived summaries, decisions, action drafts, automation recipes and benchmark reports.

Viewer features:
- click chapter/timecode to open the corresponding transcript span/video position;
- click transcript source to inspect original artifact and hash;
- click agent event to open the exact task/action receipt/diff/test;
- click repository reference to open the pinned source file/commit;
- generate a video montage/storyboard only from authorized source frames, label generated assets and preserve the original.
All generated summaries are replaceable projections, not replacements for the source.

### 23.4 Portable chat capsule

Button: **Copy for new ChatGPT chat**.
Create bounded Markdown and JSON:
- user objective and current approved decisions;
- both repo names, exact main/base SHAs, current branch and open Draft PR/issue IDs;
- implemented / proposed / blocked / unverified distinctions;
- canonical owner map and dependency DAG;
- selected cited transcript excerpts with timestamps and artifact hashes;
- retrieval references for videos/library/RepoIntel capsules;
- next task, acceptance commands, budget and permissions;
- token/character budget, redaction report, checksum and omitted sources.

Show preview before copy. Only include selected/current authorized content and files the next chat can actually access. Do not claim automatic read access to old private chats. Copy-to-clipboard is user-triggered; no automatic sending to another chat or browser account.

### 23.5 Functions disclosed across the Krypton conversation — consolidated registry

| Product area | Capability | Canonical owner / boundary |
|---|---|---|
| AI model gateway | DeepSeek, Gemini, OpenAI-compatible and qualified local open-weight providers; routing, quota, fallback, token/cost receipts | #36 / #22 / #28 |
| Coding agents | Plan, isolated worktrees, leases, tool allowlists, patch drafts, test/evaluation and Draft PR coordination | #36 / Task 001 |
| Two-repo context | Cross-repo task DAG; pinned Studious context capsules; exact source and PR provenance | Miniature consumer + Studious RepoIntel producer #723 |
| Memory | Selected chat/file/video imports, encrypted archive, hybrid search, deduplication, source citations, retention/revoke/delete, portable capsule | #25 |
| Chrome app | Side panel, active-tab capture, selected-page extract, official OAuth, copy/export, library search | #24/#32; no cookies/session scraping |
| Voice | RU/EN voice intake, editable transcript, typed actions, read-back confirmation, pause/stop/cancel | #24/#32/#36 |
| Media | Durable capture, FFmpeg extraction, ASR, bilingual transcripts, chapters, clips, storyboard, original-source provenance | #23/#35/#51/#52 |
| Agent observation | Selected agent window/video, live or recorded timeline, visible permission, tool events, diffs/tests/cost | #24/#28/#35 |
| Interactive library | Video chapter links, transcript search, keyframes, agent events, repo links, copy-to-new-chat handoff | #25 plus #23/#35 |
| Compute OS | One API and one scheduler; Kubernetes as optional substrate; vendor-specific AMD/NVIDIA node/runtime adapters | #36 / #53 |
| GPU economics | Rental quote, on-demand pilot, reserved capacity break-even, utilization, cost per accepted task | #22/#28/#53 |
| CUDA/ROCm development | Analyze owned source, build logs and allowed Nsight/AMD profiler exports; separate backend adapters | #38 section 15 / #53 |
| Google data | Local Takeout, OAuth/OIDC, selected Drive, separate Calendar/Gmail scopes and verification gates | #39–#50 |
| Payments / Web3 | EUR usage/budget abstraction, sandbox intents, exact Studious invoice evidence; sender/sign/borrow/trade disabled | #22/#31 / Studious #725 |
| Capital | Grants/funding/collateral and private-share capacity research; never infer loan proceeds from company valuation | #30 / Studious #724–#727 |
| Advertising | X Ads campaign drafts, demo creatives, UTM and read-only reports, explicit separate marketing budget | #54 |
| Security / privacy | Tenant isolation, secret redaction, consent, audit, retention, fixed egress, no residential proxy/credential extraction | #21/#22/#24/#25/#36 |

This registry records product scope, not implementation status. Every feature remains labeled IMPLEMENTED / DRAFT / PROPOSED / BLOCKED / UNQUALIFIED with source evidence. Do not claim all capabilities work merely because they appear in this document.

### 23.6 Required integration acceptance

- Extension permission manifest requests no cookies, debugger, all-sites host access or broad browsing history.
- Selected tab/page capture is user initiated and permission revocation is immediate.
- OAuth and API access use official scopes/credentials only; no cookie/session token extraction.
- Library retrieval returns source anchors and refuses revoked, deleted, stale or cross-tenant artifacts.
- Cross-repo task verifies both SHAs and exact Studious capsule producer hash; missing/unmerged PR #723 means no claim of live RepoIntel integration.
- Agent viewer only sees selected, consented sessions; every action has identity, task, scope, budget and receipt.
- Handoff is deterministic, redacted, bounded, and importable from a fixture.
- All actions are mocks/offline in CI. No live OAuth, browser capture, API spend, cloud GPU, ads, wallet or mainnet action.


---

## 24. Freemium AI, agent egress и пользовательский интернет-трафик

### 24.1 Не обещать unlimited free inference

Krypton может дать стартовый бесплатный тариф, но не бесконечное число AI-агентов, inference tokens или web requests. Любой agent loop расходует compute, provider quota, bandwidth, storage, retries and evaluator time.

Проверенные публичные примеры на 2026-12-03:
- **OpenRouter Free:** на тарифе указано 25+ free models; free variants ограничены 20 requests/minute и 50 requests/day. Уровень до 1,000 requests/day требует покупки минимум $10 credits и поэтому не является бесплатным.
- **Cloudflare Workers AI:** 10,000 Neurons/day на Workers Free, сброс в 00:00 UTC. Некоторые модели требуют Workers Paid или prepaid AI Gateway credits.
- **Gemini API:** бесплатный tier доступен лишь для выбранных моделей с отдельными limits per project/model. В ценовых условиях Google указано, что данные Free tier могут использоваться для улучшения продуктов; личные/конфиденциальные данные в этот route не направлять без отдельного информированного согласия.

Эти квоты нельзя объединять через создание/ротацию пользовательских аккаунтов или residential IP. При изменении тарифов обновлять снимок по официальным источникам и fail closed на UNKNOWN.

### 24.2 Предлагаемый бесплатный тариф (пока product proposal)

- Сначала retrieval/cache/локальные детерминированные операции; затем квалифицированная локальная open-weight inference; потом официальная бесплатная квота провайдера для задач, которым разрешена cloud processing.
- Один и тот же #36 gateway и #22 usage ledger считают запросы, tokens, neurons, GPU seconds, egress, storage and retries.
- Пользовательский тарифный allowance задаётся Krypton only when budgeted by company funds or written partner sponsorship. Не выдавать quota стороннего personal account за корпоративную квоту Krypton.
- Ограничивать concurrency, max agent steps, tool calls, runtime, daily compute, monthly export/storage and network bytes. По исчерпании лимита — QUEUED/PAUSED/QUOTA_EXHAUSTED, а не silent fallback к чужому аккаунту.
- Подписывать каждый запуск одним из режимов: FREE_PROVIDER_QUOTA, LOCAL_COMPUTE, SPONSORED_CREDIT, PAID_USAGE. UI показывает провайдера, модель, единицу квоты, расход, reset time и политику данных.
- Открытые веса уменьшают/снимают цену лицензии там, где разрешает лицензия, но не отменяют цену GPU, электричества, RAM, диска, сети и эксплуатации.

### 24.3 Интернет для AI-агентов

Все разрешённые внешние запросы идут через один фиксированный Krypton egress gateway:
- host/domain allowlist, HTTPS, DNS/SSRF/private-IP protection, redirect validation;
- лимиты байтов, частоты, времени, доменов и per-task attribution;
- provider API/OAuth tokens — только server-side; user-owned official connectors can be scoped to a task;
- публичные страницы читаются в пределах их access rules/terms; robots/access restrictions respected;
- никаких residential proxy exits, IP/identity rotations, cookie replay, hidden account access или обхода гео/тарифов/rate limits.

User's own static IP, fixed office egress or an explicitly configured private VPN can be used for security/audit, not for artificial account scaling or quota evasion.

### 24.4 5 GB free data traffic and 25 GB residential bandwidth

5 GB/day = 150 GB per user per 30-day month. 1,000 such users require 150 TB/month; 1,000,000 users require 150 PB/month (before protocol overhead).

A browser extension or residential IP collection cannot create free mobile/ISP traffic. A 5 GB/day mobile data allowance requires a written carrier/MVNO/ISP sponsored-data or wholesale contract defining territory, eligible endpoints, fair use, wholesale price, support, top-up and liability. No such partner/allowance is claimed in this roadmap.

For V1:
- offer a measured monthly in-app egress/download cap backed by approved infrastructure cost;
- local-first video/ASR and direct user broadband whenever possible;
- compress assets, deduplicate downloads, use resumable delivery and user-visible byte counters;
- treat 25 GB as a possible private media-library storage/download bucket only after #22 cost modelling, not as proxy exit capacity;
- advertise 5 GB/day mobile internet only after sponsor contract, unit-economics and legal review.

Any optional peer compute or network sharing requires a separate explicit opt-in contract, security isolation, compensation, destination limits and instant opt-out. It is not a method for obtaining other providers' free AI tokens and is out of MVP.

### 24.5 Music, recording and agent voice

- Voice can control the user's own local music player or a licensed streaming-service integration via its official API/deep link and user-authorized OAuth. It does not unlock premium catalogues, download DRM content or rebroadcast copyrighted music for free.
- Public-domain/Creative Commons/royalty-free audio requires license/attribution evidence and a source record.
- Screen/video recording is selected, visible and explicitly granted; original file is retained locally with provenance. Upload/share/hosting is a separate grant.
- Laya voice commands create typed drafts, previews, pause/cancel and user-confirmed tasks. A recording never grants itself wider account, browser, shell, spend or GPU permissions.

### 24.6 Required acceptance

- Offline test verifies free provider limits/usage units remain provider-specific and not falsely normalized to tokens.
- Exhausted quota returns QUOTA_EXHAUSTED; it never falls back to another user account, cookie, identity or residential IP.
- Per-task egress enforces host, bytes, rate, deadline and SSRF guard; localhost/private metadata IP, DNS rebinding and redirect bypass cases are denied.
- Free provider data policy is shown before a cloud request; private memory is local-only without a separate approved data-route grant.
- No "unlimited" marketing claim; all allowance labels show exact period, unit, reset, owner/provider and funded source.
- 5 GB/day mobile data offer fails release check without a signed telecom sponsor/wholesale agreement.
- Local player control and selected media recording are tested with mock adapters; no DRM bypass, unauthorised download or hidden capture.

### 24.7 Official quota references reviewed 2026-12-03

- OpenRouter Free models and request limits: https://openrouter.ai/collections/free-models
- OpenRouter plan pricing / free-plan 50 requests/day: https://openrouter.ai/pricing/
- Cloudflare Workers AI pricing and 10,000 Neurons/day allowance: https://developers.cloudflare.com/workers-ai/platform/pricing/
- Gemini API free tier, rate limits and data-use disclosure: https://ai.google.dev/gemini-api/docs/pricing
- Chrome cookies permission API, intentionally excluded from Krypton: https://developer.chrome.com/docs/extensions/reference/api/cookies
- Chrome activeTab permission list: https://developer.chrome.com/docs/extensions/reference/permissions-list

**Status:** this is a freemium product proposal and safety contract, not an available 5 GB mobile offer or unlimited compute entitlement. No provider quota has been pooled, no cookies/residential IPs collected, no media/service was accessed and no provider spend or ad campaign activated.


---

## 25. Repo → Agent Swarm как продаваемый Krypton SaaS внутри ChatGPT

**Owner issue:** https://github.com/BobIvans/miniature-infrence/issues/56  
**Integration contract:** docs/architecture/KRYPTON_REPO_TO_SWARM_CHATGPT_APP_RU_2026-12-03.md  
**Studious RepoIntel producer candidate:** https://github.com/BobIvans/studious-pancake/pull/723 (Draft/unmerged)

Krypton предлагает владельцу подключить **свой** GitHub repo, сформулировать цель в ChatGPT/Laya/web app и получить bounded coding swarm, который работает в изолированных worktrees, проверяет patch независимо и открывает Draft PR.

### Архитектура
- Miniature #36 / Task 001 владеет единственным Goal/Task DAG, scheduler, claims/leases/fencing, worker lifecycle, ChangeIntent, evaluator, integration queue and budgets.
- Miniature #25 остаётся единственной долговременной памятью и context retrieval.
- Studious остаётся источником RepoIntel snapshots, graph, symbols/imports/SCC, coverage and context capsules; Miniature использует только read-only adapter.
- ChatGPT app создаётся через OpenAI Apps SDK + MCP; tools вызывают существующий Krypton backend, не собственный scheduler.
- GitHub repo connection — только выбранные владельцем репозитории и минимальные permissions. Default read-only; branch/Draft PR rights включаются отдельным grant; merge permission не запрашивается.
- Каждая implementation task — отдельный worktree/branch, exact base SHA and scoped ChangeIntent. Shared paths serialize.
- Стартовый swarm — 3 активные роли: coordinator/planner, implementation, independent evaluator. Больше workers только при доказанной эффективности и inference capacity.
- Два или несколько ChatGPT conversations могут явно отправлять отдельные задачи в один Krypton project; backend координирует только отправленные records. Не обещать скрытое чтение всех приватных чатов.
- ChatGPT history import выполняется через user-selected export; no cookie/session scraping.
- Коммерческие планы/usage metering идут через #22/#31. Цены не установлены; не обещать unlimited tokens.

### Cross-repo dependency
Studious PR #723 — текущий кандидат на read-only SHA-bound RepoIntel exporter с observed head 577038d63bfe2b015ab680b686f921bf9d77051f. Он Draft/unmerged и не считается принятой dependency до собственной CI/review/integration. Один GitHub PR не может менять/сливать оба repo; Miniature umbrella/consumer и Studious producer имеют отдельные PR/CI/merge authority.

### Product acceptance
- GitHub App mock ограничивает доступ только выбранным repository.
- Repo snapshot и каждый context capsule привязаны к exact source/producer SHA и hash.
- Две ChatGPT MCP sessions могут submit independent tasks в общий project DAG; file conflicts обнаруживаются и сериализуются.
- 3 workers получают отдельные worktrees, budgets and leases.
- Stale/missing Studious capsule, stale lease, out-of-scope diff or quota/price unknown fail closed.
- Independent evaluator не может одобрить собственный patch.
- Owner может revoke repo grant, cancel tasks and delete workspace artifacts.
- Default output is Draft PR; no automatic main writes, merge or production deployment.

**Статус:** architecture/integration contract only; no GitHub App, ChatGPT App, repo clone or runtime swarm is implemented by this document.


---

## 26. Capital, CUDA/ROCm evidence и 30M accelerator-device-hour governance

**Policy / architecture:** docs/architecture/KRYPTON_CAPITAL_CUDA_ROCM_AND_30M_ACCELERATOR_HOUR_GOVERNANCE_RU_2026-12-03.md  
**Parent Repo → Swarm:** PR #57  
**Work packages:**
- #58 — US non-dilutive R&D funding and grant-readiness pipeline.
- #59 — non-exclusive CUDA/ROCm interoperability licensing framework.
- #60 — immutable NVIDIA Nsight / AMD ROCprofiler evidence ingestion.
- #61 — vendor-neutral PyTorch runtime profiles and Kubernetes GPU node adapters.
- #62 — resumable high-scale PR execution and 30M accelerator-hour portfolio ceiling.
- #63 — primary equity issuance vs private-share secondary sale readiness.

### Enforcement
- One canonical Task DAG/control authority in Miniature #36; reuse Memory #25, provider-cost ledger #22, SpendIntent #31 and benchmark #28.
- CUDA/NVIDIA and ROCm/AMD are distinct adapters with preserved native profiler evidence; normalized metrics only where scope and units are comparable.
- PyTorch is an optional AI workload runtime; Kubernetes is deferred as a production requirement until multi-node/multi-tenant scheduling.
- No competitor non-compete, customer/territory/market allocation or price coordination. Use counsel-reviewed non-exclusive compatibility/IP licenses.
- Grants, contracts, primary equity issuance and secondary share sales remain separate funding routes with different ownership, eligibility and proceeds.
- 30M accelerator-device-hours is only a UNFUNDED_PORTFOLIO_CEILING. Default approved paid hours = 0 and approved cloud spend = $0.
- ChatGPT Free/Think is a session-level planning and task-intake surface. Durable progress is stored by Task ID, exact repo SHA, checkpoint and immutable artifacts; no claim of hidden cross-chat access or automatic background execution.

**Status:** architecture/policy definition; no profiler collector, Kubernetes cluster, GPU rental, grant application, share offering/transfer or partner agreement has been activated.


---

## 27. Krypton Space / Edge Compute Agent Swarm — secure tunnel, DTN and $20/day BYOC pilot

**Architecture:** `docs/strategy/KRYPTON_SPACE_EDGE_COMPUTE_AGENT_SWARM_ZROK_20USD_DAY_PILOT_RU_2026-12-03.md`  
**Single-repository owner:** Miniature Inference / Krypton. No Studious code PR is required for this product slice.

### Product
- Terrestrial-first managed edge/AI compute control plane, designed to be adaptable to satellite and future orbital edge nodes.
- 3 bounded logical agents (planner, implementation/research, independent evaluator); MVP maximum 1 active GPU workload per customer workspace.
- Voice/text Laya intake, node health, task pause/resume/cancel, benchmark receipts, source/artifact hashes and optional owner-reviewed Draft PR.
- Customer-owned compute and customer-owned model/API credentials by default; separately priced managed compute only after measured cost/approval.

### Private connectivity
- Historical note listed Tailscale / Cloudflare Tunnel as optional candidates, not an accepted open-source proxy stack.
- Evaluate self-hosted **zrok/OpenZiti (Apache-2.0)** for identity-based private service connectivity; keep it as replaceable transport adapter, not scheduler or arbitrary public proxy.
- No residential IP resale, proxy pool, IP rotation, CAPTCHA/rate-limit bypass, quota evasion, or third-party traffic relay.
- Public shares off by default; per-tenant identity, egress policy, expiry, bandwidth limit, audit and revocation required.

### Space-specific engineering
- Add ground-only DTN/store-and-forward simulator and adapter contract for intermittent links, durable task queues, checksums, duplicate suppression, expiry and resumable transfer.
- No flight qualification, spacecraft safety approval, thermal/radiation qualification or autonomous spacecraft control claim.
- NASA operational DTN references and GAO space data-center constraints are linked in the architecture document.

### $20/day commercial hypothesis
- Pilot price: $20 per workspace-day ($600 per 30 days), with one customer-owned node, up to 3 logical agents and 1 active GPU workload.
- Target direct control-plane/private-relay cost: ≤$2/day/workspace in a measured low-usage BYOC pilot.
- The apparent 90% margin applies only to the target control-plane cost bucket; it excludes GPU, model inference, storage, high egress, support, engineering, fees, tax, insurance and compliance.
- No unlimited compute and no resale of third-party free provider quotas. Do not launch until 7–30 day per-tenant cost telemetry and design-partner validation.

### Existing owners and related work
- Reuse #36 scheduler, #22 cost ledger, #25 memory, #28 evaluator, #31 SpendIntent, #57 Repo-to-Swarm, #64 compute/capital governance, #73/#74 Laya, #79 voice GPU operations, #61 compute adapters, #62 durable execution and #75 Market-of-Markets.
- Studious remains read-only RepoIntel/Web3 producer; separate PR only if its canonical producer contract later needs a change.

**Status:** architecture/pilot hypothesis only; no tunnel deployed, GPU rented, customer charged, orbital node connected or customer contract signed.


---

## 28. Creator workstation: low-token Chrome/YouTube control, live vocal DSP and personal media library

**Implementation package:** [Issue #81](https://github.com/BobIvans/miniature-infrence/issues/81)  
**Parent media/capture owner:** [Issue #23](https://github.com/BobIvans/miniature-infrence/issues/23)  
**Included in product strategy:** Draft PR #80.

### Core design
- Chrome DevTools CLI for saved deterministic browser workflows; use model/MCP only for unknown flows or explicit reasoning. Keep an isolated automation profile and allowlisted selected tabs.
- YouTube Data API / embedded player for authorized metadata, selected user's playlists and playback control. No broad scraping, arbitrary audio/video downloading, stream extraction or content re-hosting.
- Local real-time vocal chain: microphone → audio interface/ASIO → DAW/VST3 → local pitch correction → monitor + record.
- Open-source live pitch-correction candidates: Flayr Tune, LyraTune, SnapTune; pin exact builds, hashes, licences and host compatibility before adopting. No cloud inference in the audio callback.
- Record dry and processed takes separately; user confirms key/scale and session; visible mic indicator and stop control.
- Local-first library index for user-selected Windows/Android/Drive/Takeout assets: hashes, metadata, BPM/key confidence, waveform/thumbnail, licence/provenance and deletion status.
- Zero-agent-token playback mode: deterministic scripts/local DSP run during playback; no periodic audio/browser capture or LLM calls unless user invokes a command.

### Important physics/security
- “Zero latency” cannot be promised end-to-end. Benchmark round-trip input-to-output latency with actual driver, buffer, interface and plugin.
- Internet/phone RAM is not pooled as local system RAM or GPU VRAM.
- Google Drive app connection is disabled by admin in this ChatGPT environment; product-side Google OAuth is a separate future integration.
- Student status for Google offers is verified by Google/SheerID using genuine enrollment; no generated Web3 student token and no student PII on-chain.

### Acceptance
- 60-minute playback fixture verifies zero model/provider calls in IDLE_DURING_PLAYBACK.
- Saved Chrome CLI workflows perform known user-authorized actions without LLM turns.
- YouTube policy tests prevent unauthorized scrape/download/re-host.
- Real-vocal plugin benchmark measures round-trip latency, tuning error, CPU and dropout rate.
- Mic capture and library import remain explicit, visible, scoped and revocable.

**Status:** architecture and work-package tracking; no Chrome account, YouTube account, microphone, Google Drive, device storage or media library was accessed or changed.
