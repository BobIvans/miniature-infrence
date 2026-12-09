"""Deterministic offline replay for compute fabric."""

from __future__ import annotations

import hashlib
import json
import sys
import tempfile
from pathlib import Path


def main() -> int:
    src_dir = str(Path(__file__).resolve().parents[2] / "src")
    if src_dir not in sys.path:
        sys.path.insert(0, src_dir)

    from inference_factory.compute.contracts import (
        AcceleratorVendor,
        NodeCapabilities,
        NodeIdentity,
        NodeKind,
        NodeState,
        ResourceSnapshot,
    )
    from inference_factory.compute.registry import NodeRegistry
    from inference_factory.ledger.store import EventStore

    d = tempfile.mkdtemp()
    db = Path(d) / "replay.sqlite3"
    now = [1000]
    store = EventStore(str(db), now=lambda: now[0])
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
    reg.register(
        ident,
        NodeCapabilities(accelerator_vendor=AcceleratorVendor.CPU),
        "proof",
    )
    snap = ResourceSnapshot(
        observed_at_unix=1000,
        expires_at_unix=1030,
        node_state=NodeState.ONLINE,
        cpu_util_pct=42.0,
    )
    reg.record_heartbeat("n1", snap, "tok")
    events = store.tail(limit=100)
    rows = [{"id": e.id, "type": e.type} for e in events]
    payload = json.dumps(rows, sort_keys=True)
    h = hashlib.sha256(payload.encode()).hexdigest()
    store.close()
    out = {"replay_hash": h, "event_count": len(events)}
    print(json.dumps(out, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
