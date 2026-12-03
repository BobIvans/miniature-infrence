"""Local OpenAI-compatible faster-whisper endpoint for Laya Desk."""
from __future__ import annotations

import argparse
import json
import tempfile
import threading
from email import policy
from email.parser import BytesParser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

MAX_AUDIO_BYTES = 20 * 1024 * 1024
ALLOWED_SUFFIXES = {".wav", ".mp3", ".m4a", ".webm", ".ogg", ".flac", ".mp4"}
LOOPBACK_HOSTS = {"127.0.0.1", "localhost", "::1"}


class LocalSTTError(ValueError):
    """Invalid local transcription request."""


def parse_audio_multipart(content_type: str, body: bytes) -> tuple[str, bytes, str | None]:
    if not content_type.lower().startswith("multipart/form-data;"):
        raise LocalSTTError("expected multipart/form-data")
    envelope = (
        f"Content-Type: {content_type}\r\nMIME-Version: 1.0\r\n\r\n".encode("ascii")
        + body
    )
    message = BytesParser(policy=policy.default).parsebytes(envelope)
    if not message.is_multipart():
        raise LocalSTTError("malformed multipart request")

    audio_name: str | None = None
    audio_bytes: bytes | None = None
    language: str | None = None
    for part in message.iter_parts():
        field_name = part.get_param("name", header="content-disposition")
        payload = part.get_payload(decode=True) or b""
        if field_name == "file":
            supplied_name = (part.get_filename() or "audio.wav").replace("\\", "/")
            audio_name = supplied_name.rsplit("/", 1)[-1]
            audio_bytes = payload
        elif field_name == "language":
            candidate = payload.decode("utf-8", errors="strict").strip().lower()
            if candidate in {"en", "ru", "lv"}:
                language = candidate

    if not audio_name or not audio_bytes:
        raise LocalSTTError("multipart request must include a non-empty file field")
    if len(audio_bytes) > MAX_AUDIO_BYTES:
        raise LocalSTTError("audio exceeds 20 MiB")
    suffix = Path(audio_name).suffix.lower()
    if suffix not in ALLOWED_SUFFIXES:
        raise LocalSTTError(f"unsupported audio extension: {suffix or '(none)'}")
    return suffix, audio_bytes, language


class LocalWhisper:
    def __init__(self, model_size: str, device: str, compute_type: str, download_root: str | None):
        try:
            from faster_whisper import WhisperModel
        except ImportError as exc:
            raise RuntimeError(
                "faster-whisper is missing; install it with: python -m pip install faster-whisper"
            ) from exc
        self.model_size = model_size
        self.model = WhisperModel(
            model_size,
            device=device,
            compute_type=compute_type,
            download_root=download_root,
        )
        self.lock = threading.Lock()

    def transcribe(self, suffix: str, audio_bytes: bytes, language: str | None) -> dict[str, Any]:
        temp_path: str | None = None
        try:
            with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as handle:
                handle.write(audio_bytes)
                temp_path = handle.name
            with self.lock:
                segments, info = self.model.transcribe(
                    temp_path,
                    language=language,
                    beam_size=5,
                    vad_filter=True,
                )
                rows = [
                    {"start": float(segment.start), "end": float(segment.end), "text": segment.text}
                    for segment in segments
                ]
            return {
                "task": "transcribe",
                "language": info.language,
                "duration": float(info.duration),
                "text": "".join(row["text"] for row in rows).strip(),
                "segments": rows,
            }
        finally:
            if temp_path:
                Path(temp_path).unlink(missing_ok=True)


class STTHandler(BaseHTTPRequestHandler):
    server_version = "LayaLocalSTT/1"

    def log_message(self, fmt: str, *args: Any) -> None:
        return

    def _json(self, status: int, value: dict[str, Any]) -> None:
        data = json.dumps(value, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(data)

    def _is_loopback_host(self) -> bool:
        host = (self.headers.get("Host") or "").split(":")[0].strip("[]").lower()
        return host in LOOPBACK_HOSTS

    def do_GET(self) -> None:
        if not self._is_loopback_host():
            self._json(403, {"error": "loopback Host header required"})
            return
        if urlparse(self.path).path == "/health":
            self._json(200, {"status": "ready", "model": self.server.model_size})
        else:
            self._json(404, {"error": "not found"})

    def do_POST(self) -> None:
        if not self._is_loopback_host():
            self._json(403, {"error": "loopback Host header required"})
            return
        if urlparse(self.path).path != "/v1/audio/transcriptions":
            self._json(404, {"error": "not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length < 1 or length > MAX_AUDIO_BYTES + 1024 * 1024:
                raise LocalSTTError("request body is empty or exceeds the upload limit")
            body = self.rfile.read(length)
            if len(body) != length:
                raise LocalSTTError("request ended before Content-Length")
            suffix, audio, language = parse_audio_multipart(
                self.headers.get("Content-Type", ""),
                body,
            )
            result = self.server.whisper.transcribe(suffix, audio, language)
            self._json(200, result)
        except (LocalSTTError, ValueError) as exc:
            self._json(400, {"error": str(exc)})
        except Exception as exc:  # noqa: BLE001
            self._json(500, {"error": f"local inference failed: {type(exc).__name__}"})


class LocalSTTServer(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True

    def __init__(self, address: tuple[str, int], whisper: LocalWhisper):
        super().__init__(address, STTHandler)
        self.whisper = whisper
        self.model_size = whisper.model_size


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Local-only faster-whisper endpoint for Laya Desk")
    parser.add_argument("--host", default="127.0.0.1", choices=("127.0.0.1", "localhost"))
    parser.add_argument("--port", type=int, default=8001)
    parser.add_argument("--model", default="base", choices=("tiny", "base", "small", "medium"))
    parser.add_argument("--device", default="cpu", choices=("cpu", "cuda"))
    parser.add_argument("--compute-type", default="int8")
    parser.add_argument("--download-root", default=".cache/laya-whisper")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if not 1 <= args.port <= 65535:
        raise SystemExit("port must be between 1 and 65535")
    print(
        f"Loading faster-whisper model={args.model} device={args.device} "
        f"compute_type={args.compute_type}; first run may download model weights."
    )
    whisper = LocalWhisper(args.model, args.device, args.compute_type, args.download_root)
    server = LocalSTTServer((args.host, args.port), whisper)
    print(f"Laya local STT ready at http://{args.host}:{args.port}/v1/audio/transcriptions")
    try:
        server.serve_forever(poll_interval=0.5)
    except KeyboardInterrupt:
        print("\nStopping local STT.")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
