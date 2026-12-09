"""Compute contract tests."""

from __future__ import annotations

import json

import pytest
from pydantic import ValidationError

from inference_factory.compute.contracts import (
    AcceleratorVendor,
    AmdRocmCapabilities,
    ComputeNode,
    NodeCapabilities,
    NodeIdentity,
    NodeKind,
    NodeState,
    ResourceSnapshot,
    RevocationReceipt,
    RuntimeProfile,
    PairingProof,
    PairingState,
    verify_profile_matches_node,
)
from inference_factory.contracts.schemas import (
    EXPORTED_SCHEMAS,
    export_schemas,
)


def _identity(node_id="n1"):
    return NodeIdentity(
        node_id=node_id,
        owner_subject_id="owner",
        node_kind=NodeKind.MOCK,
        device_fingerprint_sha256="a" * 64,
        agent_version="0.1.0",
        platform="linux",
    )


def test_resource_snapshot_unavailable_not_zero():
    snap = ResourceSnapshot(observed_at_unix=1, expires_at_unix=2)
    assert snap.cpu_util_pct is None
    assert snap.clock_mhz is None
    assert "cpu_util_pct" in snap.unavailable_metrics
    assert snap.metric_status["cpu_util_pct"] == "UNAVAILABLE"


def test_resource_snapshot_available_metric_status():
    snap = ResourceSnapshot(
        observed_at_unix=1,
        expires_at_unix=2,
        cpu_util_pct=50.0,
    )
    assert snap.metric_status["cpu_util_pct"] == "AVAILABLE"


def test_contract_forbids_unknown_fields():
    with pytest.raises(ValidationError):
        NodeIdentity(
            node_id="n1",
            owner_subject_id="o",
            node_kind=NodeKind.MOCK,
            device_fingerprint_sha256="a" * 64,
            agent_version="0.1",
            platform="linux",
            bogus="x",
        )


def test_compute_node_aggregate():
    node = ComputeNode(identity=_identity(), capabilities=NodeCapabilities())
    assert node.state == NodeState.UNKNOWN
    assert node.identity.pairing_state == PairingState.UNPAIRED


def test_schema_export_includes_compute():
    assert "ComputeNode" in EXPORTED_SCHEMAS
    assert "RevocationReceipt" in EXPORTED_SCHEMAS


def test_schema_export_roundtrip(tmp_path):
    paths = export_schemas(tmp_path)
    assert paths
    path = tmp_path / "schemas" / "ComputeNode.schema.json"
    data = json.loads(path.read_text())
    assert "properties" in data


def test_profile_match_vendor_mismatch():
    node = ComputeNode(
        identity=_identity(),
        capabilities=NodeCapabilities(
            accelerator_vendor=AcceleratorVendor.AMD,
            vram_total_bytes=100,
            amd_rocm=AmdRocmCapabilities(available=True, gfx_arch="gfx942"),
        ),
    )
    profile = RuntimeProfile(
        profile_id="p", vendor=AcceleratorVendor.NVIDIA, runtime_name="CUDA"
    )
    res = verify_profile_matches_node(profile, node)
    assert not res.compatible


def test_amd_nvidia_isolated():
    amd = AmdRocmCapabilities(available=True, gfx_arch="gfx942")
    nv = None
    caps = NodeCapabilities(
        accelerator_vendor=AcceleratorVendor.AMD, amd_rocm=amd, nvidia_cuda=nv
    )
    assert caps.amd_rocm.available is True
    assert caps.nvidia_cuda is None


def test_revocation_receipt_fields():
    r = RevocationReceipt(
        revocation_id="r1",
        target_type="NODE",
        target_id="n1",
        reason="test",
        revoked_by="op",
        revoked_at_unix=1,
        confirmed_stopped=True,
    )
    assert r.confirmed_stopped is True


def test_pairing_proof():
    p = PairingProof(
        challenge="c",
        signature="s",
        public_key_fingerprint_sha256="f" * 64,
        issued_at_unix=1,
    )
    assert p.challenge == "c"
