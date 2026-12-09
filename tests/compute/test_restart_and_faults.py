"""Restart and fault injection tests."""

from __future__ import annotations

import pytest

from inference_factory.compute.contracts import (
    NodeIdentity,
    NodeCapabilities,
    NodeKind,
)
from inference_factory.compute.registry import NodeRegistry
from inference_factory.ledger.store import EventStore
from inference_factory.compute.errors import UnauthorizedNodeError


def test_revoked_node_survives_reopen():
    # Use file-backed store to simulate restart
    import tempfile
    import os

    d = tempfile.mkdtemp()
    db = os.path.join(d, "l.sqlite3")
    now = [1000]
    store = EventStore(db, now=lambda: now[0])
    reg = NodeRegistry(store, now=lambda: now[0])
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
    reg.revoke("n1", "test", "op")
    store.close()

    # reopen
    store2 = EventStore(db, now=lambda: now[0])
    reg2 = NodeRegistry(store2, now=lambda: now[0])
    # recover revoked set manually via recovery
    from inference_factory.compute.recovery import recover

    recover(reg2, store2)
    with pytest.raises(UnauthorizedNodeError):
        reg2.get("n1")
    store2.close()


def test_stale_fencing_rejected_after_restart():
    import tempfile
    import os

    d = tempfile.mkdtemp()
    db = os.path.join(d, "l.sqlite3")
    now = [1000]
    store = EventStore(db, now=lambda: now[0])
    from inference_factory.compute.reservations import ReservationManager

    res = ReservationManager(store, now=lambda: now[0])
    l1 = res.reserve(node_id="n1", job_id="j1", fencing_token=5)
    store.close()

    store2 = EventStore(db, now=lambda: now[0])
    res2 = ReservationManager(store2, now=lambda: now[0])
    # fenced_check on unknown lease raises
    with pytest.raises(Exception):
        res2.fenced_check(l1.lease_id, 5)
    store2.close()


def test_eventstore_rebuild():
    store = EventStore(":memory:")
    store.append(
        type="task_registered",
        actor="a",
        payload={"initial_status": "READY"},
        task_id="t1",
        goal_id="g1",
    )
    state = store.rebuild_from_events()
    assert "t1" in state
    store.close()
