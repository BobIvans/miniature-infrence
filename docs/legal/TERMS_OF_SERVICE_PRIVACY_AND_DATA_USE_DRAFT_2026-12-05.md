# Miniature Terms of Service and Data Use — Draft for Legal Review

**Status:** DRAFT ONLY — not effective terms, not legal advice, and not ready for publication or production onboarding. Requires review by qualified counsel for the actual operator entity, hosting locations, user base and launch jurisdictions.

**Product:** Miniature — one Tab to iterate intelligence  
**Draft date:** 2026-12-05

## 1. Service description

Miniature is an independent, browser-based engineering and intelligence-iteration service. It can provide a code workbench, GitHub repository connection, agent orchestration, source library, task/review packets, testing, local/self-hosted model inference and related workflow tools.

Miniature is not OpenAI, ChatGPT, GitHub, Telegram, Google or an affiliate of those services. Their products, accounts, APIs, connectors and trademarks remain subject to their own terms. A user connecting ChatGPT.com or GitHub to Miniature does not make Miniature an official provider of those services.

The free tier means that eligible features can be used without a subscription charge. It does not promise unlimited storage, inference, API calls, compute, network use, concurrent agents, execution time or third-party service capacity. Free capacity may be limited, queued, metered or temporarily unavailable.

## 2. Accounts and connections

Users may connect only accounts and repositories they own or are authorised to administer. Repository access is limited to the GitHub App/OAuth permissions the user grants. Read access, branch/commit/PR write access and administrative permissions are separate capabilities.

A GitHub connection to Miniature is distinct from a GitHub connector connection inside ChatGPT. A ChatGPT App connection to Miniature is another separate authorisation. No connection grants Miniature access to a user's entire ChatGPT history, hidden conversations, browser cookies, private local storage or other accounts.

Users may use ChatGPT.com independently and manually provide selected prompts, outputs, review packets or official exports to Miniature. Miniature processes only the content explicitly passed through a supported connection or supplied by the user. Sign-in with ChatGPT identity alone does not grant model inference, conversation history or memory access.

## 3. User content and rights

The user retains rights they already hold in source code, documents, transcripts, prompts and other materials. The user is responsible for ensuring they have the rights, licences, authority and permissions required to provide content to Miniature and to request the selected processing.

The user grants Miniature a limited, non-exclusive, revocable service licence to receive, process, transform, index, retrieve, display and return the selected content only as needed to provide and secure the requested Miniature features, under the selected account/source scope and the published retention schedule.

This service licence does not transfer ownership and does not permit unrestricted publication, resale, cross-tenant disclosure or model training. OpenAI's consumer Terms state that, as between OpenAI and the user and to the extent permitted by law, users retain ownership of Input and own Output; the user remains responsible for ensuring that the Input they provide is lawful and that they have the required rights. This does not transfer rights in third-party material embedded in a prompt, output, repository or transcript.

## 4. Intelligence improvement and use of submitted data

Miniature's engineering objective is to maximise verified intelligence gained per unit of authorised information, token, time, energy and cost.

Content may be processed by Miniature-controlled/local inference and other explicitly selected providers to deliver the user's requested service. The default product configuration should use the platform's declared model route and should not silently send private source content to unrelated external model providers.

Any use of submitted content for cross-user model training, fine-tuning, benchmarking, public Golden Data, product research or shared datasets must be separately described and enabled only for sources whose platform terms, licences, participant rights and applicable law permit that purpose. A general acceptance of these Terms or a broad personal-library import is not, by itself, the required permission for every additional purpose.

Miniature may retain non-content operational measurements needed for reliability and abuse prevention, such as task IDs, model/tool version, byte/token counts, latency, success/failure, test verdict and cost estimates. Such telemetry must be minimised, access-controlled and must not contain hidden chain-of-thought, secrets or unnecessary raw content.

## 5. ChatGPT and other AI content

Users may supply ChatGPT-generated text, review comments, code suggestions and official exports for their own workspace tasks, provided they have the rights to provide the included content. Miniature may store the user-selected packet/receipt, source label, hash, and concise structured findings as part of that user's service history.

