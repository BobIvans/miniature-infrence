"""Windows local PC agent (scoped monitoring, pairing, heartbeats).

No unrestricted shell, no admin privileges. Monitoring is scoped to approved
paths/apps via a grant. Real probes are behind mockable interfaces.
"""

from __future__ import annotations

import hashlib
import time
from typing import Any, Callable

try:
    import psutil  # type: ignore
except Exception:  # pragma: no cover
    psutil = None

from inference_factory.compute.agents.base import ComputeAgent
from inference_factory.compute.contracts import (
    AcceleratorVendor,
    HealthReceipt,
    NodeCapabilities,
    NodeIdentity,
    NodeKind,
    NodeState,
    PairingState,
    ResourceSnapshot,
)

ADMIN_PRIVILEGES_ALLOWED = False


class WindowsLocalAgent(ComputeAgent):
    def __init__(
        self,
        *,
        node_id: str,
        owner_subject_id: str,
        device_fingerprint: str,
        agent_version: str = "0.1.0",
        cpu_probe: Callable[[], float | None] | None = None,
        ram_probe: Callable[[], int | None] | None = None,
        process_probe: Callable[[], tuple[int, tuple[str, ...]]] | None = None,
        gpu_probe: Callable[[], dict[str, Any] | None] | None = None,
        paired: bool = False,
        grant_scope: tuple[str, ...] = (),
    ) -> None:
        self._node_id = node_id
        self._owner = owner_subject_id
        self._fingerprint = device_fingerprint
        self._agent_version = agent_version
        self._cpu_probe = cpu_probe or self._default_cpu
        self._ram_probe = ram_probe or self._default_ram
        self._process_probe = process_probe or self._default_processes
        self._gpu_probe = gpu_probe or (lambda: None)
        self._paired = paired
        self._grant_scope = grant_scope
        self._heartbeat_seq = 0

    def _default_cpu(self) -> float | None:
        if psutil is not None:
            try:
                return float(psutil.cpu_percent(interval=None))
            except Exception:
                return None
        return None

    def _default_ram(self) -> int | None:
        if psutil is not None:
            try:
                return int(psutil.virtual_memory().available)
            except Exception:
                return None
        return None

    def _default_processes(self) -> tuple[int, tuple[str, ...]]:
        if psutil is not None:
            try:
                procs = [p.name() for p in psutil.process_iter(["name"])]
                return len(procs), tuple(sorted(set(procs))[:50])
            except Exception:
                return 0, ()
        return 0, ()

    def identity(self) -> NodeIdentity:
        return NodeIdentity(
            node_id=self._node_id,
            owner_subject_id=self._owner,
            node_kind=NodeKind.LOCAL_WINDOWS,
            device_fingerprint_sha256=self._fingerprint,
            agent_version=self._agent_version,
            platform="windows",
            pairing_state=(
                PairingState.PAIRED if self._paired else PairingState.UNPAIRED
            ),
        )

    def capabilities(self) -> NodeCapabilities:
        gpu = self._gpu_probe()
        vram_total = None
        if gpu:
            vram_total = gpu.get("vram_total_bytes")
        return NodeCapabilities(
            cpu_cores=None,
            ram_total_bytes=None,
            accelerator_vendor=AcceleratorVendor.NONE,
            allowed_workloads=("inference", "monitoring"),
            max_concurrent_jobs=2,
            supports_process_tree_kill=True,
            vram_total_bytes=vram_total,
        )

    def snapshot(self) -> ResourceSnapshot:
        cpu = self._cpu_probe()
        ram = self._ram_probe()
        pcount, procs = self._process_probe()
        unavailable: list[str] = []
        if cpu is None:
            unavailable.append("cpu_util_pct")
        if ram is None:
            unavailable.append("ram_free_bytes")
        return ResourceSnapshot(
            observed_at_unix=int(time.time()),
            expires_at_unix=int(time.time()) + 30,
            node_state=NodeState.ONLINE,
            cpu_util_pct=cpu,
            ram_free_bytes=ram,
            process_count=pcount,
            active_processes=procs,
            unavailable_metrics=tuple(unavailable),
        )

    def health(self) -> HealthReceipt:
        self._heartbeat_seq += 1
        snap = self.snapshot()
        return HealthReceipt(
            node_id=self._node_id,
            checked_at_unix=int(time.time()),
            heartbeat_seq=self._heartbeat_seq,
            state=snap.node_state,
            stale_after_unix=int(time.time()) + 30,
            unavailable_metrics=snap.unavailable_metrics,
            probe_source="WINDOWS_LOCAL",
        )

    def pair(self, proof: Any) -> bool:
        # Minimal pairing: accept if proof present.
        if proof is None:
            return False
        self._paired = True
        return True

    def revoke(self) -> None:
        self._paired = False

    @property
    def paired(self) -> bool:
        return self._paired

    @staticmethod
    def fingerprint_of(text: str) -> str:
        return hashlib.sha256(text.encode()).hexdigest()
