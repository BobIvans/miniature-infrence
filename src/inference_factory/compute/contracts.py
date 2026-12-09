"""Canonical Universal Compute Fabric contracts.

Single canonical ComputeNode representation shared by browser, voice operator,
coding agent, and the resource scheduler. Reuses existing owners (EventStore,
BudgetGovernor, HaltSupervisor, TaskGraph/Lease, ProfileManifest) without
creating duplicate authorities.
"""

from __future__ import annotations

from datetime import datetime
from enum import Enum

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel
from inference_factory.contracts.budget import BudgetEnvelope
from inference_factory.contracts.lease import Lease


class NodeKind(str, Enum):
    LOCAL_WINDOWS = "LOCAL_WINDOWS"
    LOCAL_LINUX_AMD = "LOCAL_LINUX_AMD"
    LOCAL_LINUX_NVIDIA = "LOCAL_LINUX_NVIDIA"
    CLOUD_INSTANCE = "CLOUD_INSTANCE"
    MOCK = "MOCK"


class AcceleratorVendor(str, Enum):
    AMD = "AMD"
    NVIDIA = "NVIDIA"
    CPU = "CPU"
    NONE = "NONE"


class NodeState(str, Enum):
    ONLINE = "ONLINE"
    DEGRADED = "DEGRADED"
    DRAINING = "DRAINING"
    OFFLINE = "OFFLINE"
    QUARANTINED = "QUARANTINED"
    REVOKED = "REVOKED"
    UNKNOWN = "UNKNOWN"


class PairingState(str, Enum):
    UNPAIRED = "UNPAIRED"
    PENDING = "PENDING"
    PAIRED = "PAIRED"
    REVOKED = "REVOKED"


class TrustLevel(str, Enum):
    UNTRUSTED = "UNTRUSTED"
    STANDARD = "STANDARD"
    TRUSTED = "TRUSTED"
    REVOKED = "REVOKED"


class JobState(str, Enum):
    QUOTED = "QUOTED"
    PROVISION_BLOCKED_UNAPPROVED = "PROVISION_BLOCKED_UNAPPROVED"
    PROVISIONING = "PROVISIONING"
    ACTIVE = "ACTIVE"
    EXPIRING = "EXPIRING"
    TERMINATED = "TERMINATED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"


class MetricStatus(str, Enum):
    AVAILABLE = "AVAILABLE"
    UNAVAILABLE = "UNAVAILABLE"


UNAVAILABLE = None


class AmdRocmCapabilities(VersionedModel):
    rocm_version: str | None = None
    hip_version: str | None = None
    driver_version: str | None = None
    gfx_arch: str | None = None
    device_uuid: str | None = None
    available: bool = False


class NvidiaCudaCapabilities(VersionedModel):
    driver_version: str | None = None
    cuda_driver_version: str | None = None
    supported_cuda_max: str | None = None
    compute_capability: str | None = None
    device_uuid: str | None = None
    available: bool = False


class NodeIdentity(VersionedModel):
    node_id: str = Field(min_length=1)
    owner_subject_id: str = Field(min_length=1)
    node_kind: NodeKind
    device_fingerprint_sha256: str = Field(min_length=1)
    agent_version: str = Field(min_length=1)
    platform: str = Field(min_length=1)
    public_key_fingerprint_sha256: str | None = None
    pairing_state: PairingState = PairingState.UNPAIRED
    paired_at_unix: int | None = None


class NodeCapabilities(VersionedModel):
    cpu_cores: int | None = Field(default=None, ge=0)
    cpu_threads: int | None = Field(default=None, ge=0)
    ram_total_bytes: int | None = Field(default=None, ge=0)
    storage_total_bytes: int | None = Field(default=None, ge=0)
    network_bandwidth_mbps: float | None = None
    power_watts_limit: float | None = None
    accelerator_vendor: AcceleratorVendor = AcceleratorVendor.NONE
    accelerator_count: int = Field(default=0, ge=0)
    vram_total_bytes: int | None = Field(default=None, ge=0)
    allowed_workloads: tuple[str, ...] = ()
    max_concurrent_jobs: int = Field(default=1, ge=1)
    supports_process_tree_kill: bool = False
    amd_rocm: AmdRocmCapabilities | None = None
    nvidia_cuda: NvidiaCudaCapabilities | None = None


