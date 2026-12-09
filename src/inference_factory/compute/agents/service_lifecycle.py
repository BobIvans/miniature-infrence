"""Service lifecycle adapter (deterministic, mockable executor)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable


@dataclass
class ServiceLifecycle:
    """install/start/stop/restart/status with a pluggable executor."""

    executor: Callable[[list[str]], bool] | None = None

    def _run(self, argv: list[str]) -> bool:
        if self.executor is not None:
            return bool(self.executor(argv))
        # Default: pretend success (dry-run).
        return True

    def install(self) -> bool:
        return self._run(["install"])

    def start(self) -> bool:
        return self._run(["start"])

    def stop(self) -> bool:
        return self._run(["stop"])

    def restart(self) -> bool:
        return self.stop() and self.start()

    def status(self) -> str:
        ok = self._run(["status"])
        return "running" if ok else "stopped"
