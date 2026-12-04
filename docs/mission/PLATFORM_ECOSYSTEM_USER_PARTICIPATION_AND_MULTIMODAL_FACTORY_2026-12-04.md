# Platform Ecosystem, User Participation and Multimodal Intelligence Factory

**Mission:** \`CC-MASTER-2026-12-04\`  
**Owner:** Miniature Command Center; domain ownership remains in canonical source repositories  
**Status:** Future product and governance contract; not a deployed commercial program  
**Capture:** normalized from user requirements on 2026-12-04

## 1. Product direction

Build one configurable browser tab where a user can work with multiple authorised AI providers and local models; connect repositories, Notion and selected apps; execute voice- and text-driven tasks; control approved browser/PC actions; inspect real agent work; preserve a multimodal library; and independently decide whether to contribute data, device compute, model evaluations or marketplace work.

This is a product ecosystem, not a way to silently take control of users' computers, resell their network connections or acquire rights to all of their content by default.

Miniature remains the canonical execution/control plane. Existing repositories and services retain their owners. Do not introduce a second task ledger, scheduler, source Library, RepoIntel graph or model-routing authority.

## 2. One model router, several legal connection modes

The router must distinguish an official programmable API, a local model process, a user-authorised OAuth connector and a human-operated consumer application. They are not interchangeable.

### 2.1 Provider registry

Each provider/model entry records:
- provider and product-surface identity;
- endpoint mode: \`OFFICIAL_API\`, \`LOCAL_RUNTIME\`, \`OAUTH_TOOL\`, or \`USER_MEDIATED_UI\`;
- exact model ID, immutable version/revision where available, model family and supported modalities;
- context/token limits and tool/function-call capabilities;
- current rate limits, free quota, billing unit, prices, region and account-specific availability;
- retention, training/improvement use, data residency and prohibited-data restrictions;
- current Terms/Privacy/acceptable-use URL, effective date and hash of the reviewed policy snapshot;
- credential owner, permission scopes, secret-vault reference and last validation time;
- measured latency, quality, structured-output correctness, coding acceptance and failure rate;
- compatibility with task risk, source-data consent and current execution budget.

Model names and free quotas are dynamic. Refresh provider metadata at dispatch time or use a recent, explicitly dated cache. Pin the exact model/version and policy snapshot to every run receipt. “Latest model” is a resolver request, not a permanent hardcoded alias.

### 2.2 Initial routing lanes

| Provider / source | Permitted integration mode | Initial role | Important boundary |
|---|---|---|---|
| Inkling 2 Mini / MI300X | Local inference adapter after exact compatibility qualification | Own compute and controlled coding experiments | Stock upstream ROCm lane remains blocked; Seekr FP8 candidate remains experimental until W4-05 and independent reproduction pass |
| Google Gemini API / AI Studio | Official Gemini Developer API with user/project credentials | Experimental model, research, coding and fallback | Free-tier availability and model list change; Google currently states Free Tier content may be used to improve its products |
| xAI / Grok | Official xAI API | Research and coding challenger | Consumer Grok Free and the programmable Grok API are distinct; API usage is billed by tokens in current pricing documentation |
| OpenAI API | Official OpenAI API and approved business/developer integrations | Programmable production or high-quality model lane | API terms, prices, account access and data controls apply; never expose API secrets to the browser |
| ChatGPT Free consumer app | \`USER_MEDIATED_UI\` only, or an explicitly supported future integration | Human-in-the-loop review and user-operated assistant | Do not scrape ChatGPT sessions, extract consumer outputs programmatically, share account credentials, bypass rate limits or pretend the Free UI is an API |
| Notion | Notion OAuth/API connector with page/workspace scopes | User-selected documents, tasks, project notes and Library bridge | Not a model endpoint; do not create a duplicate canonical Library or assume access to every workspace page |

Official policy/source references reviewed 2026-12-04:

- Gemini API pricing and free/paid data-use distinction: https://ai.google.dev/gemini-api/docs/pricing
- xAI API pricing and API/consumer product distinction: https://docs.x.ai/developers/pricing and https://x.ai/api
- OpenAI EEA Terms of Use: https://openai.com/policies/eu-terms-of-use/
- OpenAI consumer data controls: https://help.openai.com/en/articles/7730893-data-controls
- Notion API and connection permissions: https://developers.notion.com/reference/intro and https://www.notion.com/help/add-and-manage-connections-with-the-api

The current OpenAI EEA consumer Terms restrict programmatically extracting data/outputs and using outputs to develop models that compete with OpenAI. Miniature must not implement an unofficial ChatGPT Free scraping/proxy path. Users can still work directly with ChatGPT in its official UI and bring explicitly selected material into their own Library using supported export/share mechanisms and applicable rights.

Google's current Gemini API pricing page distinguishes the Free Tier, where content may be used to improve Google products, from Paid Tier, where content is stated not to be used for that purpose. This is a material privacy-routing attribute, not a blanket right for Miniature to reuse that content for its own model training. xAI's current API pricing is token-billed; the free Grok consumer application is not a free API quota. Notion connections must be granted by users for selected workspace/pages and use least-privilege scopes.

Recheck these pages, account entitlements, rate limits and regional availability at launch. This section records a dated design baseline, not a permanent statement of commercial terms.

### 2.3 Routing policy

For every task, compute eligible routes from:
1. required capability and modality;
2. task complexity and uncertainty;
3. information sensitivity and source ACL;
4. provider data-use/retention policy and user consent;
5. exact model/GPU/runtime compatibility;
6. measured quality on matching tasks;
7. latency, queue depth, quota and availability;
8. remaining token, time, resource and monetary budgets;
9. licensing and contractual restrictions.

Use deterministic/local retrieval, exact search, FTS/BM25 and small local models for low-cost steps. Route complex architecture, debugging, conflicting evidence and independent review to stronger eligible models. Do not send sensitive user data to a provider whose data policy is not permitted by the source's consent and task policy. No free tier may be treated as unlimited, guaranteed or production-SLA capacity.

A route failure may fall back to another eligible profile only when the new provider is permitted for the same source scope. Emit \`model.route.selected\`, \`model.route.fallback\` and usage receipts with provider/model/version, policy snapshot, source IDs, reason, token counts, costs, retries and evaluator outcome.

### 2.4 One tab and adaptable UI

The browser Control Center should be schema-driven and user-configurable: agents, mission/task graph, repository/function explorer, Library, research, remote IDE, inference/compute, automations, devices, history/replay, cost and permissions. Users can rearrange panels and create saved layouts without changing execution authority.

The app may display first-party tools and connected services, open official ChatGPT/Gemini/Grok pages, and invoke approved APIs. It must not impersonate those products, bypass their login/usage restrictions or claim that a user interface subscription supplies a programmatic API.

Notion, GitHub and other knowledge/workflow providers are adapters in one integration registry. Use official OAuth/API scopes, user-selected pages/repos and incremental cursor sync. Notion's published API reference currently documents an average rate limit of three requests per second per integration; treat limits as dynamic and implement queueing/backoff rather than repeated full rescans.

## 3. Adaptive autonomy: do not confuse safety with low intelligence

The initial Inkling pilot values (8 steps, 12 model calls, 20 tool calls, 4,096 new tokens per call and 900 seconds) are a **small-task benchmark profile only**. They are not global ceilings for every model, agent, task or product.

Every TaskSpec must still have a finite, explicit budget and authority envelope. However, the envelope may be much larger for long-horizon or unusual requirements. The system must support progressive extension instead of stopping capable agents merely because a simple pilot limit was reached.

### 3.1 Task complexity and execution profiles

Select a task profile from evidence, not from model brand:

- \`QUICK\`: short retrieval, formatting, simple edits and routine tests;
- \`STANDARD\`: multi-file implementation and ordinary debugging;
- \`DEEP\`: complex debugging, architecture, multi-repository research and Type-2 review;
- \`LONG_HORIZON\`: multi-stage projects, large migrations and extended agent collaboration;
- \`EXPERIMENTAL\`: novel research, unusual toolchains, model experiments and uncertain feasibility.

Each profile supplies initial token/time/tool/model-call ceilings, maximum concurrency, allowed tools, review policy and approval thresholds. The profile is a starting envelope. The coordinator can propose a larger envelope when evidence supports it.

### 3.2 Evidence-based budget extension

When the remaining budget is insufficient, the agent must be allowed to submit an \`ExecutionBudgetExtensionRequest\` with:
- task/run/attempt IDs and current TaskSpec hash;
- consumed versus remaining input/output tokens, model calls, tool calls, time, compute and cost;
- concrete progress evidence: changed source/patch hashes, newly passing tests, resolved dependencies, verified discoveries or accepted artifacts;
- current checkpoint and exact source/artifact IDs;
- repeated-action/no-progress evidence and strategies already attempted;
- why more work is needed and what result the requested increment is expected to produce;
- proposed additional token/model/tool/time/compute/cost limits;
- risk level, data exposure, side effects, reversibility and rollback;
- recommended next model/provider profile and evaluator plan.

The user or an already approved policy may grant the requested increment. Approval creates a new immutable TaskSpec/attempt generation and a budget approval receipt; it does not edit the previous run's history. A model cannot raise its own limits or approve its own request.

Support automatic continuation inside a pre-authorised task budget; user-approved one-time extensions; user-approved per-task extensions; reusable narrowly scoped policy envelopes for recurring low-risk work; and mandatory step-up approval for high-impact device, financial, security, privacy, destructive or externally visible actions.

### 3.3 Progress and stagnation

Do not classify a difficult task as stalled merely because two arbitrary steps passed without a visible code diff. Research, reproductions, dependency resolution and debugging can make valid progress before code changes.

Use task-specific progress signals, such as a new source fact, changed hypothesis, new reproduction, narrower failure, changed relevant state hash, newly passing test, resolved dependency, accepted artifact or explicit state transition. The no-progress window and repeated-action threshold are finite but configurable by task/risk profile.

Detect true cycles through repeated action signatures, unchanged input/output hashes, repeated identical failure, circular dependencies, unproductive repeated model/tool sequences and elapsed deadlines. On a confirmed stall:
1. checkpoint the current state and evidence;
2. stop new admissions when the approved envelope is exhausted;
3. cancel and reap child processes when necessary;
4. request a model/profile change, evaluator review or user budget extension;
5. never blindly relaunch the same model against unchanged state and the same strategy.

The model may continue deep reasoning through multiple bounded calls while within the approved envelope. A new approved envelope allows further work. This preserves the ability to complete unusual requirements without permitting an infinite hidden execution loop.

### 3.4 Model and agent separation

The model's trained internal architecture (including Inkling 2 Mini's fixed three-pass core) must not be modified by the outer loop governor. The control plane limits external model requests, tokens, tool actions, recursive child tasks, retries and total execution time. These are separate layers and separate telemetry.

## 4. Permissioned PC control and risk transparency

The Local PC Agent must accept requests for any supported command/capability rather than silently hiding a whole category of useful user-authorised work. However, a grant always describes an exact operation and effect.

Every request displays executable/program and exact argv (or browser/UI action sequence); selected PC, app, window, browser profile, files and working directory; network destinations/scope and data sent/received; expected file/system changes, external side effects and reversibility; requested duration, resource limits, output cap and budget; risk category and why it applies; rollback/restore option and what STOP can/cannot undo.

Risk categories: \`LOW\`, \`MODERATE\`, \`HIGH\`, \`CRITICAL\`. Risk labels inform the user; they are not silently substituted for consent. A user can grant a precise supported command once, for a task, for a selected session or through a named policy for a known workspace. High/critical actions require stronger confirmation and may be restricted by law, provider terms or OS security. No generic "allow anything forever" token is issued.

W2-08 keeps exact request/TaskSpec/device/target hash binding, short expiry, action count, revoke, visible session, separate browser/UI/input/file/screen/microphone/camera capabilities and confirmed process-tree STOP. A browser notification is advisory; only the authenticated in-tab approval surface grants access. The executable + argv path uses \`shell=False\`, a workspace-confined cwd and a declared environment/network policy.

## 5. User-contributed compute and the edge-compute network

The long-term platform may allow people to contribute some combination of CPU, GPU, VRAM, RAM, disk cache, idle time and bandwidth. Contributions are independent opt-ins; no device resource is assumed free or available simply because the app is installed.

### 5.1 Contribution controls

A participant chooses:
- resources to contribute (CPU/GPU/RAM/disk/bandwidth);
- maximum percentage/capacity and time windows (for example idle-only);
- thermal, power, battery and network caps;
- supported job classes and maximum job duration;
- whether local model execution is private to the participant or their node can join a shared pool;
- whether jobs may download public model weights or datasets;
- reward method (no reward, compute credits, discount, revenue share or separately documented payout programme);
- retention and diagnostic telemetry settings.

Show current and historical usage, job IDs, workload hashes, power/network estimates when available, earnings/credits, active grants and a one-click pause/stop/revoke control. The local owner always wins scheduling priority and can stop contribution immediately.

### 5.2 Secure execution model

A contributed node must run a signed, version-pinned worker in a restricted container, WASM runtime or qualified microVM. No root/admin by default, no arbitrary host filesystem, no clipboard/browser-cookie access, no private LAN reachability, no secret access and no unrestricted inbound listener. A task packet includes exact image digest, code hash, allowed input/output objects, resource envelope, network allowlist, expiry and signed job identity.

Use independent result verification, redundant execution for selected jobs, challenge tasks, output-size caps, rate limits and contributor reputation. Treat remote outputs as untrusted until verified. BOINC's volunteer-computing security notes document risks including falsified results, malicious executable distribution, data-server overrun and host abuse: https://github.com/BOINC/boinc/wiki/Security-in-volunteer-computing.

### 5.3 Residential internet boundary

Do not turn participant residential IPs into an open proxy marketplace. That exposes users to abuse, legal complaints, account bans, ISP violations and traffic attribution risk.

A safer product is a **user-controlled edge browser/compute node**: the owner explicitly chooses the browsing session, target sites and purpose; only approved domains and task IDs are reachable; no generic third-party proxy requests or arbitrary inbound traffic; source pages and network requests are visible and attributable; the user can pause, revoke and inspect all active access; third-party workloads cannot reach unrelated LAN devices or the user's personal browser profile.

This allows a user to use their own connection for their own authorised internet tasks, without selling anonymous residential egress to strangers.

### 5.4 Contribution economics

If the platform sells compute services built from contributed resources, disclose the revenue model before activation. Define measurable compute units, validated job completion, credit conversion, fees, payout threshold, expiry, taxes, electricity/network cost responsibility and dispute handling. Do not pay for raw self-reported GPU-hours alone; use verified resource and completed-work receipts.

Any product created from contributed compute or data must identify which contribution permissions it relies on and which rewards/revenue-share terms apply. No contribution is implied by installing the app.

## 6. User data contribution and model improvement

The basic service, personal library and PC-control features must work when every optional contribution is disabled.

Separate, off-by-default choices are required for:
1. processing the user's data to perform the user's requested service;
2. retaining selected data in the user's private Library;
3. contributing selected data for internal research and evaluation;
4. using selected data to train or fine-tune models operated by the platform;
5. publishing selected examples or sharing them with collaborators;
6. sharing selected contributions with external model providers;
7. contributing compute or hardware;
8. participating in beta/experimental model trials;
9. making user-created outputs or products available in a marketplace.

Each choice must state data categories, exact purpose, beneficiaries, provider recipients, retention, access controls, geographic processing, rights/permissions needed, reward (if any), model-training implications and withdrawal process. Do not use vague language like "improve everything" as a substitute for specific purposes.

### 6.1 Training-data lineage

For every candidate training/evaluation example, retain source/message/artifact IDs plus hashes; contributor and tenant; captured consent/agreement version and specific purpose ID; third-party personal/copyrighted content screening state; transformations/redactions and model/tool versions; dataset and training-run IDs; which model checkpoints or evaluations consumed the example; and deletion/withdrawal and future-exclusion status.

Do not mix sources whose provider terms forbid the intended downstream use. For example, the current OpenAI EEA consumer Terms restrict using outputs to develop models that compete with OpenAI. Gemini Free Tier's provider-side use for Google's improvement is not a licence for Miniature to train its own model from those prompts. Review each source's licence/terms separately.

A training contribution consent must not imply ownership of all the user's IP or of third-party material the user does not have permission to license. Explain that removing data from future datasets is different from proving perfect unlearning from an already trained checkpoint; any promise about deletion/unlearning must match what the technical and legal process can actually do.

## 7. A single onboarding agreement with separate optional schedules

Use one readable umbrella participation agreement, but do **not** make it a single bundled consent covering every data and hardware purpose.

The agreement package should contain independent optional schedules:
- **Core Service & Data Processing:** data needed to provide the selected service, roles, retention, security and data-subject rights;
- **AI Research & Model Training:** independently selectable data categories, purposes, model rights, recipients, retention, withdrawal and existing-checkpoint disclosure;
- **Compute Contribution:** resource caps, job types, sandbox, local control, telemetry, compensation/credits, risks and revocation;
- **Beta / Experimental Models:** quality limitations, failure risk, evaluation logging and optional sharing;
- **PC / Browser Device Access:** capabilities, commands, risk levels, session visibility, approval and STOP;
- **Marketplace / Product Participation:** content/IP licence, permitted commercial uses, contributor attribution, fees/revenue share and payout conditions;
- **Collaboration / Sharing:** named recipients, selected datasets and scopes, not blanket access to all private history.

Each schedule has a separate affirmative opt-in, version, timestamp, scope, purposes, actor, withdrawal method and audit receipt. Refusing optional data training or compute contribution must not block the core service where those contributions are not necessary for the service. Withdrawal must be as easy as activation, stop future collection/use within the declared policy and trigger the documented data/dataset workflow. Keep separate revocation controls for device, data and compute grants.

This is an engineering policy, not production legal text. Before launch, obtain EEA/LV privacy, consumer, IP, tax, platform-terms and AI-regulatory review; complete required DPIA/security assessments. Do not publish a blanket agreement until qualified counsel validates the actual controller, processor, data flows and commercial model.

## 8. Multimodal capture and cheapest useful ingestion

Support user-authorised imports/capture for AI conversation exports and message threads; Notion pages and selected workspace content; Git repositories/issues/PRs/diffs/code symbols/test logs/CI; Markdown/text/HTML/PDF/Office/JSON/JSONL/CSV/Parquet; images/screenshots/scans; audio/microphone/system/tab audio; video/screen/window recordings and timestamped frames; selected browser tabs/page/DOM/URLs/navigation events; voice commands and approved automation/action histories; structured tool/API outputs and external research source receipts.

Every capture mode is separately permissioned and visibly indicated. No ambient microphone, camera, entire-screen or hidden all-tab recording by default. Only capture a selected tab/window/session or an official export the user authorised. Where other people are recorded, handle participant consent and applicable recording law.

### 8.1 Storage and processing pipeline

\`Capture/Import → Immutable Artifact → Verify Hash/ACL → Format Adapter → Derived Structure → Chunk/Transcript/AST/Frames → Retrieval Indexes → Context Capsule → TaskSpec → Output/Evaluation Receipt\`

- Preserve exact original bytes in private encrypted, tenant-scoped object storage. Public Git receives only sanitised projections, schemas and non-sensitive references.
- Store metadata, source IDs, hashes, cursors, event IDs and bounded status in the canonical EventStore. Do not store multi-GB media inside event rows.
- Parse deterministically before calling a model: document structure, code AST, tables, JSON records, HTML/DOM, log events and chat message order.
- Use ASR for authorised audio when transcription is useful; preserve timestamps, language and speaker labels where permitted. Do not transcribe every file by default.
- For video, retain original media, create timecoded transcripts and sample frames at scene changes or task-relevant intervals rather than embedding every frame.
- For images/screenshots, retain original and metadata; perform OCR/visual extraction only when permissioned and needed by the task.
- Build exact-ID and metadata indexes first, then FTS/BM25 and code-symbol/entity indexes. Add embeddings/vector indexes only where a same-corpus benchmark proves better recall or lower total cost.
- Use local/CPU parsing and deduplication before paid inference; reuse parser results and content hashes. Batch jobs, checkpoint cursors, avoid repeated full rescans and embed only selected eligible chunks.
- Every derivative links to source ID/hash, exact span/page/line/timecode, parser/model version, confidence and ACL.
- Deletion, retention, export and revocation operate on source IDs and derivative lineage; no cross-tenant raw-content deduplication side channel.

Do not run an LLM on every heartbeat or every imported chunk. Deterministic metadata/events and indexes do most of the work; use capable models only for semantic extraction, difficult multimodal interpretation, Type-2 review and research.

## 9. Product and revenue opportunities

Possible products include hosted AI workspace and programmable Library; paid compute/inference capacity and private GPU nodes; voice/browser/desktop automation and approved workflow packs; repository/function intelligence and coding-agent workspaces; enterprise private knowledge and retrieval services; opt-in model-evaluation and research programmes; and a contributor marketplace for skills, datasets with valid rights, validated compute and reusable automation products.

Every product must have an explicit data/compute source map, ownership/licence, security model and commercial disclosure. Do not infer platform ownership of user ideas, private source material or device capacity from ordinary usage.

## 10. Phased rollout and dependencies

1. **Foundation:** source/consent identities, exact provenance, adaptive TaskSpec budgets, current provider/terms registry, existing EventStore and safe capability grants.
2. **Private knowledge:** official exports, multimodal artifact store, parsers, source coverage, FTS/code/temporal indexes and historical-intent gap audit.
3. **Provider aggregation:** official Gemini/xAI/OpenAI APIs, user-managed credentials in a vault, Notion OAuth/page-scoped connector, local inference adapter, fallback and spend controls. ChatGPT consumer Free remains a user-operated surface unless an officially supported API/integration is available.
4. **PC and voice:** in-tab approval card, exact risk preview, device pairing, selected browser/UIA controls, push-to-talk/voice commands and visible recording state.
5. **Compute contribution beta:** independent opt-in, restricted signed worker, local quotas, telemetry, verified compute receipts, STOP and reward accounting. Start with a small trusted pilot; do not offer open residential proxy access.
6. **Data/model contribution beta:** separate opt-in, small licensed and consented dataset, lineage, exclusion/withdrawal workflow, audit and quality benchmark.
7. **Products/marketplace:** only after contributor terms, legal approvals, accounting, security and independent evaluator receipts pass.

The system may keep researching and preparing these tasks now. It must not mark any future service LIVE until the actual runtime, consent interfaces and independent qualifications exist.
