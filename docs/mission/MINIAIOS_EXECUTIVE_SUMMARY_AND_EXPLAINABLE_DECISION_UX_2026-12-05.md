# MiniAIOS Research Executive Summary and Explainable Decision UX
**Date:** 2026-12-05  
**Status:** RESEARCH_SUMMARY_COMPLETE; PRODUCT_REQUIREMENT_CAPTURED; RUNTIME_NOT_IMPLEMENTED  
**Canonical PR:** `BobIvans/miniature-infrence#94`

## 1. Executive summary

The completed MiniAIOS deep-research report supports two and only two top-level priorities:

1. **Intent-to-Verified-Capability.** Preserve authorised source evidence, identify what is genuinely new or changed, reconcile it against existing knowledge/functions/tasks, compile an AimSpec and dependency graph, execute only under scoped grants, and return independently verified delivery evidence.
2. **Universal Aim Benchmark and Adaptive Intelligence Lab.** Evaluate tasks, models, retrieval strategies, runtimes and agent topologies against pinned baselines and held-out examples. Measure quality, evidence, cost, latency, retries, rework and accepted goodput. Keep experimental adaptation outside production until it demonstrates repeatable gains.

The report's central design conclusion is that no single memory or agent framework supplies the complete Intent-to-Verifiable-Outcome system. Miniature should reuse proven components and protocols while owning its canonical source provenance, Aim/task/evidence graph, permission model, evaluation contract and delivery receipts.

### Research synthesis

- **Memory:** originals and source occurrences must remain recoverable. Summaries, embeddings and graph projections are derived indexes, not replacements for originals. Novelty detection must distinguish duplicates, extensions, supersession and conflicts.
- **Aim evaluation:** each Aim needs explicit goals, constraints, success criteria, an evaluation rubric and a dependency DAG. Estimated work units must remain distinct from observed and independently verified completed units.
- **Agent collaboration:** shared durable evidence is useful; separate model context windows do not merge into one pooled attention window. Compare one, two and four workers under equivalent total budgets before expanding the swarm.
- **Adaptation:** latent/test-time adaptation is a research track. Benchmark it offline with held-out tasks, versioning and rollback before any production routing or model update.
- **Runtime and observability:** reuse durable workflow/orchestration components where justified. Instrument authorised task, model, tool, memory, permission and resource events; treat anomaly detection as evidence triage, not a basis for unsupported accusations.
- **Capture and privacy:** source capture is user-initiated and permissioned. A URL is a locator, not proof of content access or completeness. Private originals belong in an ACL-protected private store, never in the public repository.
- **Commercial claims:** storage, compute credits, student rewards, model comparisons and partnerships require current, attributable evidence and terms review. Do not promise guaranteed income, unlimited storage, government-funded compute or model superiority.

The report is a completed research synthesis, not proof that these runtime capabilities are deployed. Model names, context limits, current provider terms, prices, eligibility and legal claims must be rechecked against dated primary sources before implementation or marketing.

## 2. New product requirement: transparent explanations without exposing hidden chain-of-thought

The user likes short, protective explanations when a boundary, uncertainty or sensitive risk matters. Miniature should preserve that product quality: explain decisions in a way that feels helpful rather than alarming, and let users request more detail.

**The product must not expose or persist hidden model chain-of-thought, private scratchpads, internal deliberation, hidden safety instructions or confidential system prompts.** A user-facing explanation is a separate, deliberately authored output. A button can reveal more of that safe explanation; it cannot unlock private internal reasoning.

### 2.1 UX behaviour

Default view stays calm and compact. For a meaningful answer or action, offer a clearly labelled **“Why this result?”** or **“Show explanation”** control.

When expanded, show only useful, user-facing fields:

- **What I understood:** a concise statement of the Aim or request being addressed.
- **What influenced the result:** the decisive constraints, evidence and source references.
- **What was done:** a short action/decision summary, not a transcript of private deliberation.
- **Assumptions and uncertainty:** what is known, inferred, missing or not verified.
- **Alternatives:** high-level options considered and why the chosen path fits the stated criteria.
- **Protective note:** when applicable, what user interest or boundary is being protected, what the system can safely do instead, and whether user approval is needed.
- **Next step:** the smallest useful action or approval needed from the user.

The user may choose a more detailed explanation by pressing the control. Do not make users repeatedly dismiss protective notes that are genuinely material. Do not display a warning just to decorate an ordinary answer.

### 2.2 When to show a protective note

Show a short note automatically when a material issue affects the answer or action, including:

- sensitive personal or confidential data may be exposed;
- a permission is missing, too broad, expired or being revoked;
- a proposed action is irreversible, externally visible, costly or changes access;
- evidence is incomplete, a source cannot be opened, or a claim is uncertain;
- a safety, security, privacy, legal or data-loss boundary changes what can be done.

For low-impact cases, make the explanation available on demand. A protective note should be factual and kind, not paternalistic or frightening. It should not repeat the sensitive value it is protecting.

Suggested note structure:

`{note_type, trigger, user_safe_reason, protected_interest, safe_alternative, required_user_action, source_refs, severity, policy_version}`

Example style (illustrative, not a claim about a specific incident):  
“Small privacy note: this link may contain private conversation text. I’ll keep it out of the public repository and save only a source reference here. You can provide an authorised export when you’re ready.”

### 2.3 Explanation and privacy contract

A `RationaleReceipt` may persist:

