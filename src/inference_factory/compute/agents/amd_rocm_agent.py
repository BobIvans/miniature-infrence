"""Linux AMD ROCm node agent."""

from __future__ import annotations

import time
from typing import Any, Callable

from inference_factory.compute.agents.base import ComputeAgent
from inference_factory.compute.contracts import (
    AcceleratorVendor,
    AmdRocmCapabilities,
    HealthReceipt,
    NodeCapabilities,
    NodeIdentity,
    NodeKind,
    NodeState,
    PairingState,
    ResourceSnapshot,
)


class AmdRocmAgent(ComputeAgent):
    def __init__(
        self,
        *,
        node_id: str,
        owner_subject_id: str,
        device_fingerprint: str,
        agent_version: str = "0.1.0",
        probe: Callable[[], dict[str, Any] | None] | None = None,
        paired: bool = False,
    ) -> None:
        self._node_id = node_id
        self._owner = owner_subject_id
        self._fingerprint = device_fingerprint
        self._agent_version = agent_version
        self._probe = probe
        self._paired = paired
        self._heartbeat_seq = 0
        self._last_info: dict[str, Any] = {}

    def _info(self) -> dict[str, Any]:
        if self._probe is not None:
            raw = self._probe()
        else:
            from inference_factory.compute.agents.amd_smi_probe import (
                probe_amd_smi,
                normalize_amd_info,
            )

            raw = normalize_amd_info(probe_amd_smi())
        self._last_info = raw or {}
        return self._last_info

    def identity(self) -> NodeIdentity:
        return NodeIdentity(
            node_id=self._node_id,
            owner_subject_id=self._owner,
            node_kind=NodeKind.LOCAL_LINUX_AMD,
            device_fingerprint_sha256=self._fingerprint,
            agent_version=self._agent_version,
            platform="linux",
            pairing_state=(
                PairingState.PAIRED if self._paired else PairingState.UNPAIRED
            ),
        )

    def capabilities(self) -> NodeCapabilities:
        info = self._info()
        amd = AmdRocmCapabilities(
            rocm_version=info.get("rocm_version"),
            hip_version=None,
            driver_version=info.get("driver_version"),
            gfx_arch=info.get("gfx_arch"),
            device_uuid=info.get("device_uuid"),
            available=bool(info.get("device_uuid") or info.get("gfx_arch")),
        )
        return NodeCapabilities(
            accelerator_vendor=AcceleratorVendor.AMD,
            accelerator_count=1 if amd.available else 0,
            vram_total_bytes=info.get("vram_total_bytes"),
            supports_process_tree_kill=True,
            amd_rocm=amd,
        )

    def snapshot(self) -> ResourceSnapshot:
        info = self._info()
        unavailable: list[str] = []
        for m in (
            "gpu_util_pct",
            "clock_mhz",
            "power_watts",
            "temp_celsius",
            "vram_used_bytes",
            "vram_total_bytes",
        ):
            if info.get(m) is None:
                unavailable.append(m)
        return ResourceSnapshot(
            observed_at_unix=int(time.time()),
            expires_at_unix=int(time.time()) + 30,
            node_state=NodeState.ONLINE if info else NodeState.DEGRADED,
            vram_total_bytes=info.get("vram_total_bytes"),
            vram_used_bytes=info.get("vram_used_bytes"),
            gpu_util_pct=info.get("gpu_util_pct"),
            clock_mhz=info.get("clock_mhz"),
            power_watts=info.get("power_watts"),
            temp_celsius=info.get("temp_celsius"),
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
            probe_source="AMDSMI",
        )
