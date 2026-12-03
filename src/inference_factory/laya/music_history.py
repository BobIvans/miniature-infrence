"""Consent-bound selected-tab music samples and metadata-only local history.

Raw samples are decoded/fingerprinted in a temporary directory and never written
to the EventStore. AcoustID lookup is disabled unless the user configures an API
key; when enabled, only the Chromaprint fingerprint and duration are sent.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit, urlunsplit

MAX_SAMPLE_BYTES = 5 * 1024 * 1024
MAX_SAMPLE_SECONDS = 12
_ALLOWED_AUDIO_TYPES = {
    "audio/webm": ".webm",
    "audio/ogg": ".ogg",
    "audio/mp4": ".m4a",
    "audio/wav": ".wav",
    "audio/x-wav": ".wav",
}
_SESSION_RE = re.compile(r"^[A-Za-z0-9._-]{8,80}$")


class MusicHistoryError(ValueError):
    """Invalid or unsafe selected-tab music sample."""


def sanitize_source_url(value: str) -> str:
    """Keep the page identity but discard query strings, fragments and credentials."""
    if not isinstance(value, str) or len(value) > 4096:
        raise MusicHistoryError("source URL is missing or oversized")
    parsed = urlsplit(value.strip())
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        raise MusicHistoryError("source URL must be an HTTP(S) page")
    if parsed.username or parsed.password:
        raise MusicHistoryError("source URL must not contain credentials")
    host = parsed.hostname.lower()
    if parsed.port:
        host = f"{host}:{parsed.port}"
    return urlunsplit((parsed.scheme, host, parsed.path[:2048], "", ""))


def _decode_header(value: str | None, *, limit: int, field: str) -> str:
    if not value:
        return ""
    try:
        decoded = urllib.parse.unquote(value, errors="strict")
    except (UnicodeDecodeError, ValueError) as exc:
        raise MusicHistoryError(f"{field} header is invalid") from exc
    if len(decoded) > limit or any(ord(ch) < 32 for ch in decoded):
        raise MusicHistoryError(f"{field} is invalid or oversized")
    return decoded


def _run_fingerprint(
    audio: bytes, content_type: str, *, ffmpeg: str, fpcalc: str
) -> tuple[str, int]:
    if not shutil.which(ffmpeg):
        raise MusicHistoryError("FFmpeg is required for local sample decoding")
    if not shutil.which(fpcalc):
        raise MusicHistoryError("Chromaprint fpcalc is not installed")
    suffix = _ALLOWED_AUDIO_TYPES[content_type]
    with tempfile.TemporaryDirectory(prefix="laya-music-") as directory:
        root = Path(directory)
        source = root / ("sample" + suffix)
        wav = root / "sample.wav"
        source.write_bytes(audio)
        decode = [
            ffmpeg, "-nostdin", "-hide_banner", "-loglevel", "error", "-y",
            "-protocol_whitelist", "file,pipe,data", "-i", str(source),
            "-t", str(MAX_SAMPLE_SECONDS), "-vn", "-ac", "1", "-ar", "11025",
            "-f", "wav", str(wav),
        ]
        try:
            subprocess.run(decode, check=True, capture_output=True, timeout=30)
            result = subprocess.run(
                [fpcalc, "-json", "-length", str(MAX_SAMPLE_SECONDS), str(wav)],
                check=True, capture_output=True, text=True, timeout=30,
            )
            payload = json.loads(result.stdout)
        except (OSError, subprocess.SubprocessError, json.JSONDecodeError) as exc:
            detail = getattr(exc, "stderr", b"")
            if isinstance(detail, bytes):
                detail = detail.decode("utf-8", "replace")
            raise MusicHistoryError(
                f"local Chromaprint generation failed: {str(detail)[:300] or type(exc).__name__}"
            ) from exc
    fingerprint = payload.get("fingerprint")
    duration = payload.get("duration")
    if not isinstance(fingerprint, str) or not fingerprint or len(fingerprint) > 10000:
        raise MusicHistoryError("fpcalc returned no valid fingerprint")
    if not isinstance(duration, (int, float)) or not 1 <= int(duration) <= MAX_SAMPLE_SECONDS + 2:
        raise MusicHistoryError("fpcalc returned an invalid sample duration")
    return fingerprint, int(duration)


def _lookup_acoustid(
    fingerprint: str, duration: int, *, api_key: str
) -> dict[str, Any]:
    """Send only a fingerprint and duration to AcoustID after explicit configuration."""
    form = urllib.parse.urlencode({
        "client": api_key,
        "duration": str(duration),
        "fingerprint": fingerprint,
        "meta": "recordings",
        "format": "json",
    }).encode("ascii")
    request = urllib.request.Request(
        "https://api.acoustid.org/v2/lookup",
        data=form,
        headers={
            "Content-Type": "application/x-www-form-urlencoded",
            "Accept": "application/json",
            "User-Agent": "Miniature-Laya/1.0",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=12) as response:
            payload = json.loads(response.read(1_000_000).decode("utf-8"))
    except (OSError, urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        raise MusicHistoryError(f"AcoustID lookup failed: {type(exc).__name__}") from exc
    if not isinstance(payload, dict) or payload.get("status") != "ok":
        raise MusicHistoryError("AcoustID returned an unsuccessful response")
    matches = payload.get("results")
    if not isinstance(matches, list):
        return {"status": "NO_MATCH"}
    ranked = sorted(
        (item for item in matches if isinstance(item, dict)),
        key=lambda item: float(item.get("score", 0) or 0),
        reverse=True,
    )
    if not ranked:
        return {"status": "NO_MATCH"}
    best = ranked[0]
    score = float(best.get("score", 0) or 0)
    recordings = best.get("recordings") or []
    recording = next((item for item in recordings if isinstance(item, dict)), {})
    artists = recording.get("artists") or []
    artist_names = [
        item.get("name") for item in artists
        if isinstance(item, dict) and isinstance(item.get("name"), str)
    ]
    title = recording.get("title")
    if score < 0.65 or not isinstance(title, str) or not title.strip():
        return {"status": "LOW_CONFIDENCE_OR_NO_MATCH", "confidence": score}
    return {
        "status": "MATCHED",
        "confidence": score,
        "track_title": title[:240],
        "artist": ", ".join(artist_names)[:240],
        "recording_id": str(recording.get("id", ""))[:128],
    }


def identify_music_sample(
    *,
    audio: bytes,
    content_type: str,
    source_url: str,
    source_title: str,
    session_id: str,
    clip_index: int,
    store: Any,
    repo_sha: str,
    ffmpeg: str = "ffmpeg",
    fpcalc: str = "fpcalc",
    acoustid_api_key: str | None = None,
    captured_at: str | None = None,
) -> dict[str, Any]:
    """Fingerprint one selected-tab sample, optionally identify it, and save metadata only."""
    if content_type not in _ALLOWED_AUDIO_TYPES:
        raise MusicHistoryError("unsupported audio content type")
    if not isinstance(audio, bytes) or not 1 <= len(audio) <= MAX_SAMPLE_BYTES:
        raise MusicHistoryError("audio sample must be 1 byte..5 MB")
    if not _SESSION_RE.fullmatch(session_id or ""):
        raise MusicHistoryError("invalid capture session ID")
    if not 0 <= int(clip_index) <= 100000:
        raise MusicHistoryError("invalid sample index")
    url = sanitize_source_url(source_url)
    title = source_title.strip()[:240]
    timestamp = captured_at or datetime.now(timezone.utc).isoformat()
    fingerprint = None
    duration = None
    recognition: dict[str, Any] = {"status": "CAPTURED_NOT_IDENTIFIED"}

    try:
        fingerprint, duration = _run_fingerprint(
            audio, content_type, ffmpeg=ffmpeg, fpcalc=fpcalc
        )
        if acoustid_api_key:
            recognition = _lookup_acoustid(
                fingerprint, duration, api_key=acoustid_api_key
            )
        else:
            recognition = {"status": "FINGERPRINT_READY_NO_PROVIDER"}
    except MusicHistoryError as exc:
        recognition = {
            "status": "IDENTIFICATION_UNAVAILABLE",
            "reason": str(exc)[:240],
        }

    payload = {
        "schema_version": "laya.song-history-event.v1",
        "captured_at": timestamp,
        "source_url": url,
        "source_title": title,
        "track_title": recognition.get("track_title"),
        "artist": recognition.get("artist"),
        "recording_id": recognition.get("recording_id"),
        "provider": "acoustid" if acoustid_api_key and fingerprint else "none",
        "confidence": recognition.get("confidence"),
        "recognition_status": recognition["status"],
        "fingerprint": fingerprint,
        "fingerprint_duration_seconds": duration,
        "raw_audio_retained": False,
        "capture_session_id": session_id,
        "clip_index": int(clip_index),
    }
    event_id, created = store.append(
        type="music_track_sample",
        actor="laya.chrome_tab_capture",
        payload=payload,
        repo_sha=repo_sha,
        idempotency_key=f"laya-music:{session_id}:{int(clip_index)}",
    )
    return {"event_id": event_id, "created": created, **payload}
