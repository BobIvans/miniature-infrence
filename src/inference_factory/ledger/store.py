"""SQLite WAL append-only event store with leases, fencing and idempotency.

Design rules (Task 001 / ChangeIntent protocol / AGENTS.md):
- Append-only: corrections create superseding rows; history is never mutated.
- Idempotency: duplicate deliveries with the same key append exactly once.
- Fencing: leases carry monotonically increasing tokens per task; a write with
  a stale token is rejected.
- Recovery: task state is rebuildable from events alone (process restart safe).
"""

from __future__ import annotations

import json
import sqlite3
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterable

_LEDGER_SCHEMA_VERSION = 1

_SCHEMA = """
CREATE TABLE IF NOT EXISTS meta (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ts_unix INTEGER NOT NULL,
    actor TEXT NOT NULL,
    type TEXT NOT NULL,
    goal_id TEXT,
    task_id TEXT,
    intent_id TEXT,
    idempotency_key TEXT UNIQUE,
    supersede_event_id INTEGER,
    repo_sha TEXT,
    payload TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_events_task ON events(task_id);
CREATE INDEX IF NOT EXISTS idx_events_type ON events(type);
CREATE TABLE IF NOT EXISTS leases (
    task_id TEXT PRIMARY KEY,
    worker_id TEXT NOT NULL,
    fencing_token INTEGER NOT NULL,
    acquired_at_unix INTEGER NOT NULL,
    heartbeat_at_unix INTEGER NOT NULL,
    expires_at_unix INTEGER NOT NULL,
    active INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS tasks (
    task_id TEXT PRIMARY KEY,
    goal_id TEXT NOT NULL,
    parent_task_id TEXT,
    status TEXT NOT NULL,
    retries INTEGER NOT NULL DEFAULT 0,
    updated_at_unix INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS artifacts (
    artifact_id TEXT PRIMARY KEY,
    sha256 TEXT NOT NULL,
    bytes INTEGER NOT NULL,
    kind TEXT NOT NULL,
    created_at_unix INTEGER NOT NULL,
    meta TEXT NOT NULL,
    content BLOB NOT NULL
);
"""


class LedgerError(Exception):
    pass


class StaleFencingError(LedgerError):
    """A write attempted with an older fencing token than the active lease."""


class DuplicateDelivery(LedgerError):
    """An event with this idempotency key was already appended."""


@dataclass(frozen=True)
class Event:
    id: int
    ts_unix: int
    actor: str
    type: str
    goal_id: str | None
    task_id: str | None
    intent_id: str | None
    idempotency_key: str | None
    supersede_event_id: int | None
    repo_sha: str | None
    payload: dict[str, Any]


@dataclass(frozen=True)
class LeaseRow:
    task_id: str
    worker_id: str
    fencing_token: int
    acquired_at_unix: int
    heartbeat_at_unix: int
    expires_at_unix: int
    active: bool


