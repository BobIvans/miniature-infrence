# Miniature Creator Studio and Social Distribution — Executable Product Specification

**Date:** 2026-12-09  
**Parent mission:** Miniature PR #94  
**Status:** Product/engineering specification only. No public social network, real-time autotune engine, Spotify integration or automatic publishing is claimed as deployed.

## 1. Product outcome

Build a creator workspace where a person can turn their own idea, voice recording, selected screen recording or rights-cleared reference into multiple content formats:

- Russian story, rap, spoken word or podcast;
- meaning-preserving English adaptation;
- voice recording, pitch correction/autotune and audio effects;
- voice + instrumental / beat;
- captioned short video and long-form version;
- text post, topic card, learning clip or product demo;
- private Library asset and approved export to external platforms.

The platform may later include its own short-video feed and creator marketplace. The first release is a creator production workflow, not an attempt to reproduce the full TikTok, YouTube, Spotify and X infrastructure simultaneously.

## 2. First creator journey

1. **Start a project:** choose Voice, Rap, Podcast, Tech clip, Learning, Product demo or General video.
2. **Add source:** type a brief, record own voice, upload owned media, or save a permitted reference URL.
3. **Capture visibly:** when recording a browser tab or PC screen, the user selects the exact tab/window and starts/stops capture. Show a persistent recording indicator.
4. **Transcribe and index:** preserve original audio/video as private source if retention was selected; generate transcript, timecodes, speaker labels where appropriate, scenes and source hash.
5. **Generate options:** draft hook, story, lyrics, English adaptation, captions, shot list, title, description and 9:16/1:1/16:9 edits.
6. **Create and mix:** edit text/timing, add a licensed instrumental or owned beat, preview voice effects, align captions and export.
7. **Verify rights and claims:** check voice, lyrics, image, footage, music, sample and product claims.
8. **Approve destination:** export or publish only after the user previews the exact asset hash and destination-specific permissions.
9. **Learn from results:** ingest authorised aggregate analytics, update the user's declared preferences and improve the creator workflow.

One source should be reusable across all the user's approved outputs. Do not copy multi-gigabyte source video into each derivative; use immutable source references and versioned render recipes.

## 3. Media and recording controls

### 3.1 Screen and feed observation

Use existing W5-01/W5-02 capture and W7-03 recording owners. The capture UI must show:
- selected display/tab/window and capture categories (screen, tab audio, microphone, system audio);
- exact start/stop state and recording duration;
- visible pause/stop indicator;
- local versus named cloud processing;
- raw-media retention choice and delete control;
- source hash and derived asset lineage.

Always-on or background 24/7 recording is not part of MVP. A user watching TikTok, YouTube or another feed may save a URL/bookmark, selected timestamp or their own commentary. A screen recording of third-party material does not grant a right to republish that material. The product must not silently capture the entire browsing feed, read browser cookies, scrape private platform APIs or re-upload another creator's content without rights.

For third-party content, use one of:
- official embed/link with source attribution;
- permitted official API data;
- user-uploaded content with a rights declaration;
- user-created commentary/reaction using only the material they are authorised to use.

### 3.2 Voice and audio engine

The first practical version should use a local audio effects chain where supported:
- microphone input with clear user consent;
- headphone/monitor output to reduce feedback;
- low-latency input/output buffer;
- pitch correction/autotune preview, key/scale controls and adjustable correction strength;
- EQ, compressor, reverb, delay and noise gate;
- record dry and processed versions as separate linked assets;
- export a mixed file with a processing receipt.

Cloud audio processing requires a selected provider, disclosed data route, retention settings and explicit action. Do not retain microphone input after a session is stopped unless the user saves it.

The user's own voice can be processed. Voice conversion or cloning of another identifiable person requires the appropriate rights and explicit consent; default to no third-party impersonation. Model training on the user's voice is a separate opt-in and is not required for audio editing.

## 4. Russian-to-English music and storytelling adaptation

Create a dedicated CreativeAdaptation workflow instead of treating translation as a single text-generation prompt.

Input:
- original Russian lyrics/story/voice transcript;
- genre, energy, audience, intended format and emotional effect;
- optional BPM, beat, key and target syllable count;
- user's preferred vocabulary and words that must remain unchanged.

Generated, editable outputs:
- source-faithful English meaning;
- singable/performable English version;
- line-by-line alignment between original and adaptation;
- syllable count, stress/accent and approximate rhythm per line;
- rhyme family and end-word suggestions;
- pronunciation and phonetic guide;
- bilingual captions and short-form hook variants;
- version difference and user approval state.

Quality checks:
- preserve the intended meaning and emotional arc;
- do not silently replace sensitive or personally important references;
- show where a rhyme or rhythm choice changed literal meaning;
- use human approval for final lyrics and translation;
- keep the original-language source immutable.

The output is a creative adaptation proposal, not a claim of perfect translation. A fluent reviewer should approve publication-quality English lyrics.

## 5. Content types and the future feed

The initial content model should support multiple native lanes, so the future feed does not treat every post as the same object:

- VOICE — short voice note, narration or podcast excerpt;
- VOICE_BEAT — user voice with owned/licensed instrumental;
- MUSIC — original or rights-cleared song, snippet or remix;
- VIDEO_SHORT — vertical clip;
- VIDEO_LONG — long-form recording;
- TECH — coding, product, AI or engineering content;
- LEARNING — educational card, tutorial or lesson;
- STORY — text-first narrative, poem or rap;
- REFERENCE — a saved link or bookmark, not a rehosted copy of third-party media.

