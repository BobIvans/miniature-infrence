"""Compile source-coverage-aware gaps from user intents to implementation evidence.

This deterministic projection does not import history, query GitHub, validate
signatures, persist receipts, create TaskSpecs, or dispatch workers. Callers
must authenticate source, repository, test and evaluator references before
passing evidence marked VERIFIED.
"""
from __future__ import annotations

import re
from collections import defaultdict
from collections.abc import Mapping, Sequence
from typing import Any

_GIT_SHA = re.compile(r"^(?:[0-9a-f]{40}|[0-9a-f]{64})$")
_CONTENT_SHA = re.compile(r"^[0-9a-f]{64}$")
_REPOSITORY = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")

_VERIFIED = "IMPLEMENTED_VERIFIED"
_NON_USER = "NON_USER_AUTHORED"


def _nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _nonnegative_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and value >= 0


def _source_scope_is_complete(scope: Mapping[str, Any] | None) -> bool:
    """Require explicit import counts plus zero omissions/errors; absence is UNKNOWN."""
    if not scope or str(scope.get("coverage_status", "UNKNOWN")).upper() != "COMPLETE":
        return False
    expected = scope.get("expected_records")
    imported = scope.get("imported_records")
    if not _nonnegative_int(expected) or not _nonnegative_int(imported):
        return False
    return imported == expected and not scope.get("omissions") and not scope.get("errors")


def _source_identity_is_valid(intent: Mapping[str, Any]) -> bool:
    source_hash = intent.get("source_sha256")
    return (
        _nonempty(intent.get("source_id"))
        and _nonempty(intent.get("message_id"))
        and _nonempty(intent.get("source_locator"))
        and isinstance(source_hash, str)
        and bool(_CONTENT_SHA.fullmatch(source_hash))
    )


def _target_revisions(intent: Mapping[str, Any]) -> list[tuple[str, str]] | None:
    raw = intent.get("target_repository_revisions")
    if not isinstance(raw, (list, tuple)) or not raw:
        return None
    revisions: list[tuple[str, str]] = []
    for item in raw:
        if not isinstance(item, Mapping):
            return None
        repository = item.get("repository")
        commit_sha = item.get("commit_sha")
        if (
            not isinstance(repository, str)
            or not _REPOSITORY.fullmatch(repository)
            or not isinstance(commit_sha, str)
            or not _GIT_SHA.fullmatch(commit_sha)
        ):
            return None
        key = (repository, commit_sha)
        if key in revisions:
            return None
        revisions.append(key)
    return revisions


def _implementation_scope_is_complete(
    scope: Mapping[str, Any] | None,
    *,
    repository: str,
    commit_sha: str,
) -> bool:
    """Require an exact, complete repository index at the requested commit."""
    if not scope:
        return False
    if str(scope.get("coverage_status", "UNKNOWN")).upper() != "COMPLETE":
        return False
    if scope.get("repository") != repository:
        return False
    if scope.get("commit_sha") != commit_sha or scope.get("indexed_commit_sha") != commit_sha:
        return False
    if not _nonempty(scope.get("scope_id")) or not _nonempty(scope.get("index_generation")):
        return False
    expected_files, indexed_files = scope.get("expected_files"), scope.get("indexed_files")
    expected_symbols, indexed_symbols = scope.get("expected_symbols"), scope.get("indexed_symbols")
    if not all(_nonnegative_int(value) for value in (
        expected_files, indexed_files, expected_symbols, indexed_symbols
    )):
        return False
    return (
        expected_files == indexed_files
        and expected_symbols == indexed_symbols
        and not scope.get("omissions")
        and not scope.get("errors")
    )


def _valid_code_proof(item: Mapping[str, Any], *, runtime_required: bool) -> bool:
    """Check evidence shape only; adapters must authenticate each referenced receipt."""
    commit_sha = item.get("commit_sha")
    path = item.get("path")
    return all((
        str(item.get("kind", "")).upper() == "CODE",
        str(item.get("verification_status", "")).upper() == "VERIFIED",
        _nonempty(item.get("verification_receipt_id")),
        _nonempty(item.get("verifier_id")),
        isinstance(item.get("repository"), str)
        and bool(_REPOSITORY.fullmatch(item["repository"])),
        isinstance(commit_sha, str) and bool(_GIT_SHA.fullmatch(commit_sha)),
        _nonempty(path)
        and not path.startswith("/")
        and ".." not in path.split("/"),
        _nonempty(item.get("symbol")),
        _nonempty(item.get("test_receipt_id")),
        _nonempty(item.get("evaluation_receipt_id")),
        (not runtime_required or _nonempty(item.get("runtime_receipt_id"))),
    ))


