# Global Free Compute Portfolio, 11 Inference Workloads and Equity Preservation

**Date:** 2026-12-09  
**Status:** RESEARCHED / PROPOSED — applications not submitted by this document; no allocation or investment confirmed.  
**Priority:** P0 for compute applications and AMD ROCm qualification; P1 for large public compute allocations and strategic partnerships.

## 1. Correct positioning of the AMD $10,000 programme

AMD AI Start-Up provides a **base allocation of $10,000 USD in AMD Developer Cloud credits**, not 10,000 GPUs or physical chips, plus shared CI access and technical guidance.

Published eligibility:
- Commercial applicant: incorporated legal entity, functional website and active development on AMD ROCm.
- Open-source applicant: at least 1,000 GitHub stars or equivalent community traction, permissive licence and active ROCm development.
- AMD describes the programme as supporting projects that aim to be functional and robust on ROCm-enabled hardware, including through frameworks such as PyTorch and vLLM.
- Applications are generally reviewed within about one week.
- Individual developers are directed to the separate AMD AI Developer Program.

The current Miniature repository README describes one active physical MI300X lane with vLLM + ROCm + AITER, a pinned single-card qualification campaign and a DeepSeek V4.1-Flash-1017 target. This establishes a coherent ROCm-related workload story in the documentation, but application evidence must include the actual code, versions, tests, benchmark receipts and a functioning website. A list of planned models alone is not proof of active ROCm development.

AMD's separate Instinct Evaluation Program is another channel for start-ups and companies: it routes applications to cloud partners, whose evaluation duration and capacity vary. AMD says the evaluation team responds within two weeks. Treat this as a request for a limited evaluation, not guaranteed free compute.

AMD references:
- https://www.amd.com/en/developer/programs/ai-start-up-program.html
- https://developer.amd.com/ai-developer-program/
- https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html
- https://www.amd.com/en/products/accelerators/instinct/eval-request.html

## 2. Eleven workload types — application-ready taxonomy, not an implementation claim

The user's project vision refers to 11 inference types. The current public README and benchmark contract do not enumerate 11 implemented inference engines. They currently show one active MI300X serving lane and a benchmark workload matrix. Use the following as a **proposed 11-workload portfolio** and map each row to a real adapter, model, test and evidence receipt before saying it is supported.

| # | Inference workload | What to demonstrate | Evidence/status required |
|---:|---|---|---|
| 1 | Chat and coding generation | General assistant and code completion/generation | Model + runtime + task tests |
| 2 | Long-context prefill and retrieval | Large project context and source-grounded summaries | Populated context-length and retrieval-accuracy tests |
| 3 | Continuous-batched decode | Multi-session throughput and latency | Matched concurrency sweep |
| 4 | Prefix/prompt caching | Reuse of common project/system prefixes | Cache-hit counters and correctness |
| 5 | Structured generation and tool calling | JSON/function calls and agent tool loops | Schema validity and tool-success tests |
| 6 | Multi-agent reasoning and code review | Researcher, coder and independent reviewer sessions | Accepted task/patch goodput |
| 7 | Embeddings | Vector representations for private project knowledge | Model, throughput and retrieval evaluation |
| 8 | Reranking | Reorder candidate memory and document results | NDCG/recall or equivalent fixed retrieval evaluation |
| 9 | Speech recognition / ASR | Voice notes and screen-demo narration transcription | Word error rate, latency and timestamp evaluation |
| 10 | Text-to-speech / audio generation | Spoken prompts, voice UI and ad narration | Naturalness, intelligibility, latency and voice rights |
| 11 | Vision and video understanding | Screenshots, frames, UI demonstrations and multimodal context | VLM capability, frame/scene accuracy and privacy tests |

Important:
- This is a workload taxonomy, not proof that all 11 models or services are implemented.
- Some entries may be model tasks; others are serving optimizations or agent workflows. Describe them accurately in the AMD application.
- Speculative decoding, AITER kernels, quantization, KV/prefix cache, continuous batching and offload are optimization dimensions, not extra product workload types.
- Do not silently substitute models or report mocks as GPU results.
- The AMD application should link each workload to a model/runtime, ROCm support status, repository PR, acceptance test and benchmark receipt.

