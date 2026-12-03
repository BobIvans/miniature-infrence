# Agent Arena — model-guessing game, coding quality and hourly inference benchmark

**Date:** 2026-12-03  
**Owner:** Miniature Inference  
**Issue:** #28  
**Related PR:** #21  
**Mode:** offline / fixture first / live provider calls disabled by default

## 1. Product idea

Agent Arena is a playful but evidence-driven multi-agent comparison room. A user watches authorized AI agents perform the same coding task, guesses which model family powers each anonymous agent, sees a reveal from the provider-declared model metadata and compares how well each agent actually completed the task.

It combines:
- a grid of named agent work sessions and selected, approved screen windows;
- event timeline showing intake, plan, tool calls, file diffs, tests, retries, cost and acceptance;
- model-blind challenge with score, confidence and later reveal;
- coding-task leaderboard based on actual accepted results;
- hourly GPU inference monitor and rent/stop estimator;
- optional sender-free flashloan replay scenario using Studious fixtures only.

This is not a way to prove a model's identity from writing style. Prompt style, context, quantization, wrappers, system prompts, sampling and tools can make different models look alike. The game records a guess and compares it with declared session metadata. Unknown or unverifiable model identity stays UNKNOWN.

## 2. Game loop

1. User chooses a benchmark pack and authorizes visible agent sessions.
2. Agents A/B/C receive the same frozen task prompt, repo commit, context budget, tool allowlist and time budget.
3. The view hides model name but shows a neutral label, current task state, approved event transcript and redacted diff.
4. User guesses provider/model family and confidence; the application records the guess before reveal.
5. The backend checks the declared local model ID/checkpoint hash or remote provider response metadata. If the provider does not reliably disclose the ID, the reveal is "provider/model unverified" rather than guessed truth.
6. Independent evaluator runs identical tests and security checks; user can view the patch and evidence.
7. Reveal card shows model id, version/date, license route, accelerator/runtime, prompt/template hash, price snapshot and confidence-quality-cost scores.

Scoring suggestions:
- exact declared model ID: 5 points;
- correct model family/provider only: 2 points;
- confidence-weighted score to discourage blind certainty;
- separate engineering score based on accepted patch and tests — never combine this with the fun guessing score.

Do not infer protected personal traits or a human operator's thoughts/attention. The app only analyses approved task/session events.

## 3. Privacy and screen controls