def reconcile_intent_coverage(
    user_intents: Sequence[Mapping[str, Any]],
    source_scopes: Sequence[Mapping[str, Any]],
    implementation_scopes: Sequence[Mapping[str, Any]],
    implementation_evidence: Sequence[Mapping[str, Any]],
) -> list[dict[str, Any]]:
    """Map preserved user intents to implementation evidence and full scan coverage.

    Intent fields: intent_id, author_type, source_id, message_id,
    source_locator, source_sha256 and target_repository_revisions. The latter is
    an explicit list of repository + exact commit SHA pairs that must be fully
    indexed before absence can be called NOT_FOUND_IN_SCANNED_SCOPE.

    Source scopes require explicit COMPLETE status, expected/imported counts
    and empty omissions/errors. Implementation scopes independently require
    COMPLETE status, exact requested and indexed commit SHA, matching file and
    symbol counts, a generation ID and empty omissions/errors.

    CODE evidence can be structurally classified IMPLEMENTED_VERIFIED only
    when exact repository/commit/path/symbol, test, evaluation and trusted
    verifier references are present. This function validates the shape of
    these fields; the caller must authenticate receipts against canonical
    Git, CI, runtime and evaluation stores first.

    Original source occurrences are never merged or deleted. Assistant or
    external suggestions are not upgraded into user-originated requirements.
    Results are prioritisation candidates only: dispatch_authorized is always
    false and TaskSpec admission remains a separate control-plane operation.
    """
    source_by_id: dict[str, Mapping[str, Any]] = {}
    for scope in source_scopes:
        source_id = scope.get("source_id")
        if not _nonempty(source_id):
            raise ValueError("every source scope requires source_id")
        if source_id in source_by_id:
            raise ValueError(f"duplicate source scope: {source_id}")
        source_by_id[source_id] = scope

    repo_scopes: dict[tuple[str, str], Mapping[str, Any]] = {}
    for scope in implementation_scopes:
        repository, commit_sha = scope.get("repository"), scope.get("commit_sha")
        if (
            not isinstance(repository, str)
            or not _REPOSITORY.fullmatch(repository)
            or not isinstance(commit_sha, str)
            or not _GIT_SHA.fullmatch(commit_sha)
        ):
            raise ValueError("every implementation scope requires repository and exact commit_sha")
        key = (repository, commit_sha)
        if key in repo_scopes:
            raise ValueError(f"duplicate implementation scope: {repository}@{commit_sha}")
        repo_scopes[key] = scope

    evidence_by_intent: dict[str, list[Mapping[str, Any]]] = defaultdict(list)
    for evidence in implementation_evidence:
        intent_id = evidence.get("intent_id")
        if not _nonempty(intent_id):
            raise ValueError("every implementation evidence record requires intent_id")
        evidence_by_intent[intent_id].append(evidence)

    seen: set[str] = set()
    results: list[dict[str, Any]] = []
    for intent in user_intents:
        intent_id = intent.get("intent_id")
        if not _nonempty(intent_id):
            raise ValueError("every intent requires intent_id")
        if intent_id in seen:
            raise ValueError(f"duplicate intent_id: {intent_id}")
        seen.add(intent_id)

        author_type = str(intent.get("author_type", "UNKNOWN")).upper()
        base = {
            "intent_id": intent_id,
            "source_id": intent.get("source_id"),
            "message_id": intent.get("message_id"),
            "source_locator": intent.get("source_locator"),
            "source_sha256": intent.get("source_sha256"),
            "canonical_idea_id": intent.get("canonical_idea_id"),
            "author_type": author_type,
            "dispatch_authorized": False,
        }
        if author_type != "USER":
            results.append({
                **base,
                "status": _NON_USER,
                "next_action": "NONE",
                "candidate_for_priority_queue": False,
                "source_scope_complete": False,
                "implementation_scopes_complete": False,
                "implementation_scope_refs": [],
                "evidence_refs": [],
                "evidence_record_count": 0,
                "reason_codes": ["ASSISTANT_OR_EXTERNAL_PROPOSAL_IS_NOT_A_USER_REQUIREMENT"],
            })
            continue

        source_valid = _source_identity_is_valid(intent)
        source_complete = _source_scope_is_complete(source_by_id.get(intent.get("source_id")))
        targets = _target_revisions(intent)
        implementation_scope_refs: list[str] = []
        implementation_scopes_complete = bool(targets)
        if targets:
            for repository, commit_sha in targets:
                scope = repo_scopes.get((repository, commit_sha))
                if not _implementation_scope_is_complete(
                    scope, repository=repository, commit_sha=commit_sha
                ):
                    implementation_scopes_complete = False
                elif scope:
                    implementation_scope_refs.append(str(scope["scope_id"]))

        evidence = evidence_by_intent.get(intent_id, [])
        verified = [
            item for item in evidence
            if _valid_code_proof(item, runtime_required=bool(intent.get("runtime_required", False)))
        ]
        if verified:
            status, next_action = _VERIFIED, "NONE"
            reasons = ["EXACT_CODE_TEST_EVALUATION_AND_TRUSTED_VERIFIER_REFERENCES_PRESENT"]
            selected = verified
        elif any(str(item.get("kind", "")).upper() == "BLOCKER" for item in evidence):
            status, next_action = "BLOCKED", "RESOLVE_RECORDED_BLOCKER"
            reasons = ["EXPLICIT_BLOCKER_EVIDENCE_PRESENT"]
            selected = evidence
        elif any(str(item.get("kind", "")).upper() == "CODE" for item in evidence):
            status, next_action = "PARTIAL", "VERIFY_OR_COMPLETE_IMPLEMENTATION"
            reasons = ["CODE_REFERENCE_LACKS_COMPLETE_INDEPENDENT_VERIFICATION"]
            selected = evidence
        elif any(str(item.get("kind", "")).upper() == "DOC" for item in evidence):
            status, next_action = "DOC_ONLY", "IMPLEMENT_OR_REUSE_DOCUMENTED_CAPABILITY"
            reasons = ["DOCUMENTATION_IS_NOT_IMPLEMENTATION_EVIDENCE"]
            selected = evidence
        elif any(str(item.get("kind", "")).upper() == "TASK" for item in evidence):
            status, next_action = "PLANNED", "ADMIT_OR_REPLAN_EXISTING_TASK"
            reasons = ["TASK_OR_PR_EXISTS_WITHOUT_IMPLEMENTATION_PROOF"]
            selected = evidence
        elif not source_valid or not source_complete or not targets or not implementation_scopes_complete:
            status, next_action = "UNKNOWN_COVERAGE", "COMPLETE_OR_REPAIR_SOURCE_AND_REPOSITORY_COVERAGE"
            reasons = []
            if not source_valid:
                reasons.append("SOURCE_IDENTITY_OR_HASH_INCOMPLETE")
            if not source_complete:
                reasons.append("SOURCE_SCOPE_NOT_PROVEN_COMPLETE")
            if not targets:
                reasons.append("TARGET_REPOSITORY_REVISIONS_NOT_DECLARED")
            elif not implementation_scopes_complete:
                reasons.append("TARGET_REPOSITORY_INDEX_COVERAGE_INCOMPLETE")
            selected = []
        else:
            status, next_action = "NOT_FOUND_IN_SCANNED_SCOPE", "CREATE_IMPLEMENTATION_CANDIDATE"
            reasons = ["SOURCE_AND_ALL_TARGET_REPOSITORY_SCOPES_PROVEN_COMPLETE_WITH_NO_LINKED_IMPLEMENTATION_EVIDENCE"]
            selected = []

        refs: list[str] = []
        for item in selected:
            for field in (
                "verification_receipt_id", "test_receipt_id", "evaluation_receipt_id",
                "runtime_receipt_id", "artifact_id", "task_id", "doc_ref", "blocker_id",
            ):
                value = item.get(field)
                if _nonempty(value) and value not in refs:
                    refs.append(value)

        results.append({
            **base,
            "status": status,
            "next_action": next_action,
            "candidate_for_priority_queue": status not in {_VERIFIED, _NON_USER},
            "source_scope_complete": source_complete,
            "implementation_scopes_complete": implementation_scopes_complete,
            "implementation_scope_refs": implementation_scope_refs,
            "reason_codes": reasons,
            "evidence_refs": refs,
            "evidence_record_count": len(evidence),
        })

    return results