Miniature does not scrape ChatGPT consumer tabs, extract ChatGPT browser cookies, replay private consumer endpoints or claim access to hidden ChatGPT conversations. Users should use supported Apps SDK/MCP integrations, official export, direct user-supplied transfer or bounded ReviewBundle handoff.

ChatGPT plan usage, where any future approved integration permits it, is governed by OpenAI's current eligibility, authorisation and usage rules. Miniature does not promise that a Free ChatGPT plan can be pooled, transferred, resold or used as an unlimited inference backend.

## 6. GitHub and code execution

Users remain responsible for selecting the repositories and branches to which they grant access and for complying with applicable source repository licences, organisation policies and third-party rights.

Miniature agents may inspect selected code, create isolated workspaces, run authorised tests and prepare patches. A patch is not merged merely because an agent created it, a ChatGPT conversation recommended it or a GitHub reaction was added. High-impact changes require the applicable task, review, tests and approval receipts. Users must review consequential changes before merge or deployment unless a separate explicit product capability and approval have been enabled.

Miniature may retain PR metadata, bounded diffs, review comments, checks, content hashes and patch/evaluation receipts according to the user's workspace and retention settings. It should not ingest whole repositories when a bounded PR snapshot is enough.

## 7. Library import and data minimisation

A user may choose one broad “Import my selected library” action to connect selected accounts, repositories, exports, folders and source categories without approving every file separately. The selection screen must show which sources and categories are included.

The import grant authorises only the service purposes described during setup. It does not:
- waive source-platform terms or licences;
- grant rights held by other people;
- authorise unrelated users' private data;
- automatically permit public sharing or resale;
- automatically permit cross-user model training or benchmarking;
- make the user the controller/owner of content they do not have rights to provide.

The user can disconnect a source, pause future sync, export their data and request deletion subject to the final service retention, legal obligations, security incident preservation and backup schedule.

## 8. Telegram-specific restriction

Connecting a Telegram account or accessing a message through a signed-in browser proves only the access available to that account. It does not grant a general licence to scrape, index, harvest, aggregate or use Telegram content for AI/ML development, enhancement, benchmarking or deployment.

Telegram's current API Terms and Content Licensing Terms restrict those uses. Telegram states a narrow exception may be available only where all relevant users individually provide explicit, informed, affirmative and continuing consent for the specific content and specific chat/channel/non-global context. Consent in one context is not transferable to other chats or the wider platform.

Acceptance of Miniature's Terms cannot override Telegram's contract or supply consent on behalf of other participants. Until a separate rights review confirms an eligible use, Telegram-derived content must not enter Miniature's AI/ML training, benchmarking or shared Golden Data pipelines. Synthetic or properly licensed fixtures may be used for technical search/index benchmarks.

## 9. Recording, transcription and media

The first transcription workflow is designed to avoid durable raw-video storage:
- capture begins only after an explicit user action and a visible selected-tab recording indicator;
- microphone, tab audio, tab video, system audio and camera are separate capabilities;
- raw media is processed transiently in memory or a temporary encrypted buffer solely to produce the requested transcription;
- raw media is not placed in the durable Library, application logs, routine backups or agent context by default;
- the resulting transcript and necessary source metadata are stored only under the user's selected workspace purpose and retention controls;
- temporary media buffers are erased at the end of processing or when the user cancels, subject to documented technical limits.

A future video archive/replay feature requires a separate product disclosure, explicit opt-in, storage location, retention period, access controls, export and deletion workflow. It must not be enabled merely because transcription is enabled.

A transcript may still contain personal, sensitive or confidential information. Not retaining the video does not eliminate the need to protect and govern the transcript.

## 10. Local models and external providers

“Local model” means a model operated on infrastructure controlled by Miniature or the selected user device, as stated in the actual deployment interface. The UI must identify when content is routed to a third-party provider instead.

A model operating locally does not remove source rights, confidentiality, access control, data-protection or security obligations. Miniature should not transmit selected code, transcripts or library items to an external provider unless the active task, provider route and applicable user setting allow that processing.

