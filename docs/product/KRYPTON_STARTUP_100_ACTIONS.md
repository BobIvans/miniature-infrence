# Krypton — 100 startup actions
**Status:** proposed execution backlog, not completed tasks, agent sessions or commitments.  
**Control plane:** BobIvans/miniature-infrence. **Workers:** BobIvans/super. **Evidence:** BobIvans/studious-pancake.  
**Current gate:** PR #127 remains OPEN/DRAFT/FROZEN. All task dispatch, GPU/cloud launch, paid API and financial execution remain disabled until a separate owner-approved GoalContract.

This plan deliberately distinguishes 100 actionable work items from 100 simultaneously running coding agents. Repository operating rules start with 3–5 active workers, expanding only when matched-task benchmarks show a quality and throughput benefit. The first implementation PR should be small and reviewable.

## Workstream A — Founder, governance and offer (01–10)
1. **Founder / M0:** Write the one-sentence product promise: offline-first personal AI workbench that turns selected voice/media/code into verified decisions and tasks. Deliverable: approved positioning.
2. **Product:** Choose the first customer segment: independent developers and small creator studios. Deliverable: ICP and exclusions.
3. **Product:** Interview 10 developers/creators about capture-to-code and media workflow pain. Deliverable: notes with consent and source IDs.
4. **Product:** Define one MVP journey: record/import → transcript → decision → Codex draft → test receipt. Deliverable: journey map.
5. **Finance:** Create 12-month lean budget with zero paid compute baseline. Deliverable: cash runway sheet.
6. **Governance:** Keep PR #127 frozen; document the separate GoalContract needed for any dispatch. Deliverable: freeze acknowledgement.
7. **Security:** Define owner, reviewer and operator roles; one accountable owner per action. Deliverable: RACI.
8. **Legal:** Map company structure, founder residency and customer jurisdictions with Latvian/UAE/Swiss advisers. Deliverable: questions matrix, not a tax-evasion structure.
9. **Product:** Define success metrics: time-to-first-transcript, accepted patch/task, weekly retained users, gross margin. Deliverable: KPI dictionary.
10. **Portfolio:** Select one MVP; park hotel/hospital, bank, token and space execution until the first product is validated. Deliverable: priority decision.

## Workstream B — Offline library and knowledge MVP (11–20)
11. **Miniature:** Specify SourceAsset schema with SHA-256, timestamps, consent, owner, retention and sync status.
12. **Miniature:** Implement local import for one explicit user-selected audio/video file.
13. **Miniature:** Add chunk manifest and resumable processing for one-hour recordings.
14. **Miniature:** Preserve original media immutably; store edited media and transcript as child artifacts.
15. **SUPER:** Select one local ASR runtime and pin version/model/licence.
16. **SUPER:** Produce timestamped RU/EN transcript fixtures and confidence values.
17. **Miniature:** Add reversible tags, topics and user-corrected transcript segments.
18. **Miniature:** Implement typed DecisionCard: IDEA, TASK_REQUEST, DECISION, EVIDENCE, BLOCKER, QUESTION.
19. **Miniature:** Add source-range search and exact provenance links.
20. **QA:** Pass an offline 60-minute import/transcribe/search/recovery test with no duplicate source.

## Workstream C — Voice, PC and accessible input (21–30)
21. **Product:** Define push-to-talk interaction, visible recording state and cancel action.
22. **SUPER:** Evaluate local ASR on the user's actual Windows PC; record CPU/RAM latency.
23. **Miniature:** Turn transcripts into editable intent drafts, never direct commands.
24. **Miniature:** Build ActionPlan preview with target app, files, scope, cost and side effects.
25. **Desktop:** Specify Windows companion packaging and signed installer.
26. **Desktop:** Specify authenticated local IPC with nonce/replay protection.
27. **Desktop:** Add selected-folder and selected-window capture only after explicit user gesture.
28. **Accessibility:** Add keyboard, switch-scanning, screen-reader and optional eye-gaze input.
29. **Security:** Require distinct accessible confirmation for file write, shell, publish and payment actions.
30. **QA:** Test false ASR, accidental clicks, STOP, offline mode and revocation.

## Workstream D — Live voice, autotune and music capture (31–40)
31. **Creator:** Install/review REAPER as a local trial workflow; keep the user in control of installation.
32. **Audio:** Configure the audio interface's manufacturer ASIO driver where available.
33. **Audio:** Start with 128–256 sample buffer and tune for stable lowest latency on the actual device.
34. **Audio:** Insert ReaTune in the monitored vocal input chain and test live-input mode.
35. **Audio:** Route processed vocal to headphones while recording a separate dry source.
36. **Audio:** Keep DSP callback isolated from network, LLM, disk and database work.
37. **Creator:** Add project tempo/key, take and stem metadata.
38. **Creator:** Add RU rhyme/stress/internal-rhyme assistant for original text.
39. **Rights:** Add source/license/performer consent records for every imported sample or voice.
40. **QA:** Measure end-to-end headphone latency and dropouts; preserve a reproducible preset.

