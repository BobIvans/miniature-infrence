"""Content-addressed artifact references with observability helpers."""

from __future__ import annotations

import json
from pathlib import Path

from inference_factory.ledger.store import EventStore, LedgerError


class ArtifactStore:
    """Immutable artifact references: patches, test logs, benchmark JSON, traces.

    AGENTS.md: store large outputs as immutable artifacts and pass IDs+hashes,
    never the payloads themselves.
    """

    def __init__(self, store: EventStore) -> None:
        self._store = store

    def put(self, content: bytes, *, kind: str, meta: dict | None = None) -> str:
        return self._store.store_artifact(content=content, kind=kind, meta=meta or {})

    def put_json(self, obj: object, *, kind: str, meta: dict | None = None) -> str:
        return self.put(
            json.dumps(obj, sort_keys=True, indent=2).encode("utf-8"),
            kind=kind,
            meta=meta,
        )

    def get(self, artifact_id: str) -> tuple[bytes, dict]:
        return self._store.get_artifact(artifact_id)

    def verify(self, artifact_id: str) -> bool:
        """Content still hashes to the id (tamper check)."""
        import hashlib

        content, _ = self.get(artifact_id)
        return f"art-{hashlib.sha256(content).hexdigest()[:32]}" == artifact_id


def write_artifact_evidence(target: Path, artifact_id: str, content: bytes, meta: dict) -> Path:
    """Persist an evidence receipt next to code (used by the harness/CLI)."""
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = {"artifact_id": artifact_id, "meta": meta, "content": content.decode("utf-8")}
    target.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")
    return target


__all__ = ["ArtifactStore", "LedgerError", "write_artifact_evidence"]