The existing docs/benchmarking/BENCHMARK_CONTRACT.md should remain canonical for output/input/cache/speculation accounting and single-card qualification.

## 3. Microsoft for Startups — substantial Azure route

Current Microsoft for Startups benefits are milestone-based:

| Milestone | Azure credits | Requirement |
|---|---:|---|
| 1 | $200 | Azure signup + personal LinkedIn identity verification |
| 2 | $5,000 | Business verification; startup must be a registered legal entity |
| 3 | $25,000 | 5+ Azure workloads, each with at least $1 spend, sustained for 60 days |
| 4 | $50,000 | 7+ Azure workloads, each with at least $1 spend, sustained for 60 days |
| 5 | $150,000 | 10+ Azure workloads and about $3,000/month Azure usage sustained for 60 days |

The $200 starting sponsorship can be initiated before the legal-entity milestone, but if business verification is not completed within 90 days or when $200 cumulative use is reached, sponsorship is cancelled and billing converts to pay-as-you-go. After business verification, the $5,000 milestone has a 180-day period to meet the next milestone. Higher milestones require real, sustained service consumption, not merely activating features.

Microsoft says applications are typically reviewed within three business days. Its startup technical benefits include GPU-enabled clusters such as ND H100/A100 VMs and on-demand GPU VMs, subject to availability; serverless GPU quota requests are also subject to availability and the documented support process.

The Investor Network can unlock higher-value benefits earlier for startups backed by an eligible VC, accelerator, incubator or university partner with a referral code. The published standard programme describes up to $150,000 over time; eligible Investor Network benefits may go higher, up to $200,000 subject to programme status and prior usage.

**Critical distinction:** Microsoft's “10 Azure workloads” means 10 distinct active Azure services, not 10 inference types in Miniature. A single app with 11 inference modes does not automatically qualify for the $150k milestone. Conversely, 10 unrelated service deployments without a coherent product are not a good reason to consume credits.

GPU credits are useful for eligible Azure services. Microsoft's documented GPU benefits include H100/A100-class infrastructure and serverless GPUs subject to availability. Do not assume a milestone guarantees MI300X access or a specific SKU.

Official references:
- https://learn.microsoft.com/en-us/startups/microsoft-for-startups/overview
- https://learn.microsoft.com/en-us/startups/standard-benefits/unlock-more-benefits
- https://learn.microsoft.com/en-us/startups/investor-network-benefits/technical-benefits/technical-benefits-overview
- https://learn.microsoft.com/en-us/microsoft-for-startups/application/

## 4. AWS Activate — $5,000 self-funded route and larger scale tier

Current AWS Activate programme:
- Founders self-funded tier starts with $1,000; selected participants may receive up to $5,000.
- The applicant must meet startup profile conditions, be self-funded/bootstrapped, be founded within the past 10 years, have a functioning company website, be new to Activate credits or request more than previously received, and have an AWS account on the Paid Tier Plan.
- AWS says applicants should receive a decision within 5–10 business days.
- Portfolio tier: up to $200,000 for pre-Series B startups with an Organization ID from an eligible Activate Provider (such as an accelerator, investor or VC).
- AI Startup Credits after Activate Portfolio are invite-only and $200,000+; larger offers depend on the workload and account-manager review. AWS says some AI startup credit packages have reached into the millions, but this is not a generally available self-service grant.

A cloud credit amount is not a guarantee of an MI300X instance. AWS credits apply to eligible AWS services and terms; actual GPU SKU, region, inventory, price and service eligibility must be checked.

Official:
- https://aws.amazon.com/startups/credits/
- https://aws.amazon.com/aws-startups/learn/applying-for-aws-activate-credits-a-step-by-step-guide/

## 5. EU compute — three different levels

### A. AI Factories Playground

