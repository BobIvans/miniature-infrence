"""Deterministic per-node RAM placement planner.

This module plans one host-RAM reservation; it does not mutate the ledger.
The caller must commit the reservation atomically with the task/lease claim.
Physical RAM across unrelated devices is never combined into one pool.
"""
from __future__ import annotations

import hashlib
from collections.abc import Mapping, Sequence
from typing import Any


def plan_ram_reservation(
    nodes: Sequence[Mapping[str, Any]],
    active_reservations: Sequence[Mapping[str, Any]],
    *,
    request_id: str,
    required_bytes: int,
    preferred_bytes: int | None = None,
    workload_class: str = "GENERAL",
    now_unix: int,
    heartbeat_ttl_seconds: int = 60,
    reservation_ttl_seconds: int = 900,
) -> dict[str, Any]:
    """Choose one healthy node satisfying a node-local RAM reservation request."""
    if not isinstance(request_id, str) or not request_id.strip():
        raise ValueError("request_id must be non-empty")
    if required_bytes <= 0:
        raise ValueError("required_bytes must be positive")
    preferred = preferred_bytes if preferred_bytes is not None else required_bytes
    if preferred < required_bytes:
        raise ValueError("preferred_bytes must be >= required_bytes")
    if heartbeat_ttl_seconds < 1 or reservation_ttl_seconds < 1:
        raise ValueError("TTL values must be positive")

    matching = [r for r in active_reservations if r.get("request_id") == request_id]
    if len(matching) > 1:
        raise ValueError("multiple reservations exist for one request_id")
    if matching:
        prior = matching[0]
        same_request = (
            prior.get("required_bytes") == required_bytes
            and prior.get("preferred_bytes", prior.get("ram_bytes")) == preferred
            and prior.get("workload_class", workload_class) == workload_class
        )
        if not same_request:
            raise ValueError("idempotency key reused with a different RAM request")
        if (
            str(prior.get("state", "ACTIVE")).upper() == "ACTIVE"
            and int(prior.get("expires_at_unix", 0)) > now_unix
        ):
            return {
                "status": "ALREADY_RESERVED",
                "request_id": request_id,
                "reservation_id": prior.get("reservation_id"),
                "node_id": prior.get("node_id"),
                "ram_bytes": prior.get("ram_bytes"),
                "expires_at_unix": prior.get("expires_at_unix"),
                "idempotent_replay": True,
                "reason_codes": ["EXISTING_ACTIVE_RESERVATION_REUSED"],
            }

    candidates: list[dict[str, Any]] = []
    rejected: list[dict[str, str]] = []
    for node in nodes:
        node_id = node.get("node_id")
        if not isinstance(node_id, str) or not node_id.strip():
            continue
        state = str(node.get("state", "UNKNOWN")).upper()
        heartbeat = int(node.get("heartbeat_at_unix", 0))
        if state != "ONLINE":
            rejected.append({"node_id": node_id, "reason": "NODE_NOT_ONLINE"})
            continue
        if heartbeat <= 0 or now_unix - heartbeat > heartbeat_ttl_seconds:
            rejected.append({"node_id": node_id, "reason": "STALE_NODE_HEARTBEAT"})
            continue
        allowed = node.get("allowed_workload_classes", [])
        if allowed and workload_class not in allowed:
            rejected.append({"node_id": node_id, "reason": "WORKLOAD_CLASS_NOT_ALLOWED"})
            continue

        total = int(node.get("ram_total_bytes", 0))
        os_free = int(node.get("ram_free_bytes", 0))
        system_reserve = int(node.get("ram_system_reserve_bytes", 0))
        if total <= 0 or os_free < 0 or system_reserve < 0 or system_reserve >= total:
            rejected.append({"node_id": node_id, "reason": "INVALID_RAM_TELEMETRY"})
            continue

        reserved = sum(
            int(item.get("ram_bytes", 0))
            for item in active_reservations
            if item.get("node_id") == node_id
            and str(item.get("state", "ACTIVE")).upper() == "ACTIVE"
            and int(item.get("expires_at_unix", now_unix + 1)) > now_unix
            and item.get("request_id") != request_id
        )
        logical_free = max(0, total - system_reserve - reserved)
        # min() is deliberately conservative: both live OS-free telemetry and
        # logical unreserved capacity must independently satisfy admission.
        available = min(os_free, logical_free)
        if available < required_bytes:
            rejected.append({"node_id": node_id, "reason": "INSUFFICIENT_NODE_LOCAL_RAM"})
            continue
        allocation = min(preferred, available)
        candidates.append({
            "node_id": node_id,
            "available_bytes": available,
            "allocation_bytes": allocation,
            "waste_bytes": available - allocation,
        })

    if not candidates:
        return {
            "status": "BLOCKED_CAPACITY",
            "request_id": request_id,
            "required_bytes": required_bytes,
            "preferred_bytes": preferred,
            "rejected_nodes": rejected,
            "reason_codes": ["NO_SINGLE_NODE_CAN_SATISFY_REQUEST"],
            "cross_node_pooling_used": False,
        }

    # Best-fit placement preserves the largest nodes for larger jobs.
    # Stable node_id tie-breaks make replay deterministic.
    candidates.sort(key=lambda item: (item["waste_bytes"], item["node_id"]))
    chosen = candidates[0]
    reservation_seed = f"{request_id}:{chosen['node_id']}:{chosen['allocation_bytes']}"
    reservation_id = "RAM-" + hashlib.sha256(reservation_seed.encode("utf-8")).hexdigest()[:24]
    return {
        "status": "PLANNED",
        "request_id": request_id,
        "reservation_id": reservation_id,
        "node_id": chosen["node_id"],
        "ram_bytes": chosen["allocation_bytes"],
        "resource_kind": "HOST_RAM",
        "required_bytes": required_bytes,
        "available_before_reservation_bytes": chosen["available_bytes"],
        "expires_at_unix": now_unix + reservation_ttl_seconds,
        "idempotent_replay": False,
        "cross_node_pooling_used": False,
        "reason_codes": ["SINGLE_NODE_FIT", "BEST_FIT_PLACEMENT"],
        "alternative_node_count": len(candidates) - 1,
    }
