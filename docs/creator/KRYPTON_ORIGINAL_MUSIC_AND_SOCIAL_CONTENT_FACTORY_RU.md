# Krypton — Rights-Aware Russian Creator & Music Video Factory

**Date:** 21 December 2026  
**Market owner:** Latvia / EU creator account; Russian-language audience and regional expansion subject to platform availability and local law.  
**Delivery mode:** Draft-first creator workflow; human-controlled publication.  
**Status:** Proposed implementation specification. Not an active publishing integration and not a claim that monetization is enabled.

## 1. Product goal

Build a repeatable, voice-operated production desk for original music, creator videos and AI startup content.

A user can say in Russian:
- "Сделай 20-секундный тизер моей новой песни."
- "Подготовь три версии клипа: X, TikTok и YouTube Shorts."
- "Переведи мой припев на русский, сохрани смысл и ритм."
- "Подготовь movie commentary edit из разрешённых кадров."
- "Собери контент-план о том, как мы строим Krypton."
- "Сделай черновик поста с демонстрацией voice-to-code."
- "Подготовь письмо для музыкального менеджмента с предложением официального feat."

The system produces scripts, lyrics drafts, shot lists, subtitles, edit decision lists, audio/video derivative files, captions, platform-specific exports, source/rights manifests and review cards.

**It does not publish autonomously, fabricate an artist collaboration, clone a real artist's voice, use uncleared tracks or film footage, or claim an unshipped Krypton feature is already live.**

## 2. Reuse existing Miniature owners

Do not create a second media engine, recorder, local memory database, scheduler, task graph, spend ledger or marketing agent.

- #23 / #35 — capture session durability, source media, transcripts, edit pipeline and artifact receipts.
- #25 — canonical personal/media library, provenance, source references, retention and deletion.
- #24 / #32 — Laya desktop, voice intake, session selection and approval UI.
- #78 — selected-tab music recognition, local song history and voice-controlled playback/metadata actions.
- #81 — creator workstation, local vocal workflow, DAW and low-token content tools.
- #54 — X Ads draft creation, campaign approval, UTM and ad reporting.
- #22 / #31 — sole usage/cost ledger and spend authorization.
- #36 — sole Task DAG, scheduler, worker leases, evaluator, permissions and STOP.

No second X or TikTok account controller should bypass the canonical approvals.

## 3. Rights and identity ledger (hard gate)

Every media asset must have an explicit rights status before it can enter a public/commercial export:

- OWNED_BY_USER
- LICENSED_FOR_PLATFORM
- LICENSED_FOR_CROSS_PLATFORM
- PUBLIC_DOMAIN_VERIFIED
- PERMISSION_PENDING
- COMMENTARY_REVIEW_REQUIRED
- PROHIBITED
- UNKNOWN

Required manifest fields:
- asset_id, asset_type, file_hash, source_url or source_device;
- work_title, composition_owner, sound_recording_owner, performer(s), publisher/label where known;
- license/permission document reference and SHA;
- allowed territories, platforms, organic/commercial/ad use, derivative/remix/sync rights;
- term/expiry, attribution requirements, credit wording and restrictions;
- user declaration, reviewer, review timestamp and state;
- voice/likeness consent for every identifiable performer/AI voice;
- source-media and derivative artifact lineage.

Missing rights = export may be watermarked/private preview only. Publishing or ad use remains blocked.

### Critical distinctions

1. A license to use a sound inside TikTok does not automatically grant rights to export it to X, YouTube or an off-platform MP4. TikTok's Commercial Music Library terms and available tracks are region/placement-specific.
2. A film clip may involve separate rights in the film, script, score, sound recording, performer likeness and subtitles. A music license does not clear the movie scene.
3. "Fan edit", filters, speed changes, captions or a short duration do not automatically make a derivative lawful or eligible for monetization.
4. Commentary, criticism or review may have jurisdiction-specific exceptions, but those are not automatic platform licenses. Require a human legal/editorial review before using third-party footage.
5. The user may record and use their own voice and instrumental performances, or works for which they have written permission.
6. Never label an unconfirmed concept as an official collaboration with OG Buda, Baby Cute or another artist. A public release using their name, likeness, voice, composition or master requires written permission appropriate to that use.

## 4. Original Russian music workflow

### Inputs

