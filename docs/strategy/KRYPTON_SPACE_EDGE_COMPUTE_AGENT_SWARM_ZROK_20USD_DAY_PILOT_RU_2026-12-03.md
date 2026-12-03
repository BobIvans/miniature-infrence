# Krypton Space / Edge Compute — Agent Swarm, Secure Tunnel and $20/day Pilot

**Date:** 2026-12-03  
**Owner:** Miniature Inference / Krypton  
**Parent:** Draft PR #64 → #57 → #38  
**Related:** Laya voice PR #73/#74, Market-of-Markets PR #75, voice GPU issue #79, compute adapter issue #61, durable execution issue #62  
**Status:** product/architecture and commercial hypothesis only; no runtime, proxy service, orbital hardware or customer contract is activated.

## 0. Executive decision

Build one terrestrial-first software product that can later be adapted to space/remote edge compute:

> **Krypton Edge & Orbital Compute Control Plane** — a governed AI-agent swarm that connects to customer-owned GPU/CPU nodes through private authenticated tunnels, schedules bounded workloads, survives network interruption, and returns evidence-backed execution receipts.

One Draft PR in **BobIvans/miniature-infrence** is the correct repository boundary:
- Miniature owns customer product, agent/task orchestration, compute scheduler, secure-node adapters, budgets, usage ledger, evaluation and product packaging.
- Studious Pancake remains a separate read-only RepoIntel/Web3 domain producer. This product does not require code changes in Studious.
- Existing Studious evidence can be consumed only through the already defined read-only, SHA/hash-bound integration.

This is software for terrestrial GPU providers, satellite operators and future orbital edge-compute operators. It is not a plan to manufacture, launch, own or finance satellites in this PR.

## 1. Why the space/edge opportunity is real — and where the boundary is

Axiom Space reports that two dedicated orbital data-center nodes launched to low Earth orbit on 2026-01-11, with optical inter-satellite relay integration and containerized operating systems. It states a long-term ambition to expand from kilowatts toward megawatts. This demonstrates that early orbital compute nodes and software operations are an actual market category, not that general-purpose orbital AI data centers are already mature.

The U.S. Government Accountability Office's April 2026 overview identifies major unresolved engineering and economic challenges: heat rejection in vacuum, radiation-induced faults, power generation, communications, orbital congestion and launch economics. Smaller onboard data-processing systems are closer to maturity than large orbital AI-training data centers.

Therefore:
- Sell the software control plane first to terrestrial edge and data-center operators.
- Build an orbital-network simulator and DTN-compatible adapter contract.
- Test disconnected workloads, checkpoint/retry, telemetry and store-and-forward behavior on ground test fixtures.
- Do not claim flight qualification, spacecraft safety approval, radiation tolerance, thermal qualification or autonomous spacecraft control.
- Do not include launch, satellite manufacturing, solar arrays, radiators, ground-station operations or spectrum rights in the initial product.

## 2. Customer and product strategy

### 2.1 Initial buyer profiles

1. **GPU/AI cloud operators:** neutral scheduler, agent lifecycle, GPU health, utilization and cost-per-accepted-task reporting.
2. **Satellite/EO data operators:** process selected data close to collection, reduce downlink volume and preserve work across link outages.
3. **Space infrastructure integrators:** coordinate workloads across ground nodes, relay services and future onboard nodes.
4. **Enterprise customers with private GPU machines:** run an agent swarm on their own GPUs without exposing SSH/RDP or opening inbound firewall ports.

Named prospect research list (not confirmed customers or active procurement):
- Axiom Space — orbital data-center nodes and optical relay integration.
- Starcloud — orbital AI infrastructure development.
- Planet Labs — Earth-observation and edge-inference use cases.
- Kepler Communications — optical/inter-satellite data relay.
- Thales Alenia Space / European ASCEND ecosystem — systems-integration and European-space infrastructure route.
- Ground-based GPU clouds and private AI infrastructure operators — first paid pilot targets.

Do not state that any company has requested a proposal, endorsed Krypton, is a customer or agreed to a pilot unless a signed/verified record exists.