- Entry-level access to test AI Factory systems.
- Continuous/FIFO application; evaluation within at most two working days if all eligibility and technical checks pass.
- Small allocations for one, two or three months.
- For the Industrial Innovation Playground webinar/call, the stated allocation is 5,000 GPU-hours on a single system. Eligibility includes affiliation with an industry organization and a valid organization VAT number.
- EuroHPC's FAQ says Industrial Innovation calls are for the industrial sector; AI for Science and Collaborative EU projects have a separate eligibility route for academia, research institutes, public authorities and industry established in an eligible country.
- Latvia is listed among eligible countries, but country eligibility does not remove entity/sector requirements.

This is a valuable route only after confirming applicant type with the hosting Latvian AI Factory/antenna. Do not promise that an unregistered individual receives 5,000 hours.

Official:
- https://www.eurohpc-ju.europa.eu/ai-factories/ai-factories-access-modes/playground-access-ai-factories_en
- https://www.eurohpc-ju.europa.eu/ai-factories/faqs-ai-factories_en
- Webinar material: EuroHPC AI Factories Industrial Innovation – Playground (4 Nov 2026).

### B. AI Factories Fast Lane

Fast Lane is a larger industrial access route. Public programme material describes up to 50,000 GPU-hours for a period of up to three months, with assessment targeted within four working days. It requires an industrial organization, HPC familiarity and a valid organization VAT number. It is not the no-registration individual route.

Official:
- https://www.eurohpc-ju.europa.eu/fast-lane-access-ai-factories_en

### C. AI Factories Large Scale

- More than 50,000 GPU-hours.
- Allocations for three, six or twelve months.
- Two cut-off dates per month; review is technical and peer-reviewed.
- EuroHPC states access can be granted within ten working days from a cut-off date if the proposal passes.
- It is for high-impact/high-gain innovative research with convincing scientific or technical value and capacity to use the allocation, not an ordinary commercial request for free tokens.

This is a possible large-scale research collaboration if Miniature can formulate a genuine research campaign around agent reliability, privacy-preserving multi-agent systems, inference efficiency or reproducible AI safety evaluation, with qualified collaborators and a credible technical work plan.

Official:
- https://www.eurohpc-ju.europa.eu/ai-factories/ai-factories-access-modes/large-scale-access-ai-factories_en
- https://www.eurohpc-ju.europa.eu/ai-factories/faqs-ai-factories_en

### D. EU AI Gigafactories — biggest long-term infrastructure opportunity

The EU launched a call to establish up to seven AI Gigafactories:
- up to €10 billion in combined EU and national public support;
- at least €20 billion expected private investment;
- infrastructure for training, fine-tuning and inference;
- tender applications were due 12 November 2026, so the consortium-building call is now closed;
- selection is expected in early 2027 and operations are expected to start after infrastructure deployment, not immediately.

These funds support consortia building/operating gigafactories, not a direct €10 billion startup grant and not a credit balance a single applicant can withdraw. The later route for Miniature is to seek access as an eligible user, research/industry partner or customer when the services become available.

Official:
- https://www.eurohpc-ju.europa.eu/eurohpc-joint-undertaking-launches-ai-gigafactories-call-2026-07-30_en
- https://digital-strategy.ec.europa.eu/en/news/eu-launches-ai-gigafactories-call-boost-europes-computing-capacity-and-unlock-more-eu30-billion

## 6. United States — largest public compute routes

### A. DOE INCITE / leadership computing

INCITE awards leadership-class compute allocations on DOE's Frontier and Aurora systems:
- expected 500,000–2,000,000 **node-hours** per system for typical awards;
- one-to-three-year project periods;
- US and non-US researchers/teams from academia, national labs, industry and federal agencies can apply;
- projects must demonstrate transformational science/engineering impact and a real need for leadership-scale HPC, with scientific/technical peer review and technical readiness assessment.

Node-hours are not GPU-hours: a node contains a particular multi-accelerator CPU/GPU configuration. Do not convert INCITE node-hours to MI300X hours without the exact node configuration and a valid normalization method.