- task/Aim/decision IDs and timestamp;
- concise user-facing rationale;
- exact source and evidence references the user is allowed to see;
- assumptions, uncertainty and confidence calibration;
- actions taken and their observable outcomes;
- protective-note category and the applicable policy/version;
- explanation visibility and user-selected detail level.

It must not persist hidden chain-of-thought, private scratchpads, secret values, unnecessary raw prompts, credentials, or other tenants' material. Sensitive source bytes remain in the private source store with ACL, retention and grant checks. Public Git receives only sanitised schemas, requirements and non-sensitive provenance.

### 2.4 Safety and disclosure boundaries

The explanation must never reveal:

- hidden chain-of-thought or private model deliberation;
- internal system/developer prompts or confidential policy text;
- API keys, cookies, credentials, private source text or another user's data;
- exploitable detector thresholds, security bypass details or unmitigated attack paths.

It may explain the user-visible reason for a limit, the category of risk, the relevant permission or missing evidence, and a safe next step. Do not present an internal safety classifier score as a definitive judgement about a person.

### 2.5 Low-stress product tone

Use a reassuring, matter-of-fact style. Explain what is protected and what remains possible. Prefer “I’ll keep the private source out of the public repo; an authorised private import can still be used” over accusatory language. Do not guilt users, dramatise ordinary uncertainty or create unnecessary confirmation steps.

## 3. ChatGPT and provider positioning

Miniature may support user-authorised ChatGPT/OpenAI workflows as one provider or interoperability route, alongside other supported providers. Product copy must not imply that Miniature is made, approved, sponsored, endorsed or advertised by OpenAI/ChatGPT unless a real, documented agreement authorises that claim.

Permitted positioning is factual and capability-specific, for example: “Miniature helps organise authorised AI conversations, project context and code work into traceable Aims and verified outcomes.” Mention ChatGPT compatibility only after the relevant official integration is implemented and tested. Keep Miniature provider-neutral; do not make a consumer ChatGPT subscription, private account access or unsupported chat-history extraction a platform dependency. Follow current trademark and platform terms before using names, logos or comparative claims.

## 4. Architecture and ownership mapping

This is an extension of existing mission tasks, not a second explanation, logging or memory subsystem.

| Existing task | Required extension |
|---|---|
| W0-06 | Threat-model explanation rendering, redaction, prompt injection, cross-tenant leakage and sensitive evidence handling. |
| W2-03 | Build an ACL-filtered evidence bundle for explanations; show source coverage and omissions. |
| W2-20 | Observe explanation quality/privacy regressions and operational anomalies from authorised telemetry only. |
| W2-24 | Define provenance-backed `RationaleReceipt`; prohibit hidden chain-of-thought persistence. |
| W2-25 | Evaluate explanation grounding, calibration, completeness, privacy-safe disclosure and user comprehension; do not reward verbosity. |
| W3-13 | Keep ChatGPT/provider interoperability official, permissioned and accurately described. |
| W7-02 | Add the user-facing explanation panel, optional detail control and context-sensitive protective notes. |

Canonical data ownership remains unchanged: one source Library, one consent/grant registry, one Task DAG, one event ledger, one provenance graph and one integration writer.

## 5. Acceptance tests

1. An ordinary low-risk answer does not receive a needless warning.
2. A material privacy/permission/irreversible-action boundary produces a short, kind protective note.
3. The note explains the user-visible reason and a safe alternative without echoing the sensitive value.
4. “Show explanation” reveals structured rationale, sources, assumptions and observed actions only.
5. The control never reveals hidden chain-of-thought, system prompts, secrets, private source bytes or other-tenant data.
6. No hidden chain-of-thought is written to the EventStore, object store, logs, traces, scorecards, exports or public Git.
7. Explanation fields link to the exact Aim, decision, source and artifact IDs and respect the viewer's ACL.
8. Missing or expired evidence is labelled honestly; the UI never implies a URL was opened or a task was verified without a receipt.
9. User-selected detail level is respected without suppressing a legally or materially required warning.
10. Marketing and UI tests reject unsupported OpenAI/ChatGPT endorsement, sponsorship or superiority claims.
11. Tone tests check that explanations are respectful, calm, specific and actionable.
12. Independent review confirms that explanation generation does not change the underlying permission decision or bypass approval gates.

## 6. Research references to revalidate before implementation

The completed research report consulted, among other sources:

- Letta, *Agent Memory*: https://www.letta.com/blog/agent-memory
- Google Research, *Titans + MIRAS: Helping AI have long-term memory*: https://research.google/blog/titans-miras-helping-ai-have-long-term-memory/
- Amazon Science, *Beyond Task Success*: https://www.amazon.science/publications/beyond-task-success-an-eight-metric-tiered-evaluation-protocol-for-llm-agents-over-fragmented-operational-data
- OpenAI Help Center, *Sharing conversations and scheduled tasks in ChatGPT*: https://help.openai.com/en/articles/7925741-sharing-conversations-and-scheduled-tasks-in-chatgpt
- Microsoft, *Microsoft Agent Framework Version 1.0*: https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/

These links are research starting points, not blanket validation of every claim in the report. Record retrieval date and exact product/model version for any dynamic capability, context length, pricing, availability or policy statement.

## 7. Implementation status

- Research Executive Summary: COMPLETE in the Deep Research report.
- This product requirement: RECORDED IN PR #94 as documentation and mission acceptance criteria.
- UI implementation: NOT IMPLEMENTED.
- RationaleReceipt schema/runtime: NOT IMPLEMENTED.
- User-facing explanation and protective-note tests: NOT RUN.
- OpenAI/ChatGPT endorsement or partnership: NOT CLAIMED.
