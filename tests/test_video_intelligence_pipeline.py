from __future__ import annotations
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools.video_intelligence.worker import KnowledgeGraph, ingest_video


class VideoIntelligencePipelineTests(unittest.TestCase):
    def test_synthetic_ingest_writes_receipt_and_source_linked_graph(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            video = root / "obs.mp4"
            video.write_bytes(b"synthetic-obs-video")
            output, db_path = root / "out", root / "knowledge.sqlite3"
            metadata = {"duration_seconds": 12.0, "format_name": "mp4", "video_codec": "h264",
                        "width": 1920, "height": 1080, "frame_rate": "30/1", "has_audio": False,
                        "audio_stream_count": 0, "size_bytes_reported": video.stat().st_size}
            frames = [{"index": 0, "filename": "frame-0001.jpg", "relative_path": "frame-0001.jpg",
                       "sha256": "d" * 64, "size_bytes": 100, "timestamp_ms": 0,
                       "sampling_interval_seconds": 10, "timestamp_status": "SAMPLED_INTERVAL_ESTIMATE"}]
            with patch("tools.video_intelligence.ingestion.probe_video", return_value=metadata), \
                 patch("tools.video_intelligence.ingestion.extract_keyframes", return_value=frames):
                receipt = ingest_video(video, output_root=output, db_path=db_path, progress=lambda _: None)
            self.assertEqual(receipt["source"]["source_kind"], "OBS_SCREEN_RECORDING")
            job = output / receipt["source"]["source_sha256"]
            self.assertTrue((job / "manifest.json").is_file())
            self.assertTrue((job / "knowledge_graph_bundle.json").is_file())
            graph = KnowledgeGraph(db_path)
            try:
                kinds = {row["node_type"] for row in graph.search("OBS")}
                self.assertEqual(kinds, {"VIDEO_SOURCE", "VIDEO_FRAME"})
                self.assertEqual(graph.db.execute("SELECT COUNT(*) FROM edges WHERE edge_type='HAS_FRAME'").fetchone()[0], 1)
            finally:
                graph.close()


if __name__ == "__main__":
    unittest.main()