- User-owned lyric sheet, melody, instrumental, reference voice recording or DAW project.
- A language/locale target (Russian, Latvian, English or a selected mix).
- User's intended message, mood, tempo/key if known, length and distribution platform.
- Optional references described by broad attributes (e.g. melodic trap, dark piano rap, energetic club rap, atmospheric drill); do not copy a named living artist's exact style, flow, melody, lyrics or vocal identity.

### Transformation pipeline

1. Ingest user-provided original material and assign source hashes.
2. Transcribe the user's vocal take locally where possible.
3. Normalize Russian spelling and punctuation without silently changing meaning.
4. Create a faithful translation/adaptation plus separate singable version.
5. Preserve line meaning, rhyme intent, syllable counts and stress notes as review suggestions, not guaranteed exact musical fit.
6. Generate alternative hooks/verses from original prompts, not from unlicensed lyrics.
7. Produce a performance guide and lyric sheet.
8. User records final vocals in their own voice or with a consenting vocalist.
9. Keep dry take immutable; save tuned/processed version as a separate derivative.
10. Render stems/preview, caption, credits and distribution metadata.
11. Run rights, privacy, AI disclosure, language and quality checks before release.

### Official collaboration path

For an aspirational OG Buda / Baby Cute feature:
- treat them as independent prospective collaborators, not confirmed participants;
- prepare a one-page pitch, original demo, split sheet proposal, master/composition ownership outline, budget range, deliverables and intended territories/platforms;
- route outreach to verified management/business contacts;
- do not use their names, photos, voices, unreleased material or likeness to imply endorsement;
- no auto-send. The user reviews recipient and message before sending.

## 5. Movie and short-form video formats

Allowed production lanes:
- user-shot footage;
- original scenes and generated visuals with documented model/output rights;
- licensed stock/video packs with explicit social/commercial/derivative rights;
- verified public-domain films and footage;
- commentary/review format using only the amount and context that an appropriate human reviewer approves.

For a movie-review clip, the creator contribution must be substantial: original narration, critical analysis, comparison, explanation or educational framing. Do not build a pipeline that downloads full films, strips DRM, removes watermarks, or reposts scenes with a song and caption.

Recommended template:
1. 0–2 sec: original hook / question.
2. 2–8 sec: licensed or approved visual context.
3. 8–22 sec: original commentary or creator explanation.
4. 22–28 sec: conclusion and creator identity.
5. 28–30 sec: original CTA to full review or Krypton product page.

The same footage can have distinct edits for each platform only when the license permits those platforms and each export is authored for that destination.

## 6. Platform export profiles

### X

- Prioritize original creator posts, original clips, short threads, development diaries and product demonstrations.
- X Creator Revenue Sharing sunset on 7 September 2026. The current program is Original Content Rewards.
- Current published eligibility includes a supported country, age 18+, account in good standing, eligible Premium subscription, at least 500 verified followers and 500,000 Home Timeline impressions from verified users in the previous 90 days. Meeting thresholds does not guarantee acceptance.
- Original Content Rewards excludes copied/minimally changed/aggregated/cross-posted content and content created or posted using automated means. Therefore agents can prepare post drafts and analytics, but the human publishes eligible reward content manually.
- Do not use purchased engagement, engagement bots, artificial impressions or repetitive engagement bait.
- Keep source project and original master; export a native X-specific version rather than downloading a TikTok version with a watermark.

### TikTok

- Use original owned audio, written licenses, or tracks selected from the current Commercial Music Library for the applicable territory and placement.
- TikTok's CML may be used for eligible organic and paid content on TikTok; that does not grant cross-platform music rights.
- For branded/business content, use the Commercial Music Library or separately documented commercial music permissions.
- Make a distinct TikTok export with native format, captions and platform-specific hook.
- Check disclosure requirements for AI-generated or materially altered content and any synthetic likeness/voice before publishing.
- Do not assume TikTok content upload is available from within Russia. TikTok announced suspension of new video content and LIVE in Russia in March 2022; current regional availability must be checked before promising reach. Do not bypass local/platform restrictions with VPN or false location.

### Export manifest

Each export gets:
- platform, account type, intended territory and organic/ad label;
- video aspect ratio, duration, resolution, subtitles and caption;
- audio asset ID, license region and platform scope;
- music/composition and master credits;
- AI disclosure state;
- campaign/UTM ID if promotional;
- preview hash, final hash, reviewer and approval receipt.

## 7. Funding and audience funnel

Social media payout is not the primary business funding plan. The main funnel is original content → audience → product evidence → waitlist/demo → paid pilot → recurring SaaS subscription.

### Content pillars

