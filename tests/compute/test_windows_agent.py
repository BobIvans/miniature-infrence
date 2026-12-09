"""Windows agent tests."""

from __future__ import annotations

import time

from inference_factory.compute.agents.process_tree import (
    terminate_process_tree,
    spawn_test_tree,
)
from inference_factory.compute.agents.windows_agent import (
    WindowsLocalAgent,
    ADMIN_PRIVILEGES_ALLOWED,
)


def test_admin_privileges_false():
    assert ADMIN_PRIVILEGES_ALLOWED is False


def test_windows_mock_registers():
    agent = WindowsLocalAgent(
        node_id="w1",
        owner_subject_id="owner",
        device_fingerprint="a" * 64,
        cpu_probe=lambda: 10.0,
        ram_probe=lambda: 1024,
        process_probe=lambda: (3, ("a.exe",)),
        paired=True,
    )
    node = agent.to_node()
    assert node.identity.node_kind.value == "LOCAL_WINDOWS"
    assert node.latest_snapshot.cpu_util_pct == 10.0
    assert node.latest_snapshot.ram_free_bytes == 1024


def test_heartbeat():
    agent = WindowsLocalAgent(
        node_id="w2", owner_subject_id="o", device_fingerprint="a" * 64
    )
    h = agent.health()
    assert h.probe_source == "WINDOWS_LOCAL"
    assert h.heartbeat_seq == 1


def test_process_tree_termination():
    proc, child_pids = spawn_test_tree()
    time.sleep(0.5)
    terminated, confirmed = terminate_process_tree(proc.pid, timeout=5.0)
    # confirm all gone

    assert proc.poll() is not None
    for cp in child_pids:
        from inference_factory.compute.agents.process_tree import _is_alive

        assert not _is_alive(cp), f"child {cp} still alive"
    assert confirmed is True