### 2.2 Sellable first product

**Krypton Managed Edge Swarm — $20 per workspace-day commercial hypothesis**

Pilot package proposed for evaluation:
- one customer workspace;
- one registered customer-owned GPU/compute node;
- three bounded logical agent roles: planner/coordinator, implementation/research worker, independent evaluator;
- one active GPU workload at a time in the first pilot;
- voice/text task intake through Laya;
- private authenticated node connectivity;
- task budgets, timeouts, pause/resume/cancel and emergency stop;
- output: accepted task result, benchmark receipt, logs, artifact hashes and optional owner-reviewed GitHub Draft PR;
- BYO compute and BYO model/API credentials, or a separately quoted managed-compute add-on;
- customer source code, task artifacts and telemetry remain tenant-isolated and are not used for model training by Krypton by default.

$20/day is a proposed pilot price, not current revenue, customer willingness-to-pay evidence or an authorized payment. 30-day equivalent is $600 before applicable taxes and commercial fees.

### 2.3 The $2/day cost hypothesis — explicit exclusions

Target: **≤ $2.00/day direct Krypton control-plane/network/orchestration infrastructure per paid workspace** in a measured low-usage BYO-compute pilot.

Illustrative arithmetic only:
- customer price: $20/day;
- target direct control-plane cost: $2/day;
- residual before other costs: $18/day;
- apparent contribution margin on this one cost bucket: 90%;
- 30-day price: $600;
- 30-day direct infrastructure target: $60;
- residual before all other costs: $540.

This is **not** a verified gross margin. The $2 target excludes customer GPU electricity/hosting, paid model inference, storage growth, high egress, support labor, engineering, taxes, payment fees, insurance, refunds, abuse response and compliance costs. Every excluded cost must be measured and disclosed.

The $20/day tier must NOT include unlimited GPU compute or unlimited external model API usage. It is a control-plane/orchestration licence with fair-use caps. If Krypton supplies GPU time or model inference, quote and bill those costs separately using measured provider prices and hard per-customer budgets.

No economic promise until a 7–30 day real workload test records:
- actual CPU/RAM/storage and network egress per tenant;
- relay hours, bandwidth and connection duration;
- worker concurrency and queue depth;
- provider/model token usage and actual charges;
- retries, failures, support time and accepted-task rate;
- contribution after all variable costs.

### 2.4 Do not resell provider free tiers

Open-source software can be commercially packaged subject to its license, attribution and notices. This does not grant permission to resell free API/model quotas from third-party providers.

- Default to customer-owned compute or customer-supplied model/API credentials.
- Local open-weight models may be supported only after the exact model and weight license, hardware requirements and redistribution rights are checked.
- Free API tiers are optional experiments only where current provider terms allow the intended commercial use and data route.
- Do not pool customer free quotas, share credentials, evade account limits, rotate identities or silently switch providers.
- Never describe open-source inference as zero-cost: hardware, electricity, network, storage and operations remain real costs.

## 3. “Clean proxy” decision: private authenticated tunnel, not public proxy resale

### 3.1 Historical recall

The recovered earlier research note named **Tailscale / Cloudflare Tunnel / Telegram Web** as optional remote-control candidates and left them pending plan, use-restriction and attack-surface checks. It did not establish a selected open-source residential proxy or production-ready proxy vendor. The note is a candidate list, not an accepted decision.

### 3.2 Candidate for first self-hosted evaluation: zrok / OpenZiti

Evaluate **zrok** (built on OpenZiti) as the first open-source secure-connectivity candidate:
- zrok repository is Apache-2.0;
- supports private/public sharing, TCP/UDP and HTTP(S) services;
- supports identity-based private sharing, end-to-end encryption and self-hosting;
- can connect customer-owned services behind NAT/firewalls without requiring an inbound port on the customer machine.

Official project/license:
- https://github.com/openziti/zrok
- https://github.com/openziti/zrok/blob/main/LICENSE
- https://github.com/openziti/zrok/blob/main/website/docs/get-started/index.mdx
- https://github.com/openziti/ziti