class ResourceSnapshot(VersionedModel):
    observed_at_unix: int = Field(ge=0)
    expires_at_unix: int = Field(ge=0)
    node_state: NodeState = NodeState.UNKNOWN
    telemetry_receipt_id: str | None = None
    cpu_util_pct: float | None = None
    ram_free_bytes: int | None = None
    vram_total_bytes: int | None = None
    vram_used_bytes: int | None = None
    gpu_util_pct: float | None = None
    clock_mhz: float | None = None
    power_watts: float | None = None
    temp_celsius: float | None = None
    process_count: int | None = None
    active_processes: tuple[str, ...] = ()
    unavailable_metrics: tuple[str, ...] = ()
    metric_status: dict[str, str] = Field(default_factory=dict)

    @model_validator(mode="after")
    def _fill_metric_status(self) -> "ResourceSnapshot":
        fields = (
            "cpu_util_pct",
            "ram_free_bytes",
            "vram_total_bytes",
            "vram_used_bytes",
            "gpu_util_pct",
            "clock_mhz",
            "power_watts",
            "temp_celsius",
            "process_count",
        )
        status = dict(self.metric_status)
        unavailable = list(self.unavailable_metrics)
        for f in fields:
            if f not in status:
                is_unavail = getattr(self, f) is None
                status[f] = "UNAVAILABLE" if is_unavail else "AVAILABLE"
                if is_unavail and f not in unavailable:
                    unavailable.append(f)
        object.__setattr__(self, "metric_status", status)
        object.__setattr__(self, "unavailable_metrics", tuple(unavailable))
        return self


class RuntimeProfile(VersionedModel):
    profile_id: str = Field(min_length=1)
    vendor: AcceleratorVendor
    arch: str | None = None
    min_vram_bytes: int | None = Field(default=None, ge=0)
    runtime_name: str = Field(min_length=1)
    min_runtime_version: str | None = None
    profile_manifest_id: str | None = None


class ComputeNode(VersionedModel):
    identity: NodeIdentity
    capabilities: NodeCapabilities
    latest_snapshot: ResourceSnapshot | None = None
    state: NodeState = NodeState.UNKNOWN
    active_grant_id: str | None = None
    trust_level: TrustLevel = TrustLevel.UNTRUSTED


class ComputeLease(VersionedModel):
    lease_id: str = Field(min_length=1)
    node_id: str = Field(min_length=1)
    job_id: str = Field(min_length=1)
    gpu_device_ids: tuple[str, ...] = ()
    exclusive_gpu: bool = False
    grant_id: str | None = None
    fencing_token: int = Field(ge=1)
    max_cost_usd: float | None = Field(default=None, ge=0)
    expires_at_unix: int = Field(ge=0)
    revoked_at_unix: int | None = None
    task_lease: Lease | None = None


class HealthReceipt(VersionedModel):
    node_id: str = Field(min_length=1)
    checked_at_unix: int = Field(ge=0)
    heartbeat_seq: int = Field(default=0, ge=0)
    state: NodeState
    stale_after_unix: int = Field(ge=0)
    unavailable_metrics: tuple[str, ...] = ()
    probe_source: str = Field(min_length=1)


class RunReceipt(VersionedModel):
    job_id: str = Field(min_length=1)
    lease_id: str = Field(min_length=1)
    fencing_token: int = Field(ge=1)
    node_id: str = Field(min_length=1)
    profile_id: str | None = None
    exit_status: str = Field(min_length=1)
    process_tree_terminated: bool = False
    termination_receipt: str | None = None
    artifact_ids: tuple[str, ...] = ()
    trace_id: str | None = None
    measured: bool = False
    label: str = "SIMULATED"