class EventStore:
    """Transactional event/task/lease/artifact store. Sync core; drivers wrap it."""

    def __init__(self, path: str | Path, *, now: Callable[[], int] | None = None) -> None:
        self._path = Path(path)
        self._now = now or (lambda: int(time.time()))
        if str(self._path) != ":memory:":
            self._path.parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(str(self._path), isolation_level=None)
        self._conn.row_factory = sqlite3.Row
        self._conn.execute("PRAGMA journal_mode=WAL")
        self._conn.execute("PRAGMA synchronous=FULL")
        self._conn.executescript(_SCHEMA)
        self._conn.execute(
            "INSERT INTO meta(key, value) VALUES('schema_version', ?) "
            "ON CONFLICT(key) DO NOTHING",
            (str(_LEDGER_SCHEMA_VERSION),),
        )

    def close(self) -> None:
        self._conn.close()

    # ------------------------------------------------------------------ events
    def append(
        self,
        *,
        type: str,
        actor: str,
        payload: dict[str, Any],
        goal_id: str | None = None,
        task_id: str | None = None,
        intent_id: str | None = None,
        idempotency_key: str | None = None,
        supersede_event_id: int | None = None,
        repo_sha: str | None = None,
        ts_unix: int | None = None,
        strict: bool = False,
    ) -> tuple[int, bool]:
        """Append one event. Returns (event_id, created).

        A duplicate delivery of an existing idempotency key writes nothing new
        and returns (existing_id, False) — side effects must stay idempotent.
        With strict=True a duplicate raises DuplicateDelivery instead.
        """
        ts = ts_unix if ts_unix is not None else self._now()
        cur = self._conn.execute(
            "INSERT INTO events(ts_unix, actor, type, goal_id, task_id, intent_id,"
            " idempotency_key, supersede_event_id, repo_sha, payload)"
            " VALUES(?,?,?,?,?,?,?,?,?,?)"
            " ON CONFLICT(idempotency_key) DO NOTHING",
            (
                ts,
                actor,
                type,
                goal_id,
                task_id,
                intent_id,
                idempotency_key,
                supersede_event_id,
                repo_sha,
                json.dumps(payload, sort_keys=True),
            ),
        )
        if cur.rowcount == 0:
            row = self._conn.execute(
                "SELECT id FROM events WHERE idempotency_key=?", (idempotency_key,)
            ).fetchone()
            if strict:
                raise DuplicateDelivery(
                    f"idempotency key already recorded: event {row['id']}"
                )
            return int(row["id"]), False
        return int(cur.lastrowid), True

    def get_event(self, event_id: int) -> Event:
        row = self._conn.execute("SELECT * FROM events WHERE id=?", (event_id,)).fetchone()
        if row is None:
            raise LedgerError(f"event {event_id} not found")
        return self._row_to_event(row)

    def events_for_task(self, task_id: str) -> list[Event]:
        rows = self._conn.execute(
            "SELECT * FROM events WHERE task_id=? ORDER BY id", (task_id,)
        ).fetchall()
        return [self._row_to_event(r) for r in rows]

    def events_by_type(self, type: str, limit: int = 1000) -> list[Event]:
        rows = self._conn.execute(
            "SELECT * FROM events WHERE type=? ORDER BY id DESC LIMIT ?", (type, limit)
        ).fetchall()
        return [self._row_to_event(r) for r in reversed(rows)]

    def tail(self, limit: int = 50) -> list[Event]:
        rows = self._conn.execute(
            "SELECT * FROM events ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
        return [self._row_to_event(r) for r in reversed(rows)]

    @staticmethod
    def _row_to_event(row: sqlite3.Row) -> Event:
        return Event(
            id=row["id"],
            ts_unix=row["ts_unix"],
            actor=row["actor"],
            type=row["type"],
            goal_id=row["goal_id"],
            task_id=row["task_id"],
            intent_id=row["intent_id"],
            idempotency_key=row["idempotency_key"],
            supersede_event_id=row["supersede_event_id"],
            repo_sha=row["repo_sha"],
            payload=json.loads(row["payload"]),
        )

    # ------------------------------------------------------------------ leases
    def acquire_lease(
        self, *, task_id: str, worker_id: str, ttl_seconds: int, ts_unix: int | None = None
    ) -> LeaseRow:
        """Acquire or re-acquire the lease for a task.

        The fencing token is monotonically increasing per task regardless of
        which worker acquires it, so a crashed/stale worker can never commit
        after a newer owner is admitted. Acquiring over an *unexpired foreign*
        lease is rejected; over an expired lease (or own lease) it succeeds.
        """
        ts = ts_unix if ts_unix is not None else self._now()
        row = self._conn.execute(
            "SELECT * FROM leases WHERE task_id=?", (task_id,)
        ).fetchone()
        if row is not None and row["active"]:
            if row["expires_at_unix"] > ts and row["worker_id"] != worker_id:
                raise LedgerError(
                    f"task {task_id} actively leased by {row['worker_id']} "
                    f"until {row['expires_at_unix']}"
                )
            token = int(row["fencing_token"]) + 1
        else:
            token = (int(row["fencing_token"]) + 1) if row is not None else 1
        expires = ts + ttl_seconds
        self._conn.execute(
            "INSERT INTO leases(task_id, worker_id, fencing_token, acquired_at_unix,"
            " heartbeat_at_unix, expires_at_unix, active)"
            " VALUES(?,?,?,?,?,?,1)"
            " ON CONFLICT(task_id) DO UPDATE SET worker_id=excluded.worker_id,"
            " fencing_token=excluded.fencing_token, acquired_at_unix=excluded.acquired_at_unix,"
            " heartbeat_at_unix=excluded.heartbeat_at_unix,"
            " expires_at_unix=excluded.expires_at_unix, active=1",
            (task_id, worker_id, token, ts, ts, expires),
        )
        return LeaseRow(task_id, worker_id, token, ts, ts, expires, True)

    def heartbeat_lease(self, *, task_id: str, worker_id: str, ttl_seconds: int,
                        ts_unix: int | None = None) -> LeaseRow:
        row = self._active_lease(task_id)
        ts = ts_unix if ts_unix is not None else self._now()
        if row is None or row.worker_id != worker_id or not row.active:
            raise LedgerError(f"no active lease on {task_id} for worker {worker_id}")
        expires = max(row.expires_at_unix, ts) + ttl_seconds
        self._conn.execute(
            "UPDATE leases SET heartbeat_at_unix=?, expires_at_unix=? WHERE task_id=?",
            (ts, expires, task_id),
        )
        return LeaseRow(
            row.task_id, row.worker_id, row.fencing_token, row.acquired_at_unix, ts, expires, True
        )

    def release_lease(self, *, task_id: str, worker_id: str, ts_unix: int | None = None) -> None:
        row = self._active_lease(task_id)
        if row is None or row.worker_id != worker_id:
            raise LedgerError(f"no active lease on {task_id} for worker {worker_id}")
        self._conn.execute(
            "UPDATE leases SET active=0 WHERE task_id=?", (task_id,)
        )

    def active_lease(self, task_id: str, ts_unix: int | None = None) -> LeaseRow | None:
        """Active lease as of now; an expired lease reads as inactive."""
        row = self._active_lease(task_id)
        if row is None:
            return None
        ts = ts_unix if ts_unix is not None else self._now()
        if row.active and row.expires_at_unix <= ts:
            self._conn.execute("UPDATE leases SET active=0 WHERE task_id=?", (task_id,))
            return LeaseRow(
                row.task_id, row.worker_id, row.fencing_token, row.acquired_at_unix,
                row.heartbeat_at_unix, row.expires_at_unix, False,
            )
        return row if row.active else None

    def _active_lease(self, task_id: str) -> LeaseRow | None:
        row = self._conn.execute(
            "SELECT * FROM leases WHERE task_id=?", (task_id,)
        ).fetchone()
        if row is None:
            return None
        return LeaseRow(
            row["task_id"], row["worker_id"], row["fencing_token"], row["acquired_at_unix"],
            row["heartbeat_at_unix"], row["expires_at_unix"], bool(row["active"]),
        )

    def fenced_write(
        self,
        *,
        task_id: str,
        fencing_token: int,
        write: Callable[[sqlite3.Connection], Any],
    ) -> Any:
        """Execute a mutation only if the token matches the current lease token.

        A stale token (older than the active lease) is rejected: the classic
        split-brain guard. Callers must run inside one transaction.
        """
        row = self._active_lease(task_id)
        current = row.fencing_token if row is not None else None
        if current is None or int(fencing_token) != current:
            raise StaleFencingError(
                f"fencing token {fencing_token} rejected on {task_id}"
                f" (current: {current if current is not None else 'none'})"
            )
        try:
            self._conn.execute("BEGIN IMMEDIATE")
            result = write(self._conn)
            self._conn.execute("COMMIT")
            return result
        except Exception:
            self._conn.execute("ROLLBACK")
            raise

    # ------------------------------------------------------------------ tasks
    def upsert_task(
        self, *, task_id: str, goal_id: str, parent_task_id: str | None,
        status: str, retries: int = 0, ts_unix: int | None = None,
        conn: sqlite3.Connection | None = None,
    ) -> None:
        ts = ts_unix if ts_unix is not None else self._now()
        (conn or self._conn).execute(
            "INSERT INTO tasks(task_id, goal_id, parent_task_id, status, retries, updated_at_unix)"
            " VALUES(?,?,?,?,?,?)"
            " ON CONFLICT(task_id) DO UPDATE SET status=excluded.status,"
            " retries=excluded.retries, updated_at_unix=excluded.updated_at_unix",
            (task_id, goal_id, parent_task_id, status, retries, ts),
        )

    def task_status(self, task_id: str) -> str | None:
        row = self._conn.execute(
            "SELECT status FROM tasks WHERE task_id=?", (task_id,)
        ).fetchone()
        return row["status"] if row is not None else None

    def tasks(self) -> list[dict[str, Any]]:
        rows = self._conn.execute("SELECT * FROM tasks ORDER BY task_id").fetchall()
        return [dict(r) for r in rows]

    def rebuild_from_events(self) -> dict[str, str]:
        """Rebuild the tasks table from the event log alone (restart recovery).

        Applies task_registered / task_status events in id order. Returns the
        reconstructed status map; the caller can compare it to the materialized
        table to detect corruption.
        """
        rows = self._conn.execute(
            "SELECT * FROM events WHERE type IN ('task_registered','task_status')"
            " ORDER BY id"
        ).fetchall()
        state: dict[str, str] = {}
        registered: dict[str, tuple[str, str | None]] = {}
        for row in rows:
            payload = json.loads(row["payload"])
            if row["type"] == "task_registered":
                registered[row["task_id"]] = (row["goal_id"], payload.get("parent_task_id"))
                state[row["task_id"]] = payload.get("initial_status", "PROPOSED")
            else:
                if row["task_id"] in state or row["task_id"] in registered:
                    state[row["task_id"]] = payload["to_status"]
        self._conn.execute("DELETE FROM tasks")
        for tid, status in state.items():
            goal_id, parent = registered.get(tid, ("unknown", None))
            self.upsert_task(
                task_id=tid, goal_id=goal_id, parent_task_id=parent, status=status
            )
        return state

    # ---------------------------------------------------------------- artifacts
    def store_artifact(
        self, *, content: bytes, kind: str, meta: dict[str, Any] | None = None,
        ts_unix: int | None = None,
    ) -> str:
        """Content-addressed, immutable artifact. Same content => same id."""
        import hashlib

        sha = hashlib.sha256(content).hexdigest()
        artifact_id = f"art-{sha[:32]}"
        ts = ts_unix if ts_unix is not None else self._now()
        self._conn.execute(
            "INSERT INTO artifacts(artifact_id, sha256, bytes, kind, created_at_unix, meta, content)"
            " VALUES(?,?,?,?,?,?,?)"
            " ON CONFLICT(artifact_id) DO NOTHING",
            (artifact_id, sha, len(content), kind, ts,
             json.dumps(meta or {}, sort_keys=True), content),
        )
        return artifact_id

    def get_artifact(self, artifact_id: str) -> tuple[bytes, dict[str, Any]]:
        row = self._conn.execute(
            "SELECT content, meta FROM artifacts WHERE artifact_id=?", (artifact_id,)
        ).fetchone()
        if row is None:
            raise LedgerError(f"artifact {artifact_id} not found")
        return bytes(row["content"]), json.loads(row["meta"])