Proprietary use is possible but requires full cost recovery under a proprietary user agreement, and the proposer must contact the INCITE manager before submitting. For a project intended to receive free research time, the non-proprietary research path is more relevant.

This is a serious, high-effort research proposal, not a two-week cloud startup credit route. A useful Miniature angle would be an independently evaluated research campaign on safe multi-agent execution, agent reliability, inference efficiency or privacy-preserving AI software systems. It must have a genuine research question, not simply seek free compute for a commercial code factory.

Official:
- https://doeleadershipcomputing.org/call-for-proposals/

### B. NAIRR Pilot

The NSF/DOE NAIRR Pilot aggregates public and partner-contributed compute, models, platforms and educational resources. Its ALCF allocation route is limited to US-based researchers/educators at US institutions, including startups and small businesses **with federal grants**, and requires an institutional email. Some individual resources have additional eligibility criteria. Awards in that route are described as up to twelve months with monthly review.

A Latvian independent developer without an eligible US institutional/federal-grant relationship is not a direct-fit applicant. Potential route: collaborate with an eligible US university, nonprofit, federally funded R&D center or startup with a federal grant on a genuine joint research project.

Official:
- https://www.alcf.anl.gov/nairr-program
- https://www.nsf.gov/cise/updates/nairr-2-years-advancing-american-artificial-intelligence

### C. DOE Genesis Mission

DOE announced more than $800 million in partner commitments for the Genesis Mission. The portfolio includes compute resources/credits, cloud infrastructure, models, research partnerships, expertise and direct funding. The first RFA round selected 278 projects, including 19 led by companies; selected teams are to access the Genesis Mission Platform and HPC resources.

This $800M is not a public pool that any startup can claim, and the first RFA's selection announcement was made in July 2026. A future route is to partner with an already-selected lab, company or research team, or pursue a future call if announced. Do not claim that DOE has allocated funds to Miniature.

Official:
- https://www.energy.gov/undersecretaryforscience/articles/us-department-energy-announces-more-800-million-partner
- https://www.energy.gov/articles/secretary-energy-chris-wright-announces-first-genesis-mission-projects-selected-accelerate

## 7. Nominal compute equivalents at $1.99 per MI300X GPU-hour

For comparison only, calculate:

MI300X-equivalent GPU-hours = USD credit amount / $1.99

This is a **dollar-value proxy**, not a performance equivalence, a promised instance, or confirmation that the credit can be spent on MI300X. Azure, AWS and EuroHPC may use different GPU hardware, billing units, service restrictions, CPU/storage/network charges and regional prices. Actual prices and eligible services must be verified before spending.

| Programme / amount | Nominal MI300X-equivalent hours |
|---|---:|
| AMD Developer Cloud $100 | ~50 GPU-hours |
| AMD AI Start-Up $10,000 | ~5,025 GPU-hours |
| AWS Activate Founders $1,000 | ~503 GPU-hours |
| AWS Activate Founders max $5,000 | ~2,513 GPU-hours |
| AWS Portfolio $200,000 | ~100,503 GPU-hours |
| Microsoft initial $200 | ~101 GPU-hours |
| Microsoft $5,000 milestone | ~2,513 GPU-hours |
| Microsoft $25,000 milestone | ~12,563 GPU-hours |
| Microsoft $50,000 milestone | ~25,126 GPU-hours |
| Microsoft $150,000 standard milestone ceiling | ~75,377 GPU-hours |
| Microsoft $200,000 illustrative investor-network ceiling | ~100,503 GPU-hours |
| EuroHPC Playground industrial example 5,000 GPU-hours | 5,000 actual GPU-hours; $9,950 at the proxy rate |
| EuroHPC Large Scale >50,000 GPU-hours | >50,000 actual GPU-hours; >$99,500 at the proxy rate |

Do not sum all these rows into one guaranteed pool. The programmes are not necessarily simultaneously eligible, credits are service-bound and may be non-transferable, and some tiers require an incorporated company, investor referral, paid account, VAT registration or sustained usage.

