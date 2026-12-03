"""Ledger tests: idempotency, fencing, restart recovery, artifacts."""

import pytest

from inference_factory.ledger.store import (
    DuplicateDelivery,
    EventStore,
    LedgerError,
    StaleFencingError,
)


def test_event_append_and_duplicate_idempotency(tmp_path):
    store = EventStore(tmp_path / "l.db")
    eid1, created1 = store.append(
        type="x", actor="a", payload={"n": 1}, idempotency_key="k1"
    )
    eid2, created2 = store.append(
        type="x", actor="a", payload={"n": 1}, idempotency_key="k1"
    )
    assert created1 and not created2
    assert eid1 == eid2
    with pytest.raises(DuplicateDelivery):
        store.append(type="x", actor="a", payload={"n": 1}, idempotency_key="k1", strict=True)
    store.close()


def test_fencing_token_monotonic_and_stale_rejected(tmp_path, fixed_now):
    store = EventStore(tmp_path / "l.db", now=fixed_now)
    l1 = store.acquire_lease(task_id="t", worker_id="w1", ttl_seconds=100, ts_unix=fixed_now())
    assert l1.fencing_token == 1
    # A write with the current token succeeds.
    store.fenced_write(task_id="t", fencing_token=1, write=lambda conn: conn.execute("SELECT 1"))
    # Expire the lease; a second worker acquires with token 2.
    fixed_now.advance(200)
    l2 = store.acquire_lease(task_id="t", worker_id="w2", ttl_seconds=100, ts_unix=fixed_now())
    assert l2.fencing_token == 2
    with pytest.raises(StaleFencingError):
        store.fenced_write(task_id="t", fencing_token=1, write=lambda conn: None)
    store.close()


def test_active_foreign_lease_blocks_new_acquire(tmp_path, fixed_now):
    store = EventStore(tmp_path / "l.db", now=fixed_now)
    store.acquire_lease(task_id="t", worker_id="w1", ttl_seconds=100, ts_unix=fixed_now())
    with pytest.raises(LedgerError):
        store.acquire_lease(task_id="t", worker_id="w2", ttl_seconds=100, ts_unix=fixed_now())
    # After expiry the re-acquire succeeds.
    fixed_now.advance(200)
    l2 = store.acquire_lease(task_id="t", worker_id="w2", ttl_seconds=100, ts_unix=fixed_now())
    assert l2.worker_id == "w2"
    store.close()


def test_lease_expiry_reads_inactive(tmp_path, fixed_now):
    store = EventStore(tmp_path / "l.db", now=fixed_now)
    store.acquire_lease(task_id="t", worker_id="w1", ttl_seconds=50, ts_unix=fixed_now())
    lease = store.active_lease("t", ts_unix=fixed_now() + 10)
    assert lease is not None and lease.active
    lease = store.active_lease("t", ts_unix=fixed_now() + 100)
    assert lease is None or not lease.active
    store.close()


def test_restart_recovery_rebuilds_state(tmp_path, fixed_now):
    db = tmp_path / "l.db"
    store = EventStore(db, now=fixed_now)
    store.append(type="task_registered", actor="c", task_id="t1", goal_id="g",
                 payload={"task": {"depends_on": []}, "initial_status": "READY"},
                 idempotency_key="reg:t1")
    store.append(type="task_registered", actor="c", task_id="t2", goal_id="g",
                 payload={"task": {"depends_on": []}, "initial_status": "READY"},
                 idempotency_key="reg:t2")
    store.append(type="task_status", actor="w", task_id="t1",
                 payload={"from_status": "READY", "to_status": "RUNNING"},
                 idempotency_key="s1")
    store.upsert_task(task_id="t1", goal_id="g", parent_task_id=None, status="RUNNING")
    store.upsert_task(task_id="t2", goal_id="g", parent_task_id=None, status="READY")
    store.close()

    # Reopen as after a process restart and rebuild purely from events.
    store2 = EventStore(db, now=fixed_now)
    state = store2.rebuild_from_events()
    assert state == {"t1": "RUNNING", "t2": "READY"}
    assert store2.task_status("t1") == "RUNNING"
    store2.close()


def test_artifacts_are_content_addressed_and_tamper_evident(tmp_path):
    store = EventStore(tmp_path / "l.db")
    aid1 = store.store_artifact(content=b"hello", kind="patch", meta={})
    aid2 = store.store_artifact(content=b"hello", kind="patch", meta={})
    assert aid1 == aid2
    content, meta = store.get_artifact(aid1)
    assert content == b"hello"
    # Simulate tampering: rewrite content under the same id, verify() must fail.
    store._conn.execute(
        "UPDATE artifacts SET content=? WHERE artifact_id=?", (b"evil", aid1)
    )
    from inference_factory.ledger.artifacts import ArtifactStore

    assert not ArtifactStore(store).verify(aid1)
    store.close()
