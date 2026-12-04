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