Each post carries owner, creator, language, licence/rights receipts, source asset IDs, derivative lineage, moderation state, visibility, comments/remix policy, audio metadata, captions, and export/share permissions.

### 5.1 Feed MVP

Start with a private creator feed inside Miniature that displays the user's own approved outputs and selected references. Add:
- lane filters;
- saved playlist/collection;
- following/creator bookmarks only after social-account consent;
- “Remix my version” and “Create response” actions;
- topic/interest preference controls;
- an explanation for why a Miniature-owned item is recommended;
- report, hide and block controls.

Use first-party user actions and declared interests to rank the user's own or authorised content. Do not infer sensitive traits or use private chats, repository code, cookies, hidden browsing history or cross-site fingerprints for feed ranking or ads.

### 5.2 Public social network as a later stage

A public short-video network is a substantial separate product requiring:
- reliable video upload, transcode, moderation and delivery;
- creator identities and account recovery;
- rights/licensing, takedown and repeat-infringer process;
- safety, reporting, appeals and age-appropriate design;
- spam/bot/fraud protection;
- privacy, portability, data deletion and security;
- recommendation transparency and ranking controls;
- creator payout accounting, tax and chargeback controls;
- trust/safety operations and infrastructure cost.

Therefore the first release should use the existing creator workspace and a private/invite-only feed. Expand to a public network only when content quality, rights checks, moderation and delivery economics are proven.

## 6. Spotify and external destination integrations

Use the typed connector registry (W3-03) with user OAuth and exact scopes. Do not simulate integrations by browser-cookie reuse.

Spotify:
- initially allow the user to connect an account, inspect permitted playlist metadata and create/update playlists using tracks available in Spotify's catalog and the permissions actually granted;
- retain Miniature-generated original audio in the user's Miniature Library as a separate media asset;
- do not promise that arbitrary locally generated MP3s can be inserted as playable Spotify catalogue tracks;
- publishing original recordings to streaming catalogues requires a suitable distribution/rights route, not merely a playlist API.

TikTok, YouTube, Instagram, X and other platforms:
- use the official API, embed or export flow available to the exact app/account and country;
- show upload scopes, moderation status, destination, privacy visibility and review state;
- do not repost automatically when the platform does not grant the required API access or the source rights are unknown;
- keep the portable master asset and captions inside Miniature so the creator may download and publish manually.

Where an official publishing API is unavailable, the workflow ends in a destination-specific export pack, not a fake “posted” status.

## 7. Monetisation and compute incentives

Possible revenue mechanisms to validate in order:
1. creator workspace subscription or paid render packs;
2. team/agency workspace and collaboration features;
3. paid storage/transcription/render tiers with transparent limits;
4. marketplace fee for licensed assets, beats or production services;
5. clearly labelled sponsored placements inside Miniature-owned inventory;
6. creator revenue share after qualified views, fraud controls and payment operations exist;
7. partner-funded compute credits or capped creator grants.

A compute reward is an actual awarded/contracted credit pool or funded Miniature subsidy, not a promise that every creator receives unlimited free AI. The platform must show per-user quota, route, model, input/output tokens, estimated/actual costs, expiry and sponsor/funding source. Credits cannot be double-counted as cash revenue and must have a liability/expiry policy.

Ads must be visibly labelled and kept separate from organic ranking and AI recommendations. Never sell private creator voice, transcripts or drafts to advertisers.

## 8. Implementation mapping and order

Reuse existing mission task owners:

| Order | Existing task(s) | Deliverable |
|---|---|---|
| P0 | W5-01, W5-02 | User-started media capture, private ingestion, transcript/source receipts |
| P1 | W5-03, W7-03 | Searchable media timeline, scene/timecode retrieval and selected-reference workflow |
| P1 | W7-17 | One recording → verified storyboard → reviewed multi-format output |
| P2 | W7-24 | Russian master, English creative adaptation, own-voice processing and licensed music provenance |
| P3 | W7-19, W7-23 | First-party sponsored creator discovery with privacy-safe aggregate reporting |
| P4 | W7-09 and future approved mobile work | Mobile capture/share companion and public-feed qualification |

Do not create a second capture service, media archive, rights registry, sponsor ledger or function catalogue. Extend existing owners and interfaces.

## 9. First acceptance demo

The smallest credible Creator Studio demo is:
1. user enters a Russian rap/story brief or records their own voice;
2. Miniature stores the source privately with source hash and consent/retention receipt;
3. transcription and line timing are generated;
4. one English adaptation is proposed with aligned lines and rhythm notes;
5. user adds an owned/licensed instrumental and previews a local audio effect chain;
6. Miniature generates a 9:16 storyboard, subtitle file and a text post;
7. user approves or edits each asset and destination;
8. the final export has a reproducible manifest linking all inputs, rights and versions.

No public posting, monetisation, playlist write or third-party repost occurs without a separate approved action.

## 10. Required tests

- visible capture start/stop and permission revocation;
- microphone indicator and no post-stop capture;
- source/derivative hash lineage and retention;
- rights/voice/music/sample missing-state blocks export;
- RU/EN alignment, subtitle timing, rhythm metadata and manual edit retention;
- external content cannot be re-uploaded without a rights receipt;
- Spotify connector uses only scopes granted and catalogued tracks;
- external post status is based on actual API receipt;
- ad disclosure and organic ranking independence;
- credit exhaustion and no negative/unfunded compute balance;
- public/private visibility, deletion and moderation gates.

**Canonical owners:** W5-01/W5-02/W5-03/W7-03/W7-17/W7-24.