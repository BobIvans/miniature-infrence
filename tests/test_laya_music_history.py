from __future__ import annotations

import pytest

from inference_factory.ledger.store import EventStore
from inference_factory.laya import music_history


def test_source_url_history_discards_query_fragment_and_credentials():
    assert music_history.sanitize_source_url(
        "https://www.youtube.com/watch?v=secret&list=private#t=23"
    ) == "https://www.youtube.com/watch"
    with pytest.raises(music_history.MusicHistoryError):
        music_history.sanitize_source_url("file:///private/song.mp3")
    with pytest.raises(music_history.MusicHistoryError):
        music_history.sanitize_source_url("https://user:pass@example.com/watch")


def test_failed_local_fingerprint_still_records_honest_metadata_only_event(monkeypatch, tmp_path):
    store = EventStore(tmp_path / "history.sqlite3")

    def unavailable(*args, **kwargs):
        raise music_history.MusicHistoryError("fpcalc is not installed")

    monkeypatch.setattr(music_history, "_run_fingerprint", unavailable)
    audio = b"example-tab-audio-bytes-that-must-not-be-persisted"
    try:
        result = music_history.identify_music_sample(
            audio=audio,
            content_type="audio/webm",
            source_url="https://music.example/watch?id=secret",
            source_title="Selected tab",
            session_id="session-12345678",
            clip_index=0,
            store=store,
            repo_sha="a" * 40,
        )

        assert result["recognition_status"] == "IDENTIFICATION_UNAVAILABLE"
        assert result["raw_audio_retained"] is False
        assert result["source_url"] == "https://music.example/watch"
        assert result["fingerprint"] is None
        assert result["created"] is True

        event = store.events_by_type("music_track_sample")[0]
        assert event.payload["raw_audio_retained"] is False
        assert "audio" not in event.payload
        assert audio.decode("ascii") not in str(event.payload)

        repeated = music_history.identify_music_sample(
            audio=audio,
            content_type="audio/webm",
            source_url="https://music.example/watch?id=secret",
            source_title="Selected tab",
            session_id="session-12345678",
            clip_index=0,
            store=store,
            repo_sha="a" * 40,
        )
        assert repeated["event_id"] == result["event_id"]
        assert repeated["created"] is False
        assert len(store.events_by_type("music_track_sample")) == 1
    finally:
        store.close()


def test_acoustid_is_opt_in_and_track_confidence_is_source_anchored(monkeypatch, tmp_path):
    store = EventStore(tmp_path / "history.sqlite3")
    calls = []

    monkeypatch.setattr(
        music_history,
        "_run_fingerprint",
        lambda *args, **kwargs: ("chromaprint-value", 12),
    )

    def lookup(fingerprint, duration, *, api_key):
        calls.append((fingerprint, duration, api_key))
        return {
            "status": "MATCHED",
            "confidence": 0.91,
            "track_title": "Example track",
            "artist": "Example artist",
            "recording_id": "recording-123",
        }

    monkeypatch.setattr(music_history, "_lookup_acoustid", lookup)
    try:
        result = music_history.identify_music_sample(
            audio=b"temporary-sample",
            content_type="audio/wav",
            source_url="https://music.example/track/1",
            source_title="Music page",
            session_id="session-12345679",
            clip_index=1,
            store=store,
            repo_sha="b" * 40,
            acoustid_api_key="explicit-test-key",
        )
        assert calls == [("chromaprint-value", 12, "explicit-test-key")]
        assert result["recognition_status"] == "MATCHED"
        assert result["track_title"] == "Example track"
        assert result["confidence"] == 0.91
        assert result["raw_audio_retained"] is False
    finally:
        store.close()


def test_unsupported_content_type_does_not_create_history(monkeypatch, tmp_path):
    store = EventStore(tmp_path / "history.sqlite3")
    try:
        with pytest.raises(music_history.MusicHistoryError, match="unsupported"):
            music_history.identify_music_sample(
                audio=b"x",
                content_type="application/octet-stream",
                source_url="https://music.example/",
                source_title="",
                session_id="session-12345678",
                clip_index=0,
                store=store,
                repo_sha="c" * 40,
            )
        assert store.events_by_type("music_track_sample") == []
    finally:
        store.close()
