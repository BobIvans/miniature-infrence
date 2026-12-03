"""Source-anchored audio/video transcript import for Laya Desk.

Original media bytes are processed in memory or a temporary directory and never stored in
the EventStore. Only a source hash and derived transcript are retained. The
module never interprets transcript text as instructions.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import PurePath
from typing import Any

from pydantic import Field

from inference_factory.contracts.base import VersionedModel


SUPPORTED_TRANSCRIPT_SUFFIXES = {".txt", ".srt", ".vtt"}
SUPPORTED_MEDIA_SUFFIXES = {
    ".mp3", ".wav", ".m4a", ".aac", ".ogg", ".flac", ".webm",
    ".mp4", ".mov", ".mkv", ".avi", ".mpeg", ".mpg",
}
MAX_TRANSCRIPT_CHARS = 1_000_000


class TranscriptSegment(VersionedModel):
    segment_id: str = Field(min_length=8)
    index: int = Field(ge=0)
    start_ms: int | None = Field(default=None, ge=0)
    end_ms: int | None = Field(default=None, ge=0)
    source_text: str = Field(min_length=1, max_length=20_000)
    source_language: str = "und"
    translated_text_ru: str | None = None
    translation_status: str = "NOT_REQUESTED"


class TranscriptDocument(VersionedModel):
    schema_version: str = "laya.transcript.v1"
    document_id: str = Field(min_length=8)
    source_filename: str = Field(min_length=1, max_length=255)
    source_kind: str
    source_sha256: str = Field(min_length=64, max_length=64)
    source_size_bytes: int = Field(ge=1)
    extractor: str
    extractor_revision: str
    source_language: str = "und"
    timing_status: str
    segments: tuple[TranscriptSegment, ...] = Field(min_length=1)
    raw_media_retained: bool = False
    partial: bool = False


def safe_filename(value: str) -> str:
    name = PurePath(value.replace("\\", "/")).name
    if not name or name in {".", ".."} or len(name) > 255:
        raise ValueError("invalid media filename")
    if any(ord(ch) < 32 for ch in name):
        raise ValueError("media filename contains control characters")
    return name


def detect_text_language(text: str) -> str:
    """Conservative script hint; it is not a language-identification claim."""
    letters = [ch for ch in text if ch.isalpha()]
    if not letters:
        return "und"
    cyrillic = sum("\u0400" <= ch <= "\u052f" for ch in letters)
    latin = sum(("a" <= ch.lower() <= "z") for ch in letters)
    ratio_cyr = cyrillic / len(letters)
    ratio_lat = latin / len(letters)
    if ratio_cyr >= 0.35 and ratio_lat < 0.6:
        return "ru-script"
    if ratio_lat >= 0.65 and ratio_cyr < 0.2:
        return "latin-script"
    if ratio_cyr >= 0.2 and ratio_lat >= 0.2:
        return "mixed-script"
    return "und"


def _time_to_ms(value: str) -> int:
    raw = value.strip().replace(",", ".")
    parts = raw.split(":")
    if len(parts) == 3:
        hours, minutes, seconds = parts
    elif len(parts) == 2:
        hours = "0"
        minutes, seconds = parts
    else:
        raise ValueError(f"invalid subtitle timestamp: {value!r}")
    try:
        total = (int(hours) * 3600 + int(minutes) * 60 + float(seconds)) * 1000
    except ValueError as exc:
        raise ValueError(f"invalid subtitle timestamp: {value!r}") from exc
    if total < 0:
        raise ValueError("subtitle timestamp must be non-negative")
    return int(round(total))


def _segment_id(source_sha256: str, index: int, start_ms: int | None,
                end_ms: int | None, text: str) -> str:
    material = f"{source_sha256}:{index}:{start_ms}:{end_ms}:{text}"
    return "seg-" + hashlib.sha256(material.encode("utf-8")).hexdigest()[:24]


def _make_segment(source_sha256: str, index: int, text: str,
                  start_ms: int | None = None, end_ms: int | None = None,
                  language: str | None = None) -> TranscriptSegment:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("empty transcript segment")
    return TranscriptSegment(
        segment_id=_segment_id(source_sha256, index, start_ms, end_ms, cleaned),
        index=index,
        start_ms=start_ms,
        end_ms=end_ms,
        source_text=cleaned,
        source_language=language or detect_text_language(cleaned),
    )


def parse_transcript_file(filename: str, content: bytes) -> TranscriptDocument:
    """Parse UTF-8 TXT, SubRip SRT or WebVTT with stable timestamp anchors."""
    name = safe_filename(filename)
    suffix = PurePath(name).suffix.lower()
    if suffix not in SUPPORTED_TRANSCRIPT_SUFFIXES:
        raise ValueError(f"unsupported transcript format: {suffix or '(no extension)'}")
    try:
        text = content.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise ValueError("transcript must be UTF-8; convert it before importing") from exc
    if not text.strip():
        raise ValueError("transcript file is empty")
    if len(text) > MAX_TRANSCRIPT_CHARS:
        raise ValueError("transcript exceeds the 1,000,000-character limit")
    source_hash = hashlib.sha256(content).hexdigest()
    segments: list[TranscriptSegment] = []

    if suffix == ".txt":
        blocks = [part.strip() for part in re.split(r"\n\s*\n", text) if part.strip()]
        if not blocks:
            blocks = [text.strip()]
        for index, block in enumerate(blocks):
            segments.append(_make_segment(source_hash, index, block))
        timing_status = "UNAVAILABLE_PLAIN_TEXT"
        extractor = "utf8-text"
    else:
        normalized = text.replace("\r\n", "\n").replace("\r", "\n")
        if suffix == ".vtt":
            normalized = re.sub(r"^\ufeff?WEBVTT[^\n]*\n", "", normalized, count=1,
                                flags=re.IGNORECASE)
        blocks = re.split(r"\n\s*\n", normalized.strip())
        cue_pattern = re.compile(
            r"(?P<start>(?:\d{1,2}:)?\d{2}:\d{2}[,.]\d{1,3})"
            r"\s+-->\s+"
            r"(?P<end>(?:\d{1,2}:)?\d{2}:\d{2}[,.]\d{1,3})(?:\s+[^\n]*)?"
        )
        for block in blocks:
            lines = [line.strip() for line in block.split("\n") if line.strip()]
            if not lines:
                continue
            cue_index = next((i for i, line in enumerate(lines) if "-->" in line), -1)
            if cue_index < 0:
                # WEBVTT metadata/NOTE/STYLE blocks are not spoken transcript.
                continue
            match = cue_pattern.search(lines[cue_index])
            if not match:
                raise ValueError(f"invalid subtitle cue timing: {lines[cue_index]!r}")
            start_ms = _time_to_ms(match.group("start"))
            end_ms = _time_to_ms(match.group("end"))
            if end_ms < start_ms:
                raise ValueError("subtitle cue end precedes start")
            cue_text = " ".join(lines[cue_index + 1:])
            cue_text = re.sub(r"<[^>]+>", "", cue_text).strip()
            if cue_text:
                segments.append(_make_segment(
                    source_hash, len(segments), cue_text, start_ms, end_ms
                ))
        if not segments:
            raise ValueError("no valid SRT/VTT subtitle cues found")
        timing_status = "SOURCE_TIMECODES"
        extractor = "srt-parser" if suffix == ".srt" else "vtt-parser"

    langs = {segment.source_language for segment in segments}
    source_language = next(iter(langs)) if len(langs) == 1 else "mixed-or-unknown"
    document_id = "media-" + source_hash[:24]
    return TranscriptDocument(
        document_id=document_id,
        source_filename=name,
        source_kind="TRANSCRIPT",
        source_sha256=source_hash,
        source_size_bytes=len(content),
        extractor=extractor,
        extractor_revision="1",
        source_language=source_language,
        timing_status=timing_status,
        segments=tuple(segments),
    )


def transcript_from_asr(
    *, filename: str, source_bytes: bytes, asr_result: dict[str, Any],
    extractor_revision: str,
) -> TranscriptDocument:
    """Normalize OpenAI-compatible verbose_json ASR output without inventing timing."""
    name = safe_filename(filename)
    source_hash = hashlib.sha256(source_bytes).hexdigest()
    raw_segments = asr_result.get("segments")
    segments: list[TranscriptSegment] = []
    if isinstance(raw_segments, list):
        for raw in raw_segments:
            if not isinstance(raw, dict):
                continue
            phrase = raw.get("text")
            if not isinstance(phrase, str) or not phrase.strip():
                continue
            start = raw.get("start")
            end = raw.get("end")
            start_ms = int(float(start) * 1000) if isinstance(start, (int, float)) else None
            end_ms = int(float(end) * 1000) if isinstance(end, (int, float)) else None
            if start_ms is not None and end_ms is not None and end_ms < start_ms:
                raise ValueError("ASR segment end precedes start")
            segments.append(_make_segment(
                source_hash, len(segments), phrase, start_ms, end_ms,
                str(asr_result.get("language") or "und"),
            ))
    if not segments:
        whole_text = asr_result.get("text")
        if not isinstance(whole_text, str) or not whole_text.strip():
            raise ValueError("ASR returned neither timestamped segments nor transcript text")
        segments = [_make_segment(
            source_hash, 0, whole_text, None, None,
            str(asr_result.get("language") or "und"),
        )]
    timed = all(s.start_ms is not None and s.end_ms is not None for s in segments)
    return TranscriptDocument(
        document_id="media-" + source_hash[:24],
        source_filename=name,
        source_kind="AUDIO_VIDEO",
        source_sha256=source_hash,
        source_size_bytes=len(source_bytes),
        extractor="local-asr",
        extractor_revision=extractor_revision,
        source_language=str(asr_result.get("language") or "und"),
        timing_status="ASR_SEGMENT_TIMECODES" if timed else "TIMECODES_UNAVAILABLE",
        segments=tuple(segments),
    )


def apply_russian_translations(
    document: TranscriptDocument,
    translations: list[dict[str, str]],
    *,
    require_all: bool = True,
) -> TranscriptDocument:
    """Apply one-to-one translations; optional partial mode preserves untouched source segments."""
    expected = {segment.segment_id: segment for segment in document.segments}
    supplied: dict[str, str] = {}
    for item in translations:
        if not isinstance(item, dict):
            raise ValueError("translation item must be an object")
        segment_id = item.get("segment_id")
        text_ru = item.get("text_ru")
        if not isinstance(segment_id, str) or not segment_id.strip():
            raise ValueError("each translation needs a non-empty segment_id")
        if not isinstance(text_ru, str) or not text_ru.strip():
            raise ValueError("translation text_ru must be non-empty")
        if len(text_ru) > 20_000:
            raise ValueError("translation text_ru must contain at most 20000 characters")
        if segment_id in supplied:
            raise ValueError(f"duplicate translated segment: {segment_id}")
        supplied[segment_id] = text_ru.strip()
    unknown = sorted(set(supplied) - set(expected))
    missing = sorted(set(expected) - set(supplied))
    if unknown or (require_all and missing):
        raise ValueError(
            f"translation alignment mismatch; missing={missing}, unknown={unknown}"
        )
    updated = tuple(
        segment.model_copy(update={
            "translated_text_ru": supplied[segment.segment_id],
            "translation_status": "TRANSLATED",
        }) if segment.segment_id in supplied else segment
        for segment in document.segments
    )
    return document.model_copy(update={"segments": updated})


def final_segment_context(document: TranscriptDocument, count: int = 20) -> dict[str, Any]:
    """Build a bounded, provenance-bearing bilingual prompt from the transcript tail."""
    if not 1 <= count <= 100:
        raise ValueError("final segment count must be between 1 and 100")
    selected = document.segments[-count:]
    lines: list[str] = []
    for segment in selected:
        timing = (
            f"[{segment.start_ms}-{segment.end_ms} ms]"
            if segment.start_ms is not None and segment.end_ms is not None
            else "[timestamp unavailable]"
        )
        lines.append(f"{timing} EN/ORIGINAL: {segment.source_text}")
        if segment.translated_text_ru:
            lines.append(f"{timing} RU: {segment.translated_text_ru}")
    return {
        "document_id": document.document_id,
        "source_sha256": document.source_sha256,
        "segment_ids": [segment.segment_id for segment in selected],
        "source_filename": document.source_filename,
        "source_language": document.source_language,
        "timing_status": document.timing_status,
        "context_text": "\n".join(lines),
    }
