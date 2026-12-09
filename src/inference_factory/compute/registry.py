"""Node registry, pairing and heartbeat tracking backed by EventStore."""

from __future__ import annotations

import time
from typing import Callable

from inference_factory.compute.contracts import (
    ComputeNode,
    HealthReceipt,
    NodeIdentity,
    NodeState,
    ResourceSnapshot,
)
from inference_factory.compute.errors import (
    StaleNodeError,
    UnauthorizedNodeError,
)
from inference_factory.ledger.store import EventStore


class NodeRegistry:
    def __init__(
        self, store: EventStore, *, now: Callable[[], int] | None = None
    ) -> None:
        self.store = store
        self._now = now or (lambda: int(time.time()))
        self._nodes: dict[str, ComputeNode] = {}
        self._heartbeats: dict[str, int] = {}
        self._revoked: set[str] = set()

    def register(
        self, identity: NodeIdentity, capabilities, pairing_proof
    ) -> ComputeNode:
        from inference_factory.compute.contracts import (
            ComputeNode,
            NodeCapabilities,
            TrustLevel,
        )

        if pairing_proof is None:
            raise UnauthorizedNodeError("missing pairing proof")
        if identity.pairing_state != "PAIRED" and pairing_proof is not None:
            # accept pairing proof as pairing
            identity = identity.model_copy(
                update={
                    "pairing_state": "PAIRED",
                    "paired_at_unix": self._now(),
                }
            )
        node = ComputeNode(
            identity=identity,
            capabilities=(
                capabilities
                if not isinstance(capabilities, dict)
                else NodeCapabilities(**capabilities)
            ),
            state=NodeState.ONLINE,
            trust_level=TrustLevel.STANDARD,
        )
        self._nodes[identity.node_id] = node
        self.store.append(
            type="node_registered",
            actor=identity.owner_subject_id,
            task_id=None,
            payload={"node": node.model_dump(mode="json")},
            idempotency_key=f"node-reg:{identity.node_id}",
        )
        return node

    def get(self, node_id: str) -> ComputeNode:
        if node_id in self._revoked:
            raise UnauthorizedNodeError(f"node revoked: {node_id}")
        node = self._nodes.get(node_id)
        if node is None:
            raise UnauthorizedNodeError(f"unknown node: {node_id}")
        return node

    def list_nodes(self, include_offline: bool = True) -> tuple[ComputeNode, ...]:
        out = []
        for nid, n in self._nodes.items():
            if nid in self._revoked:
                continue
            if not include_offline and n.state in (
                NodeState.OFFLINE,
                NodeState.REVOKED,
            ):
                continue
            out.append(n)
        return tuple(out)

    def record_heartbeat(
        self, node_id: str, snapshot: ResourceSnapshot, auth_token: str
    ) -> HealthReceipt:
        if node_id in self._revoked:
            raise UnauthorizedNodeError(f"node revoked: {node_id}")
        node = self._nodes.get(node_id)
        if node is None:
            raise UnauthorizedNodeError(f"unknown node: {node_id}")
        if not auth_token:
            raise UnauthorizedNodeError("missing auth token")
        # stale check: snapshot expiry
        now = self._now()
        if snapshot.expires_at_unix < now:
            raise StaleNodeError("snapshot expired")
        node = node.model_copy(
            update={"latest_snapshot": snapshot, "state": snapshot.node_state}
        )
        self._nodes[node_id] = node
        self._heartbeats[node_id] = now
        self.store.append(
            type="node_heartbeat",
            actor=node_id,
            payload={
                "node_id": node_id,
                "snapshot": snapshot.model_dump(mode="json"),
            },
            idempotency_key=f"hb:{node_id}:{snapshot.observed_at_unix}",
        )
        from inference_factory.compute.contracts import HealthReceipt

        return HealthReceipt(
            node_id=node_id,
            checked_at_unix=now,
            heartbeat_seq=len(self._heartbeats),
            state=snapshot.node_state,
            stale_after_unix=now + 30,
            unavailable_metrics=snapshot.unavailable_metrics,
            probe_source="REGISTRY",
        )

    def revoke(self, node_id: str, reason: str, actor: str) -> None:
        self._revoked.add(node_id)
        node = self._nodes.get(node_id)
        if node is not None:
            from inference_factory.compute.contracts import TrustLevel

            node = node.model_copy(
                update={
                    "state": NodeState.REVOKED,
                    "trust_level": TrustLevel.REVOKED,
                }
            )
            self._nodes[node_id] = node
        self.store.append(
            type="node_revoked",
            actor=actor,
            payload={"node_id": node_id, "reason": reason},
            idempotency_key=f"revoke:{node_id}:{reason}",
        )

    def is_revoked(self, node_id: str) -> bool:
        return node_id in self._revoked

    def mark_stale(self, node_id: str) -> None:
        node = self._nodes.get(node_id)
        if node is not None:
            from inference_factory.compute.contracts import NodeState

            self._nodes[node_id] = node.model_copy(update={"state": NodeState.OFFLINE})

    def check_stale(self, node_id: str, stale_after_seconds: int = 60) -> bool:
        last = self._heartbeats.get(node_id)
        if last is None:
            return True
        if self._now() - last > stale_after_seconds:
            self.mark_stale(node_id)
            return True
        return False
