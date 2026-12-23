# Krypton Creative Cloudroom — integrated product and execution contract

**Status:** proposal + machine-readable contracts only. This is not a running site or active worker system.  
**Parent:** https://github.com/BobIvans/miniature-infrence/issues/163  
**Related OPEN/DRAFT proposals:** PR #144 (capability/security boundary), PR #159 (compute/Codex handoff), PR #160 (voice/creator workflow). They are references, not merged runtime dependencies.  
**Base:** main at 90cd33f218723b62a4f81d5970955d5747d42bf3 (2026-12-22).  
**Execution posture:** no dispatch, GPU/cloud launch, payment settlement, wallet signing, public publishing, deployment or merge is enabled.

## 1. Product decision: one creative workspace

Krypton should feel like one chat-first studio. A user describes an outcome in Russian or English by voice or text; Krypton creates one editable project; specialist agents create and verify parts of that project; the user receives a playable/viewable preview and continues by chatting.

One project spine connects:

- **Voice and idea intake:** explicit recording, transcription, selected-file import, source references and consent.
- **Writing room:** original lyrics, rhyme/meter suggestions, hooks, translation/localization and revisions.
- **Music room:** track brief, tempo/key metadata, user-supplied or licensed audio, vocal takes, stems, arrangement/mix jobs and version history. Real-time monitoring stays local; asynchronous AI jobs stay outside the audio callback.
- **Video and clips:** waveform/beat markers, scene plan, subtitles, vertical edits, cover art, RU/EN/LV variants and export packages.
- **Creator workspace:** project library, profiles/channels, playlists, draft feed, calendar and analytics. Public UGC, live streaming and broad recommendation feeds are later phases after moderation, rights/takedown and delivery economics are demonstrated.
- **Growth room:** organic post drafts, creative variants, captions, UTM metadata and read-only performance reporting. Paid campaigns remain paused until campaign-specific authorization exists.
- **Cloudroom / app builder:** the same chat can request a landing page, creator tool or internal app. Codex workers receive scoped tasks and isolated worktrees; they return patches, tests and preview artifacts.
- **Compute catalog:** show only capacity with evidenced provider, region, hardware/runtime, terms, availability, quote expiry and cost. Research grants and promotional credits are not resale capacity.
- **Web3 intelligence and payment boundary:** public chain/token/pool evidence is read-only. App billing/invoices are separate from DeFi analytics. No worker holds wallet keys or signs/broadcasts transactions.

A CreativeProject links brief → source assets → rights evidence → lyrics → audio versions → clip versions → localization → campaign drafts → code/tools → analytics. Every derivative retains parent artifact, source hash, rights state and responsible task ID.

## 2. End-to-end user journey

Example: “Сделай из моей голосовой заметки трек и три вертикальных клипа на русском и английском; подготовь страницу релиза, но ничего не публикуй.”

1. **Chat intake:** capture an explicit voice note or accept an uploaded recording; show transcript and editable brief. No hidden microphone, browser, tab, cookie or screen collection.
2. **Project compiler:** create one CreativeProject and a typed TaskEnvelope. Ask about missing rights or ambiguous intent; a URL is not permission to extract or remix media.
3. **Plan preview:** show DAG stages, agents/capabilities, outputs, dependencies, cost estimate, budget ceiling and actions that are draft-only.
4. **Parallel production:** bounded independent workers handle lyric/rhyme research, arrangement suggestions, audio processing, clip/edit/caption variants, translation, cover/metadata and (when requested) site/code tasks. Each task has one artifact owner. Workers exchange artifact references and typed events, not shared writable folders.
5. **Rights and quality review:** a separate reviewer checks asset rights, voice/likeness consent, transformations, provenance, moderation and output quality. Unknown rights mean no remix, monetized export or publication.
6. **Preview:** return playable audio, video preview, lyrics, subtitles, source references, change list, tests (for code) and usage estimate.
7. **Chat-led revision:** user says “сделай припев короче”, “подними вокал”, “добавь субтитры” or “сделай второй вариант”. The compiler creates child tasks within the existing grant; it cannot broaden permissions or budget.
8. **Action gate:** save drafts and run approved checks automatically. Consequential external actions require approval for the exact target and payload. Payments require a separate step-up factor or provider-hosted authorization.

## 3. Shared objects create synergy

