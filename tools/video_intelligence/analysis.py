"""Validate and import structured Hermes observations into the local graph."""
from __future__ import annotations
import json
import re
from pathlib import Path
from typing import Any
from .security import VideoIntelligenceError, utc_now
from .graph import KnowledgeGraph

ANALYSIS_NODE_TYPES = {
    "OBSERVATION", "SCENE", "APPLICATION", "CODE", "ERROR", "IDEA",
    "TASK_CANDIDATE", "TECHNOLOGY", "DECISION", "QUESTION",
}

def import_analysis_file(analysis_path: Path, db_path: Path) -> int:
    """Import reviewed Hermes output as evidence-linked candidates, never executable tasks."""
    try:
        payload = json.loads(analysis_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise VideoIntelligenceError(f"Cannot read analysis JSON: {type(exc).__name__}") from exc
    if not isinstance(payload, dict) or payload.get("schema_version") != "krypton.video-analysis.v1":
        raise VideoIntelligenceError("Analysis must use schema_version krypton.video-analysis.v1")
    source_sha = payload.get("source_sha256")
    if not isinstance(source_sha, str) or not re.fullmatch(r"[0-9a-f]{64}", source_sha):
        raise VideoIntelligenceError("Analysis source_sha256 must be a lowercase SHA-256")
    observations = payload.get("observations")
    if not isinstance(observations, list) or not observations or len(observations) > 500:
        raise VideoIntelligenceError("Analysis must contain 1..500 observations")
    graph = KnowledgeGraph(db_path)
    imported = 0
    try:
        source = graph.source_by_sha256(source_sha)
        if source is None:
            raise VideoIntelligenceError("No ingested video matches this source SHA-256")
        nodes: list[dict[str, Any]] = []
        edges: list[dict[str, Any]] = []
        seen_ids: set[str] = set()
        for item in observations:
            if not isinstance(item, dict):
                raise VideoIntelligenceError("Each observation must be an object")
            observation_id = item.get("id")
            kind = item.get("kind")
            title = item.get("title")
            summary = item.get("summary")
            evidence = item.get("evidence")
            confidence = item.get("confidence")
            if not isinstance(observation_id, str) or not re.fullmatch(r"[A-Za-z0-9_.-]{1,80}", observation_id):
                raise VideoIntelligenceError("Observation id contains unsupported characters")
            if observation_id in seen_ids:
                raise VideoIntelligenceError(f"Duplicate observation id: {observation_id}")
            seen_ids.add(observation_id)
            if kind not in ANALYSIS_NODE_TYPES:
                raise VideoIntelligenceError(f"Unsupported observation kind: {kind!r}")
            if not all(isinstance(v, str) and v.strip() for v in (title, summary, evidence)):
                raise VideoIntelligenceError("Observation title, summary and evidence must be non-empty strings")
            if len(title) > 240 or len(summary) > 5000 or len(evidence) > 10000:
                raise VideoIntelligenceError("Observation text exceeds schema limits")
            if not isinstance(confidence, (int, float)) or isinstance(confidence, bool) or not 0 <= confidence <= 1:
                raise VideoIntelligenceError("confidence must be between 0 and 1")
            start_ms = item.get("start_ms")
            end_ms = item.get("end_ms")
            if start_ms is not None and (not isinstance(start_ms, int) or start_ms < 0):
                raise VideoIntelligenceError("start_ms must be a non-negative integer")
            if end_ms is not None and (not isinstance(end_ms, int) or end_ms < 0):
                raise VideoIntelligenceError("end_ms must be a non-negative integer")
            if start_ms is not None and end_ms is not None and end_ms < start_ms:
                raise VideoIntelligenceError("end_ms precedes start_ms")
            duration_ms = int(float(source["duration_seconds"]) * 1000)
            if (start_ms is not None and start_ms > duration_ms) or (end_ms is not None and end_ms > duration_ms):
                raise VideoIntelligenceError("Observation timestamp lies outside the source video")
            node_id = f"analysis:{source_sha}:{observation_id}"
            candidate_status = "PROPOSED_NOT_EXECUTED" if kind == "TASK_CANDIDATE" else "EVIDENCE_ONLY"
            nodes.append({
                "node_id": node_id, "node_type": kind, "title": title.strip(), "content": summary.strip(),
                "payload": {"observation_id": observation_id, "evidence": evidence.strip(),
                            "confidence": float(confidence), "status": candidate_status,
                            "source_sha256": source_sha, "source_filename": source["filename"]},
                "source_id": source["source_id"], "start_ms": start_ms, "end_ms": end_ms,
                "created_at": utc_now(),
            })
            frame_index = item.get("frame_index")
            if frame_index is not None:
                if not isinstance(frame_index, int) or frame_index < 0:
                    raise VideoIntelligenceError("frame_index must be a non-negative integer")
                frame_node_id = f"frame:{source_sha}:{frame_index}"
                if not graph.has_node(frame_node_id):
                    raise VideoIntelligenceError(f"Referenced frame does not exist: {frame_index}")
                edge_from = frame_node_id
            else:
                edge_from = source["source_id"]
            edges.append({
                "edge_id": f"edge:{source_sha}:analysis:{observation_id}",
                "source_node_id": edge_from, "target_node_id": node_id,
                "edge_type": "EVIDENCED_BY_FRAME" if frame_index is not None else "EVIDENCED_BY_VIDEO",
                "payload": {"start_ms": start_ms, "end_ms": end_ms},
            })
        with graph.db:
            for node in nodes:
                graph.put_node(node)
            for edge in edges:
                graph.put_edge(edge)
        imported = len(nodes)
    finally:
        graph.close()
    return imported
