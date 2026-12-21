"""Single-file OBS recording ingestion pipeline."""
from __future__ import annotations
import json
import subprocess
import tempfile
from pathlib import Path
from typing import Any, Callable
from .security import VideoIntelligenceError, sha256_file, resolve_selected_video, utc_now, MAX_DURATION_SECONDS, MAX_REMOTE_FRAMES_BYTES
from .media import probe_video, extract_keyframes, analyze_frame_local, transcribe_local_audio, _run_process
from .graph import KnowledgeGraph
from .graph_build import _build_graph
from .hermes import build_hermes_handoff

def ingest_video(
    video_path: Path,
    *,
    output_root: Path,
    db_path: Path,
    ffmpeg: str = "ffmpeg",
    ffprobe: str = "ffprobe",
    frame_interval: int = 10,
    max_frames: int = 60,
    asr_url: str | None = None,
    asr_language: str | None = None,
    vision_url: str | None = None,
    vision_model: str | None = None,
    remote_vision: bool = False,
    runner: Callable[..., Any] = subprocess.run,
    progress: Callable[[str], None] = print,
) -> dict[str, Any]:
    selected = resolve_selected_video(video_path)
    progress("1/6 Проверка выбранного файла и SHA-256…")
    source_hash = sha256_file(selected)
    progress("2/6 Чтение метаданных через ffprobe…")
    metadata = probe_video(selected, ffprobe, runner=runner)
    imported_at = utc_now()
    source_id = f"video:{source_hash}"
    source = {
        "source_id": source_id, "source_sha256": source_hash,
        "filename": selected.name, "size_bytes": selected.stat().st_size,
        "duration_seconds": metadata["duration_seconds"], "imported_at": imported_at,
        "source_kind": "OBS_SCREEN_RECORDING", "metadata": metadata,
        "absolute_path": str(selected),
    }
    job_dir = output_root / source_hash
    frame_dir = job_dir / "keyframes"
    progress("3/6 Извлечение ограниченного набора ключевых кадров…")
    frames = extract_keyframes(selected, frame_dir, ffmpeg=ffmpeg,
                               interval_seconds=frame_interval, max_frames=max_frames,
                               duration_seconds=metadata["duration_seconds"], runner=runner)
    observations: list[dict[str, Any]] = []
    if vision_url:
        if not vision_model:
            raise VideoIntelligenceError("--vision-model is required with --vision-url")
        if remote_vision and sum(int(frame["size_bytes"]) for frame in frames) > MAX_REMOTE_FRAMES_BYTES:
            raise VideoIntelligenceError("Remote keyframe payload exceeds the 50 MiB aggregate safety cap")
        progress("4/6 Анализ выбранных кадров через настроенную vision-модель…")
        for frame in frames:
            frame_path = frame_dir / frame["filename"]
            description = analyze_frame_local(frame_path, vision_url, vision_model, remote=remote_vision)
            observations.append({
                "frame_index": frame["index"], "timestamp_ms": frame["timestamp_ms"],
                "description": description, "provider_mode": "REMOTE_EXPLICIT_OPT_IN" if remote_vision else "LOCAL_LOOPBACK",
            })
    transcripts: list[dict[str, Any]] = []
    if asr_url and metadata["has_audio"]:
        progress("5/6 Извлечение и локальная транскрипция звуковой дорожки…")
        with tempfile.TemporaryDirectory(prefix="krypton-video-audio-") as temp_dir:
            audio_path = Path(temp_dir) / "audio.wav"
            command = [ffmpeg, "-hide_banner", "-loglevel", "error", "-nostdin", "-y",
                       "-i", str(selected), "-map", "0:a:0", "-vn", "-ac", "1", "-ar", "16000",
                       "-c:a", "pcm_s16le", "-t", str(MAX_DURATION_SECONDS), str(audio_path)]
            _run_process(command, timeout=1800, runner=runner)
            asr = transcribe_local_audio(audio_path, asr_url, language=asr_language)
            raw_segments = asr.get("segments") if isinstance(asr.get("segments"), list) else []
            if raw_segments:
                for index, item in enumerate(raw_segments):
                    if not isinstance(item, dict) or not isinstance(item.get("text"), str) or not item["text"].strip():
                        continue
                    start = item.get("start")
                    end = item.get("end")
                    start_ms = int(float(start) * 1000) if isinstance(start, (int, float)) else None
                    end_ms = int(float(end) * 1000) if isinstance(end, (int, float)) else None
                    if start_ms is not None and end_ms is not None and (start_ms < 0 or end_ms < start_ms):
                        continue
                    transcripts.append({"index": len(transcripts), "start_ms": start_ms, "end_ms": end_ms,
                                        "text": item["text"].strip(), "language": asr.get("language", "und"),
                                        "timing_status": "ASR_SEGMENT_TIMECODES" if start_ms is not None and end_ms is not None else "TIMECODE_UNAVAILABLE"})
            elif isinstance(asr.get("text"), str) and asr["text"].strip():
                transcripts.append({"index": 0, "start_ms": None, "end_ms": None, "text": asr["text"].strip(),
                                    "language": asr.get("language", "und"), "timing_status": "TIMECODE_UNAVAILABLE"})
    else:
        progress("5/6 ASR пропущен: локальный --asr-url не задан или в видео нет аудио.")
    progress("6/6 Сохранение manifest и узлов/связей локального графа знаний…")
    public_source = {k: v for k, v in source.items() if k != "absolute_path"}
    nodes, edges = _build_graph(public_source, frames, transcripts, observations, job_dir)
    graph = KnowledgeGraph(db_path)
    try:
        graph.commit_ingestion(public_source, nodes, edges)
    finally:
        graph.close()
    receipt = {
        "schema_version": "krypton.video-intelligence.receipt.v1",
        "source": public_source,
        "processing": {
            "ffmpeg": ffmpeg, "ffprobe": ffprobe, "requested_frame_interval_seconds": frame_interval,
            "actual_frame_interval_seconds": frames[0]["sampling_interval_seconds"],
            "keyframes": len(frames), "transcript_segments": len(transcripts),
            "visual_observations": len(observations), "raw_video_copied": False,
            "remote_processing": remote_vision,
        },
        "artifacts": {
            "keyframes_dir": str(frame_dir), "database": str(db_path),
            "hermes_handoff": str(job_dir / "hermes_video_request.md"),
        },
        "completed_at": utc_now(),
    }
    job_dir.mkdir(parents=True, exist_ok=True)
    (job_dir / "manifest.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2), encoding="utf-8")
    (job_dir / "knowledge_graph_bundle.json").write_text(json.dumps({
        "schema_version": "krypton.knowledge-graph-bundle.v1", "source": public_source,
        "nodes": nodes, "edges": edges,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    (job_dir / "hermes_video_request.md").write_text(
        build_hermes_handoff(selected, source_hash, selected.stat().st_size), encoding="utf-8"
    )
    return receipt
