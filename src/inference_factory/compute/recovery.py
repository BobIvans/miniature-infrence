"""Restart recovery: reconstruct state from EventStore."""

from __future__ import annotations

from typing import Any, Callable

from inference_factory.compute.registry import NodeRegistry


def recover(
    registry: NodeRegistry, store: Any, *, now: Callable[[], int] | None = None
) -> dict[str, Any]:
    # Replay node events.
    nodes = {}
    revoked = set()
    for ev in store.tail(limit=100000):
        if ev.type == "node_registered":
            n = ev.payload.get("node")
            if n:
                nodes[n["identity"]["node_id"]] = n
        elif ev.type == "node_revoked":
            revoked.add(ev.payload.get("node_id"))
    # Apply revoked state
    for nid in revoked:
        registry._revoked.add(nid)
    return {"nodes": list(nodes.keys()), "revoked": list(revoked)}