A proposed USD $7 million free-access compute target for 2027 would correspond to about **3.52 million MI300X-equivalent GPU-hours** at $1.99/hour. If the ambition is EUR 7 million, convert using a dated EUR/USD rate before publishing. Measure actual provisioned and consumed capacity, not list-price notional credits, expired offers or investments into data-centre construction.

## 8. Two-week acquisition sequence

### Days 1–2
- Apply for AMD AI Developer Program / the $100 Developer Cloud credit.
- Prepare the $10,000 AMD AI Start-Up case only if the company or open-source eligibility path is real.
- Contact AMD AI Start-Up programme and request a precise written eligibility answer for Miniature's 11-workload portfolio and active ROCm evidence.
- Contact the Latvian AI Factory/antenna to establish whether a registered Latvian entity with VAT is required for Playground/Industrial Innovation; check the separate research route.
- Start Microsoft for Startups only if willing to create an Azure account and keep all usage/billing safeguards in place.

### Days 2–5
- Apply to Microsoft for Startups for the initial $200 if the account and verification requirements fit.
- If a registered company exists, complete business verification for the $5,000 milestone.
- Build the AWS Activate profile, create/verify a Paid Tier AWS account, publish the working website and submit the self-funded Founders application.
- Prepare an AMD Instinct Evaluation Program application with actual ROCm workload, device preference and evaluation plan.

### Days 5–10
- Track AWS's 5–10 business-day response estimate.
- Track Microsoft's typical three-business-day decision and any separate GPU quota support process.
- Submit EuroHPC Playground only after confirming the correct applicant category.
- Draft a large-scale EuroHPC research proposal only if the scientific/technical work plan and collaborators justify >50,000 GPU-hours.

### Days 10–14
- Follow up with AMD Instinct Evaluation (team response within two weeks).
- Confirm actual provider SKU, GPU count, region, availability, credit expiry and data retention before activating any instance.
- Begin only a small, reproducible benchmark after owner approval.
- Keep provider balances and actual GPU-hours separate in the ledger.

This timetable is an application plan, not a promise that credits or GPUs will arrive within fourteen days.

## 9. Preserve founder control and avoid selling the company too early

The financing goal should be to delay any sale of the parent company until the product has measurable value, paying users or strategically valuable compute/partnership agreements. Remaining private is a valid choice; there is no obligation to sell simply because a grant or pilot ends.

Use this order:

1. **Non-dilutive resources first:** free tiers, compute credits, EuroHPC allocations, research grants, sponsored pilot compute and revenue from early customers.
2. **Commercial contracts second:** paid product pilots, cloud referrals, co-marketing, marketplace fees and limited revenue share tied to a clearly defined product or customer channel.
3. **Strategic equity only after proof:** raise a minority round after usage, retention, verified task-completion metrics, gross margins, compute economics and IP ownership are clear.
4. **Company sale or control transaction last:** consider only when the price, obligations, voting structure, IP rights, employee outcomes and long-term mission justify it.

### Do not combine 50% control, 15% voting shares and a 15% pool without defining each

These are different economic and governance concepts:

- **50% of voting control:** could give a partner blocking or co-control rights, depending on board/shareholder arrangements.
- **50% of profits:** a contract-level profit/revenue share is not the same as owning 50% of the company. Define gross vs net, attributable revenues, cost deductions, term, cap and audit rights.
- **15% of ordinary equity:** an economic shareholding; it may or may not provide 15% of votes.
- **15% of a voting class:** special share rights can give different voting power from economic ownership. Do not assume 15% shares means 15% control.
- **15% employee/advisor option pool:** this is usually an equity reserve for hiring and incentives, which dilutes existing owners on a fully diluted basis. It is not a separate investor package and should not be double-promised.

A safer OpenAI proposal starts with **no parent-company equity offered**:
- API credits and a time-limited compute pilot;
- technical support and co-development;
- a ChatGPT App and sponsored-agent pilot;
- agreed rights to use jointly produced benchmarks and selected open-source components;
- a defined commercial revenue share only for jointly sourced/co-developed transactions or a separately governed joint venture.

