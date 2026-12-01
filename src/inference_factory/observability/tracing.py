"""Causal observability: trace context + evidence artifacts.

OpenTelemetry-compatible trace context without the OTel dependency: traces
correlate but are not the authoritative ledger (WORK_PACKAGE_BACKLOG policy).
"""

from __future__ import annotations

import itertools
import json
import uuid

_COUNTER = itertools.count(1)


class TraceContext:
    """W3C-trace-parent shaped identifiers, zero dependencies."""

    def __init__(self, trace_id: str | None = None, parent_span_id: str | None = None) -> None:
        self.trace_id = trace_id or uuid.uuid4().hex
        self.parent_span_id = parent_span_id

    def child_span(self) -> "Span":
        return Span(trace_id=self.trace_id, parent_span_id=self.parent_span_id)


class Span:
    def __init__(self, trace_id: str, parent_span_id: str | None) -> None:
        self.trace_id = trace_id
        self.span_id = uuid.uuid4().hex[:16]
        self.parent_span_id = parent_span_id
        self.attributes: dict[str, object] = {}
        self.events: list[dict[str, object]] = []

    def set_attribute(self, key: str, value: object) -> None:
        self.attributes[key] = value

    def add_event(self, name: str, attributes: dict | None = None) -> None:
        self.events.append({"name": name, "attributes": attributes or {}})

    def to_json(self) -> str:
        return json.dumps(
            {
                "trace_id": self.trace_id,
                "span_id": self.span_id,
                "parent_span_id": self.parent_span_id,
                "attributes": self.attributes,
                "events": self.events,
            },
            sort_keys=True,
        )


def next_evidence_id() -> str:
    return f"ev-{next(_COUNTER):08d}"
