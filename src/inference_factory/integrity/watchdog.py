"""Streaming generation-integrity watchdog (INF-090 / BENCHMARK_CONTRACT §15).

A bounded rolling-window watchdog over streamed generation. It is SEPARATE
from the post-hoc evaluator. Detectors: repeated token n-grams/spans,
punctuation/low-diversity collapse, entropy collapse when logprobs are
exposed, reasoning-channel loops, repeated identical tool signatures without
state change, malformed tool calls and invalid JSON/schema.

Thresholds are task- and channel-aware (``ThresholdTable``). The negative
corpus rule from §15 is built into normalization: repeated SYNTAX in code,
JSON, tables and markdown is not treated as degeneration — repetition
signatures are computed over normalized alphabetic tokens, and code-like
content requires a higher repetition ratio to trip.

Verdicts are the shared contract: OK | SUSPECT | CONFIRMED | UNKNOWN
(``contracts.integrity``). A CONFIRMED trip cancels the generation, marks the
attempt uncommitted, blocks tool execution and quarantines the exact failing
profile (see integrity.quarantine / integrity.retry).
"""

from __future__ import annotations

import hashlib
import re
import string
from collections import Counter, deque

from pydantic import Field, model_validator

from inference_factory.contracts.base import VersionedModel
from inference_factory.contracts.integrity import (
    WATCHDOG_VERDICTS,
    GenerationIntegrityEvent,
)

CHANNELS = ("content", "reasoning", "tool_call")
TASK_CLASSES = ("LIGHT_ITER", "STANDARD", "HEAVY_CTX")

_ALPHANUM = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
_PUNCT_SET = set(string.punctuation)
_CODE_TOKENS = {
    "def", "class", "import", "from", "return", "if", "else", "elif", "for",
    "while", "try", "except", "with", "as", "lambda", "self", "None", "True",
    "False", "const", "let", "var", "function", "end", "do", "then", "fi",
}


class DetectorThresholds(VersionedModel):
    """Defaults; the table overrides per (task_class, channel)."""

    window_tokens: int = Field(default=400, ge=32)
    ngram_size: int = Field(default=8, ge=2)
    soft_repeat_count: int = Field(default=4, ge=2, description="SUSPECT threshold")
    hard_repeat_count: int = Field(default=8, ge=3, description="CONFIRMED threshold")
    min_unique_ratio: float = Field(default=0.08, gt=0, le=1)
    punctuation_only_ratio: float = Field(default=0.65, gt=0, le=1)
    code_repeat_multiplier: int = Field(default=2, ge=1,
                                        description="code/JSON needs more repetition to trip")
    entropy_mean_floor: float = Field(default=-0.02, description="mean logprob above → collapse")
    entropy_min_samples: int = Field(default=24, ge=4)
    tool_cycle_limit: int = Field(default=3, ge=2)
    malformed_limit: int = Field(default=2, ge=1)


class ThresholdTable(VersionedModel):
    """Task- and channel-aware thresholds (INF-090 acceptance 2)."""

    defaults: DetectorThresholds = Field(default_factory=DetectorThresholds)
    overrides: dict[str, DetectorThresholds] = Field(default_factory=dict)

    def for_channel(self, task_class: str, channel: str) -> DetectorThresholds:
        return self.overrides.get(f"{task_class}|{channel}", self.defaults)


class WatchdogObservation(VersionedModel):
    verdict: str
    signal: str | None = None
    event: GenerationIntegrityEvent | None = None
    window_hash: str = ""

    @model_validator(mode="after")
    def _check(self) -> "WatchdogObservation":
        if self.verdict not in WATCHDOG_VERDICTS:
            raise ValueError(f"unknown verdict {self.verdict!r}")
        return self


def normalize_tokens(text: str) -> list[str]:
    """Lowercase alphabetic token stream; syntax punctuation is dropped so
    repeated code/JSON/table syntax does not look like degeneration."""
    return [t.lower() for t in _ALPHANUM.findall(text) if t not in _CODE_TOKENS]


def window_hash_of(tokens: list[str]) -> str:
    blob = "\x1f".join(tokens).encode("utf-8")
    return hashlib.sha256(blob).hexdigest()[:32]