1. **Build in public:** weekly Krypton demonstrations, benchmark receipts, source-grounded roadmap and honest build status.
2. **Voice to action:** examples of voice transcription, intent preview, approved task execution and STOP.
3. **Coding swarm:** bounded coding agents, independent tests, code review and Draft PR workflow.
4. **Knowledge memory:** one thousand user-selected conversations/documents distilled into a searchable, cited knowledge graph.
5. **Music creator desk:** original songs, user-recorded vocals, vocal processing, subtitles and clip generation.
6. **Film culture:** original reviews/commentary and licensed/public-domain visual essays.
7. **Web3 security:** read-only monitoring, simulation and reproducible risk reports; no investment-return claims.
8. **Compute transparency:** measured tokens/sec, latency, quality, cost per accepted task and real hardware provenance.

### Weekly pilot cadence (proposal, not an actual publishing schedule)

- 3 original 20–40 second vertical videos.
- 2 X build-in-public posts with screenshots/engineering evidence.
- 1 original music teaser or vocal performance.
- 1 weekly demo thread that links to a waitlist/demo.
- 1 monthly long-form project video / founder update.

Publish manually after review; use platform-native scheduling only when the user's account and the platform's terms support it.

### Conversion path

Video/Post → Krypton landing page → waitlist/demo request → qualification → paid pilot → subscription/enterprise contract

Measure qualified signups, booked demos, demo completion, activation, task success, retained users and contribution margin. Do not use raw views as the only measure.

## 8. Russian-language script pack (starting drafts)

These are sample scripts for original footage and product demonstrations. Replace any capability wording with the actual current build status; mark prototypes as prototype.

### A. 25-second video — "Голос превращается в действие"

**0–3 sec — Hook:**  
"Представь: ты говоришь компьютеру задачу — и видишь, что именно он собирается делать."

**3–9 sec — Demo:**  
Show a push-to-talk recording, editable Russian transcript and a typed task preview.

**9–17 sec — Proof:**  
"Сначала контекст. Потом план. Затем агент работает в ограниченной среде, запускает тесты и показывает результат."

**17–22 sec — Safety:**  
"Никаких скрытых действий: ты видишь разрешения, можешь остановить задачу и проверить изменения."

**22–25 sec — CTA:**  
"Krypton. Голосовой интерфейс для реальной работы с AI."

### B. 30-second video — "Тысяча разговоров → карта знаний"

**Hook:** "Сколько полезных идей теряется в старых чатах?"  
Show user-selected conversation exports and a local search interface.  
Voiceover: "Krypton собирает разрешённые документы и диалоги в карту знаний: от идеи к решению, задаче, коду и тесту. Каждый вывод связан с источником."  
CTA: "Не перечитывай всё вручную. Найди нужное и проверь первоисточник."

### C. 30-second video — "16 параллельных агентов"

Use only measured live demos or a mock clearly labelled as a concept.  
Hook: "А если не один агент, а команда из шестнадцати — с одной системой контроля?"  
Show separate task cards, budgets, worktrees and evaluator.  
Voiceover: "Каждый агент получает отдельную задачу и лимит. Результаты объединяются только после проверки. Скорость — не обещание, а измеряемый benchmark."  
CTA: "Следи за открытыми тестами Krypton."

### D. 20-second music teaser — "Мой голос / мой звук"

Use only the user's original lyric, vocal and instrumental.  
Visual: recording booth / DAW session / dry-versus-processed vocal waveform.  
Voiceover: "Это не чужой голос и не чужая песня. Это мой текст, мой тейк и мой звук — от первой записи до готового клипа."  
CTA: "Новый оригинальный трек — скоро."

### E. 30-second film-culture clip

Use approved/public-domain/owned stills or footage only.  
Hook: "Почему эта сцена работает даже без экшена?"  
Show only cleared footage. The creator adds original narration about composition, pacing, lighting or character writing.  
CTA: "Полный разбор — в авторском видео."

### F. 20-second AI startup post

"Мы строим AI-систему, где голос, память, код и вычисления работают вместе. Не обещаем магические триллионы токенов. Показываем реальные тесты, стоимость выполненной задачи и проверяемые результаты. Krypton — строим открыто."

## 9. Original Russian lyric seed (not an artist imitation)

**Working title: "Свой маршрут"**

Припев (draft):
> Я не жду сигнал — я сам включаю свет,  
> Собираю мысли в путь, которого ещё нет.  
> Шум вокруг стихает, если знаю свой маршрут,  
> Всё, что было только в планах, мои руки создают.

