from __future__ import annotations

import pytest

from inference_factory.laya.desk import LayaError, voice_filename_for_content_type


@pytest.mark.parametrize(
    ("content_type", "expected"),
    [
        ("audio/wav", "voice.wav"),
        ("audio/x-wav; codecs=1", "voice.wav"),
        ("audio/webm", "voice.webm"),
        ("audio/mpeg", "voice.mp3"),
        ("audio/ogg", "voice.ogg"),
        ("audio/mp4", "voice.m4a"),
        ("audio/flac", "voice.flac"),
        ("audio/aac", "voice.aac"),
    ],
)
def test_voice_filename_matches_audio_container(content_type: str, expected: str) -> None:
    assert voice_filename_for_content_type(content_type) == expected


def test_voice_filename_rejects_unknown_container() -> None:
    with pytest.raises(LayaError, match="unsupported audio content type"):
        voice_filename_for_content_type("audio/unknown")