class CostReceipt(VersionedModel):
    job_id: str = Field(min_length=1)
    node_id: str = Field(min_length=1)
    provider_id: str | None = None
    billing_unit: str = Field(min_length=1)
    unit_price_usd: float = Field(ge=0)
    duration_seconds: float = Field(ge=0)
    estimated_cost_usd: float = Field(ge=0)
    ceiling_usd: float | None = None
    quote_observed_at_unix: int = Field(ge=0)
    quote_fresh_until_unix: int = Field(ge=0)


class RevocationReceipt(VersionedModel):
    revocation_id: str = Field(min_length=1)
    target_type: str = Field(min_length=1)
    target_id: str = Field(min_length=1)
    reason: str = Field(min_length=1)
    revoked_by: str = Field(min_length=1)
    revoked_at_unix: int = Field(ge=0)
    terminated_pids: tuple[int, ...] = ()
    confirmed_stopped: bool = False


class PairingProof(VersionedModel):
    challenge: str = Field(min_length=1)
    signature: str = Field(min_length=1)
    public_key_fingerprint_sha256: str = Field(min_length=1)
    issued_at_unix: int = Field(ge=0)


class ProfileMatchResult(VersionedModel):
    profile_id: str
    node_id: str
    compatible: bool
    reasons: tuple[str, ...] = ()


class ComputeJobView(VersionedModel):
    job_id: str
    node_id: str | None = None
    lease_id: str | None = None
    state: JobState = JobState.QUOTED
    exit_status: str | None = None


class BoundedComputeJobRequest(VersionedModel):
    job_id: str = Field(min_length=1)
    node_id: str = Field(min_length=1)
    profile: RuntimeProfile
    grant_id: str = Field(min_length=1)
    budget: BudgetEnvelope
    allowed_command: str | None = None
    max_cost_usd: float | None = Field(default=None, ge=0)
    quote_observed_at_unix: int | None = None
    quote_fresh_until_unix: int | None = None


def verify_profile_matches_node(
    profile: RuntimeProfile, node: ComputeNode
) -> ProfileMatchResult:
    reasons: list[str] = []
    caps = node.capabilities
    if profile.vendor not in (caps.accelerator_vendor, AcceleratorVendor.CPU):
        reasons.append(
            "vendor mismatch: "
            f"profile={profile.vendor} node={caps.accelerator_vendor}"
        )
    if profile.min_vram_bytes is not None:
        if (
            caps.vram_total_bytes is None
            or caps.vram_total_bytes < profile.min_vram_bytes
        ):
            reasons.append("insufficient VRAM")
    if profile.runtime_name == "ROCm":
        if caps.amd_rocm is None or not caps.amd_rocm.available:
            reasons.append("ROCm unavailable on node")
        if (
            profile.arch
            and caps.amd_rocm
            and caps.amd_rocm.gfx_arch
            and profile.arch != caps.amd_rocm.gfx_arch
        ):
            reasons.append(
                "arch mismatch: "
                f"profile={profile.arch} node={caps.amd_rocm.gfx_arch}"
            )
    if profile.runtime_name == "CUDA":
        if caps.nvidia_cuda is None or not caps.nvidia_cuda.available:
            reasons.append("CUDA unavailable on node")
        if (
            profile.arch
            and caps.nvidia_cuda
            and caps.nvidia_cuda.compute_capability
            and profile.arch != caps.nvidia_cuda.compute_capability
        ):
            reasons.append(
                "compute capability mismatch: "
                f"profile={profile.arch} "
                f"node={caps.nvidia_cuda.compute_capability}"
            )
    return ProfileMatchResult(
        profile_id=profile.profile_id,
        node_id=node.identity.node_id,
        compatible=len(reasons) == 0,
        reasons=tuple(reasons),
    )


def now_unix() -> int:
    return int(datetime.now().timestamp())