- Capture OFF by default.
- Each window/session needs an explicit CaptureGrant with source/window ID, scope, start/expiry, visible indicator, pause/stop, and retention.
- No silent desktop-wide screen recording, keystroke capture, microphone capture, browser-cookie collection or arbitrary remote monitoring.
- Prefer event stream, terminal outputs, changed files, test receipts and thumbnails. Full-frame recordings are a separately authorized artifact.
- Do not display hidden chain-of-thought; show action/event summaries, tool calls, stdout/stderr after redaction, diffs and verifier results.
- Redact credentials, tokens, private keys, account numbers, PAN/CVV, cookies, personal data and customer secrets before persistence.
- Provide deletion and retention policies; user-selected session recording is not permission to train models on it.
- Reuse the current Visual Agent Control Room (#24) and media capture contracts (#23); do not invent a second screen recorder or session database.

## 4. Coding model candidate stack

First open-weight candidate:
- Qwen3-Coder-Next, Apache-2.0 model card, 80B total parameters / 3B active, designed for coding agents and local development.
- The model card's efficiency and agentic capability descriptions are vendor claims. They are not independent proof of Sonnet-equivalent engineering quality.
- Verify checkpoint provenance, tokenizer, runtime support, actual memory use, quantization, ROCm kernels, vLLM compatibility, KV cache, throughput and quality before adoption.

Other candidates may be added after a licence and hardware screen. Do not treat all "open-weight" licenses as open source or commercial-use permissive. Inspect code, checkpoint weights, tokenizer, datasets, assets, model service and derivative-use terms separately.

Paid reference:
- Claude Sonnet 5.5 official API pricing is $2 per million input tokens and $10 per million output tokens. The model has a 1M context window and max output 128K according to current documentation.
- This is a paid reference, not a free API quota or target that an open model has already matched.
- No official daily entitlement for 10 million free Sonnet-equivalent coding tokens was confirmed in this research.
- 2027 Christmas/holiday promotions are not published as of 2026-12-03. Build a deal monitor for future announcements; do not count seasonal discounts or create auto-purchases.

10M tokens arithmetic at Sonnet 5.5 list price:
- 10M input tokens/day: $20/day, approximately $600 per 30 days.
- 10M output tokens/day: $100/day, approximately $3,000 per 30 days.
- 10M total tokens/day at a 50% input / 50% output split: $60/day, approximately $1,800 per 30 days.
- 10M total tokens/day at 80% input / 20% output: $36/day, approximately $1,080 per 30 days.
Actual bills depend on caching, batch, context, retries, tools, images and model routing. Do not call these free tokens.

## 5. Inference measurement contract

Record for every measurement interval:
- provider and region, instance type, GPU count, exact GPU SKU/VRAM, billable period and price timestamp;
- model ID, version/checkpoint SHA, license, quantization, runtime/container SHA, ROCm/vLLM version, context length, max output;
- prompts/input tokens, cached tokens, prefill tokens, generated output tokens, reasoning if separately exposed, tool tokens and failed/retried tokens;
- request count, concurrency, batch size, queue delay, first-token latency, inter-token latency, p50/p95, uptime and GPU utilisation;
- accepted tasks, tests passed, regressions, security findings, independent evaluator score and human review;
- storage/network/egress/idle time and credit/discount status.

Core metrics:
- output tokens/sec = generated output tokens ÷ decode wall-clock seconds;
- gross output tokens/hour = output tokens ÷ total elapsed seconds × 3600;
- quality-adjusted output tokens/hour = output tokens/hour × accepted-task quality ratio;
- accepted tasks/hour = accepted completed tasks ÷ total run hours;
- cost/accepted task = all billable compute + storage + network + model API + attributable ops cost ÷ accepted tasks;
- useful code throughput = accepted code changes, not raw token volume.

Do not combine prompt input and generated output into a single throughput label. Do not convert a single fast short batch into a 24-hour sustained rate.

## 6. Hourly capacity targets and rent economics

30,000,000 output tokens/hour equals 8,333.33 generated output tokens/second sustained across the whole cluster. This is a cluster-level objective, not a claim that one MI300X will meet it.

A separate 10,000,000 output-token/day target equals 115.74 generated output tokens/second average. Make both targets explicit in the benchmark config.

Example one-GPU rental arithmetic, using DigitalOcean's published MI300X on-demand price of $2.59 per GPU-hour:
- 1 GPU × 1 hour: $2.59.
- 1 GPU × 8 hours/day × 30 days: $621.60 before storage/network/tax.
- 1 GPU × 24 hours/day × 30 days: $1,864.80 before storage/network/tax.
- 3 GPUs × 24 hours/day × 30 days: $5,594.40 before storage/network/tax.
- At an advertised $1.99/GPU-hour offer, a 24/7 month would be $1,432.80, but provider availability, configuration, region, minimum duration and spot/contract terms must be rechecked.

These are billable-hour illustrations, not procurement instructions or a cloud quote. Stop instances explicitly; powered-off-but-not-destroyed resources, disk, object storage, IP, network egress and reserved contracts can continue charging.

AMD currently advertises $100 Developer Cloud credits for eligible AI Developer Program members and separately a $10,000 base-credit opportunity for eligible incorporated AI startups actively developing on ROCm. These are service credits, not cash, not automatically awarded, and not to be double-counted. The existing project campaign budget and owner approval remain controlling.

## 7. Model-quality gate: "Sonnet-level" must be measured

Use a frozen, versioned benchmark suite that represents actual repository tasks:
- understand task and retrieve correct repo context;
- make focused changes in a temporary worktree;
- add/modify tests;
- pass targeted, full and security tests;
- handle tool failures and recover safely;
- produce accurate PR description and citations;
- avoid secrets, unsafe writes and out-of-scope changes.

Evaluation dimensions:
- blind correctness and acceptance;
- test pass/regression;
- task completion without hints;
- tool-call validity and recovery;
- security/prompt-injection handling;
- latency and cost per accepted task;
- reviewer edits needed after model submission.

Report paired task sets, run count, confidence intervals and failures. Do not claim Sonnet equivalence based on a benchmark leaderboard, parameter count or one successful PR. No model is eligible to write to the user's repositories until the existing worktree/lease/evaluator and approval gates authorize it.

## 8. Flashloan Arena integration (paper only)

The game can display agent tasks that:
- retrieve a route candidate from Studious Pancake;
- compare Jupiter / 0x / DEX quote evidence and identify quote loss;
- reconstruct a lender/builder/asset identity;
- calculate amount-specific fees, slippage, gas/tip and profit threshold;
- replay a pinned snapshot and exact-state simulation;
- classify pass/block reason and export evidence.

It may not:
- sign, send, borrow, bridge, trade or create accounts/wallets;
- simulate success with synthetic data if required live evidence is missing;
- call a fixture result a live market result;
- activate live-enabled flags.

Maintain production-ready-default-off, live_enabled=false, sign_enabled=false, send_enabled=false and execution_authority=NONE.

## 9. Agent workers and budget governance

Reuse the Miniature single DAG. Bounded workers:
- Model Scout: candidates, license and model manifest.
- Runtime Engineer: isolated adapter and ROCm/vLLM experiments.
- Benchmark Operator: fixed test corpus and run receipts.
- Visual Session Engineer: UI/recording permission and screen display.
- Cost Analyst: hourly pricing, GPU bill and cost per accepted task.
- Independent Evaluator: blinded comparison, test replay and security score.
- Flashloan Evidence Worker: read-only Studious inputs / offline replay only.
- Funding Agent: program scan and application draft only.

Start with at most three focused implementation workers plus a separate evaluator; one owner per file/issue. Agents may create Draft PRs and evidence; they may not merge, launch paid GPU, create cards, approve a grant, submit an application or conduct a chain transaction.

## 10. Delivery sequence

P0:
1. Complete current Miniature Task 001 and Task 002.
2. Capture exact one-MI300X baseline with model/runtime pins and hard spend ceiling.
3. Build offline task fixtures and hourly cost calculator.

P1:
4. Agent Arena static UI and anonymized model-guessing game.
5. Local Qwen3-Coder-Next candidate qualification and blind evaluation.
6. Link Visual Control Room (#24) and capture grants (#23).
7. Read-only Studious flashloan route/replay board.

P2:
8. Add provider price feed and rental calculator; no provisioning by default.
9. Add grant/opportunity scanner and application draft pipeline using the funding dossier.
10. Add 2027 seasonal pricing/promotions monitor, with user approval before any redemption or spend.

P3:
11. Multi-GPU scaling only after single-GPU cost/quality evidence and explicit budget.
12. Customer-facing public leaderboard only with redacted tasks and opt-in data rights.

## 11. Sources checked 2026-12-03

- Qwen3-Coder-Next model card and Apache-2.0 licence label: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Anthropic Sonnet 5.5 model overview and token prices: https://platform.claude.com/docs/en/models/sonnet-5-5/overview
- DigitalOcean MI300X dedicated inference pricing: https://docs.digitalocean.com/products/inference/details/pricing/
- AMD AI Developer Program: https://developer.amd.com/ai-developer-program/
- AMD Developer Cloud credits: https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html
- AMD AI Startup Program: https://www.amd.com/en/developer/programs/ai-start-up-program.html

No model has been loaded, no GPU rented, no API key created, no screen capture started, no flashloan executed and no code merged by this specification.