## Workstream E — Coding and three-repo worker lane (41–50)
41. **Miniature:** Reconcile #165 contracts with existing issue #36 and exact task-authority semantics.
42. **Miniature:** Implement deterministic task-plan validation before any worker dispatch.
43. **Miniature:** Require exact repo/base SHA, paths/symbol scope, dependencies, budget and acceptance commands.
44. **SUPER:** Prepare Codex CLI local adapter for user-owned Windows session only.
45. **SUPER:** Run each task in one isolated Git worktree with allow-listed test commands.
46. **Studious:** Expose read-only exact-SHA RepoIntel/context capsule through a narrow adapter.
47. **Security:** Add authenticated grant verification, nonce, expiry, replay and revocation tests.
48. **QA:** Add clean-checkout evaluator independent from implementer.
49. **Integration:** Create a single integration queue and serialize overlapping paths.
50. **Measurement:** Compare solo against 3–5 workers on matched coding tasks; expand only if quality-adjusted goodput improves.

## Workstream F — TikTok/creator growth and ads (51–60)
51. **Creator:** Build a rights-cleared voice-note-to-clip draft pipeline.
52. **Creator:** Create 3 original hooks and captions per selected project.
53. **Video:** Generate 9:16 storyboards and subtitle drafts without copying third-party protected clips.
54. **Growth:** Research TikTok Creative Center public trends and retain source links/dates.
55. **Growth:** Implement campaign draft planner; no auto-publish.
56. **Growth:** Add X/YouTube/TikTok OAuth only after official permissions and account owner approval.
57. **Growth:** Set a first-party analytics taxonomy for views, qualified watch time, CTR and conversion.
58. **Growth:** Run one controlled creative experiment after exact budget approval.
59. **Sales:** Produce one product-demo video showing an actual local workflow and its limitations.
60. **QA:** Measure creator activation and repeat usage before building a social network.

## Workstream G — AI model, compute and app marketplace (61–70)
61. **Model Router:** Build provider catalogue with terms, region, cap, price and verified timestamp.
62. **Model Router:** Separate OWNED_COMMERCIAL, CONTRACTED_COMMERCIAL, CUSTOMER_BYOK, RESEARCH_GRANT, PROMOTIONAL_CREDIT and PERSONAL_CONSUMER_PLAN.
63. **Policy:** Explicitly prohibit pooling/reselling personal Go/consumer quotas or rotating accounts to evade limits.
64. **Compute:** Register real hardware IDs only when a physical/contracted node exists.
65. **SUPER:** Pin ROCm, kernel, container, vLLM, AITER and model checkpoint hashes.
66. **SUPER:** Qualify a small AMD-compatible model first; DeepSeek V4.1 Flash TP4 remains candidate until exact pinned qualification.
67. **Economics:** Record input/output tokens, GPU seconds, failed jobs and cost per accepted task separately.
68. **Marketplace:** Publish only owned/contracted, measured and commercially permitted capacity.
69. **Apps:** Create signed app manifests, declared scopes and sandbox fixture tests.
70. **Billing:** Add a PSP checkout sandbox only after pricing and refund policies exist; never store raw card data.

## Workstream H — grants, AMD and venture funding (71–80)
71. **AMD:** Join AMD AI Developer Program and request the published initial AMD Developer Cloud credit via Member Perks.
72. **AMD:** Prepare a reproducible workload description: model, ROCm path, inference/ASR/embedding objective, time budget and public GitHub evidence.
73. **AMD:** Send a request for additional complimentary hours to devcloudrequests@amd.com; ask whether larger support or partner allocation is available, without assuming $10,000 is a published grant.
74. **AMD:** Distinguish the published $100 initial developer credit from a 2026 hackathon's $10,000 prize pool.
75. **LIAA:** Check company eligibility for Innovation Voucher up to €25,000, support intensity 45–100% depending on service, while funds remain.
76. **LIAA:** Test Start-up Support eligibility for up to €300,000 / up to 45% of qualified employee remuneration, subject to registration, innovation/first-customer or qualified VC conditions and availability.
77. **EIC:** Assess 2027 EIC Accelerator fit and maturity; prepare short proposal only if genuine deep-tech innovation and TRL/SME rules fit.
78. **EIC STEP:** Treat €10–30m equity support as late-stage scale-up instrument, not pre-product startup cash.
79. **VC:** Build a data room: cap table, IP chain, customer evidence, product demo, benchmark receipts, unit economics and 18-month plan.
80. **Investor relations:** Request warm introductions to 10 relevant pre-seed/seed investors and 3 compute/hardware strategic partners; no mass spam.

