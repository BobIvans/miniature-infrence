# ChatGPT Ads, Creative Apps and Miniature Demo Studio

**Date:** 2026-12-09  
**Status:** RESEARCHED / PROPOSED — no account connected, campaign created, or creative published by this document.

## 1. New OpenAI Ads Manager capabilities verified 2026-12-09

OpenAI currently documents a **ChatGPT Ads Manager plugin for ChatGPT and Codex**. It connects to Ads Manager accounts the user can access and supports:
- drafting ad titles and descriptions from a public website URL or brief;
- selecting an image from the website, using a supplied image, reusing eligible creative, or generating an image after the user chooses;
- creating coordinated standard ad variants using the same approved image/crop/destination;
- previewing the landing page, image, copy, campaign settings, budget and targeting before upload;
- creating/updating supported campaigns, ad groups and ads after explicit confirmation;
- reviewing impressions, clicks, spend, CTR, CPC, CPM and configured conversion data;
- one-time or recurring recommendation-only campaign reviews.

A user can draft and preview creative without an Ads Manager account. Uploading or saving an ad requires an eligible account with write access. Billing, payment, tax, legal identity and account verification are completed in Ads Manager. The plugin cannot bypass account eligibility or policy review.

Official sources:
- https://help.openai.com/en/articles/20001558-using-the-ads-manager-plugin-in-chatgpt-and-codex
- https://help.openai.com/en/articles/20001213-setting-up-your-ads-manager-account

### ChatGPT Ads market facts

- Ads may appear to eligible ChatGPT Free and Go users. Plus, Pro, Business, Enterprise and Edu users do not receive ads.
- The “New to ChatGPT ads?” message may appear to a Pro user as an invitation to become an advertiser, not as an ad served to that Pro user.
- Advertisers do not receive users' chats, memories or private details. Reporting is aggregate and non-identifying.
- The current ChatGPT Ads test is being gradually rolled out in select regions.
- Latvia is listed for Ads Manager self-service, but the legal entity that advertises and is billed must be based in an available country. A location in Latvia alone does not establish that an individual without a legal business entity is eligible.
- Ads personalization is not initially available in the EEA or Switzerland; contextual relevance may still be based on the current thread where ads are available.
- OpenAI's current Ads landing page advertises €500 ad credit after €500 spend, with an offer end date of December 31, 2026. Confirm eligibility and exact terms inside the actual account before budgeting.

Official sources:
- https://help.openai.com/en/articles/20001047-ads-and-privacy-controls-in-chatgpt
- https://help.openai.com/en/articles/20001245-ads-manager-availability-by-country
- https://openai.com/ads/

## 2. ChatGPT app integrations to test

These are separate tools with separate user connections; none becomes automatically connected merely because a user mentions it.

| App | Best initial use in Miniature workflow | Boundary |
|---|---|---|
| ChatGPT Ads Manager | Draft/preview ChatGPT ads, manage campaigns, review results | User account, advertiser verification, explicit confirmation and spend |
| Higgsfield | Generate short product/demo video creatives, effects and voiceovers | User's own connected account and available credits |
| Supermetrics Marketing Agent | Cross-channel campaign analysis and reporting across supported marketing sources | Connected accounts, source-specific permissions and approval for writes |
| Runway (candidate) | Multi-shot product videos, animation, music/SFX and voiceover | Evaluate separately; avoid overlapping dependencies until a benchmark |

### Initial integration experiment

1. Create a public-safe Miniature landing-page brief and demo workspace.
2. Draft one ChatGPT ad in Ads Manager and preview it; do not launch or set spend automatically.
3. Generate one 15–30 second vertical demo in Higgsfield (or separately benchmark Runway).
4. Prepare one campaign measurement template via Supermetrics, using synthetic or explicitly connected campaign data.
5. Export the creative, transcript, prompt, source URLs and approvals into the Miniature campaign workspace.
6. Compare time-to-first-approved-creative, quality, cost, rights status and edit effort.
7. Save the verified result as a reusable advertising workflow.

## 3. Miniature Demo Studio — first vertical slice

**Input:** a user-approved product demo, selected browser capture, script or product brief.