Do not build separate identities, project libraries, memories, task queues or ledgers for each creative app. Integrate providers as replaceable adapters around a small common domain:

| Shared object | Used by | Invariant |
|---|---|---|
| Workspace / CreativeProject | chat, music, video, creator, coding | one project ID and owner; immutable history |
| SourceAsset + Consent + RightsEvidence | voice, music, clips, creator, ads | source hash, origin, consent, ownership/licence, territory, term and permitted uses |
| TaskEnvelope / Task DAG | every specialist agent and integration | parent goal, exact scope, dependency IDs, budget and expiry |
| CapabilityGrant / ChangeIntent | Codex, media workers, provider adapters | least privilege, exact task/scope, bounded budget, revocation |
| ArtifactReceipt | lyrics, audio, video, web app, evidence | immutable hash, parent refs, version and verifier result |
| UsageReceipt | inference, GPU, audio/video processing, storage and egress | measured usage and capacity class; no invented token/GPU capacity |
| ApprovalReceipt | draft-to-publish, code integration, provider and financial actions | action digest, target, amount/scope, expiry and one-time nonce |
| Decision/Event record | all surfaces | source provenance, actor, policy version and append-only correction |

Connect Descript, OBS, model providers, storage, distribution platforms and payment providers only through named adapters with separate capability and health records. Verify each provider's current API, permission model, terms and licence before enabling it. An installed connector does not make every action permissible.

## 4. Coding agents can operate buttons through grants

The target interaction is **chat-first operation**: the user describes work; agents invoke typed application actions through the server-side tool/API layer. They must not blindly click arbitrary browser buttons, reuse browser sessions or scrape cookies. A tool call is checked at the service boundary; UI visibility is not authorization.

### Pre-authorizable actions

A workspace owner may issue a bounded, revocable standing grant for:
- read selected repositories/files and existing issues/PRs;
- create a dedicated branch and isolated worktree;
- modify only admitted paths under a versioned ChangeIntent;
- run allow-listed tests, linters and offline fixtures;
- create/update a **draft** PR and add progress/evidence comments;
- prepare music/video/campaign drafts using user-owned or licensed assets;
- create child tasks whose scope and budget are strictly inherited;
- query read-only provider quotes and public Web3 data.

For this class, one initial policy setup means the owner need not press a button for every test, branch, draft or status update. The service still checks grant expiry, scope, budget, idempotency and revocation immediately before each action.

### Actions that are never implied by “do everything”

| Action | Required gate |
|---|---|
| Merge protected code / change protected branch | explicit approval of exact PR + head SHA; single integration writer; clean protected evaluation |
| Production deployment / public release | exact target, version and rollback plan; fresh explicit approval |
| Publish creator content / start livestream | exact account, assets, rights, audience, destination and schedule; explicit approval |
| Activate or spend on ads | exact account, campaign, audience, creative, dates, currency and daily/total cap; explicit approval |
| Charge/transfer money or settle payment | exact payee, amount, currency, invoice and provider quote; provider-hosted authorization or separate step-up factor |
| Wallet signing, transaction broadcast, borrowing, swaps or custody | denied to agents; no private key in worker context |
| Read secrets, expand account permissions or change policy authority | denied to workers; owner/operator-controlled path |

A typed chat confirmation may authorize a low/medium-risk action when policy permits. High-impact payment and wallet operations require a separate strong factor or the payment provider's own authorization. Approval is bound to the exact canonical action digest and expires quickly; it cannot be reused for a different amount, target or payload.

### Chat command examples