Это новый текстовый черновик, не копия песни, не имитация OG Buda/Baby Cute и не официальный совместный трек. Перед записью проверить ритм, вокальную мелодию и совпадения с существующими произведениями.

## 10. AI and media tooling boundaries

- Suno/other music generation: original prompts only, verify commercial rights for exact plan/tier and output; do not generate a real artist voice or impersonation.
- Descript/DAW/FFmpeg: editing and transcription on user-owned/authorized files.
- TikTok Commercial Music Library: TikTok-only scope where the track and region allow it.
- X: separately licensed/owned audio.
- Music recognition: metadata/link/fingerprint only; no downloading full third-party songs.
- Movie sources: user-owned, licensed or verified public-domain.
- Chrome: selected tab only; visible capture, explicit gesture, bounded sample, stop/revoke.
- Voice: push-to-talk; transcript editable before dispatch.
- LLMs: use for ambiguous intent, lyric brainstorming, translation and review; deterministic local scripts handle repeated rendering and export.
- No automatic posting, mass messaging, fake views, likes, follows, comments or purchases.

## 11. Implementation packages and acceptance

### C1 — rights/provenance schema
- Add rights state and rights manifest to every source and derivative asset.
- Test missing, expired, wrong-region, wrong-platform and ad-use licenses fail closed.
- Test artist voice/likeness without consent is blocked.

### C2 — Russian lyric and voice workspace
- Source-hashed user lyrics, STT transcript, editable correction, faithful translation and singable adaptation.
- Save dry and processed takes separately.
- Test source remains immutable; generated lyric is marked derivative draft.

### C3 — template renderer
- Use deterministic FFmpeg/edit decision list for 9:16, 1:1 and 16:9 variants.
- Captions, safe areas, normalized audio loudness and final codec metadata.
- Platform-specific soundtrack validation and export receipts.

### C4 — commentary/review editor
- Licensed/public-domain/user-owned footage only by default.
- Source citation, commentary transcript, timecodes and frame-level provenance.
- Human review required for third-party film excerpts and legal-exception claims.

### C5 — X draft and analytics adapter (reuse #54)
- Draft posts, threads, clips and campaign concepts.
- Do not auto-publish content eligible for Original Content Rewards.
- Exclude purchased/paid/automated engagement and keep ad spend disabled until authorized.

### C6 — TikTok export and rights validation
- Local final export and metadata pack.
- Commercial Music Library region/placement selection or separate license receipt.
- Human upload/approval; no account automation until TikTok API and account permissions are independently qualified.

### C7 — creator funnel analytics
- Track outbound clicks, consented landing events, signups, demos, activations and paid pilots.
- Reconcile paid marketing costs through #22/#31.
- Keep platform payout and SaaS sales revenue as separate streams.

### Acceptance gates
- Zero unlicensed soundtrack/film asset in public export.
- Zero unauthorized artist name/voice/likeness use.
- No X reward post is auto-published by Krypton.
- No TikTok business content uses unlicensed General Music Library sounds.
- No cross-platform assumption from TikTok Commercial Music Library rights.
- No Russia distribution promise while availability is restricted/unverified.
- No claims that a feature, benchmark, partnership, revenue or user count exists without receipts.
- Stop/revoke works, originals are immutable and derivatives have reproducible lineage.
- Every public export has an approved human reviewer and an evidence receipt.

## 12. Sources

- X Original Content Rewards: https://help.x.com/en/using-x/original-content-rewards
- TikTok Commercial Music Library: https://ads.tiktok.com/resources/help/article/how-to-use-the-commercial-music-library
- TikTok Commercial Music Library overview and licensing: https://ads.tiktok.com/resources/help/article/commercial-music-library
- TikTok official Russia update (March 2022): https://newsroom.tiktok.com/bringing-more-context-to-content-on-tiktok
- OG Buda official artist channel / published management and business contacts: https://www.youtube.com/@OGBUDA

## 13. Current state

- This document is a proposed Draft implementation plan; no new song has been recorded, no media asset licensed, no collaboration agreed, no campaign drafted in a live X account and no TikTok post scheduled.
- Plugin connections, platform account grants, rights clearances and music ownership must be verified before use.
- No X/TikTok posts, messages, paid ads or creator outreach are sent by this change.
- Reuse existing issues #23/#25/#24/#54/#78/#81/#36; no second media engine or scheduler.
