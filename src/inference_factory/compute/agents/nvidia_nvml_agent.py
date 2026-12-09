"""NVIDIA NVML node agent."""

from __future__ import annotations

import time
from typing import Any, Callable

from inference_factory.compute.agents.base import ComputeAgent
from inference_factory.compute.contracts import (
    AcceleratorVendor,
    HealthReceipt,
    NvidiaCudaCapabilities,
    NodeCapabilities,
    NodeIdentity,
    NodeKind,
    NodeState,
    PairingState,
    ResourceSnapshot,
)


class NvidiaAgent(ComputeAgent):
    def __init__(
        self,
        *,
        node_id: str,
        owner_subject_id: str,
        device_fingerprint: str,
        agent_version: str = "0.1.0",
        probe: Callable[[], dict[str, Any] | None] | None = None,
        paired: bool = False,
        cuda_runtime: str | None = None,
    ) -> None:
        self._node_id = node_id
        self._owner = owner_subject_id
        self._fingerprint = device_fingerprint
        self._agent_version = agent_version
        self._probe = probe
        self._paired = paired
        self._cuda_runtime = cuda_runtime
        self._heartbeat_seq = 0
        self._last_info: dict[str, Any] = {}

    def _info(self) -> dict[str, Any]:
        if self._probe is not None:
            raw = self._probe()
        else:
            from inference_factory.compute.agents.nvidia_probe import (
                probe_nvidia,
            )

            raw = probe_nvidia()
        self._last_info = raw or {}
        return self._last_info

    def identity(self) -> NodeIdentity:
        return NodeIdentity(
            node_id=self._node_id,
            owner_subject_id=self._owner,
            node_kind=NodeKind.LOCAL_LINUX_NVIDIA,
            device_fingerprint_sha256=self._fingerprint,
            agent_version=self._agent_version,
            platform="linux",
            pairing_state=(
                PairingState.PAIRED if self._paired else PairingState.UNPAIRED
            ),
        )

    def capabilities(self) -> NodeCapabilities:
        info = self._info()
        nv = NvidiaCudaCapabilities(
            driver_version=info.get("driver_version"),
            cuda_driver_version=info.get("cuda_driver_version"),
            supported_cuda_max=(info.get("supported_cuda_max") or self._cuda_runtime),
            compute_capability=info.get("compute_capability"),
            device_uuid=info.get("device_uuid"),
            available=bool(info.get("device_uuid") or info.get("product_name")),
        )
        return NodeCapabilities(
            accelerator_vendor=AcceleratorVendor.NVIDIA,
            accelerator_count=1 if nv.available else 0,
            vram_total_bytes=info.get("vram_total_bytes"),
            supports_process_tree_kill=True,
            nvidia_cuda=nv,
        )

    def snapshot(self) -> ResourceSnapshot:
        info = self._info()
        unavailable: list[str] = []
        for m in (
            "gpu_util_pct",
            "temp_celsius",
            "power_watts",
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
            temp_celsius=info.get("temp_celsius"),
            power_watts=info.get("power_watts"),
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
            probe_source="NVML",
        )