Provider model IDs, versions, endpoint regions, retention terms, quotas and routing receipts should be recorded where available. If route/telemetry is unknown, the product must show UNKNOWN rather than claiming private or local processing.

## 11. Agent swarm, experiments and security testing

Agents may inspect and modify the user's selected repository only within the configured workspace, task and capability scope. Agents may also conduct destructive adversarial tests inside disposable, isolated Miniature-owned or user-owned test environments when the test owner has explicitly authorised that target.

Production systems, other tenants and unrelated third-party services are not included in the default security-lab scope. Security experiments use synthetic data, non-production credentials, bounded resources, default-deny egress, snapshots, rollback and a kill switch.

Agents may generate peer-evaluation reports from source-linked task evidence. Peer ratings are advisory and do not independently grant access, alter budgets, impose user restrictions or approve an agent's own output.

## 12. Service telemetry and agent lineage

Miniature may retain operational traces required to reproduce and evaluate a task: stable source/artifact/context IDs, content hashes, model/tool versions, token/byte counts when available, retrieval counts, timestamps, action IDs, tests and structured verdicts.

Miniature does not need to retain private hidden reasoning. It should store concise plans, evidence references, tool actions, alternatives, verdicts and results instead.

Telemetry is minimised and access-controlled. Raw source text is kept only when required by the selected service purpose and retention setting; otherwise a hash and authorised source pointer may be sufficient.

## 13. Privacy, security, retention and deletion

The actual service must publish a separate Privacy Notice identifying the operating entity, contact details, purposes, legal bases, controller/processor roles, categories of personal data, recipients, processing locations, retention periods, user/data-subject rights, security measures and complaint route.

The final implementation must support source revocation, export, correction where applicable, deletion, retention expiry, tenant isolation, access logging and backup expiry. Legal holds or security incident preservation must be narrow, documented and time-limited.

Providing a free tool or using local inference does not by itself remove data-protection obligations. A transcript, GitHub username, PR comment, author identity, voice transcript or event log can still relate to an identifiable person. Under GDPR, collection, recording, organisation, retrieval, use, disclosure and erasure of personal data are forms of processing; an applicable legal basis and purpose limitation must be assessed for the actual service.

## 14. Third-party services and availability

GitHub, OpenAI, Telegram, browser vendors, model providers and cloud/compute providers can change APIs, quotas, eligibility, policies and availability. Miniature may temporarily block a connector when it is revoked, rate-limited, unsupported or no longer permitted. Users are not guaranteed uninterrupted third-party service access.

## 15. Free service, resource contributions and earnings

Free use does not mean unlimited inference, permanent storage, guaranteed execution time or guaranteed access to all external model services.

Any voluntary PC/phone resource contribution is separately opt-in and metered, with owner priority, limits, pause/revoke, power/network impact and workload disclosure. Any rewards or marketplace earnings are governed by a separate offer and are not guaranteed unless an explicit funded offer says otherwise. Target scenarios such as $3/day or $99/month are not promises of earnings.

## 16. User requests, suspension and account termination

The final Terms must describe how users disconnect integrations, stop active tasks, request data export/deletion, report security issues, challenge peer-evaluation findings and close an account. Miniature may suspend a connector or task to protect security, comply with law, contain abuse or respond to a provider revocation. Such action must be logged and, where appropriate, explained to the user.

## 17. Open decisions for legal counsel before publication

- legal entity, address and governing law/jurisdiction;
- whether Miniature is controller, processor or separate controller for each processing purpose;
- EEA representative/DPO obligations, if any;
- lawful basis for account, repository, transcript, usage and security telemetry processing;
- data processing agreements and subprocessor list;
- international transfer mechanism and storage/backup regions;
- retention and deletion periods, including transient recording buffers and backups;
- copyright/database rights and platform-specific restrictions for each imported source;
- whether any optional AI/ML contribution programme is permitted for each source platform;
- minor-user policy and age restrictions;
- dispute, liability, warranty, indemnity and consumer-rights language;
- security incident and law-enforcement request handling.

