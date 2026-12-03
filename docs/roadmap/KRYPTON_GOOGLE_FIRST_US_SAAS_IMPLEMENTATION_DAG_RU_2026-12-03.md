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
