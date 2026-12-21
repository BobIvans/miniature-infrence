"""Krypton Video Intelligence CLI."""
from __future__ import annotations
import argparse
import json
import sqlite3
import sys
import urllib.parse
from pathlib import Path
from .security import VideoIntelligenceError, LOCAL_HOSTS, validate_model_url
from .pipeline import ingest_video
from .analysis import import_analysis_file
from .graph import KnowledgeGraph

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Process one selected OBS recording into the local Krypton knowledge graph")
    sub = parser.add_subparsers(dest="command", required=True)
    ingest = sub.add_parser("ingest")
    ingest.add_argument("--input", required=True)
    ingest.add_argument("--output-root", default="artifacts/krypton-video-intelligence")
    ingest.add_argument("--db", default="artifacts/laya-desk/knowledge.sqlite3")
    ingest.add_argument("--ffmpeg", default="ffmpeg")
    ingest.add_argument("--ffprobe", default="ffprobe")
    ingest.add_argument("--frame-interval", type=int, default=10)
    ingest.add_argument("--max-frames", type=int, default=60)
    ingest.add_argument("--asr-url", default=None)
    ingest.add_argument("--asr-language", choices=("ru", "en", "lv"), default=None)
    ingest.add_argument("--vision-url", default=None)
    ingest.add_argument("--vision-model", default=None)
    ingest.add_argument("--allow-remote-vision", action="store_true")
    analysis = sub.add_parser("import-analysis")
    analysis.add_argument("--analysis", required=True)
    analysis.add_argument("--db", default="artifacts/laya-desk/knowledge.sqlite3")
    search = sub.add_parser("search")
    search.add_argument("--db", default="artifacts/laya-desk/knowledge.sqlite3")
    search.add_argument("--query", required=True)
    search.add_argument("--limit", type=int, default=20)
    return parser

def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "import-analysis":
            count = import_analysis_file(Path(args.analysis), Path(args.db))
            print(f"Imported {count} evidence nodes; task candidates remain proposals only.")
            return 0
        if args.command == "search":
            graph = KnowledgeGraph(Path(args.db))
            try:
                print(json.dumps(graph.search(args.query, args.limit), ensure_ascii=False, indent=2))
            finally:
                graph.close()
            return 0
        remote = False
        if args.vision_url:
            host = urllib.parse.urlsplit(args.vision_url).hostname
            remote = host not in LOCAL_HOSTS
            validate_model_url(args.vision_url, allow_remote=args.allow_remote_vision)
            if not args.vision_url.endswith("/v1/chat/completions") or not args.vision_model:
                raise VideoIntelligenceError("Vision URL must end in /v1/chat/completions and have --vision-model")
        if remote:
            print("WARNING: selected keyframes will be sent to a remote vision provider (50 MiB total cap).")
            if input("Type UPLOAD DERIVED FRAMES to continue: ").strip() != "UPLOAD DERIVED FRAMES":
                print("Cancelled; no remote frames were sent.")
                return 2
        receipt = ingest_video(
            Path(args.input), output_root=Path(args.output_root), db_path=Path(args.db),
            ffmpeg=args.ffmpeg, ffprobe=args.ffprobe, frame_interval=args.frame_interval,
            max_frames=args.max_frames, asr_url=args.asr_url, asr_language=args.asr_language,
            vision_url=args.vision_url, vision_model=args.vision_model, remote_vision=remote,
        )
        print(json.dumps(receipt, ensure_ascii=False, indent=2))
        return 0
    except (VideoIntelligenceError, OSError, sqlite3.Error, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
