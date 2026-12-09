"""Resource reservations, GPU exclusivity and lease management."""

from __future__ import annotations

import time
import uuid
from typing import Callable

from inference_factory.compute.contracts import ComputeLease
from inference_factory.compute.errors import StaleLeaseError
from inference_factory.ledger.store import EventStore


class ReservationManager:
    def __init__(
        self, store: EventStore, *, now: Callable[[], int] | None = None
    ) -> None:
        self.store = store
        self._now = now or (lambda: int(time.time()))
        self._leases: dict[str, ComputeLease] = {}
        self._node_leases: dict[str, set[str]] = {}  # node_id -> lease ids
        self._gpu_leases: dict[str, str] = {}  # gpu_device_id -> lease_id

    def reserve(
        self,
        *,
        node_id: str,
        job_id: str,
        gpu_device_ids: tuple[str, ...] = (),
        exclusive_gpu: bool = False,
        fencing_token: int,
        max_cost_usd: float | None = None,
        ttl_seconds: int = 300,
        grant_id: str | None = None,
    ) -> ComputeLease:
        # GPU exclusivity check
        if exclusive_gpu:
            for gid in gpu_device_ids:
                if gid in self._gpu_leases:
                    existing = self._gpu_leases[gid]
                    # allow if same lease
                    if existing != "lease-pending":
                        raise ValueError(f"GPU {gid} already exclusively leased")
        now = self._now()
        lease_id = f"lease-{uuid.uuid4().hex[:12]}"
        lease = ComputeLease(
            lease_id=lease_id,
            node_id=node_id,
            job_id=job_id,
            gpu_device_ids=gpu_device_ids,
            exclusive_gpu=exclusive_gpu,
            grant_id=grant_id,
            fencing_token=fencing_token,
            max_cost_usd=max_cost_usd,
            expires_at_unix=now + ttl_seconds,
        )
        self._leases[lease_id] = lease
        self._node_leases.setdefault(node_id, set()).add(lease_id)
        if exclusive_gpu:
            for gid in gpu_device_ids:
                self._gpu_leases[gid] = lease_id
        self.store.append(
            type="compute_lease_acquired",
            actor="scheduler",
            payload={"lease": lease.model_dump(mode="json")},
            idempotency_key=f"lease-acq:{lease_id}",
        )
        return lease

    def get(self, lease_id: str) -> ComputeLease | None:
        return self._leases.get(lease_id)

    def revoke_lease(
        self,
        lease_id: str,
        *,
        reason: str,
        actor: str,
        terminated_pids: tuple[int, ...] = (),
    ) -> None:
        lease = self._leases.get(lease_id)
        if lease is None:
            return
        now = self._now()
        revoked = lease.model_copy(update={"revoked_at_unix": now})
        self._leases[lease_id] = revoked
        # free gpu
        for gid in lease.gpu_device_ids:
            if self._gpu_leases.get(gid) == lease_id:
                del self._gpu_leases[gid]
        self.store.append(
            type="compute_lease_revoked",
            actor=actor,
            payload={
                "lease_id": lease_id,
                "reason": reason,
                "terminated_pids": list(terminated_pids),
            },
            idempotency_key=f"lease-rev:{lease_id}:{reason}",
        )

    def check_expired(self) -> list[str]:
        now = self._now()
        expired = []
        for lid, lease in list(self._leases.items()):
            if lease.revoked_at_unix is None and lease.expires_at_unix <= now:
                expired.append(lid)
                self.revoke_lease(lid, reason="expired", actor="system")
        return expired

    def fenced_check(self, lease_id: str, fencing_token: int) -> None:
        lease = self._leases.get(lease_id)
        if lease is None:
            raise StaleLeaseError(f"unknown lease {lease_id}")
        if lease.revoked_at_unix is not None:
            raise StaleLeaseError(f"lease revoked {lease_id}")
        if fencing_token != lease.fencing_token:
            raise StaleLeaseError(f"stale fencing token on {lease_id}")
        if lease.expires_at_unix <= self._now():
            raise StaleLeaseError(f"lease expired {lease_id}")

    def list_leases(self, node_id: str | None = None) -> tuple[ComputeLease, ...]:
        out = []
        for lid, lease in self._leases.items():
            if node_id is not None and lease.node_id != node_id:
                continue
            out.append(lease)
        return tuple(out)
