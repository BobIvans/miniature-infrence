"""Out-of-band halt / revocation supervisor.

Workers cannot edit the supervisor, modify its policy, or restart disabled
capabilities (AGENT_WORKSPACE_PROTOCOL). The halt state is durable: a restart
must not silently resume halted work.
"""

from __future__ import annotations

from inference_factory.ledger.store import EventStore


class HaltSupervisor:
    def __init__(self, store: EventStore, *, repo_sha: str = "unknown") -> None:
        self.store = store
        self.repo_sha = repo_sha

    def halt(self, *, reason: str, actor: str = "operator") -> None:
        self.store.append(
            type="halt_issued",
            actor=actor,
            repo_sha=self.repo_sha,
            payload={"reason": reason, "authority": "out_of_band"},
            idempotency_key=f"halt:{reason}",
        )

    def resume(self, *, reason: str, actor: str = "operator") -> None:
        """Only an explicit operator resume clears a halt; workers cannot."""
        self.store.append(
            type="halt_resumed",
            actor=actor,
            repo_sha=self.repo_sha,
            payload={"reason": reason},
            idempotency_key=f"resume:{reason}",
        )

    def is_halted(self) -> bool:
        """Replay halt/resume events; the last one wins."""
        last = None
        for ev in self.store.tail(limit=10_000):
            if ev.type == "halt_issued":
                last = True
            elif ev.type == "halt_resumed":
                last = False
        return bool(last)
