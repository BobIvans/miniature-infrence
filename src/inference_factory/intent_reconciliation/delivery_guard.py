"""Prevent assistant reflection from being mistaken for delivered work.

This module is a pure projection. It does not write to Git, the EventStore,
or a task database. A complete-looking receipt counts as delivered only when
its receipt ID is also supplied by a trusted adapter after canonical-store
and provenance validation.
"""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

_REQUIRED_EVIDENCE: dict[str, tuple[str, ...]] = {
    "SAVE": ("artifact_id", "content_sha256", "locator"),
    "SAVE_TO_REPO": ("repository", "commit_sha", "path", "content_sha256"),
    "CREATE_TASK": ("task_id", "repository", "commit_sha", "manifest_path"),
    "IMPLEMENT": (
        "repository", "commit_sha", "path", "test_receipt_id", "evaluation_receipt_id"
    ),
    "CREATE_FUNCTION": (
        "repository", "commit_sha", "symbol", "test_receipt_id", "evaluation_receipt_id"
    ),
    "RESEARCH": ("artifact_id", "content_sha256", "source_refs"),
}
_COMPLETION_WORDS = {"DONE", "COMPLETED", "SAVED", "IMPLEMENTED", "DELIVERED", "PASS"}


def _nonempty(value: Any) -> bool:
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, (list, tuple, set)):
        return bool(value)
    return value is not None


def reconcile_request_delivery(
    requests: Sequence[Mapping[str, Any]],
    delivery_receipts: Sequence[Mapping[str, Any]],
    *,
    verified_receipt_ids: Sequence[str] = (),
) -> list[dict[str, Any]]:
    """Return one evidence-backed delivery state for each explicit request.

    Each request has request_id and requested_action. Receipts bind to the same
    request_id and carry action-specific evidence. verified_receipt_ids must
    come from a trusted adapter that has resolved each receipt in the canonical
    ledger and validated its provenance/integrity. A receipt's own status or
    populated fields cannot self-certify it.

    States: DELIVERED_VERIFIED, ACTION_REQUIRED, UNVERIFIED_DELIVERY,
    BLOCKED, UNSUPPORTED_ACTION.
    """
    request_ids: set[str] = set()
    trusted_ids = {value for value in verified_receipt_ids if _nonempty(value)}
    by_request: dict[str, list[Mapping[str, Any]]] = {}
    for receipt in delivery_receipts:
        request_id = receipt.get("request_id")
        if not isinstance(request_id, str) or not request_id.strip():
            raise ValueError("every delivery receipt requires request_id")
        by_request.setdefault(request_id, []).append(receipt)

    results: list[dict[str, Any]] = []
    for request in requests:
        request_id = request.get("request_id")
        if not isinstance(request_id, str) or not request_id.strip():
            raise ValueError("every request requires request_id")
        if request_id in request_ids:
            raise ValueError(f"duplicate request_id: {request_id}")
        request_ids.add(request_id)

        action = str(request.get("requested_action", "")).strip().upper()
        required = _REQUIRED_EVIDENCE.get(action)
        matching = by_request.get(request_id, [])
        claimed = str(request.get("assistant_claim", "")).strip().upper()

        if required is None:
            results.append({
                "request_id": request_id,
                "requested_action": action or "UNKNOWN",
                "status": "UNSUPPORTED_ACTION",
                "receipt_count": len(matching),
                "missing_evidence": [],
                "reason_codes": ["NO_ACTION_EVIDENCE_CONTRACT"],
                "assistant_completion_claim_verified": False,
            })
            continue

        if not matching:
            results.append({
                "request_id": request_id,
                "requested_action": action,
                "status": "ACTION_REQUIRED",
                "receipt_count": 0,
                "missing_evidence": list(required) + ["receipt_id"],
                "reason_codes": ["NO_DELIVERY_RECEIPT"],
                "assistant_completion_claim_verified": False,
                "assistant_claim_conflict": claimed in _COMPLETION_WORDS,
            })
            continue

        valid_receipt: Mapping[str, Any] | None = None
        blocked: Mapping[str, Any] | None = None
        untrusted_complete: list[Mapping[str, Any]] = []
        missing_union: set[str] = set()
        for receipt in matching:
            state = str(receipt.get("status", "")).strip().upper()
            if state == "BLOCKED" and _nonempty(receipt.get("blocker_reason")):
                blocked = receipt
            missing = [field for field in required if not _nonempty(receipt.get(field))]
            receipt_id = receipt.get("receipt_id")
            if not _nonempty(receipt_id):
                missing.append("receipt_id")
            if not missing:
                if state != "BLOCKED" and receipt_id in trusted_ids:
                    valid_receipt = receipt
                    break
                untrusted_complete.append(receipt)
            else:
                missing_union.update(missing)

        if valid_receipt is not None:
            status = "DELIVERED_VERIFIED"
            missing_evidence: list[str] = []
            reason_codes = ["ACTION_SPECIFIC_RECEIPT_AUTHENTICATED_BY_TRUSTED_ADAPTER"]
        elif blocked is not None:
            status = "BLOCKED"
            missing_evidence = sorted(missing_union)
            reason_codes = ["EXPLICIT_BLOCKER_RECORDED"]
        elif untrusted_complete:
            status = "UNVERIFIED_DELIVERY"
            missing_evidence = sorted(missing_union)
            reason_codes = ["RECEIPT_NOT_VERIFIED_BY_TRUSTED_ADAPTER"]
        else:
            status = "UNVERIFIED_DELIVERY"
            missing_evidence = sorted(missing_union)
            reason_codes = ["DELIVERY_RECEIPT_INCOMPLETE"]

        results.append({
            "request_id": request_id,
            "requested_action": action,
            "status": status,
            "receipt_count": len(matching),
            "receipt_ids": [
                str(item.get("receipt_id", "")) for item in matching if item.get("receipt_id")
            ],
            "missing_evidence": missing_evidence,
            "reason_codes": reason_codes,
            "assistant_completion_claim_verified": status == "DELIVERED_VERIFIED",
            "assistant_claim_conflict": (
                claimed in _COMPLETION_WORDS and status != "DELIVERED_VERIFIED"
            ),
        })
    return results
