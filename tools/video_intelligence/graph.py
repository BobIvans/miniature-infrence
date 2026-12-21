"""Local SQLite/FTS5 knowledge graph persistence."""
from __future__ import annotations
import json
import sqlite3
from pathlib import Path
from typing import Any
from .security import utc_now, VideoIntelligenceError

class KnowledgeGraph:
    """One local graph store for video-derived nodes, edges and FTS5 search."""
    def __init__(self, path: Path):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(str(path))
        self.db.execute("PRAGMA foreign_keys=ON")
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS sources (
            source_id TEXT PRIMARY KEY,
            source_sha256 TEXT NOT NULL UNIQUE,
            filename TEXT NOT NULL,
            size_bytes INTEGER NOT NULL,
            duration_seconds REAL NOT NULL,
            imported_at TEXT NOT NULL,
            source_kind TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS nodes (
            node_id TEXT PRIMARY KEY,
            node_type TEXT NOT NULL,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            payload_json TEXT NOT NULL,
            source_id TEXT NOT NULL REFERENCES sources(source_id),
            start_ms INTEGER,
            end_ms INTEGER,
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS edges (
            edge_id TEXT PRIMARY KEY,
            source_node_id TEXT NOT NULL REFERENCES nodes(node_id),
            target_node_id TEXT NOT NULL REFERENCES nodes(node_id),
            edge_type TEXT NOT NULL,
            payload_json TEXT NOT NULL
        );
        CREATE VIRTUAL TABLE IF NOT EXISTS node_search USING fts5(
            node_id UNINDEXED, title, content
        );
        CREATE INDEX IF NOT EXISTS idx_nodes_source ON nodes(source_id);
        CREATE INDEX IF NOT EXISTS idx_edges_source ON edges(source_node_id);
        """)

    def close(self) -> None:
        self.db.close()

    def upsert_source(self, source: dict[str, Any]) -> None:
        self.db.execute(
            "INSERT INTO sources VALUES(?,?,?,?,?,?,?) ON CONFLICT(source_id) DO UPDATE SET "
            "filename=excluded.filename,size_bytes=excluded.size_bytes,duration_seconds=excluded.duration_seconds",
            (source["source_id"], source["source_sha256"], source["filename"], source["size_bytes"],
             source["duration_seconds"], source["imported_at"], source["source_kind"]),
        )

    def put_node(self, node: dict[str, Any]) -> None:
        self.db.execute(
            "INSERT INTO nodes VALUES(?,?,?,?,?,?,?,?,?) ON CONFLICT(node_id) DO UPDATE SET "
            "node_type=excluded.node_type,title=excluded.title,content=excluded.content,payload_json=excluded.payload_json,"
            "start_ms=excluded.start_ms,end_ms=excluded.end_ms",
            (node["node_id"], node["node_type"], node["title"], node.get("content", ""),
             json.dumps(node.get("payload", {}), ensure_ascii=False, sort_keys=True), node["source_id"],
             node.get("start_ms"), node.get("end_ms"), node.get("created_at", utc_now())),
        )
        self.db.execute("DELETE FROM node_search WHERE node_id=?", (node["node_id"],))
        self.db.execute("INSERT INTO node_search(node_id,title,content) VALUES(?,?,?)",
                        (node["node_id"], node["title"], node.get("content", "")))

    def put_edge(self, edge: dict[str, Any]) -> None:
        edge_id = edge["edge_id"]
        self.db.execute(
            "INSERT OR REPLACE INTO edges VALUES(?,?,?,?,?)",
            (edge_id, edge["source_node_id"], edge["target_node_id"], edge["edge_type"],
             json.dumps(edge.get("payload", {}), ensure_ascii=False, sort_keys=True)),
        )

    def source_by_sha256(self, source_sha256: str) -> dict[str, Any] | None:
        row = self.db.execute(
            "SELECT source_id,source_sha256,filename,size_bytes,duration_seconds,imported_at,source_kind "
            "FROM sources WHERE source_sha256=?", (source_sha256,)
        ).fetchone()
        if row is None:
            return None
        keys = ("source_id", "source_sha256", "filename", "size_bytes", "duration_seconds", "imported_at", "source_kind")
        return dict(zip(keys, row))

    def has_node(self, node_id: str) -> bool:
        return self.db.execute("SELECT 1 FROM nodes WHERE node_id=?", (node_id,)).fetchone() is not None

    def search(self, query: str, limit: int = 20) -> list[dict[str, Any]]:
        if not query.strip() or limit < 1 or limit > 100:
            raise VideoIntelligenceError("Search query must be non-empty and limit must be 1..100")
        rows = self.db.execute(
            "SELECT n.node_id,n.node_type,n.title,n.content,n.payload_json,n.source_id,n.start_ms,n.end_ms "
            "FROM node_search s JOIN nodes n ON n.node_id=s.node_id WHERE node_search MATCH ? LIMIT ?",
            (query, limit),
        ).fetchall()
        keys = ("node_id", "node_type", "title", "content", "payload_json", "source_id", "start_ms", "end_ms")
        results = []
        for row in rows:
            item = dict(zip(keys, row))
            item["payload"] = json.loads(item.pop("payload_json"))
            results.append(item)
        return results

    def commit_ingestion(self, source: dict[str, Any], nodes: list[dict[str, Any]], edges: list[dict[str, Any]]) -> None:
        with self.db:
            self.upsert_source(source)
            for node in nodes:
                self.put_node(node)
            for edge in edges:
                self.put_edge(edge)
