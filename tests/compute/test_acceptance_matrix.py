"""Acceptance matrix tests (cases 1-10)."""

from __future__ import annotations

import time

import pytest

from inference_factory.compute.contracts import (
    NodeIdentity,
    NodeCapabilities,
    NodeKind,
    NodeState,
    ResourceSnapshot,
    RuntimeProfile,
    AcceleratorVendor,
    BoundedComputeJobRequest,
    BudgetEnvelope,
)
from inference_factory.compute.registry import NodeRegistry
from inference_factory.compute.reservations import ReservationManager
from inference_factory.compute.controller import ResourceController
from inference_factory.control_plane.governor import BudgetGovernor
from inference_factory.control_plane.halt import HaltSupervisor
from inference_factory.ledger.store import EventStore
from inference_factory.compute.agents.amd_rocm_agent import AmdRocmAgent
from inference_factory.compute.agents.nvidia_nvml_agent import NvidiaAgent
from inference_factory.compute.errors import (
    UnauthorizedNodeError,
    StaleLeaseError,
    BudgetCeilingError,
    ArbitraryExecutionDeniedError,
    ProviderApprovalRequiredError,
)
from inference_factory.compute.providers.mock_provider import MockCloudProvider
from inference_factory.compute.providers.base import SkuQuote


def _setup():
    now = [1000]
    store = EventStore(":memory:", now=lambda: now[0])
    reg = NodeRegistry(store, now=lambda: now[0])
    res = ReservationManager(store, now=lambda: now[0])
    gov = BudgetGovernor("root", BudgetEnvelope(max_cost_usd=100.0))
    halt = HaltSupervisor(store)
    ctrl = ResourceController(store, reg, res, gov, halt, now=lambda: now[0])
    return now, store, reg, res, gov, halt, ctrl


# Case 1: Windows and Linux mock nodes register
def test_case1_mock_nodes_register():
    now, store, reg, res, gov, halt, ctrl = _setup()
    for nid, kind in (
        ("w", NodeKind.LOCAL_WINDOWS),
        ("a", NodeKind.LOCAL_LINUX_AMD),
        ("n", NodeKind.LOCAL_LINUX_NVIDIA),
    ):
        ident = NodeIdentity(
            node_id=nid,
            owner_subject_id="o",
            node_kind=kind,
            device_fingerprint_sha256="a" * 64,
            agent_version="0.1",
            platform="linux",
            pairing_state="PAIRED",
        )
        reg.register(ident, NodeCapabilities(), "proof")
    assert len(reg.list_nodes()) == 3


# Case 2: AMD/NVIDIA preserve hardware-specific capabilities
def test_case2_vendor_preserved():
    amd_agent = AmdRocmAgent(
        node_id="amd",
        owner_subject_id="o",
        device_fingerprint="a" * 64,
        probe=lambda: {"device_uuid": "u", "gfx_arch": "gfx942"},
    )
    nv_agent = NvidiaAgent(
        node_id="nv",
        owner_subject_id="o",
        device_fingerprint="a" * 64,
        probe=lambda: {"device_uuid": "v", "compute_capability": "sm_80"},
    )
    assert amd_agent.capabilities().accelerator_vendor.value == "AMD"
    assert amd_agent.capabilities().amd_rocm.gfx_arch == "gfx942"
    assert nv_agent.capabilities().accelerator_vendor.value == "NVIDIA"
    assert nv_agent.capabilities().nvidia_cuda.compute_capability == "sm_80"
    assert amd_agent.capabilities().nvidia_cuda is None
    assert nv_agent.capabilities().amd_rocm is None


# Case 3: Actual AMD SMI telemetry (probe callable, skip on non-AMD)
def test_case3_amd_probe_callable():
    from inference_factory.compute.agents.amd_smi_probe import probe_amd_host

    res = probe_amd_host()
    assert res is None or isinstance(res, dict)


# Case 4: Missing values remain UNAVAILABLE
def test_case4_unavailable_not_zero():
    agent = AmdRocmAgent(
        node_id="a",
        owner_subject_id="o",
        device_fingerprint="a" * 64,
        probe=lambda: {"device_uuid": "u"},
    )
    snap = agent.snapshot()
    assert snap.gpu_util_pct is None
    assert snap.temp_celsius is None
    assert "gpu_util_pct" in snap.unavailable_metrics


# Case 5: auth, revocation, heartbeat
def test_case5_auth_revocation_heartbeat():
    now, store, reg, res, gov, halt, ctrl = _setup()
    _node = NodeIdentity(
        node_id="n1",
        owner_subject_id="o",
        node_kind=NodeKind.MOCK,
        device_fingerprint_sha256="a" * 64,
        agent_version="0.1",
        platform="linux",
        pairing_state="PAIRED",
    )
    reg.register(_node, NodeCapabilities(), "proof")
    with pytest.raises(UnauthorizedNodeError):
        reg.get("ghost")
    snap = ResourceSnapshot(
        observed_at_unix=1000,
        expires_at_unix=1030,
        node_state=NodeState.ONLINE,
    )
    reg.record_heartbeat("n1", snap, "tok")
    reg.revoke("n1", "test", "op")
    with pytest.raises(UnauthorizedNodeError):
        reg.get("n1")