## Workstream I — Web3, finance and compliance (81–90)
81. **Studious:** Keep public Web3 and protocol research read-only and source-pinned.
82. **Studious:** Build offline/local flashloan simulations with exact block, pool, lender, oracle and fee identity.
83. **Security:** Keep signer, wallet keys, borrowing and transaction sender out of all agents.
84. **Finance:** Separate an atomic flashloan from a term loan/equipment lease used to finance GPUs.
85. **Finance:** Compare term sheets by benchmark, spread, fees, collateral, drawdown, covenants and amortisation; don't assume a 1.25% lending rate.
86. **Legal:** Obtain EU/Latvia MiCA/CASP perimeter analysis before offering client crypto services.
87. **Legal:** Keep payment and custody services with authorised banks/PSPs/CASPs until licensed.
88. **Tax:** Obtain Latvia/UAE/Swiss tax residence, permanent establishment and transfer-pricing review before restructuring.
89. **Policy:** Ensure borrowed capital is recorded as financing, not revenue or a 1.25% tax.
90. **QA:** Verify no production financial transaction can be triggered from a demo or voice command.

## Workstream J — customer pilots, operations and long-term expansion (91–100)
91. **Sales:** Recruit 3 design partners (developer, creator, small studio) for offline capture and coding pilot.
92. **Sales:** Offer a narrow paid pilot with clear scope, human support and cancellation terms.
93. **Product:** Measure first useful result and weekly retention; stop features with no user pull.
94. **FacilityOS:** Prototype non-clinical hotel work-order/housekeeping workflows using demo data.
95. **FacilityOS:** Add certified-controller boundary for pool/HVAC telemetry; no direct LLM actuator commands.
96. **Healthcare:** Limit the first healthcare pilot to non-clinical facilities/inventory; complete DPIA and hospital security governance.
97. **Space R&D:** Build a public/licensed satellite data demo tied to one paying customer problem.
98. **Operations:** Add status, incident, cost and customer-support runbooks.
99. **Board:** Review cash runway, contracted capacity, customer commitments and gross margin monthly.
100. **Scale:** Increase agent concurrency, GPU count, international entities or financing only when accepted-task throughput, customer demand, safety, and unit economics demonstrate the next step.

## Funding facts to use in applications (checked 22 December 2026)

- AMD AI Developer Program currently documents an initial **$100 AMD Developer Cloud credit** for qualified developers; credits expire after 30 days unless the confirmation says otherwise. Additional hours may be available at AMD's discretion; email devcloudrequests@amd.com. Do not present $10,000 as an AMD credit award. AMD's June 2026 hackathon announced a **$10,000 total prize pool**, which is a separate programme.
- LIAA Innovation Voucher is listed as open while funding remains, up to **€25,000** with support intensity 45–100% depending on the voucher/service. Deadline shown: 29 February 2028.
- LIAA Start-up Support is listed as up to **€300,000**, up to 45% of qualified employee remuneration; Latvian registration, innovation/customer/qualified-VC conditions and available funding apply.
- EIC Accelerator 2027 has grant and equity/blended components for eligible innovative SMEs; its investment component is generally €1–10m. EIC STEP Scale Up 2027 is €10–30m equity for much more mature strategic-technology scale-ups.
- A grant, credit or prize is not guaranteed funding and must not be sold as compute inventory unless the terms explicitly permit resale.

## Stop / success criteria

- No 100-agent dispatch now. Start 3–5 independent workers after task auth, test harness, worktrees, evaluator and owner GoalContract exist. 100 is a future orchestration ceiling, not a first sprint target.
- No claim of 1 trillion output tokens/hour, $100k/hour revenue or $10T sales until real sustained benchmarks, customer contracts, provider costs and capacity are evidenced.
- Revenue per hour = verified billable output tokens/hour ÷ 1,000,000 × realised price per million. This excludes cost, failure, discounts, support, energy, networking and tax; report gross margin separately.
- A 1T output tokens/hour target means about 277.8 million output tokens/second. A $100,000/hour sales target at that volume implies $0.10 per million output tokens. These are arithmetic targets, not a feasibility claim.
- "Borrowed capital" is debt principal, not a special 1.25% tax. Interest, arrangement fees, guarantee fees and tax deductibility depend on actual facility and jurisdictions.
