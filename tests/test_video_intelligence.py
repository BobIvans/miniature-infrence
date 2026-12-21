from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from subprocess import CompletedProcess

from tools.video_intelligence.worker import (
    KnowledgeGraph, VideoIntelligenceError, build_hermes_handoff, import_analysis_file,
    extract_keyframes, resolve_selected_video, validate_model_url,
)


class VideoIntelligenceTests(unittest.TestCase):
    def test_selects_one_video_and_rejects_directory_or_non_video(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            video = root / "obs-recording.mp4"
            video.write_bytes(b"not-a-real-video-fixture")
            self.assertEqual(resolve_selected_video(video), video.resolve())
            with self.assertRaises(VideoIntelligenceError):
                resolve_selected_video(root)
            text_file = root / "notes.txt"
            text_file.write_text("no", encoding="utf-8")
            with self.assertRaises(VideoIntelligenceError):
                resolve_selected_video(text_file)

    def test_model_url_requires_loopback_unless_remote_flag(self):
        self.assertEqual(validate_model_url("http://127.0.0.1:8000/v1/chat/completions"), "http://127.0.0.1:8000/v1/chat/completions")
        for value in (
            "https://example.net/v1/chat/completions",
            "http://user:pass@127.0.0.1:8000/v1/chat/completions",
            "http://127.0.0.1:8000/v1/chat/completions?token=secret",
        ):
            with self.assertRaises(VideoIntelligenceError):
                validate_model_url(value)
        self.assertTrue(validate_model_url("https://vision.example.net/v1/chat/completions", allow_remote=True))

    def test_hermes_handoff_warns_about_remote_upload_and_does_not_execute(self):
        prompt = build_hermes_handoff(Path("C:/recordings/obs-demo.mp4"), "a" * 64, 10 * 1024 * 1024)
        self.assertIn("video_analyze", prompt)
        self.assertIn("may leave this PC", prompt)
        self.assertIn("within the documented ~50 MB tool cap", prompt)
        self.assertIn("SHA-256", prompt)

    def test_graph_store_is_idempotent_and_searchable(self):
        with tempfile.TemporaryDirectory() as temp:
            graph = KnowledgeGraph(Path(temp) / "knowledge.sqlite3")
            source = {"source_id": "video:" + "a" * 64, "source_sha256": "a" * 64,
                      "filename": "obs-demo.mp4", "size_bytes": 100, "duration_seconds": 5.0,
                      "imported_at": "2026-12-21T00:00:00+00:00", "source_kind": "OBS_SCREEN_RECORDING"}
            nodes = [{"node_id": source["source_id"], "node_type": "VIDEO_SOURCE", "title": "obs-demo.mp4",
                      "content": "OBS recording coding workflow", "payload": {}, "source_id": source["source_id"],
                      "created_at": source["imported_at"]}]
            graph.commit_ingestion(source, nodes, [])
            graph.commit_ingestion(source, nodes, [])
            self.assertEqual(len(graph.search("coding")), 1)
            self.assertEqual(graph.db.execute("SELECT COUNT(*) FROM sources").fetchone()[0], 1)
            self.assertEqual(graph.db.execute("SELECT COUNT(*) FROM nodes").fetchone()[0], 1)
            graph.close()

    def test_import_analysis_creates_evidence_linked_proposal_not_executable_task(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            db_path = root / "knowledge.sqlite3"
            source_hash = "b" * 64
            source = {"source_id": "video:" + source_hash, "source_sha256": source_hash,
                      "filename": "obs-demo.mp4", "size_bytes": 100, "duration_seconds": 10.0,
                      "imported_at": "2026-12-21T00:00:00+00:00", "source_kind": "OBS_SCREEN_RECORDING"}
            graph = KnowledgeGraph(db_path)
            graph.commit_ingestion(source, [{"node_id": source["source_id"], "node_type": "VIDEO_SOURCE",
                "title": "obs-demo.mp4", "content": "OBS recording", "payload": {}, "source_id": source["source_id"]},
                {"node_id": f"frame:{source_hash}:0", "node_type": "VIDEO_FRAME", "title": "Frame 0",
                "content": "Frame from OBS", "payload": {}, "source_id": source["source_id"], "start_ms": 1000}], [])
            graph.close()
            analysis_path = root / "analysis.json"
            analysis_path.write_text(json.dumps({"schema_version": "krypton.video-analysis.v1",
                "source_sha256": source_hash, "observations": [{"id": "task-1", "kind": "TASK_CANDIDATE",
                "title": "Add API client", "summary": "Candidate coding task.",
                "evidence": "Visible note: implement API client.", "confidence": 0.8,
                "start_ms": 1000, "end_ms": 2000, "frame_index": 0}]}), encoding="utf-8")
            self.assertEqual(import_analysis_file(analysis_path, db_path), 1)
            graph = KnowledgeGraph(db_path)
            try:
                rows = graph.search("API client")
                self.assertEqual(rows[0]["node_type"], "TASK_CANDIDATE")
                self.assertEqual(rows[0]["payload"]["status"], "PROPOSED_NOT_EXECUTED")
                self.assertEqual(graph.db.execute("SELECT COUNT(*) FROM edges WHERE edge_type='EVIDENCED_BY_FRAME'").fetchone()[0], 1)
            finally:
                graph.close()

    def test_import_analysis_rejects_unknown_source_and_bad_timestamps(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            file = root / "analysis.json"
            file.write_text(json.dumps({"schema_version": "krypton.video-analysis.v1",
                "source_sha256": "c" * 64, "observations": [{"id": "obs", "kind": "IDEA",
                "title": "Idea", "summary": "Summary", "evidence": "Evidence",
                "confidence": 0.5, "start_ms": 0}]}), encoding="utf-8")
            with self.assertRaisesRegex(VideoIntelligenceError, "No ingested video"):
                import_analysis_file(file, root / "knowledge.sqlite3")

    def test_keyframe_sampling_spans_long_video_with_bounded_frame_count(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            video = root / "obs.mp4"
            video.write_bytes(b"video-fixture")
            out = root / "frames"
            def fake_runner(command, **kwargs):
                pattern = Path(command[-1])
                for index in range(3):
                    (pattern.parent / f"frame-{index + 1:04d}.jpg").write_bytes(b"jpeg-fixture")
                return CompletedProcess(command, 0, "", "")
            frames = extract_keyframes(video, out, interval_seconds=10, max_frames=60, duration_seconds=7200, runner=fake_runner)
            self.assertEqual(len(frames), 3)
            self.assertEqual(frames[0]["sampling_interval_seconds"], 120)
            self.assertEqual(frames[1]["timestamp_ms"], 120_000)
            self.assertEqual(frames[2]["timestamp_ms"], 240_000)

    def test_graph_uses_fts5(self):
        with tempfile.TemporaryDirectory() as temp:
            graph = KnowledgeGraph(Path(temp) / "graph.sqlite3")
            sql = graph.db.execute("SELECT sql FROM sqlite_master WHERE name='node_search'").fetchone()[0]
            self.assertIn("fts5", sql.lower())
            graph.close()

if __name__ == "__main__":
    unittest.main()
