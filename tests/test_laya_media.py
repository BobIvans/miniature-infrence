from __future__ import annotations

import hashlib

import pytest

from inference_factory.laya.media import (
    TranscriptDocument,
    apply_russian_translations,
    final_segment_context,
    parse_transcript_file,
    transcript_from_asr,
)


def test_srt_keeps_original_text_and_timecodes():
    source = (
        "1\n00:00:01,200 --> 00:00:03,400\n"
        "Open the project and inspect the graph.\n\n"
        "2\n00:00:04,000 --> 00:00:05,000\n"
        "Не запускай сделки.\n"
    ).encode()

    doc = parse_transcript_file("demo.srt", source)

    assert doc.source_kind == "TRANSCRIPT"
    assert doc.timing_status == "SOURCE_TIMECODES"
    assert doc.raw_media_retained is False
    assert len(doc.segments) == 2
    assert doc.segments[0].start_ms == 1200
    assert doc.segments[0].end_ms == 3400
    assert doc.segments[0].source_text == "Open the project and inspect the graph."
    assert doc.segments[1].source_text == "Не запускай сделки."
    assert doc.source_sha256 == hashlib.sha256(source).hexdigest()


def test_vtt_keeps_fractional_timestamps_and_ignores_header():
    source = (
        "WEBVTT\n\n"
        "00:00:02.500 --> 00:00:04.250 align:start\n"
        "Review the final segment.\n"
    ).encode()

    doc = parse_transcript_file("demo.vtt", source)

    assert len(doc.segments) == 1
    assert doc.segments[0].start_ms == 2500
    assert doc.segments[0].end_ms == 4250


def test_plain_text_is_imported_without_fabricated_timestamps():
    source = "Первая команда.\n\nSecond instruction.".encode()

    doc = parse_transcript_file("notes.txt", source)

    assert len(doc.segments) == 2
    assert all(segment.start_ms is None for segment in doc.segments)
    assert doc.timing_status == "UNAVAILABLE_PLAIN_TEXT"
    assert doc.source_language == "mixed-or-unknown"


def test_rejects_non_utf8_and_bad_subtitle_time_order():
    with pytest.raises(ValueError, match="UTF-8"):
        parse_transcript_file("bad.srt", b"\xff\xfe")
    bad = b"1\n00:00:03,000 --> 00:00:01,000\nBackwards\n"
    with pytest.raises(ValueError, match="precedes"):
        parse_transcript_file("bad.srt", bad)


def test_asr_result_keeps_segments_when_available_and_marks_missing_times():
    raw = b"video-bytes"
    asr = {
        "text": "first second",
        "language": "en",
        "segments": [
            {"start": 0.1, "end": 0.8, "text": "first"},
            {"text": "second"},
        ],
    }

    doc = transcript_from_asr(
        filename="clip.mp4",
        source_bytes=raw,
        asr_result=asr,
        extractor_revision="whisper-pinned-test",
    )

    assert doc.source_kind == "AUDIO_VIDEO"
    assert doc.source_sha256 == hashlib.sha256(raw).hexdigest()
    assert doc.segments[0].start_ms == 100
    assert doc.segments[0].end_ms == 800
    assert doc.segments[1].start_ms is None
    assert doc.timing_status == "TIMECODES_UNAVAILABLE"
    assert doc.raw_media_retained is False


def test_russian_translation_is_aligned_without_changing_original_or_timing():
    doc = parse_transcript_file(
        "demo.srt",
        (
            "1\n00:00:00,000 --> 00:00:01,000\n"
            "Create a test.\n\n"
            "2\n00:00:01,000 --> 00:00:02,000\n"
            "Do not merge.\n"
        ).encode(),
    )
    first, second = doc.segments
    updated = apply_russian_translations(
        doc,
        [
            {"segment_id": first.segment_id, "text_ru": "Создай тест."},
            {"segment_id": second.segment_id, "text_ru": "Не сливай."},
        ],
    )

    assert updated.segments[0].source_text == "Create a test."
    assert updated.segments[0].translated_text_ru == "Создай тест."
    assert updated.segments[1].translated_text_ru == "Не сливай."
    assert updated.segments[1].start_ms == second.start_ms
    assert updated.source_sha256 == doc.source_sha256


def test_partial_translation_preserves_untranslated_segments():
    doc = parse_transcript_file(
        "demo.srt",
        (
            "1\n00:00:00,000 --> 00:00:01,000\nOne.\n\n"
            "2\n00:00:01,000 --> 00:00:02,000\nTwo.\n"
        ).encode(),
    )
    first, second = doc.segments
    updated = apply_russian_translations(
        doc,
        [{"segment_id": second.segment_id, "text_ru": "Два."}],
        require_all=False,
    )

    assert updated.segments[0].translated_text_ru is None
    assert updated.segments[1].translated_text_ru == "Два."


def test_translation_rejects_missing_unknown_duplicate_and_empty_ids():
    doc = parse_transcript_file("notes.txt", b"One paragraph.")
    segment = doc.segments[0]
    with pytest.raises(ValueError, match="alignment mismatch"):
        apply_russian_translations(
            doc, [{"segment_id": "seg-unknown000000000000000", "text_ru": "x"}]
        )
    with pytest.raises(ValueError, match="duplicate"):
        apply_russian_translations(doc, [
            {"segment_id": segment.segment_id, "text_ru": "x"},
            {"segment_id": segment.segment_id, "text_ru": "y"},
        ])
    with pytest.raises(ValueError, match="non-empty"):
        apply_russian_translations(
            doc, [{"segment_id": segment.segment_id, "text_ru": "  "}]
        )


def test_final_context_selects_the_end_and_keeps_source_provenance():
    doc = parse_transcript_file(
        "notes.txt",
        "start\n\nmiddle\n\nend command".encode(),
    )
    context = final_segment_context(doc, count=2)

    assert context["document_id"] == doc.document_id
    assert context["source_sha256"] == doc.source_sha256
    assert context["segment_ids"] == [
        doc.segments[1].segment_id,
        doc.segments[2].segment_id,
    ]
    assert "start" not in context["context_text"]
    assert "end command" in context["context_text"]


@pytest.mark.parametrize("count", [0, -1, 101])
def test_final_context_count_is_bounded(count: int):
    doc = parse_transcript_file("notes.txt", b"Only one segment.")
    with pytest.raises(ValueError, match="between 1 and 100"):
        final_segment_context(doc, count=count)


def test_path_traversal_is_not_accepted_as_source_filename():
    with pytest.raises(ValueError, match="filename"):
        parse_transcript_file("../../bad.srt", b"1\n00:00:00,000 --> 00:00:01,000\nHi")