def _is_code_like(window: _ChannelWindow) -> bool:
    """Code-likeness from RAW text punctuation density (normalized tokens have
    no syntax left, so the raw stream is the honest signal)."""
    return window.raw_punctuation_ratio() > 0.12


class _ChannelWindow:
    """Bounded rolling window for one (request, channel)."""

    def __init__(self, cap: int) -> None:
        self.tokens: deque[str] = deque(maxlen=cap)
        self.tool_cycles: deque[tuple] = deque(maxlen=16)
        self.malformed_count = 0
        self.logprobs: deque[float] = deque(maxlen=cap)
        self.raw_chars = 0
        self.raw_punct_chars = 0

    def append(self, more: list[str], raw_text: str) -> None:
        self.tokens.extend(more)
        self.raw_chars += len(raw_text)
        self.raw_punct_chars += sum(1 for ch in raw_text if ch in _PUNCT_SET)

    def raw_punctuation_ratio(self) -> float:
        if self.raw_chars == 0:
            return 0.0
        return self.raw_punct_chars / self.raw_chars

    def counts_for(self, ngram_size: int) -> Counter:
        toks = list(self.tokens)
        return Counter(tuple(toks[i:i + ngram_size])
                       for i in range(len(toks) - ngram_size + 1))


class StreamingIntegrityWatchdog:
    """Feed streamed chunks; receive verdicts and contract events."""

    def __init__(self, table: ThresholdTable | None = None, *,
                 now=None) -> None:
        import time

        self._table = table or ThresholdTable()
        self._now = now or (lambda: int(time.time()))
        self._windows: dict[tuple[str, str], _ChannelWindow] = {}

    # ------------------------------------------------------------------ feed
    def feed(
        self,
        chunk: str,
        *,
        request_id: str,
        attempt_id: str,
        session_id: str,
        profile_id: str,
        task_class: str = "STANDARD",
        channel: str = "content",
        logprobs: list[float] | None = None,
        tool_signature: str | None = None,
        tool_call_valid: bool | None = None,
        schema_valid: bool | None = None,
        state_changed: bool | None = None,
    ) -> WatchdogObservation:
        if channel not in CHANNELS:
            raise ValueError(f"unknown channel {channel!r}; known: {CHANNELS}")
        thresholds = self._table.for_channel(task_class, channel)
        key = (f"{request_id}|{attempt_id}", channel)
        window = self._windows.setdefault(key, _ChannelWindow(thresholds.window_tokens))

        verdict, signal = "OK", None
        notes = ""

        if channel == "tool_call":
            verdict, signal, notes = self._check_tool_channel(
                window, thresholds, tool_signature=tool_signature,
                tool_call_valid=tool_call_valid, schema_valid=schema_valid,
                state_changed=state_changed,
            )
        else:
            tokens = normalize_tokens(chunk)
            window.append(tokens, chunk)
            if logprobs:
                window.logprobs.extend(logprobs)
            verdict, signal, notes = self._check_text_channel(
                window, thresholds, task_class=task_class, channel=channel,
                logprobs=logprobs,
            )

        if verdict == "OK":
            return WatchdogObservation(verdict="OK", signal=None)

        event = GenerationIntegrityEvent(
            event_id=f"gie-{window_hash_of(list(window.tokens))[:16]}-{self._now()}",
            request_id=request_id,
            attempt_id=attempt_id,
            session_id=session_id,
            profile_id=profile_id,
            channel=channel,
            task_class=task_class,
            verdict=verdict,
            signal=signal or "diversity_collapse",
            evidence=(notes or "")[:512],
            window_hash=window_hash_of(list(window.tokens)),
            detected_at_unix=int(self._now()),
        )
        return WatchdogObservation(verdict=verdict, signal=signal, event=event,
                                   window_hash=event.window_hash)

    # -------------------------------------------------------------- detectors
    def _check_text_channel(self, window: _ChannelWindow, th: DetectorThresholds, *,
                            task_class: str, channel: str,
                            logprobs: list[float] | None) -> tuple[str, str | None, str]:
        tokens = list(window.tokens)

        # Punctuation-only degeneration: raw stream is mostly punctuation with
        # no normalized tokens at all (e.g. "!!!!!..." forever).
        if (window.raw_chars >= 64 and not tokens
                and window.raw_punctuation_ratio() > th.punctuation_only_ratio):
            return ("CONFIRMED", "diversity_collapse",
                    f"raw_punctuation_ratio={window.raw_punctuation_ratio():.2f} "
                    "with zero tokens")

        if len(tokens) < th.ngram_size:
            return "OK", None, ""

        code_like = _is_code_like(window)
        multiplier = th.code_repeat_multiplier if code_like else 1
        counts = window.counts_for(th.ngram_size)
        if counts:
            top_ngram, top_count = counts.most_common(1)[0]

            def evidence_ngram(verdict: str, signal: str) -> tuple[str, str | None, str]:
                excerpt = " ".join(top_ngram[:12])
                return (verdict, signal,
                        f"ngram={excerpt!r} count={top_count} "
                        f"threshold={th.soft_repeat_count * multiplier}/"
                        f"{th.hard_repeat_count * multiplier} "
                        f"code_like={code_like}")

            if top_count >= th.hard_repeat_count * multiplier:
                return evidence_ngram("CONFIRMED", "ngram_repeat")
            if top_count >= th.soft_repeat_count * multiplier:
                return evidence_ngram("SUSPECT", "span_repeat")

        # Diversity collapse (prose only: identifiers legitimately repeat in
        # code-like output, so this detector is skipped there).
        if not code_like and len(tokens) >= 32:
            unique_ratio = len(set(tokens)) / len(tokens)
            if unique_ratio < th.min_unique_ratio:
                return ("CONFIRMED", "diversity_collapse",
                        f"unique_ratio={unique_ratio:.3f} < {th.min_unique_ratio}")

        # Entropy collapse only when logprobs are actually exposed.
        samples = list(window.logprobs) if window.logprobs else (logprobs or [])
        if len(samples) >= th.entropy_min_samples:
            mean_lp = sum(samples) / len(samples)
            if mean_lp > th.entropy_mean_floor:
                return ("SUSPECT", "entropy_collapse",
                        f"mean_logprob={mean_lp:.4f} > {th.entropy_mean_floor} "
                        f"(n={len(samples)})")
        return "OK", None, ""

    def _check_tool_channel(self, window: _ChannelWindow, th: DetectorThresholds, *,
                            tool_signature: str | None,
                            tool_call_valid: bool | None,
                            schema_valid: bool | None,
                            state_changed: bool | None) -> tuple[str, str | None, str]:
        if tool_signature is not None:
            window.tool_cycles.append((tool_signature, state_changed))
            recent = list(window.tool_cycles)
            same = [entry for entry in recent if entry[0] == tool_signature]
            known = [entry for entry in same if entry[1] is not None]
            if len(same) >= th.tool_cycle_limit:
                if known and all(not entry[1] for entry in known) \
                        and len(known) == len(same):
                    return ("CONFIRMED", "repeated_tool_cycle",
                            f"signature={tool_signature!r} repeated={len(same)} "
                            "without state change")
                if any(entry[1] is None for entry in same):
                    return ("UNKNOWN", "repeated_tool_cycle",
                            f"signature={tool_signature!r} repeated={len(same)} "
                            "with unknown state delta")
        if tool_call_valid is False:
            window.malformed_count += 1
            if window.malformed_count >= th.malformed_limit:
                return ("CONFIRMED", "malformed_tool_call",
                        f"malformed tool calls={window.malformed_count}")
            return ("SUSPECT", "malformed_tool_call",
                    f"malformed tool calls={window.malformed_count}")
        if schema_valid is False:
            window.malformed_count += 1
            if window.malformed_count >= th.malformed_limit:
                return ("CONFIRMED", "invalid_schema",
                        f"schema-invalid payloads={window.malformed_count}")
            return ("SUSPECT", "invalid_schema",
                    f"schema-invalid payloads={window.malformed_count}")
        return "OK", None, ""
