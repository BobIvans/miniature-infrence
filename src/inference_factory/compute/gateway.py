"""Bounded Compute Gateway consumed by browser, voice, and coding agents."""

from __future__ import annotations

from typing import Sequence

from inference_factory.compute.contracts import (
    ComputeNode,
    HealthReceipt,
    ProfileMatchResult,
    RuntimeProfile,
)
from inference_factory.compute.registry import NodeRegistry
from inference_factory.compute.controller import ResourceController


class ComputeGateway:
    def __init__(self, registry: NodeRegistry, controller: ResourceController) -> None:
        self.registry = registry
        self.controller = controller

    def list_nodes(self, include_offline: bool = True) -> tuple[ComputeNode, ...]:
        return self.registry.list_nodes(include_offline=include_offline)

    def get_node(self, node_id: str) -> ComputeNode:
        return self.registry.get(node_id)

    def get_node_health(self, node_id: str) -> HealthReceipt:
        node = self.registry.get(node_id)
        snap = node.latest_snapshot
        from inference_factory.compute.contracts import (
            HealthReceipt,
            NodeState,
        )

        if snap is None:
            return HealthReceipt(
                node_id=node_id,
                checked_at_unix=0,
                state=NodeState.UNKNOWN,
                stale_after_unix=0,
                probe_source="GATEWAY",
            )
        return HealthReceipt(
            node_id=node_id,
            checked_at_unix=snap.observed_at_unix,
            state=snap.node_state,
            stale_after_unix=snap.expires_at_unix,
            unavailable_metrics=snap.unavailable_metrics,
            probe_source="GATEWAY",
        )

    def match_profiles(
        self, node_id: str, profiles: Sequence[RuntimeProfile]
    ) -> tuple[ProfileMatchResult, ...]:
        return self.controller.match_profiles(node_id, profiles)

    def get_job_status(self, job_id: str):
        return self.controller.get_job_status(job_id)

    def get_cost_receipts(self, job_id: str | None = None):
        return self.controller.get_cost_receipts(job_id)

    def register_node(self, identity, capabilities, pairing_proof):
        return self.registry.register(identity, capabilities, pairing_proof)

    def record_heartbeat(self, node_id: str, snapshot, auth_token: str):
        return self.registry.record_heartbeat(node_id, snapshot, auth_token)

    def submit_bounded_job(self, request):
        return self.controller.submit_bounded_job(request)

    def complete_job(self, lease_id: str, fencing_token: int, receipt, cost):
        return self.controller.complete_job(lease_id, fencing_token, receipt, cost)

    def cancel_job(self, job_id: str, reason: str, actor: str):
        return self.controller.cancel_job(job_id, reason, actor)

    def revoke_node(self, node_id: str, reason: str, actor: str):
        return self.controller.revoke_node(node_id, reason, actor)
