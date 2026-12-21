"""Build source-linked graph nodes and edges from one video job."""
from __future__ import annotations
from pathlib import Path
from typing import Any

def _build_graph(source: dict[str, Any], frames: list[dict[str, Any]], transcripts: list[dict[str, Any]], observations: list[dict[str, Any]], output_dir: Path) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    source_id = source["source_id"]
    nodes: list[dict[str, Any]] = [{
        "node_id": source_id, "node_type": "VIDEO_SOURCE", "title": source["filename"],
        "content": f"OBS screen recording {source['filename']} duration {source['duration_seconds']:.2f}s",
        "payload": {k: v for k, v in source.items() if k != "absolute_path"},
        "source_id": source_id, "created_at": source["imported_at"],
    }]
    edges: list[dict[str, Any]] = []
    for frame in frames:
        node_id = f"frame:{source['source_sha256']}:{frame['index']}"
        rel = str((output_dir / "keyframes" / frame["filename"]).resolve())
        nodes.append({
            "node_id": node_id, "node_type": "VIDEO_FRAME", "title": f"Frame at ~{frame['timestamp_ms'] // 1000}s",
            "content": "OBS screen-recording keyframe",
            "payload": {**frame, "local_artifact_path": rel}, "source_id": source_id,
            "start_ms": frame["timestamp_ms"], "created_at": source["imported_at"],
        })
        edges.append({"edge_id": f"edge:{source['source_sha256']}:has-frame:{frame['index']}",
                      "source_node_id": source_id, "target_node_id": node_id, "edge_type": "HAS_FRAME"})
    for seg in transcripts:
        node_id = f"transcript:{source['source_sha256']}:{seg['index']}"
        nodes.append({
            "node_id": node_id, "node_type": "TRANSCRIPT_SEGMENT", "title": f"Transcript {seg['index'] + 1}",
            "content": seg["text"], "payload": {k: v for k, v in seg.items() if k != "text"},
            "source_id": source_id, "start_ms": seg.get("start_ms"), "end_ms": seg.get("end_ms"),
            "created_at": source["imported_at"],
        })
        edges.append({"edge_id": f"edge:{source['source_sha256']}:has-transcript:{seg['index']}",
                      "source_node_id": source_id, "target_node_id": node_id, "edge_type": "HAS_TRANSCRIPT_SEGMENT"})
    for index, obs in enumerate(observations):
        frame_index = int(obs["frame_index"])
        frame_node = f"frame:{source['source_sha256']}:{frame_index}"
        node_id = f"observation:{source['source_sha256']}:{frame_index}"
        nodes.append({
            "node_id": node_id, "node_type": "VIDEO_OBSERVATION", "title": f"Visual observation at ~{obs['timestamp_ms'] // 1000}s",
            "content": obs["description"], "payload": {k: v for k, v in obs.items() if k != "description"},
            "source_id": source_id, "start_ms": obs["timestamp_ms"], "created_at": source["imported_at"],
        })
        edges.append({"edge_id": f"edge:{source['source_sha256']}:describes:{frame_index}",
                      "source_node_id": frame_node, "target_node_id": node_id, "edge_type": "DESCRIBES_FRAME"})
    return nodes, edges