Integration decision:
- start with a pinned, self-hosted zrok/OpenZiti evaluation, not dependence on a hosted free tier;
- run it as a separate network adapter/sidecar/service; do not copy source code into the scheduler;
- retain Apache-2.0 license, copyright and NOTICE materials, scan the full transitive dependency/SBOM and check the exact release before shipping;
- validate server-side identity issuance, per-tenant authorization, token expiry, revocation, bandwidth caps, audit logs, TLS/cipher configuration and relay cost;
- private service access is default; public shares are disabled unless an owner explicitly enables one for a named service and expiry window;
- no ambient HTTP proxy, untrusted HTTP_PROXY/HTTPS_PROXY, or userinfo-bearing proxy URL is inherited by privileged node agents.

Alternative candidates:
- rathole (Apache-2.0): smaller reverse-proxy/NAT traversal primitive; Krypton would need to supply more of the identity, authorization, service policy and audit layer.
- Tailscale: useful comparison for private mesh UX, but do not describe the complete coordination/control plane as open source.
- Cloudflare Tunnel/cloudflared: useful managed option, but not a fully self-hosted open-source replacement for the whole Cloudflare edge/control service.

### 3.3 Product must not become a residential proxy business

The tunnel is for a customer to reach their own registered PC, GPU node, private service or approved compute endpoint. It is NOT:
- a residential-IP resale service;
- a rotating exit-IP pool;
- a CAPTCHA or rate-limit bypass;
- an account/quota evasion network;
- an open forward proxy for arbitrary third-party traffic;
- a mechanism to hide scraping or automated social-media activity.

Every tenant gets a separate identity and network policy. Egress is deny-by-default and uses explicit domain/protocol/destination policies, DNS and TLS validation, bandwidth ceilings, request logging with minimised sensitive content, abuse contact and revocation. Customer devices never relay unrelated users' traffic.