- “Разрешаю этой задаче создавать ветки, менять только apps/krypton/** и открывать Draft PR; бюджет 0 EUR до отдельного подтверждения.”
- “Автоматически запускай unit/contract tests и публикуй отчёты в PR.”
- “Подтверждаю создание Draft PR для задачи TASK-123 на SHA …” (only after the system displays the exact diff and target).
- “Подготовь оплату счёта на 12.00 EUR, но не отправляй её.” (creates an intent, not settlement).

“Продолжай”, “swarm it”, a voice recording or an agent recommendation never becomes an unlimited standing grant.

## 5. Three-repository ownership

| Repository | Sole responsibility | Must not become |
|---|---|---|
| miniature-infrence | product/control plane: Goal/Task DAG, scheduler, identity, grants, ChangeIntent, approval policy, STOP, EventStore, project API/UI contracts and canonical EUR usage ledger | second ledger, task scheduler or authority inside a provider |
| super | worker/runtime plane: hardware/model capability, Codex/media/compute adapters, isolation, benchmarks, worker telemetry and Artifact/Usage receipts | customer scheduler, user account system or second billing ledger |
| studious-pancake | evidence plane: exact-SHA RepoIntel/context capsules, source research, public Web3 evidence and offline/paper simulations | creator database, product scheduler, wallet custody or live transaction signer |

Cross-repo contracts are versioned. Every code task pins repo + base SHA. Every context capsule pins source SHA and hash. One designated integration writer owns each shared interface; separate agents can research and test independently.

## 6. Contract set in this PR

- task-envelope.schema.json: task, source, creative intent, execution, capabilities and budget.
- action-grant.schema.json: actor, target scope, per-capability mode, inherited child-task limits and revocation.
- approval-receipt.schema.json: one-time approval bound to an exact action digest, target and expiry.
- artifact-receipt.schema.json: code/media/evidence provenance and independent verification.
- usage-receipt.schema.json: token/compute/storage/egress evidence and lawful capacity class.
- payment-intent.schema.json: invoice preparation and settlement boundary; agent signing is structurally false.
- krypton-surface-manifest.json: modules, phases, owners and feature flags.
- examples/voice-to-song-to-clips.task.json: illustrative only; it does not dispatch workers or claim real asset rights.

Schemas set additionalProperties=false at the top level and on nested objects where explicitly declared. A future validator must also enforce cross-field policy rules (including non-billable research/promotional capacity, action/approval mode compatibility, scope inheritance, time ordering and approval replay rejection). Contract changes require a version bump or explicit compatibility note. Amounts are decimal strings or integer minor units, never binary floating-point money.

## 7. Build sequence

**Wave A — integrated spine**
- Add project/task/artifact/source/rights identifiers and contract validation in Miniature.
- Add chat-first task composer, project timeline and approval inbox; preserve accessible keyboard and mobile surfaces.
- Add one task adapter: Codex CLI/SDK/App Server for isolated coding work, but only through Miniature TaskGrant and ChangeIntent.
- Add deterministic local fixtures/tests for scope denial, grant expiry, stale SHA, duplicate action, approval replay and receipt validation.

**Wave B — creator vertical slice**
- Voice note → editable brief → original lyrics/rhyme → authorized audio draft → vertical clip + subtitles → local preview.
- Use one selected media adapter at a time; compare quality and actual cost. Recording is explicit and visible, and raw media retention is configurable.
- Unknown rights = draft-only; no public export/monetization.

**Wave C — compute and distribution**
- Provider catalog with terms, region, hardware/runtime, quote expiry, reliability and measured usage.
- Integrate official platform APIs after permissions, terms, quotas and review are checked. Publishing remains approval-gated.
- Add creator profiles/feed/community after moderation, reporting, blocking, appeal, age/safety, copyright/takedown and spam controls.

**Wave D — payments and Web3**
- First use ordinary invoice/payment-provider flows with idempotent intents and provider-side authorization.
- Show public Web3 analytics and paper simulations separately from payment status.
- Any future chain invoice requires separate legal, custody, sanctions, privacy, security and provider-capability review. No agent-held signer, private-key storage or autonomous transaction broadcasting.

## 8. Acceptance criteria

- All JSON files parse and each example references the declared schema version.
- Every surface maps to a canonical owner and shared project/task/artifact/usage model.
- The example DAG contains dependencies and rights checks before transformations/export.
- Auto-action grants are explicit, bounded, revocable, time-limited and unable to increase child-task authority.
- Approval receipts bind to a unique action digest, target, amount/scope and expiry; replay is rejected by the future validator.
- Payment intent requires step-up/provider authorization and explicitly forbids agent signing.
- Research grants and promotional credits are not automatically resold or billed as commercial capacity.
- Publishing, spend, production deploy, merge and chain transactions remain disabled absent separate owner-approved gates.
- This PR does not alter PR #127, active hardware scope, dispatch flags or frozen work-package backlogs.

## 9. Honest implementation status

This PR supplies the integrated product contract and machine-readable starting point. It does **not** deliver the finished web/mobile site, production audio generation, a running swarm, Codex sessions, GPU capacity, a payment processor, a wallet or social-platform publishing. Those require subsequent bounded implementation PRs in the owning repositories, independent tests and explicit enablement gates.