If OpenAI or another partner later wants strategic equity, negotiate a minority investment with an independently reviewed valuation, cap table, board rights, information rights, reserved matters, IP licence boundaries, transfer restrictions, exit rights and funding commitments. Avoid granting parent-company control or blanket rights to all project IP, user data or future products in exchange for an uncertain compute promise.

If a 50/50 economic split is useful, keep it in a **specific co-owned product/JV or clearly attributable revenue stream**, not automatically in the parent company. Any 15% share pool should have one defined purpose and explicit treatment in the fully diluted cap table.

Do not promise 15% equity in an outreach email before the legal company and share structure exist. Obtain Latvian/EU corporate, tax and securities advice before issuing shares, options or voting rights. I am not a financial advisor.

## 10. OpenAI collaboration should be product partnership first, not an assumed buyout

Request from OpenAI:
- Apps SDK/MCP partnership guidance;
- a capped research API credit grant and possibly higher API rate limits for a 30-day evaluation;
- Codex developer workflow collaboration, strictly within each user's plan entitlement;
- a ChatGPT Ads / Sponsored Business Agent pilot;
- technical office hours and a named developer/partnership contact;
- permission to publish independently reproducible, non-confidential benchmark results.

Propose a measured pilot around cost per independently verified task, accepted coding changes, safety outcomes, context efficiency and retention. Keep OpenAI models, user-paid entitlements, API grants, AMD GPU credits and EuroHPC time in separate ledgers.

No public OpenAI source guarantees a grant amount for Miniature. Any proposed token envelope, including 300M tokens, requires a model mix, token categories, rate limits, dollar budget and written approval. Do not claim OpenAI will fund, acquire or control Miniature.

## 11. Immediate next engineering task

Before sending AMD or Microsoft applications, prepare a one-page ROCm / 11-workload evidence matrix with one row per workload:
- supported model and revision;
- serving adapter/runtime;
- ROCm/PyTorch/vLLM/AITER version;
- target GPU and VRAM requirement;
- implemented/prototyped/planned status;
- tests and reproducible benchmark receipt;
- user-facing value and requested GPU-hours.

Audit the current main README and benchmark contract first. The README documents one active MI300X serving lane and the benchmark contract lists workload classes; neither alone proves 11 independent inference types. Only upgrade a row to IMPLEMENTED or VERIFIED with code and evidence.

## 12. Sources checked 2026-12-09

- AMD AI Start-Up Program: https://www.amd.com/en/developer/programs/ai-start-up-program.html
- AMD Developer Cloud: https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html
- AMD Instinct Evaluation Program: https://www.amd.com/en/products/accelerators/instinct/eval-request.html
- Microsoft for Startups overview: https://learn.microsoft.com/en-us/startups/microsoft-for-startups/overview
- Microsoft milestones: https://learn.microsoft.com/en-us/startups/standard-benefits/unlock-more-benefits
- Microsoft startup GPU benefits: https://learn.microsoft.com/en-us/startups/investor-network-benefits/technical-benefits/technical-benefits-overview
- AWS Activate: https://aws.amazon.com/startups/credits/
- EuroHPC Playground: https://www.eurohpc-ju.europa.eu/ai-factories/ai-factories-access-modes/playground-access-ai-factories_en
- EuroHPC Fast Lane: https://www.eurohpc-ju.europa.eu/fast-lane-access-ai-factories_en
- EuroHPC Large Scale: https://www.eurohpc-ju.europa.eu/ai-factories/ai-factories-access-modes/large-scale-access-ai-factories_en
- EuroHPC AI Gigafactories: https://www.eurohpc-ju.europa.eu/eurohpc-joint-undertaking-launches-ai-gigafactories-call-2026-07-30_en
- DOE INCITE: https://doeleadershipcomputing.org/call-for-proposals/
- NSF/DOE NAIRR at Argonne: https://www.alcf.anl.gov/nairr-program
- DOE Genesis Mission: https://www.energy.gov/undersecretaryforscience/articles/us-department-energy-announces-more-800-million-partner
