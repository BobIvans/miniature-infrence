"""Original-song text drafting through the configured local inference endpoint.

This produces an editable lyric and production brief only. Audio rendering is a
separate model/runtime capability and is never claimed to have run here.
"""
from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
from typing import Literal

from pydantic import Field, field_validator

from inference_factory.contracts.base import VersionedModel


class _RejectLocalRedirect(urllib.request.HTTPRedirectHandler):
    handler_order = 1

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError("redirects are forbidden for loopback-only inference")


def _open_local_request(request: urllib.request.Request):
    opener = urllib.request.build_opener(
        urllib.request.ProxyHandler({}),
        _RejectLocalRedirect(),
    )
    return opener.open(request, timeout=180)


class SongDraftRequest(VersionedModel):
    brief: str = Field(min_length=8, max_length=4000)
    language: Literal["ru", "en"]
    target_duration_seconds: int = Field(default=180, ge=30, le=600)
    mood: str = Field(default="hopeful", min_length=1, max_length=80)
    tempo_bpm: int = Field(default=100, ge=40, le=220)

    @field_validator("brief")
    @classmethod
    def _trim_brief(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("song brief cannot be blank")
        return value


class SongDraftResult(VersionedModel):
    schema_version: str = "laya.original-song-draft.v1"
    title: str = Field(min_length=1, max_length=160)
    language: Literal["ru", "en"]
    concept: str = Field(min_length=1, max_length=1000)
    lyrics: str = Field(min_length=1, max_length=16_000)
    song_structure: tuple[str, ...] = Field(min_length=3, max_length=16)
    production_brief: str = Field(min_length=1, max_length=4000)
    tempo_bpm: int = Field(ge=40, le=220)
    target_duration_seconds: int = Field(ge=30, le=600)
    originality_notice: str = (
        "Generated as a new draft; human review required before release."
    )
    audio_render_status: str = "NOT_RUN_NO_AUDIO_MODEL_CONFIGURED"
    publication_status: str = "DRAFT_ONLY"


def generate_original_song_draft(
    request: SongDraftRequest | dict,
    *,
    inference_url: str,
    model: str,
) -> SongDraftResult:
    """Ask the local LLM for a new lyric/production draft; no remote fallback."""
    spec = (
        request if isinstance(request, SongDraftRequest)
        else SongDraftRequest.model_validate(request)
    )
    parsed = urllib.parse.urlparse(inference_url)
    if (
        parsed.scheme != "http"
        or parsed.hostname not in {"127.0.0.1", "localhost", "::1"}
        or parsed.port is None
        or parsed.username
        or parsed.password
        or parsed.query
        or parsed.fragment
    ):
        raise ValueError("song drafting requires an explicit HTTP loopback inference URL")
    endpoint = inference_url.rstrip("/")
    endpoint += "/chat/completions" if endpoint.endswith("/v1") else "/v1/chat/completions"

    shape = {
        "title": "string",
        "language": spec.language,
        "concept": "string",
        "lyrics": "string with section labels",
        "song_structure": ["Intro", "Verse", "Chorus", "Outro"],
        "production_brief": "string",
        "tempo_bpm": spec.tempo_bpm,
        "target_duration_seconds": spec.target_duration_seconds,
    }
    system_prompt = (
        "Create a genuinely original song lyric and production brief. Do not copy "
        "or continue existing lyrics, melodies, recordings, or a named artist's "
        "distinctive style. Do not quote the user's source brief as lyrics unless "
        "they explicitly supplied it as their own original text. Keep language, "
        "meaning, structure and tempo consistent. Return ONLY JSON matching this "
        "shape: " + json.dumps(shape, ensure_ascii=False)
    )
    payload = {
        "model": model,
        "temperature": 0.7,
        "max_tokens": 5000,
        "response_format": {"type": "json_object"},
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": json.dumps(
                spec.model_dump(mode="json"), ensure_ascii=False
            )},
        ],
    }
    http_request = urllib.request.Request(
        endpoint,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with _open_local_request(http_request) as response:
            result = json.loads(response.read(4_000_000).decode("utf-8"))
    except (OSError, urllib.error.URLError, json.JSONDecodeError) as exc:
        raise ValueError(f"local song draft request failed: {exc}") from exc
    try:
        raw = result["choices"][0]["message"]["content"]
        candidate = json.loads(raw)
    except (KeyError, IndexError, TypeError, json.JSONDecodeError) as exc:
        raise ValueError("local model returned invalid song-draft JSON") from exc
    if not isinstance(candidate, dict):
        raise ValueError("local model song result must be an object")
    candidate["language"] = spec.language
    candidate["tempo_bpm"] = spec.tempo_bpm
    candidate["target_duration_seconds"] = spec.target_duration_seconds
    try:
        return SongDraftResult.model_validate(candidate)
    except Exception as exc:
        raise ValueError(f"local song draft failed schema validation: {exc}") from exc