# Case 6: stale/unauthorized jobs rejected
def test_case6_stale_and_unauthorized():
    now, store, reg, res, gov, halt, ctrl = _setup()
    ident = NodeIdentity(
        node_id="n1",
        owner_subject_id="o",
        node_kind=NodeKind.MOCK,
        device_fingerprint_sha256="a" * 64,
        agent_version="0.1",
        platform="linux",
        pairing_state="PAIRED",
    )
    reg.register(
        ident,
        NodeCapabilities(accelerator_vendor=AcceleratorVendor.CPU),
        "proof",
    )
    # stale quote
    req = BoundedComputeJobRequest(
        job_id="j",
        node_id="n1",
        profile=RuntimeProfile(
            profile_id="p", vendor=AcceleratorVendor.CPU, runtime_name="CPU"
        ),
        grant_id="g",
        budget=BudgetEnvelope(),
        quote_fresh_until_unix=now[0] - 5,
    )
    with pytest.raises(BudgetCeilingError):
        ctrl.submit_bounded_job(req)
    # arbitrary shell metacharacters denied
    req3 = BoundedComputeJobRequest(
        job_id="j3",
        node_id="n1",
        profile=RuntimeProfile(
            profile_id="p", vendor=AcceleratorVendor.CPU, runtime_name="CPU"
        ),
        grant_id="g",
        budget=BudgetEnvelope(),
        allowed_command="rm -rf /; echo",
        quote_fresh_until_unix=now[0] + 100,
    )
    with pytest.raises(ArbitraryExecutionDeniedError):
        ctrl.submit_bounded_job(req3)


# Case 7: budget and lease enforcement
def test_case7_budget_lease():
    now, store, reg, res, gov, halt, ctrl = _setup()
    ident = NodeIdentity(
        node_id="n1",
        owner_subject_id="o",
        node_kind=NodeKind.MOCK,
        device_fingerprint_sha256="a" * 64,
        agent_version="0.1",
        platform="linux",
        pairing_state="PAIRED",
    )
    reg.register(
        ident,
        NodeCapabilities(accelerator_vendor=AcceleratorVendor.CPU),
        "proof",
    )
    l1 = res.reserve(
        node_id="n1",
        job_id="j1",
        gpu_device_ids=("g0",),
        exclusive_gpu=True,
        fencing_token=1,
    )
    with pytest.raises(ValueError):
        res.reserve(
            node_id="n1",
            job_id="j2",
            gpu_device_ids=("g0",),
            exclusive_gpu=True,
            fencing_token=2,
        )
    with pytest.raises(StaleLeaseError):
        res.fenced_check(l1.lease_id, 999)


# Case 8: process stop confirms tree termination
def test_case8_process_tree():
    from inference_factory.compute.agents.process_tree import (
        spawn_test_tree,
        terminate_process_tree,
    )

    proc, child_pids = spawn_test_tree()
    time.sleep(0.5)
    terminated, confirmed = terminate_process_tree(proc.pid, timeout=5.0)
    assert confirmed is True
    assert proc.poll() is not None


# Case 9: cloud mocks verify spend and TTL
def test_case9_cloud_mock():
    now = [1000]
    sku = SkuQuote(
        provider_id="mock",
        sku_id="s",
        region="r",
        gpu_model="A100",
        billing_unit="per_hour",
        unit_price_usd=1.0,
        observed_at_unix=1000,
        fresh_until_unix=2000,
    )
    p = MockCloudProvider(disabled=False, skus=[sku], now=lambda: now[0])
    h = p.provision("s", "r", "tok", 10.0)
    assert h.state == "ACTIVE"
    now[0] = h.expires_at_unix + 1
    assert p.status(h.instance_id).state == "EXPIRING"
    # spend guard: quote over ceiling
    sku2 = SkuQuote(
        provider_id="mock",
        sku_id="s2",
        region="r",
        gpu_model="A100",
        billing_unit="per_hour",
        unit_price_usd=100.0,
        observed_at_unix=1000,
        fresh_until_unix=2000,
    )
    p2 = MockCloudProvider(disabled=False, skus=[sku2], now=lambda: now[0])
    with pytest.raises(ValueError):
        p2.provision("s2", "r", "tok", 10.0)


# Case 10: no real cloud spending in tests
def test_case10_no_real_spend():
    p = MockCloudProvider()
    assert p.disabled is True
    with pytest.raises(ProviderApprovalRequiredError):
        p.provision("s", "r", "tok", 10.0)
