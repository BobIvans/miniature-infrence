import pytest

from inference_factory.laya.music import (
    SongDraftRequest,
    SongDraftResult,
    generate_original_song_draft,
)


def test_song_request_requires_a_nonempty_brief_and_bounded_tempo():
    request = SongDraftRequest(
        brief="Оригинальная песня о ночном городе и будущем.",
        language="ru",
        tempo_bpm=104,
        target_duration_seconds=180,
    )
    assert request.language == "ru"
    assert request.tempo_bpm == 104

    with pytest.raises(Exception):
        SongDraftRequest(brief=" ", language="ru")
    with pytest.raises(Exception):
        SongDraftRequest(
            brief="Create an original song.",
            language="en",
            tempo_bpm=300,
        )


def test_song_draft_schema_never_claims_audio_or_publication():
    draft = SongDraftResult(
        title="Новый свет",
        language="ru",
        concept="Надежда и технологии.",
        lyrics="[Куплет]\nИдём вперёд.\n[Припев]\nНовый свет.",
        song_structure=("Intro", "Verse", "Chorus", "Outro"),
        production_brief="Original electronic pop; no reference-track copying.",
        tempo_bpm=104,
        target_duration_seconds=180,
    )
    assert draft.audio_render_status == "NOT_RUN_NO_AUDIO_MODEL_CONFIGURED"
    assert draft.publication_status == "DRAFT_ONLY"


@pytest.mark.parametrize("endpoint", [
    "https://api.example.com/v1",
    "http://192.168.1.10:8000/v1",
    "http://localhost:8000/v1?token=secret",
    "http://user:pass@127.0.0.1:8000/v1",
])
def test_song_draft_rejects_non_loopback_or_credential_endpoints(endpoint):
    request = SongDraftRequest(
        brief="Create a new original song about programming.",
        language="en",
    )
    with pytest.raises(ValueError, match="loopback"):
        generate_original_song_draft(
            request,
            inference_url=endpoint,
            model="local-model",
        )