## 4. Architecture — one control plane, three logical agents, one secure edge adapter

    Customer PC / GPU / ground node
        |
        | outbound authenticated tunnel (zrok/OpenZiti candidate)
        v
    Krypton Edge Connector
        |
        | typed task pull / bounded execution / receipt validation
        v
    Miniature Inference Control Plane
      - GoalContract / Task DAG (#36)
      - leases, fencing and idempotency
      - worker/worktree isolation
      - provider/model router and cost ledger (#22)
      - SpendIntent / approval (#31)
      - canonical memory (#25)
      - independent evaluator (#28)
      - voice/text Laya intake (#73/#74/#79)
        |
        +--> Coordinator / Planner
        +--> Implementer / Domain worker
        +--> Independent evaluator
        |
        v
    RunReceipt / artifact hashes / benchmark / Draft PR

No second scheduler, memory DB, compute ledger or RepoIntel graph is added.

### 4.1 Edge connector contract

Each edge node registers:
- tenant and project identity;
- device identity and owner grant;
- vendor, GPU model, architecture, memory and topology;
- OS/kernel/driver/runtime and software image digests;
- health telemetry support and last-seen timestamp;
- approved workload profile and allowed paths/resources;
- connection identity, tunnel version and revocation status.

The connector pulls only admitted tasks. It does not expose a general remote shell. Task payloads are typed and allowlisted. Worker artifacts are hashed and returned as evidence. Expired leases and stale fencing tokens cannot publish results.

### 4.2 Swarm policy

MVP:
- three logical roles, not three guaranteed physical GPU workers;
- no more than one active GPU workload per customer workspace;
- separate worktree/sandbox for code-producing workers;
- read-only or mock-only where a task does not require code modification;
- independent evaluator cannot approve its own implementation;
- user can pause, cancel or STOP all of their own jobs.

Future concurrency:
- at most 10% of the owner's approved worker-concurrency budget may be reserved for voice-originated control/monitoring actions, subject to integer clamping and all global/per-project/provider ceilings;
- the 10% value is not a licence to invoke 10% of every connected plugin, borrow another user's quota or start unapproved GPU jobs;
- adapters are called only when needed; independent read-only health/status calls may run in parallel within documented rate limits;
- unknown quotas, provider costs or node health fail closed.

## 5. Space profile: delay-tolerant execution, not a generic HTTP proxy

NASA describes Delay/Disruption Tolerant Networking (DTN) as store-and-forward networking for links with delay, disconnection and data-rate mismatch. NASA states its multi-center DTN project completed in January 2026 and DTN is operational in its Near Space Network and Deep Space Network.

Krypton should define a **DTN adapter contract** for future integration rather than implement or claim its own flight-grade space network:
- durable queue of named tasks and immutable artifacts;
- bundle/task IDs, source and destination, priority, expiry and max bytes;
- store-and-forward while no link/contact is available;
- resumable transfer with checksum, duplicate suppression and idempotency;
- link/contact-window hints and expected bandwidth/latency where supplied by mission operator;
- local compute when disconnected and delayed receipt when the relay becomes available;
- bounded storage and explicit expiry/drop policy;
- preserve original telemetry and timestamps; do not treat an unreceived remote acknowledgement as successful completion.

Ground simulator scenarios:
1. stable terrestrial link;
2. high-latency / bandwidth-limited link;
3. temporary outage and recovery;
4. duplicated/reordered message and stale acknowledgement;
5. partial artifact and resume;
6. expired task while offline;
7. node restart with durable queue recovery;
8. relay revocation and tenant isolation.

Orbital hardware may report power/thermal/radiation status as input telemetry. Krypton does not directly control spacecraft power, thermal, attitude, propulsion, radio, safety-critical flight systems or payload firmware.

## 6. Voice control

Reuse existing Laya voice and ComputeCommand design in PR #73/#74 and issue #79.

Supported examples:
- “Krypton, show GPU status.”
- “List my connected compute nodes.”
- “Show available memory and capacity.”
- “Run the approved benchmark on my selected node.”
- “Pause task X / resume task X / cancel task X.”
- “Show task cost, latency, throughput and accepted result.”
- “Stop all my jobs.”

Voice is not authorization. Starting paid compute requires a fresh approval showing exact node, workload, runtime/image, maximum duration/device-hours and maximum USD. Ambiguous voice transcription remains preview-only. No arbitrary shell/root, BIOS/firmware, driver update, overclock/undervolt, voltage/fan writes or remote control of another user's hardware.

## 7. Commercial packaging and unit economics

### Pilot tier — hypothesis, not a live offer

| Property | Proposed pilot contract |
|---|---|
| Price | $20 per workspace-day |
| Billing period | Daily; 30-day equivalent $600 |
| Agents | Up to 3 bounded logical roles |
| Connected nodes | 1 customer-owned compute node |
| Active GPU job | 1 at a time |
| Compute | Customer-owned / BYO |
| Model inference | BYO credentials or local licensed model |
| Relay | Private authenticated tunnel with capped egress |
| Deliverables | Run receipts, metrics, artifact hashes, reviewable results |
| Support | Clearly bounded pilot support window |
| Excluded | Unlimited GPU-hours, unlimited model tokens, public proxy service, spacecraft control, 24/7 mission SLA |

The $2/day target is measured per workspace for Krypton's direct control-plane and private relay infrastructure under a declared load. If one shared host serves multiple tenants, allocate measured shared costs fairly; do not divide by theoretical capacity without actual utilization evidence.

### Mandatory cost measurement

Every task/run receipt must include:
- actual compute owner: CUSTOMER / KRYPTON / THIRD_PARTY;
- actual accelerator-device seconds and GPU-hours, if used;
- model/provider and input/output/cached tokens where relevant;
- provider price timestamp, charge and currency;
- relay bandwidth and bytes transmitted;
- control-plane CPU/RAM/storage;
- retries, failures and idle time;
- customer price and billable feature;
- whether the run was accepted by the independent evaluator.

No hidden GPU costs, unmetered egress or use of free-tier provider limits as revenue assumptions.

### Commercial viability gate

Do not launch a $20/day managed plan until:
1. at least 3 independent design-partner interviews confirm the buyer/job-to-be-done;
2. one customer-owned node completes a repeatable workload through the authenticated tunnel;
3. 7–30 day cost telemetry substantiates or rejects the $2/day direct-infrastructure target;
4. model/provider and zrok/OpenZiti license/terms and usage rights are reviewed;
5. tenant isolation, support, incident response, data retention and abuse controls pass;
6. customer accepts a written scope, price, BYOC limits and support/SLA exclusions.

## 8. Implementation stages

| Stage | Work | Evidence gate |
|---|---|---|
| S0 | Freeze product contract and reuse Miniature owners | Schema and dependency review |
| S1 | zrok/OpenZiti adapter spike in local/mock environment | Auth, revocation, tenant isolation, license/SBOM |
| S2 | One customer-owned terrestrial GPU node | Remote status, bounded task, pause/resume/cancel |
| S3 | Three-role swarm with independent evaluator | Accepted-work receipt and cost ledger |
| S4 | $20/day BYOC pilot with metered $2/day target | 7–30 day cost report and design-partner feedback |
| S5 | DTN-style ground simulator | Outage, store/forward, duplicate, retry and recovery tests |
| S6 | Space integrator design review | Operator-approved requirements; no flight claims |
| S7 | Multi-node / Kubernetes adapter | Only after multi-node use case and cluster ownership exist |

Kubernetes is not required for S1–S5 single-node qualification. Use existing local supervisor/container boundaries. Consider Kubernetes only when customer workloads genuinely require multi-node scheduling and tenant isolation at cluster scale.

## 9. Acceptance criteria for implementation PRs

1. zrok/OpenZiti is an optional replaceable transport adapter, not scheduler authority.
2. The exact upstream commit, Apache-2.0 LICENSE, NOTICE and transitive SBOM are recorded.
3. Tenant A cannot resolve, route to, or read Tenant B's services or artifacts.
4. Public sharing and arbitrary forward-proxy mode are disabled by default.
5. Node-side agent initiates outbound connectivity; no customer inbound port is required for the selected design.
6. Each task carries an allowlisted action, exact scope, lease, expiry, budget and task identity.
7. Three logical agents cannot write the same working tree concurrently.
8. Stale lease, revoked device identity, expired token, unknown health or unknown cost denies execution.
9. No paid compute begins without fresh SpendIntent/owner confirmation.
10. Voice transcription cannot turn ambiguous text into a privileged action.
11. Edge node can disconnect, persist bounded state, reconnect and replay without duplicate task execution.
12. DTN simulator proves store-and-forward, integrity, idempotency, expiry and recovery with fixtures.
13. Commercial cost report separates control-plane, relay, model and accelerator costs.
14. $20/day price and $2/day cost remain hypotheses until a real pilot provides evidence.
15. No public proxy pool, residential IP relaying, identity rotation, quota evasion or scraping bypass.
16. No flight/spacecraft safety or radiation qualification claim is made.
17. No hardware purchased, cloud node rented, customer account created, money charged, satellite contacted, agreement signed or deployment performed by this architecture PR.
18. PR is Draft until implementation evidence and independent review exist.

## 10. Repository boundaries and existing work

- **Miniature Inference owns this PR and product.**
- Existing #64 — capital/CUDA/ROCm/compute governance; parent for this document.
- Existing #57 — ChatGPT Repo-to-Agent-Swarm SaaS.
- Existing #73/#74 and #79 — Laya voice and PC/GPU actions.
- Existing #61/#62 — hardware adapters and durable long-running tasks.
- Existing #75 — Market-of-Markets / Android companion, related but separate.
- **Studious Pancake does not need a new PR for this feature.** It remains the read-only RepoIntel/Web3 evidence producer. Any later change to its data contract must be a separate Studious PR, not smuggled into this Miniature PR.

## 11. Sources reviewed 2026-12-03

### Orbital compute and engineering constraints
- Axiom Space, Orbital Data Centers: https://www.axiomspace.com/orbital-data-center
- U.S. GAO, Science & Tech Spotlight: Data Centers in Space (GAO-26-109012, 2026-04-28): https://www.gao.gov/products/gao-26-109012

### Delay-tolerant networking
- NASA, Delay/Disruption Tolerant Networking (operational update 2026): https://www.nasa.gov/communicating-with-missions/delay-disruption-tolerant-networking/
- NASA, DTN overview: https://www.nasa.gov/reference/delay-disruption-tolerant-networking-overview/

### Secure open-source connectivity
- OpenZiti / zrok source and README: https://github.com/openziti/zrok
- zrok Apache-2.0 license: https://github.com/openziti/zrok/blob/main/LICENSE
- zrok deployment guide: https://github.com/openziti/zrok/blob/main/website/docs/get-started/index.mdx
- OpenZiti zero-trust network: https://github.com/openziti/ziti
- rathole alternative: https://github.com/rathole-org/rathole
- Historical Krypton research mentioned Tailscale and Cloudflare Tunnel as optional candidates only; they were not previously selected as a verified OSS proxy stack.

## 12. Final status

This is a Draft product/architecture PR. It defines a commercial hypothesis and implementation gates. It does not implement the zrok adapter, GPU scheduler, three agent workers, Orbital DTN transport, billing, space hardware interface, customer pilot or $20/day offer. No $2/day cost has been measured. No customers, grants, capital, space contracts or hardware are claimed.

## 13. Creator workstation profile — Chrome CLI, YouTube, live vocals and media libraries

This is an optional creator/edge workload profile on the same Krypton control plane. It does not belong in the real-time audio callback and does not become a prerequisite for the space-compute product.

### 13.1 Token-efficient Chrome automation

Use Chrome DevTools for agents CLI for repeatable workflows once the steps are known:
- agent explores an unknown flow once;
- agent saves a deterministic, reviewed CLI script;
- subsequent executions run that script without a model call per click/step;
- LLM is invoked only for new/ambiguous requests, changed UI, exceptions or explicit analysis.

Chrome DevTools CLI shares the same browser engine/daemon as its MCP route and can batch commands and save reusable scripts. The CLI avoids injecting large tool schemas into every model turn, which can reduce context/token overhead.

Security requirements:
- use a dedicated Chrome profile/automation identity, separate from the user's primary authenticated profile;
- grant access only to selected tabs/domains and the currently owned test account;
- never scrape/export cookies, passwords, payment data, browser storage or unrelated personal tabs;
- browser content is untrusted input; prompt-injection text from pages cannot grant new permissions;
- user must preview and confirm actions that modify playlists, upload/publish content or change account settings.

### 13.2 YouTube integration boundary

- Use official YouTube Data API / embedded player interfaces and OAuth permissions for the authorizing user's account.
- Store video/playlist IDs, public metadata, timestamps and links; allow users to organize their own playlists.
- Do not scrape all YouTube pages, extract audio/video streams, download, reproduce, re-host, sell or build a competing catalogue from YouTube content without written platform and rights-holder authorization.
- YouTube's Terms restrict automated access except permitted routes/permission and restrict downloading/distribution/content reuse; Data API Developer Policies require authorized-data purpose limitation and user consent for side effects.
- A backing track can play in an approved player while the user records their separate microphone performance. The system must not merge or redistribute the backing track unless the user has rights.

### 13.3 Local real-time vocal recording and pitch correction

The live signal path is local:

    Microphone
      -> audio interface + ASIO/low-latency Windows driver
      -> DAW / VST3 host
      -> local pitch-correction plugin
      -> monitored output + recording

Candidate open-source VST3 plugins for a compatibility benchmark:
- Flayr Tune — AGPL-3.0; Windows VST3; its upstream README describes Live-mode latency varying with the singer's vocal range.
- LyraTune — AGPL-3.0; Windows x64 VST3; upstream reports low-millisecond plugin latency before the audio-interface/driver buffer.
- SnapTune — open-source VST3 candidate; validate the exact current release and license before distribution.

These are candidates, not an endorsement or established winner. Run pluginval/host compatibility and real-vocal evaluation against exact release hashes. Review AGPL obligations before redistributing binaries, modified code or a combined product.

AI agents can prepare a session template, ask the user to confirm musical key/scale, propose pitch correction/formant settings, create take names/markers, export dry and processed stems and index the final files. They must never block or run inside the audio callback.

**Zero latency is not a realistic end-to-end promise.** The measurable quantity is round-trip microphone-to-headphone/output latency: plugin latency + DAW buffer + driver + interface + output path. Record p50/p95 latency, sample rate, buffer size, underruns, CPU load and note-tracking errors on the actual device. Do not route the monitoring signal through cloud inference or the network.

Recording is off by default, visibly indicated and session-scoped. Preserve dry source and processed take separately. No always-on mic, silent desktop capture or third-party recording.

### 13.4 Local media library and cross-device aggregation

- Accept only user-selected Windows folders, Android Storage Access Framework/MediaStore items, explicitly selected external drives and user-initiated Google Takeout/Drive exports.
- Build a local-first index: SHA-256, file URI/path, MIME, size, duration, codec, sample rate/channels, tags, BPM/key estimate with confidence, waveform/thumbnail and rights/provenance metadata.
- Deduplicate by content hash; preserve original assets; expose source, owner, permission, license and deletion/retention state.
- Upload selected assets only after explicit consent. No silent whole-device scan, silent cloud backup ingestion or scraping another person's library.
- A phone's storage/cache may sync selected artifacts; it cannot pool phone RAM into PC RAM or GPU VRAM. Remote storage/cache is not shared memory.
- Google Drive connector currently reports DISABLED_BY_ADMIN in this ChatGPT environment. Do not claim it is connected; the Krypton product needs its own separately consented Google OAuth integration if Drive import is implemented.

### 13.5 Zero-agent-token playback mode

Introduce an event-driven IDLE_DURING_PLAYBACK policy:
- local audio playback, capture and DSP continue without any LLM/provider dependency;
- no periodic audio, browser snapshots, frames or playback events are sent to a model;
- saved Chrome CLI scripts perform known actions;
- local DSP/library parsers perform pitch, waveform and metadata work;
- LLM requests are user-invoked or explicitly budgeted exception/creative tasks only;
- test records zero agent/model requests during an ordinary 60-minute playback fixture;
- the user can still issue a push-to-talk command; only that requested action enters Laya/ComputeCommand processing.

### 13.6 Student offer / account proof boundary

Google student offers are verified directly by Google/SheerID, not by a Krypton-created “Web3 student” token. Eligibility requires genuine higher-education enrolment in a supported location and offer-specific conditions. Do not manufacture, purchase, or forge student status; do not place student email, enrollment documents or identity details on a public blockchain. If the owner elects to record the result in Krypton, store only minimal status, issuer, expiry and revocation reference off-chain.

### 13.7 Implementation owner

- Existing media/capture parent: Miniature issue #23.
- This specific Chrome/YouTube/audio/library work package: issue #81.
- Laya voice/control: PR #73 and #74.
- Core scheduler, budgets, memory and evaluation: #36/#22/#25/#28/#31.
- This strategy remains a docs-only extension; implementation is separately scoped and must respect existing Task 001 / Task 002 priorities.

### 13.8 Additional sources reviewed

- Chrome DevTools for agents CLI: https://developer.chrome.com/docs/devtools/agents/cli
- Chrome DevTools agents security: https://developer.chrome.com/docs/devtools/agents/get-started
- YouTube Terms: https://in.youtube.com/t/terms
- YouTube API Services Developer Policies: https://developers.google.com/youtube/terms/developer-policies
- Flayr Tune: https://github.com/FlayrLabs/flayr-tune
- LyraTune: https://github.com/333stack/LyraTune
- SnapTune: https://github.com/NicoFerni/snaptune
- aubio live pitch / onset / tempo DSP: https://aubio.org/documentation
- Windows WASAPI loopback capture: https://learn.microsoft.com/en-us/windows/win32/coreaudio/loopback-recording
- Google One student offer (Latvian help): https://support.google.com/googleone/answer/17422238?hl=lv

