from __future__ import annotations

import pytest

from inference_factory.laya.pc_capture import CaptureError, save_transcript, validate_laya_url
from inference_factory.laya.stt_server import LocalSTTError, parse_audio_multipart


def test_laya_url_must_be_loopback_transcription_endpoint() -> None:
    assert validate_laya_url("http://127.0.0.1:8765/api/voice/transcribe")
    for value in (
        "https://127.0.0.1:8765/api/voice/transcribe",
        "http://example.com/api/voice/transcribe",
        "http://127.0.0.1:8765/other",
        "http://user:pass@127.0.0.1:8765/api/voice/transcribe",
        "http://127.0.0.1:8765/api/voice/transcribe?token=x",
    ):
        with pytest.raises(CaptureError):
            validate_laya_url(value)


def test_save_transcript_writes_only_text(tmp_path) -> None:
    target = save_transcript("hello\nworld", tmp_path)
    assert target.read_text(encoding="utf-8") == "hello\nworld\n"
    assert target.suffix == ".txt"


def test_parse_audio_multipart_extracts_wav_and_language() -> None:
    boundary = "laya-test-boundary"
    body = (
        f"--{boundary}\r\n"
        'Content-Disposition: form-data; name="model"\r\n\r\nwhisper\r\n'
        f"--{boundary}\r\n"
        'Content-Disposition: form-data; name="language"\r\n\r\nen\r\n'
        f"--{boundary}\r\n"
        'Content-Disposition: form-data; name="file"; filename="voice.wav"\r\n'
        "Content-Type: audio/wav\r\n\r\n"
    ).encode() + b"RIFFfake-wav-data\r\n" + f"--{boundary}--\r\n".encode()
    suffix, audio, language = parse_audio_multipart(
        f"multipart/form-data; boundary={boundary}",
        body,
    )
    assert suffix == ".wav"
    assert audio.startswith(b"RIFF")
    assert language == "en"


def test_parse_audio_multipart_rejects_unsupported_extension() -> None:
    boundary = "laya-test-boundary"
    body = (
        f"--{boundary}\r\n"
        'Content-Disposition: form-data; name="file"; filename="voice.exe"\r\n\r\n'
        "not-audio\r\n"
        f"--{boundary}--\r\n"
    ).encode()
    with pytest.raises(LocalSTTError, match="unsupported audio extension"):
        parse_audio_multipart(f"multipart/form-data; boundary={boundary}", body)
