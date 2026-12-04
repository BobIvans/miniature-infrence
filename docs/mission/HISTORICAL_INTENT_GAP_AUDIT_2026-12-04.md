# Historical Intent and Implementation Gap Audit

**Mission:** \`CC-MASTER-2026-12-04\`  
**Task:** W2-10  
**Status:** planned; depends on authorised history coverage

Audit every authorised and successfully imported conversation, file, media transcript, repository, commit, PR, task, function and decision. The purpose is to find what the user asked us to save/build/integrate that is not implemented, correlate ideas with reusable code, identify conflicts and produce a prioritised evidence-backed backlog.

## Source coverage

Every run enumerates exact source archives, import receipts, messages/artifacts included, omissions, attachments, date ranges/cursors, repositories and SHAs, PRs/commit ranges, files/symbols/tests searched, scan errors and retrieval budget. If any expected source scope is unresolved, report PARTIAL/UNKNOWN_SCOPE—not “all chats scanned”.

## Atomic intent records

Each user request becomes a typed IntentRecord with source/message/span IDs, authorship, original language, normalised English title, action class (BUILD/INTEGRATE/AUTOMATE/CAPTURE/RETRIEVE/CONTROL/ROUTE/RESEARCH/BENCHMARK/PROTECT/MONETIZE/DEFER), topic/idea/function/task/decision refs and coverage/confidence.

Assistant proposals, external research and code-derived inferences use separate authorship types. Never present an assistant idea as a user requirement.

## Lineage and non-destructive deduplication

Use exact IDs, hashes, repo+SHA+path+qualified symbol and task/PR IDs first. Semantic similarity only proposes links/aliases. Classify NEW, EXISTING, REVIVAL, EVOLUTION, CONFLICT, SUPERSEDED or UNKNOWN. Never delete original source occurrences, different code function versions, tests, decisions or historical failures.

## Implementation status (strict evidence)

- IMPLEMENTED_VERIFIED — exact code SHA/path/symbol, tests and independent evaluator receipt.
- PARTIAL — some requirements have implementation proof; missing criteria listed.
- DOC_ONLY — only specification/documentation found.
- PLANNED — task/PR/backlog only.
- BLOCKED — explicit dependency/permission/compatibility blocker.
- SUPERSEDED — accepted later decision replaces it.
- NOT_FOUND_IN_SCANNED_SCOPE — complete enumerated scan found no implementation.
- UNKNOWN_COVERAGE — source or repository scan incomplete.

README, docs, PR titles and task manifest are not proof of running code.

## Correlation / Type-2 review

Construct \`Aim → Intent → Topic/Idea → Function/Symbol → Task/PR → Run → Artifact/Test → Evaluation → Decision\`. Detect shared function opportunities, duplicate tasks, missing dependencies, docs-only features, orphan functions, requirements without code, existing code not mapped to user aims and cross-repo ownership conflicts.

Type-2 review is a deliberate second pass on ambiguous/high-impact merges, conflicting requests, architecture/privacy/permission/commercial decisions. It reads linked evidence, alternatives, supporting/contradicting material, reviewer/confidence and concise rationale. Do not store hidden chain-of-thought.

The output includes complete source coverage, requested-but-unimplemented functions/ideas, doc-only features, partial/blocked/unknown items, correlation graph, conflicts, current research with dated sources/licences, priority ranking and next-task proposals. New work still requires TaskSpec admission and user/budget authority.


## Executable coverage compiler addendum (2026-12-04)

A deterministic first-pass helper now complements W2-10:

- src/inference_factory/intent_reconciliation/coverage.py
- reconcile_intent_coverage(user_intents, source_scopes, implementation_evidence)
- tests/intent_reconciliation/test_coverage.py

It preserves each original intent occurrence and correlates it with code, documentation, task and blocker evidence. It distinguishes IMPLEMENTED_VERIFIED, PARTIAL, DOC_ONLY, PLANNED, BLOCKED, NOT_FOUND_IN_SCANNED_SCOPE, UNKNOWN_COVERAGE and NON_USER_AUTHORED.

Crucial negative-evidence rule: the function returns NOT_FOUND_IN_SCANNED_SCOPE only when both sides are complete: (1) the importer supplies explicit COMPLETE source coverage with exact expected/imported counts and zero omissions/errors; and (2) every explicitly targeted repository is indexed at the exact requested commit SHA with matching expected/indexed file and symbol counts, an index generation ID, and zero omissions/errors. Missing repository targets, stale commit indexes, parser gaps or scan errors yield UNKNOWN_COVERAGE. Absence is never evidence that the user did not ask for something.

Code is structurally classified IMPLEMENTED_VERIFIED only when a pinned repository/commit/path/symbol, test receipt, independent evaluation receipt and trusted-verifier reference are all present. The function does not authenticate those external objects itself: W2-10 adapters must resolve and verify them against canonical Git/CI/runtime/evaluation stores before passing the evidence. It does not store raw source text, create tasks, grant permissions or dispatch agents.

The existing reconcile_request_delivery() was tightened in the same change: complete-looking fields alone no longer self-certify a save or implementation. The caller must pass the receipt ID in verified_receipt_ids after trusted canonical-store/provenance validation. Missing or untrusted receipts remain ACTION_REQUIRED / UNVERIFIED_DELIVERY, never verified completion.

The new functions are deterministic projections, not the full W2-10 historical scanner or W2-12 event-driven candidate service. Full import coverage, RepoIntel integration, durable receipt authentication, EventStore persistence and independent source-to-code audits remain implementation work.
