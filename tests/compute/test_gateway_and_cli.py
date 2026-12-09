"""Gateway and CLI tests."""

from __future__ import annotations

from inference_factory.compute.contracts import (
    NodeIdentity,
    NodeCapabilities,
    NodeKind,
    ResourceSnapshot,
    NodeState,
)
from inference_factory.compute.registry import NodeRegistry
from inference_factory.compute.reservations import ReservationManager
from inference_factory.compute.controller import ResourceController
from inference_factory.control_plane.governor import BudgetGovernor
from inference_factory.control_plane.halt import HaltSupervisor
from inference_factory.compute.gateway import ComputeGateway
from inference_factory.ledger.store import EventStore
from inference_factory.contracts.budget import BudgetEnvelope


def _setup():
    store = EventStore(":memory:")
    reg = NodeRegistry(store)
    res = ReservationManager(store)
    gov = BudgetGovernor("root", BudgetEnvelope())
    halt = HaltSupervisor(store)
    ctrl = ResourceController(store, reg, res, gov, halt)
    gw = ComputeGateway(reg, ctrl)
    return store, reg, gw


def test_gateway_list_nodes():
    store, reg, gw = _setup()
    ident = NodeIdentity(
        node_id="n1",
        owner_subject_id="o",
        node_kind=NodeKind.MOCK,
        device_fingerprint_sha256="a" * 64,
        agent_version="0.1",
        platform="linux",
        pairing_state="PAIRED",
    )
    reg.register(ident, NodeCapabilities(), "proof")
    nodes = gw.list_nodes()
    assert len(nodes) == 1
    assert gw.get_node("n1").identity.node_id == "n1"


def test_gateway_health():
    store, reg, gw = _setup()
    ident = NodeIdentity(
        node_id="n1",
        owner_subject_id="o",
        node_kind=NodeKind.MOCK,
        device_fingerprint_sha256="a" * 64,
        agent_version="0.1",
        platform="linux",
        pairing_state="PAIRED",
    )
    reg.register(ident, NodeCapabilities(), "proof")
    snap = ResourceSnapshot(
        observed_at_unix=1,
        expires_at_unix=9999999999,
        node_state=NodeState.ONLINE,
    )
    reg.record_heartbeat("n1", snap, "tok")
    h = gw.get_node_health("n1")
    assert h.state == NodeState.ONLINE


def test_cli_compute_nodes(tmp_path):
    from inference_factory.cli.main import main

    db = tmp_path / "l.sqlite3"
    # create a node via direct registry to have data
    store = EventStore(str(db))
    reg = NodeRegistry(store)
    ident = NodeIdentity(
        node_id="n1",
        owner_subject_id="o",
        node_kind=NodeKind.MOCK,
        device_fingerprint_sha256="a" * 64,
        agent_version="0.1",
        platform="linux",
        pairing_state="PAIRED",
    )
    reg.register(ident, NodeCapabilities(), "proof")
    store.close()
    rc = main(["compute", "nodes", "--db", str(db)])
    assert rc == 0


def test_cli_compute_schemas(tmp_path):
    from inference_factory.cli.main import main

    out = tmp_path / "schemas"
    out.mkdir()
    rc = main(["compute", "schemas", str(out)])
    assert rc == 0
    assert (out / "schemas" / "ComputeNode.schema.json").exists() or (
        out / "ComputeNode.schema.json"
    ).exists()
