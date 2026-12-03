"""Explicit Windows microphone/system-output capture and local Laya transcription bridge."""
from __future__ import annotations

import argparse
import io
import json
import time
import urllib.error
import urllib.parse
import urllib.request
import wave
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

MAX_UPLOAD_BYTES = 20 * 1024 * 1024
DEFAULT_LAYA_URL = "http://127.0.0.1:8765/api/voice/transcribe"


class CaptureError(RuntimeError):
    """Capture or local transcription failed."""


def validate_laya_url(value: str) -> str:
    parsed = urllib.parse.urlparse(value)
    if (
        parsed.scheme != "http"
        or parsed.hostname not in {"127.0.0.1", "localhost", "::1"}
        or parsed.username is not None
        or parsed.password is not None
        or parsed.query
        or parsed.fragment
        or parsed.path != "/api/voice/transcribe"
    ):
        raise CaptureError("Laya URL must be a loopback /api/voice/transcribe endpoint")
    return value


def capture_wav(source: str, duration_seconds: int) -> tuple[bytes, dict[str, Any]]:
    try:
        import pyaudiowpatch as pyaudio
    except ImportError as exc:
        raise CaptureError(
            "Missing Windows audio adapter. Install it with: "
            "python -m pip install PyAudioWPatch"
        ) from exc

    if source not in {"microphone", "system"}:
        raise CaptureError("source must be microphone or system")
    if not 1 <= duration_seconds <= 120:
        raise CaptureError("duration must be between 1 and 120 seconds")

    audio_buffer = io.BytesIO()
    with pyaudio.PyAudio() as audio:
        try:
            device = (
                audio.get_default_wasapi_loopback()
                if source == "system"
                else audio.get_default_input_device_info()
            )
        except OSError as exc:
            raise CaptureError(f"Cannot open the selected {source} audio device: {exc}") from exc

        channels = min(2, int(device.get("maxInputChannels", 0)))
        sample_rate = int(device.get("defaultSampleRate", 0))
        device_index = int(device["index"])
        if channels < 1 or sample_rate < 8000:
            raise CaptureError("Selected audio device has no supported input channels/rate")

        max_seconds = (MAX_UPLOAD_BYTES - 1024 * 1024) // (sample_rate * channels * 2)
        if duration_seconds > max_seconds:
            raise CaptureError(
                f"Selected device allows at most {max_seconds}s per clip under the 20 MiB limit"
            )

        print(
            f"Capture source: {source} | device: {device.get('name', 'default')} | "
            f"{sample_rate} Hz | {channels} channel(s)"
        )
        print(f"Recording for up to {duration_seconds}s. Press Ctrl+C to stop early.")

        with wave.open(audio_buffer, "wb") as wav_file:
            wav_file.setnchannels(channels)
            wav_file.setsampwidth(pyaudio.get_sample_size(pyaudio.paInt16))
            wav_file.setframerate(sample_rate)

            def on_audio(data: bytes, frame_count: int, time_info: dict, status: int):
                wav_file.writeframesraw(data)
                return (None, pyaudio.paContinue)

            try:
                with audio.open(
                    format=pyaudio.paInt16,
                    channels=channels,
                    rate=sample_rate,
                    input=True,
                    input_device_index=device_index,
                    frames_per_buffer=1024,
                    stream_callback=on_audio,
                ):
                    deadline = time.monotonic() + duration_seconds
                    while time.monotonic() < deadline:
                        time.sleep(min(0.25, max(0.0, deadline - time.monotonic())))
            except KeyboardInterrupt:
                print("\nStop requested; finalizing the captured clip.")

        payload = audio_buffer.getvalue()

    if len(payload) < 48:
        raise CaptureError("No audio frames were captured")
    if len(payload) > MAX_UPLOAD_BYTES:
        raise CaptureError("Captured WAV exceeds Laya's 20 MiB upload limit")
    return payload, {
        "source": source,
        "device": str(device.get("name", "default")),
        "sample_rate": sample_rate,
        "channels": channels,
        "bytes": len(payload),
    }


class _RejectRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise CaptureError("redirects are forbidden for local Laya uploads")


def transcribe_with_laya(audio_bytes: bytes, laya_url: str) -> dict[str, Any]:
    endpoint = validate_laya_url(laya_url)
    request = urllib.request.Request(
        endpoint,
        data=audio_bytes,
        headers={"Content-Type": "audio/wav", "Accept": "application/json"},
        method="POST",
    )
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), _RejectRedirect())
    try:
        with opener.open(request, timeout=300) as response:
            result = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read(4096).decode("utf-8", errors="replace")
        raise CaptureError(f"Laya returned HTTP {exc.code}: {detail}") from exc
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        raise CaptureError(f"Cannot reach local Laya/STT service: {exc}") from exc
    if not isinstance(result, dict) or not isinstance(result.get("transcript"), str):
        raise CaptureError("Laya response did not contain a transcript")
    return result


def save_transcript(transcript: str, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    target = output_dir / f"pc-capture-{stamp}.txt"
    target.write_text(transcript.rstrip() + "\n", encoding="utf-8")
    return target


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Capture one explicitly approved Windows audio clip and transcribe it with local Laya."
    )
    parser.add_argument("--source", choices=("microphone", "system"), default="microphone")
    parser.add_argument("--duration", type=int, default=45, help="clip length, 1..120 seconds")
    parser.add_argument("--laya-url", default=DEFAULT_LAYA_URL)
    parser.add_argument("--output-dir", default="artifacts/laya-desk/transcripts")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        validate_laya_url(args.laya_url)
        scope = (
            "the default microphone input"
            if args.source == "microphone"
            else "all audio playing through the default Windows output device"
        )
        print(f"Consent scope: {scope}. Raw audio will be sent only to local Laya.")
        if input("Type RECORD to start this one clip: ").strip() != "RECORD":
            print("Cancelled; no audio was captured.")
            return 2

        audio_bytes, metadata = capture_wav(args.source, args.duration)
        print(f"Captured {metadata['bytes']} bytes. Sending to local Laya for transcription…")
        result = transcribe_with_laya(audio_bytes, args.laya_url)
        transcript = result["transcript"]
        output = save_transcript(transcript, Path(args.output_dir))
        document = result.get("document") or {}
        print(f"Transcript saved: {output}")
        print(f"Source SHA-256: {document.get('source_sha256', 'unavailable')}")
        print(f"Laya artifact: {result.get('artifact_id', 'unavailable')}")
        print("\n--- TRANSCRIPT ---\n" + transcript)
        return 0
    except (CaptureError, OSError, ValueError) as exc:
        print(f"ERROR: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
