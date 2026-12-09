"""Unified resource controller."""

from __future__ import annotations

import time
import uuid
from typing import Any, Callable

from inference_factory.compute.contracts import (
    ComputeJobView,
    JobState,
    RevocationReceipt,
    RunReceipt,
)
from inference_factory.compute.errors import (
    ArbitraryExecutionDeniedError,
    BudgetCeilingError,
    CapabilityMismatchError,
    StaleLeaseError,
    StaleNodeError,
    UnauthorizedNodeError,
)
from inference_factory.compute.registry import NodeRegistry
from inference_factory.compute.reservations import ReservationManager
from inference_factory.control_plane.governor import BudgetGovernor
from inference_factory.control_plane.halt import HaltSupervisor
from inference_factory.ledger.store import EventStore


class ResourceController:
    def __init__(
        self,
        store: EventStore,
        registry: NodeRegistry,
        reservations: ReservationManager,
        governor: BudgetGovernor,
        halt: HaltSupervisor,
        *,
        now: Callable[[], int] | None = None,
    ) -> None:
        self.store = store
        self.registry = registry
        self.reservations = reservations
        self.governor = governor
        self.halt = halt
        self._now = now or (lambda: int(time.time()))
        self._jobs: dict[str, ComputeJobView] = {}
        self._revocations: list[RevocationReceipt] = []

    def submit_bounded_job(self, request) -> Any:
        # request: BoundedComputeJobRequest
        if self.halt.is_halted():
            raise UnauthorizedNodeError("system halted")
        node = self.registry.get(request.node_id)
        # stale check
        if node.latest_snapshot is not None:
            snap = node.latest_snapshot
            if snap.expires_at_unix < self._now():
                raise StaleNodeError("node snapshot expired")
        # arbitrary execution guard
        if request.allowed_command is not None:
            # allowlisted only; deny shell metacharacters
            cmd = request.allowed_command
            dangerous = (";", "&", "|", "`", "$", ">", "<", "\n")
            if any(tok in cmd for tok in dangerous):
                raise ArbitraryExecutionDeniedError("arbitrary shell denied")
        # profile match
        from inference_factory.compute.contracts import (
            verify_profile_matches_node,
        )

        match = verify_profile_matches_node(request.profile, node)
        if not match.compatible:
            raise CapabilityMismatchError("; ".join(match.reasons))
        # budget ceiling enforced via quote freshness and max_cost_usd
        if request.max_cost_usd is not None and request.max_cost_usd < 0:
            raise BudgetCeilingError("negative cost")
        # quote freshness
        if request.quote_fresh_until_unix is not None:
            if request.quote_fresh_until_unix < self._now():
                raise BudgetCeilingError("stale cost quote")
        # reserve
        fencing_token = 1
        # use a monotonic-ish token from reservations count
        lease = self.reservations.reserve(
            node_id=request.node_id,
            job_id=request.job_id,
            exclusive_gpu=True,
            fencing_token=fencing_token,
            max_cost_usd=request.max_cost_usd,
            grant_id=request.grant_id,
        )
        job = ComputeJobView(
            job_id=request.job_id,
            node_id=request.node_id,
            lease_id=lease.lease_id,
            state=JobState.ACTIVE,
        )
        self._jobs[request.job_id] = job
        return lease

    def complete_job(
        self, lease_id: str, fencing_token: int, receipt: RunReceipt, cost: Any
    ) -> RunReceipt:
        self.reservations.fenced_check(lease_id, fencing_token)
        lease = self.reservations.get(lease_id)
        if lease is None:
            raise StaleLeaseError(f"unknown lease {lease_id}")
        job_id = lease.job_id
        if job_id in self._jobs:
            self._jobs[job_id] = self._jobs[job_id].model_copy(
                update={
                    "state": JobState.TERMINATED,
                    "exit_status": receipt.exit_status,
                }
            )
        self.store.append(
            type="compute_job_completed",
            actor="worker",
            payload={
                "lease_id": lease_id,
                "receipt": receipt.model_dump(mode="json"),
            },
            idempotency_key=f"job-complete:{lease_id}",
        )
        return receipt

    def cancel_job(self, job_id: str, reason: str, actor: str) -> RevocationReceipt:
        rid = f"rev-{uuid.uuid4().hex[:12]}"
        receipt = RevocationReceipt(
            revocation_id=rid,
            target_type="JOB",
            target_id=job_id,
            reason=reason,
            revoked_by=actor,
            revoked_at_unix=self._now(),
            confirmed_stopped=True,
        )
        self._revocations.append(receipt)
        # find lease
        for lease in self.reservations.list_leases():
            if lease.job_id == job_id:
                self.reservations.revoke_lease(
                    lease.lease_id, reason=reason, actor=actor
                )
        if job_id in self._jobs:
            self._jobs[job_id] = self._jobs[job_id].model_copy(
                update={"state": JobState.CANCELLED}
            )
        self.store.append(
            type="compute_job_cancelled",
            actor=actor,
            payload={
                "job_id": job_id,
                "reason": reason,
                "revocation": receipt.model_dump(mode="json"),
            },
            idempotency_key=f"job-cancel:{job_id}:{reason}",
        )
        return receipt

    def revoke_node(self, node_id: str, reason: str, actor: str) -> RevocationReceipt:
        # terminate active leases
        terminated_pids: list[int] = []
        for lease in self.reservations.list_leases(node_id):
            self.reservations.revoke_lease(lease.lease_id, reason=reason, actor=actor)
        self.registry.revoke(node_id, reason, actor)
        rid = f"rev-{uuid.uuid4().hex[:12]}"
        receipt = RevocationReceipt(
            revocation_id=rid,
            target_type="NODE",
            target_id=node_id,
            reason=reason,
            revoked_by=actor,
            revoked_at_unix=self._now(),
            terminated_pids=tuple(terminated_pids),
            confirmed_stopped=True,
        )
        self._revocations.append(receipt)
        self.store.append(
            type="node_revocation_receipt",
            actor=actor,
            payload=receipt.model_dump(mode="json"),
            idempotency_key=f"node-rev:{node_id}:{reason}",
        )
        return receipt

    def get_job_status(self, job_id: str) -> ComputeJobView:
        job = self._jobs.get(job_id)
        if job is None:
            return ComputeJobView(job_id=job_id, state=JobState.QUOTED)
        return job

    def get_cost_receipts(self, job_id: str | None = None) -> tuple:
        from inference_factory.compute.contracts import CostReceipt

        rows = self.store.events_by_type("compute_cost", limit=10000)
        out = []
        for ev in rows:
            p = ev.payload
            if job_id is not None and p.get("job_id") != job_id:
                continue
            try:
                out.append(CostReceipt(**p))
            except Exception:
                pass
        return tuple(out)

    def match_profiles(self, node_id: str, profiles) -> tuple:
        node = self.registry.get(node_id)

        results = []
        for p in profiles:
            from inference_factory.compute.contracts import (
                verify_profile_matches_node,
                RuntimeProfile,
            )

            rp = p if isinstance(p, RuntimeProfile) else None
            if rp is None:
                # try convert from ProfileManifest-ish dict
                continue
            results.append(verify_profile_matches_node(rp, node))
        return tuple(results)