## 18. Official source references reviewed 2026-12-05

- OpenAI Terms of Use: https://openai.com/policies/terms-of-use/
- OpenAI Service Terms: https://openai.com/policies/service-terms/
- OpenAI ChatGPT consumer data handling: https://help.openai.com/en/articles/7039943-how-openai-handles-data-in-consumer-services
- Telegram API Terms: https://core.telegram.org/api/terms
- Telegram Content Licensing Terms: https://telegram.org/tos/content-licensing
- Telegram Bot Developer Terms: https://telegram.org/tos/bot-developers
- GitHub API/webhook terms and documentation: https://docs.github.com/en/webhooks/webhook-events-and-payloads
- GDPR consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/

This document is a product and legal-review draft. It is not a conclusion that the product is compliant or that every proposed source use is permitted.


## 19. ChatGPT source acquisition clarification

Users may bring their own ChatGPT material to Miniature through official export, explicit user-selected transfer or a supported official App flow. The current OpenAI Terms of Use effective January 1, 2026 prohibit automatically or programmatically extracting data or Output from ChatGPT Services. Miniature and its users must not automate ChatGPT tab scraping, account-history traversal, hidden endpoint calls or reuse of browser cookies. Being the account holder does not remove this platform restriction.

As between OpenAI and the user and to the extent permitted by law, OpenAI's Terms state that the user retains rights in Input and owns Output. The user remains responsible for ensuring that any Input and third-party material they provide can lawfully be supplied to Miniature. A user grant to Miniature authorises only the processing Miniature itself may perform; it does not override OpenAI's terms or grant rights in third-party content.

Source: https://platform.openai.com/policies/terms-of-use/ (effective January 1, 2026).


## 20. User-owned Telegram voice archive and transcript-only service

A user may request a personal import/transcription workflow for selected Telegram messages they own or are authorised to process. The product should support an explicitly selected account/channel, a visible foreground browser/official-client session, per-message progress, pause/resume, source identity, content hash, timestamps and transcription receipts. Raw audio is transient by default; Miniature stores the transcript and required metadata unless the user separately enables a disclosed media-retention feature.

Acceptance of Miniature's Terms is not a blanket grant from Telegram or other channel participants. For a channel containing only the user's own recordings, the exact source/platform terms and legal basis must be reviewed as a personal-use/service-processing case. If the messages contain other speakers/authors, verify rights and any required consent before processing for a third-party service. Shared AI/ML training, benchmarking, public Golden Data and cross-user use remain separate purposes. The platform-specific AI/ML restrictions in the Telegram API and Content Licensing Terms continue to apply.

Do not scrape or export browser cookies. Use an officially supported TDLib/MTProto client, official user export or visible user-selected browser workflow only after the method is qualified. A personal archive integration is not a promise of unlimited Telegram storage.

## 21. BYOS and “unlimited free storage” claims

Miniature may explore Telegram or another user-owned archive as an external BYOS destination/transport, but the service must describe the actual owner, provider, quotas, file-size/API limits, availability, account dependency, deletion/export and restore behaviour. The Bot API's self-hosted Local Bot API server download capability is not unlimited Telegram cloud storage and does not provide generic access to a user's private account history.

Do not promise “unlimited free storage” until legal rights, provider terms, durable capacity, abuse controls, restore, support and economic funding have been verified. A safer initial product statement is that Miniature can index selected user-owned sources and keep searchable transcript derivatives while leaving original media in the user's chosen storage account. Any such source is still subject to its own terms.

## 22. AI research and agent improvement purposes

The platform's intelligence-research objective is to improve Miniature using permitted public, licensed, synthetic, user-provided and otherwise authorised material. A broad Import My Selected Library grant supports the selected service purpose and does not silently permit cross-user model training or use of source material that the user cannot license. For every source, record whether personal retrieval, team sharing, benchmarking, model training, provider disclosure or public sharing is permitted. Miniature Terms cannot override source-platform contracts.
