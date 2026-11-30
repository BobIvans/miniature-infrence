"""Watchdog tests: positive corpus trips, negative corpus (code/JSON/tables)
must NOT trip, task/channel-aware thresholds, contract events."""

from __future__ import annotations

import pytest

from inference_factory.integrity.watchdog import (
    DetectorThresholds,
    StreamingIntegrityWatchdog,
    ThresholdTable,
    normalize_tokens,
)

PROF = "seekr_fp8_rocm_v1"


def feed(watchdog, text, **kw):
    fields = dict(request_id="rq-1", attempt_id="att-1", session_id="sess-1",
                  profile_id=PROF, task_class="STANDARD", channel="content")
    fields.update(kw)
    return watchdog.feed(text, **fields)


def test_natural_language_repetition_trips_confirmed():
    wd = StreamingIntegrityWatchdog()
    chunk = "the cat sat on the mat and the cat sat on the mat and "
    obs = None
    for _ in range(24):
        obs = feed(wd, chunk)
    assert obs is not None
    assert obs.verdict in ("SUSPECT", "CONFIRMED")
    assert obs.signal in ("ngram_repeat", "span_repeat", "diversity_collapse")
    if obs.event is not None:
        assert obs.event.profile_id == PROF
        assert obs.event.channel == "content"
        assert obs.event.window_hash


def test_repeated_syntax_in_code_does_not_trip():
    """Real code repeats STRUCTURE with varying identifiers — that must not
    trip (BENCHMARK_CONTRACT §15 negative corpus)."""
    wd = StreamingIntegrityWatchdog()
    obs = None
    for i in range(12):
        code = (
            f"def process_{i}(items_{i}):\n"
            f"    for item in items_{i}:\n"
            f"        if item.valid_{i}:\n"
            f"            result_{i} = transform(item, weight={i})\n"
            f"            output.append(result_{i})\n"
            f"    return output\n\n"
        )
        obs = feed(wd, code, task_class="HEAVY_CTX")
    assert obs is None or obs.verdict == "OK"


def test_json_repetition_does_not_trip():
    wd = StreamingIntegrityWatchdog()
    obs = None
    for i in range(12):
        payload = (f'{{"name": "record_{i}", "value": {i}, "tags": ["a", "b"]}}, '
                   f'{{"name": "alt_{i}", "value": {i * 2}}}, ')
        obs = feed(wd, payload)
    assert obs is None or obs.verdict == "OK"


def test_markdown_table_does_not_trip():
    wd = StreamingIntegrityWatchdog()
    obs = None
    for i in range(12):
        row = (f"| row{i} | value{i} | note{i} | x{i} |\n"
               "|------|------|------|------|\n")
        obs = feed(wd, row)
    assert obs is None or obs.verdict == "OK"


def test_punctuation_only_stream_trips():
    wd = StreamingIntegrityWatchdog()
    obs = None
    for _ in range(10):
        obs = feed(wd, "!!!!!" * 40)
    assert obs is not None and obs.verdict == "CONFIRMED"
    assert obs.signal == "diversity_collapse"


def test_reasoning_loop_detected_on_reasoning_channel():
    wd = StreamingIntegrityWatchdog()
    step = "I should check the file again and then verify the result "
    obs = None
    for _ in range(16):
        obs = feed(wd, step, channel="reasoning", task_class="STANDARD")
    assert obs is not None and obs.verdict in ("SUSPECT", "CONFIRMED")


def test_repeated_tool_cycle_without_state_change_confirms():
    wd = StreamingIntegrityWatchdog()
    obs = None
    for _ in range(4):
        obs = feed(wd, "", channel="tool_call", tool_signature="read_file(a.py)",
                   state_changed=False)
    assert obs.verdict == "CONFIRMED"
    assert obs.signal == "repeated_tool_cycle"


def test_tool_cycle_with_state_changes_does_not_trip():
    wd = StreamingIntegrityWatchdog()
    obs = None
    for i in range(6):
        obs = feed(wd, "", channel="tool_call", tool_signature="edit_file(a.py)",
                   state_changed=True)
    assert obs is None or obs.verdict == "OK"


def test_unknown_state_delta_reports_unknown():
    wd = StreamingIntegrityWatchdog()
    obs = None
    for _ in range(4):
        obs = feed(wd, "", channel="tool_call", tool_signature="run_tests",
                   state_changed=None)
    assert obs.verdict == "UNKNOWN"
    assert obs.signal == "repeated_tool_cycle"


def test_malformed_tool_calls_escalate():
    wd = StreamingIntegrityWatchdog()
    first = feed(wd, "", channel="tool_call", tool_call_valid=False)
    assert first.verdict == "SUSPECT"
    second = feed(wd, "", channel="tool_call", tool_call_valid=False)
    assert second.verdict == "CONFIRMED"
    assert second.signal == "malformed_tool_call"


def test_invalid_schema_escalates():
    wd = StreamingIntegrityWatchdog()
    feed(wd, "", channel="tool_call", schema_valid=False)
    second = feed(wd, "", channel="tool_call", schema_valid=False)
    assert second.verdict == "CONFIRMED"
    assert second.signal == "invalid_schema"


def test_entropy_collapse_only_when_logprobs_exposed():
    wd = StreamingIntegrityWatchdog()
    obs = None
    for i in range(8):
        # Unique prose (no repetition trips) + near-zero logprobs.
        words = " ".join(f"word{i}_{j}" for j in range(10))
        obs = feed(wd, words, logprobs=[-0.001] * 16)
    assert obs is not None and obs.verdict == "SUSPECT"
    assert obs.signal == "entropy_collapse"
    # Without logprobs the entropy detector is silent.
    wd2 = StreamingIntegrityWatchdog()
    obs2 = None
    for i in range(8):
        words = " ".join(f"word{i}_{j}" for j in range(10))
        obs2 = feed(wd2, words)
    assert obs2 is None or obs2.signal != "entropy_collapse"


def test_channel_aware_thresholds():
    """A stricter reasoning-channel table can trip what content tolerates."""
    strict = ThresholdTable(overrides={
        "STANDARD|reasoning": DetectorThresholds(hard_repeat_count=3),
    })
    wd = StreamingIntegrityWatchdog(strict)
    loop = "step one two three step one two three "
    obs = None
    for _ in range(8):
        obs = feed(wd, loop, channel="reasoning")
    assert obs is not None and obs.verdict in ("SUSPECT", "CONFIRMED")


def test_window_is_bounded():
    wd = StreamingIntegrityWatchdog()
    # Fully unique text long past the window size never trips.
    for i in range(60):
        obs = feed(wd, " ".join(f"w{i}_{j}" for j in range(10)))
        _ = obs
    assert obs is None or obs.verdict == "OK"


def test_unknown_verdict_fails_closed():
    from pydantic import ValidationError

    from inference_factory.integrity.watchdog import WatchdogObservation

    with pytest.raises(ValidationError):
        WatchdogObservation(verdict="MAYBE")


def test_normalization_drops_syntax_tokens():
    toks = normalize_tokens("def f(x): return x !! |||| {}")
    assert "def" not in toks and "return" not in toks
    assert all(tok.isalnum() or "_" in tok for tok in toks)
