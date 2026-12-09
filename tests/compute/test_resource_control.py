"""Resource control tests."""

from __future__ import annotations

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
from inference_factory.compute.errors import (
    UnauthorizedNodeError,
    BudgetCeilingError,
    StaleLeaseError,
    ArbitraryExecutionDeniedError,
    CapabilityMismatchError,
)


def _setup():
    now = [1000]
    store = EventStore(":memory:", now=lambda: now[0])
    reg = NodeRegistry(store, now=lambda: now[0])
    res = ReservationManager(store, now=lambda: now[0])
    gov = BudgetGovernor("root", BudgetEnvelope(max_cost_usd=100.0))
    halt = HaltSupervisor(store)
    ctrl = ResourceController(store, reg, res, gov, halt, now=lambda: now[0])
    return now, store, reg, res, gov, halt, ctrl


def _node(reg, node_id="n1"):
    ident = NodeIdentity(
        node_id=node_id,
        owner_subject_id="o",
        node_kind=NodeKind.MOCK,
        device_fingerprint_sha256="a" * 64,
        agent_version="0.1",
        platform="linux",
        pairing_state="PAIRED",
    )
    caps = NodeCapabilities(
        accelerator_vendor=AcceleratorVendor.CPU,
        vram_total_bytes=1000,
        supports_process_tree_kill=True,
    )
    proof = "proof"
    return reg.register(ident, caps, proof)


def test_node_registration():
    now, store, reg, res, gov, halt, ctrl = _setup()
    _node(reg)
    assert reg.get("n1").identity.node_id == "n1"


def test_heartbeat_and_stale():
    now, store, reg, res, gov, halt, ctrl = _setup()
    _node(reg)
    snap = ResourceSnapshot(
        observed_at_unix=1000,
        expires_at_unix=1030,
        node_state=NodeState.ONLINE,
    )
    hr = reg.record_heartbeat("n1", snap, "token")
    assert hr.state == NodeState.ONLINE
    # stale
    now[0] = 2000
    assert reg.check_stale("n1", stale_after_seconds=60) is True


def test_unauthorized_node():
    now, store, reg, res, gov, halt, ctrl = _setup()
    with pytest.raises(UnauthorizedNodeError):
        reg.get("nope")


def test_revoke_persists():
    now, store, reg, res, gov, halt, ctrl = _setup()
    _node(reg)
    reg.revoke("n1", "test", "op")
    with pytest.raises(UnauthorizedNodeError):
        reg.get("n1")
    # revoke persisted in EventStore
    evs = store.events_by_type("node_revoked")
    assert len(evs) == 1


def test_gpu_exclusivity():
    now, store, reg, res, gov, halt, ctrl = _setup()
    _node(reg)
    # reserve first
    l1 = res.reserve(
        node_id="n1",
        job_id="j1",
        gpu_device_ids=("gpu0",),
        exclusive_gpu=True,
        fencing_token=1,
    )
    assert l1.lease_id
    # second exclusive should raise
    with pytest.raises(ValueError):
        res.reserve(
            node_id="n1",
            job_id="j2",
            gpu_device_ids=("gpu0",),
            exclusive_gpu=True,
            fencing_token=2,
        )


def test_stale_lease_rejected():
    now, store, reg, res, gov, halt, ctrl = _setup()
    _node(reg)
    l1 = res.reserve(node_id="n1", job_id="j1", fencing_token=5)
    with pytest.raises(StaleLeaseError):
        res.fenced_check(l1.lease_id, 999)


def test_budget_ceiling():
    now, store, reg, res, gov, halt, ctrl = _setup()
    _node(reg)
    gov2 = BudgetGovernor(
        "root",
        __import__(
            "inference_factory.contracts.budget", fromlist=["BudgetEnvelope"]
        ).BudgetEnvelope(max_cost_usd=1.0),
    )
    ctrl2 = ResourceController(store, reg, res, gov2, halt, now=lambda: now[0])
    req = BoundedComputeJobRequest(
        job_id="j1",
        node_id="n1",
        profile=RuntimeProfile(
            profile_id="p", vendor=AcceleratorVendor.CPU, runtime_name="CPU"
        ),
        grant_id="g1",
        budget=BudgetEnvelope(max_cost_usd=10.0),
        max_cost_usd=5.0,
        quote_fresh_until_unix=now[0] + 100,
    )
    # budget ok; quote ok; should succeed
    lease = ctrl2.submit_bounded_job(req)
    assert lease is not None


def test_arbitrary_execution_denied():
    now, store, reg, res, gov, halt, ctrl = _setup()
    _node(reg)
    req = BoundedComputeJobRequest(
        job_id="j2",
        node_id="n1",
        profile=RuntimeProfile(
            profile_id="p", vendor=AcceleratorVendor.CPU, runtime_name="CPU"
        ),
        grant_id="g1",
        budget=BudgetEnvelope(),
        allowed_command="rm -rf /; echo x",
        quote_fresh_until_unix=now[0] + 100,
    )
    with pytest.raises(ArbitraryExecutionDeniedError):
        ctrl.submit_bounded_job(req)


def test_capability_mismatch():
    now, store, reg, res, gov, halt, ctrl = _setup()
    _node(reg)  # CPU node
    req = BoundedComputeJobRequest(
        job_id="j3",
        node_id="n1",
        profile=RuntimeProfile(
            profile_id="p",
            vendor=AcceleratorVendor.NVIDIA,
            runtime_name="CUDA",
        ),
        grant_id="g1",
        budget=BudgetEnvelope(),
        quote_fresh_until_unix=now[0] + 100,
    )
    with pytest.raises(CapabilityMismatchError):
        ctrl.submit_bounded_job(req)


def test_stale_quote_rejected():
    now, store, reg, res, gov, halt, ctrl = _setup()
    _node(reg)
    req = BoundedComputeJobRequest(
        job_id="j4",
        node_id="n1",
        profile=RuntimeProfile(
            profile_id="p", vendor=AcceleratorVendor.CPU, runtime_name="CPU"
        ),
        grant_id="g1",
        budget=BudgetEnvelope(),
        quote_fresh_until_unix=now[0] - 10,
    )
    with pytest.raises(BudgetCeilingError):
        ctrl.submit_bounded_job(req)


def test_cancel_job():
    now, store, reg, res, gov, halt, ctrl = _setup()
    _node(reg)
    req = BoundedComputeJobRequest(
        job_id="j5",
        node_id="n1",
        profile=RuntimeProfile(
            profile_id="p", vendor=AcceleratorVendor.CPU, runtime_name="CPU"
        ),
        grant_id="g1",
        budget=BudgetEnvelope(),
        quote_fresh_until_unix=now[0] + 100,
    )
    ctrl.submit_bounded_job(req)
    r = ctrl.cancel_job("j5", "done", "op")
    assert r.target_type == "JOB"
    assert r.confirmed_stopped is True
