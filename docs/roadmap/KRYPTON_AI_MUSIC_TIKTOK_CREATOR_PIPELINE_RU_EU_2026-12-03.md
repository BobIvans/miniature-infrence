# Krypton AI Music + TikTok Creator Pipeline (RU/EU)

## Purpose
Specify an original-music and short-video production workflow for Russian-speaking creators in Latvia and the wider EU. The pipeline converts a user brief or voice note into original song assets, edited vertical clips, localized captions and a reviewable publishing package.

## Reuse and ownership
- Reuse Laya media import, transcript provenance, local inference and visible review UI from parent PR #32.
- Miniature owns creative task orchestration, provider routing, budgets, approvals and evidence.
- Do not add a second scheduler, media store, memory database or billing ledger.
- This PR is a product/technical specification, not a claim of a deployed music model or TikTok integration.

## Production workflow
1. Brief intake: language, audience, theme, mood, tempo range, duration, platform format and explicit rights declaration.
2. Song creation: original lyrics, melody/chord proposal, arrangement plan, stems and instrumental/vocal alternatives using providers with verified commercial-use terms.
3. Rights ledger: record model/provider, generation date, prompts, source assets, licences, contributor splits, voice permissions and permitted territories/platforms.
4. Audio QA: loudness, clipping, silence, duration, sample rate, stem alignment and export checks.
5. Video package: vertical 9:16 edits, subtitles, hook variants, cover, caption, hashtags and RU/EN/LV localization.
6. Human review: preview every song/video/caption and approve each publishing destination separately.
7. TikTok export: default to downloadable package or TikTok draft upload. Direct posting remains disabled until the app has approved API access, the user authorizes the scope and each post is explicitly confirmed.
8. Analytics: ingest only authorised metrics; distinguish views, watch time, completion, shares and conversions; do not promise virality or revenue.

## TikTok policy gates
- Follow TikTok Content Posting API prerequisites and UX: creator information query, explicit post consent, authorised video.publish scope, and API audit for public visibility. Unaudited API clients may be restricted to private visibility.
- Prefer user-reviewed drafts. Do not automate engagement, fake views, follow/unfollow, spam, scraping or bypass platform limits.
- Label realistic AI-generated or significantly AI-altered audio/video when required by TikTok rules. Never impersonate a real person's voice or likeness without permission.
- Use only original or properly licensed music, samples, footage, fonts and voices. No unlicensed artist imitation, ripped tracks or false endorsements.
- No paid promotion, ad spend, account creation or public posting is included in this specification.

## EU/RU creator positioning
- Position as a creator tool built in Europe: Russian-first creation with English/Latvian localization, creator-owned rights records, privacy controls and portable exports.
- Initial pilot: one creator, one owned account, 3–5 original tracks, 2–3 short-form edits per track, manually approved drafts.
- Competition benchmark: compare content quality and production cost against a small, consented reference set; no fabricated competitor claims or purchased engagement.

## Acceptance gates
- Every generated asset has a provenance and licence record.
- Export validation checks format, codec, duration, subtitles and audio quality.
- Posting cannot occur without destination-specific approval and valid TikTok authorization.
- AI disclosure and copyright checks are part of the review checklist.
- Analytics are reproducible and tied to the exact content version.

## Scope and status
- Documentation-only. No songs generated, accounts connected, TikToks posted, ads purchased, or paid APIs invoked.
- API eligibility, commercial music rights and provider terms must be verified before implementation.
- Draft stacked on Laya workbench PR #32; no merge requested.