**Output:** one approved creative package:
- audience and user problem;
- truthful product claim and feature-status label (live / prototype / roadmap);
- hook, 15/30/45-second script and storyboard;
- on-screen recording plan;
- recorded or generated voiceover with transcript;
- music/SFX with rights and licence metadata;
- captions, subtitles and localized variants;
- thumbnail, title, description and destination URL;
- channel-specific export dimensions and safe zones;
- approval record, source hashes and campaign metrics.

No ad may claim an unimplemented feature works today. Never use private chats, API keys, wallet screens, customer accounts or private source code in public demos; use synthetic/demo data or content the user explicitly authorizes for publication.

## 4. Russian voiceover — first Miniature concept (30 seconds)

**Working title:** «Не теряй идеи между AI-инструментами»

> Ты работаешь с ChatGPT, Codex, Gemini, браузером и десятками других инструментов. Но где остаются решения, незакрытые вопросы и идеи, к которым нужно вернуться?
>
> Мы создаём Miniature — рабочую среду, которая помогает собрать разрешённый тобой контекст, найти важное в собственной библиотеке, превратить идею в задачу и передать её AI-агентам.
>
> Одна модель исследует. Другая проверяет. Общая память хранит источники, решения и результаты.
>
> Не просто ещё один чат. Инфраструктура для AI builders.
>
> Miniature. Помни больше. Делай проверяемо.

**Production label:** prototype/roadmap narration. Before public release, replace “помогает” or “мы создаём” with precise claims that match the tested product version.

## 5. Russian video storyboard

| Time | Picture / screen recording | Voiceover / caption |
|---|---|---|
| 0–4 s | Many open AI/browser tabs; user switches between them | «Ты работаешь с десятками AI-инструментов…» |
| 4–9 s | One selected text/conversation saved into a Miniature demo library | «…но важные решения теряются между чатами.» |
| 9–15 s | Clickable Aim card links to source, decision and open question | «Miniature помогает найти идеи, вопросы и незавершённые цели.» |
| 15–22 s | Two agent lanes: Research and Review; task/evidence timeline | «Один агент исследует. Второй проверяет.» |
| 22–27 s | Compute marketplace card with AMD-first provider comparison; mark as mock/demo until live | «Подключай подходящие модели и вычислительные ресурсы.» |
| 27–30 s | Miniature logo, tagline and website URL | «Miniature. Инфраструктура для AI builders.» |

## 6. Channel-specific campaign outputs

Use one approved source project and render channel variants:
- ChatGPT Ads: concise standard creative; campaign/targeting/budget require review.
- X: short hook, video or image, source link and clear CTA.
- YouTube Shorts: vertical 9:16 demo with subtitles and a concise title.
- TikTok / Instagram Reels: vertical first-person product workflow; follow current format and music licensing rules.
- Telegram: native channel post with a clear demo clip and link; publish only to authorized channels.
- LinkedIn: founder/build-in-public explanation and measurable technical result.
- Reddit and developer communities: useful technical demonstration, disclose affiliation, obey community rules; do not disguise ads as independent reviews.
- GitHub / Hugging Face: technical demo, reproducible benchmark and project link; do not flood issues/discussions with promotion.

## 7. Privacy and measurement rules

- Ads are contextual/sponsored; never sell or disclose the user's private archive to advertisers.
- A Miniature ad campaign workspace receives only the creative assets and aggregate performance data the user approves.
- “Why am I seeing this?” explains the actual relevance signal used by Miniature, such as a selected interest or opted-in product category.
- Hide and Save are one-action controls; no third-party website overlays.
- Keep sponsor placement separate from organic rankings and benchmark results.
- Capture ad feedback only as an explicit user response or aggregate interaction; do not infer sensitive traits.
- The user must approve campaign launch, target, region, budget, schedule and external publishing.

## 8. Next coding-agent actions

1. Inspect PR #97 and current app/UI architecture; do not duplicate the memory or task system.
2. Add a campaign/creative artifact schema to the existing project and event model only after checking current contracts.
3. Prototype a Demo Studio page with script, storyboard, capture checklist, audio transcript and export manifest.
4. Add provider adapters only for integrations selected by the user; begin with ChatGPT Ads Manager and one creative generator.
5. Add explicit approval and an immutable evidence receipt before any publish, spend or campaign mutation.
6. Evaluate creative-generation integrations with the same brief, output dimensions, rights checks, edit time and cost.
7. Keep this entire module SPECIFIED until code and end-to-end tests prove it works.

No plugin was connected, no account was created, no ad was uploaded, and no campaign was launched by this specification.
