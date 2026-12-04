# Historical Intent, Function and Implementation Gap Audit

**Mission:** \`CC-MASTER-2026-12-04\`  
**Owner:** M1-002 Topic and Idea Registry; M1-003 retrieval; M1-008 independent review  
**Task:** W2-10  
**Status:** planned audit contract; no full-history audit is yet claimed

## 1. Purpose

Run a repeatable, evidence-led audit across every authorised and successfully imported conversation, chat export, file, video transcript, voice transcript, browser capture, repository, commit, PR, task, function and decision.

Answer:
1. What did the user ask to create, implement, research, save, connect, automate, measure or improve?
2. Which ideas were recorded but never implemented?
3. Which functions exist in code, and which are only described in documentation or mission plans?
4. Which ideas are duplicates, aliases, revivals, evolutions, conflicts or superseded requirements?
5. Which functions/ideas are correlated and could share one implementation?
6. Which requests are high priority, newly relevant or newly feasible?
7. What should be implemented next, and what proof will demonstrate completion?

A prior-chat summary or assistant recollection is not a substitute for the original source occurrence and an exact repository scan.

## 2. Required input coverage

Use authorised private source archives and import receipts from W2-02. Use retrieval/indexes from W2-03. Resolve exact repository SHAs and RepoIntel capsules from W2-04. Use artifact/evaluation/decision receipts where available.

For every audit run report sources expected, available, indexed and actually searched; conversations/messages/artifacts considered; repository SHAs, PR numbers, branches and commit ranges inspected; unsupported file types, missing attachments, inaccessible private sources and scan errors; date range and cursor/watermark for each collection; context budget, retrieval strategy, omitted IDs and coverage limitations.

If coverage is partial or unknown, return \`PARTIAL\` or \`UNKNOWN_SCOPE\`. Never claim “all past chats” were reviewed without receipts.

## 3. Convert requests into atomic IntentRecords

Preserve the exact source occurrence in private storage. Create a typed derivative:

\`\`\`json
{
  "schema_version": "intent-record.v1",
  "intent_id": "INT-...",
  "source_id": "SRC-...",
  "message_id": "MSG-...",
  "source_span": {"start": 0, "end": 0},
  "authorship": "USER",
  "original_language": "ru",
  "normalized_title_en": "Visible agent approval and command execution",
  "intent_type": "BUILD",
  "topic_ids": [],
  "idea_ids": [],
  "function_refs": [],
  "task_refs": [],
  "decision_refs": [],
  "evidence_refs": [],
  "novelty": "EVOLUTION",
  "status": "UNKNOWN_COVERAGE",
  "confidence": 0.0
}
\`\`\`

Assistant proposals, external research, provider statements and code-derived inferences use distinct authorship/provenance values. Never label an assistant suggestion as a user requirement.

Extract actionable intent classes such as BUILD, INTEGRATE, AUTOMATE, CAPTURE, RETRIEVE, CONTROL, ROUTE, RESEARCH, BENCHMARK, PROTECT, MONETIZE and DEFER. Keep original language; English titles/tags are derived search fields.

## 4. Non-destructive idea/function correlation

Use deterministic identity first: source/message/attachment IDs and exact hashes; repository + commit + path + qualified symbol + signature; exact TaskSpec/task/PR/decision IDs; explicit aliases and supersession links.

Then use lexical/semantic similarity to propose relationships, not to silently merge records. Classify each concept:
- \`NEW\`: no sufficiently similar earlier idea in the searched source set;
- \`EXISTING\`: equivalent earlier idea found;
- \`REVIVAL\`: user explicitly reactivates an older idea;
- \`EVOLUTION\`: earlier idea gets materially new requirements;
- \`CONFLICT\`: different sources/decisions disagree;
- \`SUPERSEDED\`: an explicit later decision replaces it;
- \`UNKNOWN\`: insufficient source coverage or evidence.

A semantic duplicate links to a canonical concept ID. It never deletes a distinct message occurrence, original wording, code function implementation/version, test, decision or historical failure.

## 5. Implementation evidence states

Every IntentRecord is compared with actual implementation evidence.

| Status | Meaning | Required proof |
|---|---|---|
| \`IMPLEMENTED_VERIFIED\` | Working implementation exists | Exact code SHA/path/symbol, tests and independent evaluator evidence |
| \`PARTIAL\` | Some acceptance criteria exist | Implemented criteria, missing criteria and source refs |
| \`DOC_ONLY\` | Architecture/specification only | Document path/section; no runtime code evidence |
| \`PLANNED\` | Exists only as task/PR/backlog | Task/PR ID and current state |
| \`BLOCKED\` | Known dependency, permission or compatibility blocker | Explicit blocker receipt and owner |
| \`SUPERSEDED\` | Replaced by a later accepted requirement/decision | Superseding decision/source ref |
| \`NOT_FOUND_IN_SCANNED_SCOPE\` | No implementation found in completely enumerated scope | Exact repositories/SHAs/paths searched and coverage receipt |
| \`UNKNOWN_COVERAGE\` | Cannot make a reliable claim | Missing source/repo/attachment/branch evidence |

A README statement, PR title or mission-manifest task is never sufficient proof of \`IMPLEMENTED_VERIFIED\`. A merged code path also needs matching tests and a current source SHA. A local prototype, mock, demo or fake event path must be labelled separately.

## 6. Correlation and Type-2 review

Build the graph:

\`User Aim → IntentRecord → Topic/Idea → Function/Repo Symbol → Task/PR → Run → Artifact/Test → Evaluation → Decision\`

Use graph traversal to find ideas mapped to one shared function/API; functions satisfying several distinct user intents; duplicate tasks and competing owners; missing dependencies; documented functions with no callers/tests; requested features with docs but no executable implementation; code not linked to the original goal; conflicts between historical requests and current policy; and implementation candidates that can be composed into a larger product.

Type-2 review is a deliberate second pass for ambiguous merges, high-impact ideas, privacy/permission decisions, architecture changes and commercial-use proposals. The reviewer receives source refs, alternatives, supporting/contradicting evidence, implementation status and confidence. It produces a concise DecisionReceipt when a real decision is made; it does not store hidden chain-of-thought.

Use cheap deterministic parsing, exact search and FTS for the broad pass. Use semantic models to rank candidates. Reserve stronger experimental/proprietary models for high-value ambiguity and independent adjudication. Keep per-source lineage through every summarisation.

## 7. Priority and "what did we forget?"

Rank gaps using user priority/recency and explicit revival; number and diversity of source occurrences; mission importance and blocker critical path; expected benefit and dependent functions/products; evidence completeness and confidence; implementation effort, risk, cost and reversibility; and duplication with accepted code or another owner's responsibility.

Do not equate frequency with importance. A single explicit, high-consequence requirement can outrank a frequently repeated idea.

The audit output includes a full intent-to-implementation matrix; requested-but-not-implemented functions/ideas; documentation-only designs incorrectly assumed to be runtime; duplicate/correlation map with source-preserving links; conflicts, superseded items and open decisions; newly discovered/current SOTA options with dated citations and licence/compatibility notes; prioritised next-task proposal for owner review; and a gap-audit receipt with coverage, exact SHAs, reviewer and confidence.

The audit proposes work; it does not silently rewrite the user's goals, grant permissions, create spending authority or launch external services. New implementation tasks must pass canonical TaskSpec and budget/permission admission gates.

## 8. Continuous operation

Run the audit after a new archive batch or repository snapshot is imported; after a mission wave or major PR merge; before a strategic architecture change; periodically as a bounded portfolio review; and when the user asks “what did I request that we have not implemented?”

Store an incremental cursor and reprocess only changed source records/repository SHAs. Retain the previous report and compare deltas. A full rebuild must be reproducible from immutable sources and versioned extraction policies.
