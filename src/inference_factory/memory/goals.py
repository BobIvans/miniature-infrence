"""Deterministic, source-linked goal discovery over MemoryArchive.

Candidates are suggestions only. Reviewing a candidate never creates or runs a
GoalContract/Task; the existing planner and approval gates remain authoritative.
"""

from __future__ import annotations

import hashlib
import json
import re
from typing import Literal

from pydantic import Field

from inference_factory.contracts.base import VersionedModel
from inference_factory.ledger.store import EventStore, LedgerError

CandidateType = Literal["goal", "question", "follow_up"]
ReviewState = Literal["proposed", "accepted", "deferred", "dismissed"]
ReviewDecision = Literal["accept", "defer", "dismiss"]

MAX_GOAL_SCAN_EVENTS = 10_000
MAX_GOAL_SOURCES = 2_000
MAX_GOAL_CANDIDATES = 2_000

_SENTENCE_RE = re.compile(
    r"[^\n.!?。！？]+(?:[.!?。！？]+|$)|[^\n]+",
    flags=re.UNICODE,
)
_GOAL_PATTERNS = (
    re.compile(
        r"\b(i want to|we want to|i need to|we need to|we should|"
        r"let's|lets|plan to|next step|follow up|follow-up|todo|to-do)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(need to|should|must|we can build|we can add|we can create)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"^(build|implement|add|create|automate|finish|ship|integrate|"
        r"test|verify|research|investigate|review|measure)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(хочу|хотим|мне нужно|нам нужно|необходимо|надо|следует|"
        r"давай|давайте|следующий шаг|позже нужно|планируем|"
        r"нужно|нужно будет)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"^(сделать|добавить|создать|реализовать|автоматизировать|"
        r"завершить|проверить|исследовать|изучить|доработать|"
        r"подключить|измерить|сравнить|сохранить)\b",
        re.IGNORECASE,
    ),
)
_QUESTION_PREFIX = re.compile(
    r"^(how|what|why|where|when|who|which|can we|could we|"
    r"как|что|почему|зачем|где|когда|кто|какой|какая|какие|"
    r"можно ли|как нам)\b",
    re.IGNORECASE,
)
_FOLLOW_UP = re.compile(
    r"\b(later|after that|next time|follow up|side quest|"
    r"потом|позже|отложить|вернуться к|на следующем этапе|"
    r"не забыть)\b",
    re.IGNORECASE,
)


class GoalDiscoveryIntegrityError(LedgerError):
    """A source artifact no longer matches its saved hash."""


class GoalCandidate(VersionedModel):
    candidate_id: str
    candidate_type: CandidateType
    text: str = Field(min_length=1)
    source_id: str
    artifact_id: str
    content_sha256: str
    source_kind: str
    source_title: str
    source_uri: str | None = None
    project_id: str | None = None
    language: str = "und"
    start_char: int = Field(ge=0)
    end_char: int = Field(ge=1)
    confidence: float = Field(ge=0.0, le=1.0)
    rationale: str
    review_state: ReviewState = "proposed"
    review_note: str | None = None
    source_event_id: int = Field(ge=1)
    created_at_unix: int = Field(ge=0)


class GoalReviewReceipt(VersionedModel):
    candidate_id: str
    decision: ReviewDecision
    review_state: ReviewState
    event_id: int = Field(ge=1)
    created: bool


class MindMapNode(VersionedModel):
    node_id: str
    node_type: Literal["root", "project", "source", "goal", "question", "follow_up"]
    label: str
    source_id: str | None = None
    candidate_id: str | None = None
    source_uri: str | None = None
    review_state: ReviewState | None = None
    confidence: float | None = Field(default=None, ge=0.0, le=1.0)


class MindMapEdge(VersionedModel):
    from_node: str
    to_node: str
    relation: Literal["contains", "supported_by"]


class MemoryMindMap(VersionedModel):
    map_id: str
    nodes: tuple[MindMapNode, ...]
    edges: tuple[MindMapEdge, ...]
    candidate_count: int = Field(ge=0)

    def to_mermaid(self) -> str:
        lines = ["flowchart TD"]
        for node in self.nodes:
            label = (
                node.label.replace("\\", "\\\\")
                .replace('"', "'")
                .replace("[", "(")
                .replace("]", ")")
                .replace("\n", " ")[:120]
            )
            lines.append(f'  {node.node_id}["{label}"]')
        for edge in self.edges:
            arrow = "-->" if edge.relation == "contains" else "-. evidence .->"
            lines.append(f"  {edge.from_node} {arrow} {edge.to_node}")
        return "\n".join(lines) + "\n"


def _candidate_identity(source_id: str, start: int, end: int, text: str) -> str:
    payload = f"{source_id}\0{start}\0{end}\0{text}".encode("utf-8")
    return "goal-" + hashlib.sha256(payload).hexdigest()[:24]


def _candidate_signal(sentence: str) -> tuple[CandidateType, float, str] | None:
    clean = sentence.strip()
    if not clean:
        return None
    is_question = clean.endswith("?") or bool(_QUESTION_PREFIX.search(clean))
    is_goal = any(pattern.search(clean) for pattern in _GOAL_PATTERNS)
    is_follow_up = bool(_FOLLOW_UP.search(clean))

    if is_question:
        return ("question", 0.78 if clean.endswith("?") else 0.68, "question_marker")
    if is_follow_up and len(clean.split()) >= 3:
        return ("follow_up", 0.70, "deferred_or_follow_up_phrase")
    if is_goal:
        return ("goal", 0.82, "explicit_intent_phrase")
    return None


class GoalDiscovery:
    """Extract reviewable candidates and construct a source-linked mind map."""

    def __init__(self, store: EventStore) -> None:
        self._store = store

    def _review_index(self) -> dict[str, tuple[ReviewState, str | None]]:
        state: dict[str, tuple[ReviewState, str | None]] = {}
        for event in self._store.events_by_type(
            "memory_goal_reviewed", limit=MAX_GOAL_SCAN_EVENTS
        ):
            payload = event.payload
            candidate_id = payload.get("candidate_id")
            review_state = payload.get("review_state")
            if candidate_id and review_state in {
                "accepted", "deferred", "dismissed"
            }:
                state[candidate_id] = (
                    review_state,
                    payload.get("note"),
                )
        return state

    def discover(
        self,
        *,
        project_id: str | None = None,
        source_kinds: tuple[str, ...] = (),
        limit: int = 100,
        include_reviewed: bool = True,
        max_sources: int = MAX_GOAL_SOURCES,
    ) -> tuple[GoalCandidate, ...]:
        if not 1 <= limit <= MAX_GOAL_CANDIDATES:
            raise ValueError(f"limit must be between 1 and {MAX_GOAL_CANDIDATES}")
        if not 1 <= max_sources <= MAX_GOAL_SOURCES:
            raise ValueError(f"max_sources must be between 1 and {MAX_GOAL_SOURCES}")

        retired = {
            event.payload.get("source_id")
            for event in self._store.events_by_type(
                "memory_source_retired", limit=MAX_GOAL_SCAN_EVENTS
            )
        }
        reviews = self._review_index()
        sources = self._store.events_by_type(
            "memory_source_saved", limit=MAX_GOAL_SCAN_EVENTS
        )[-max_sources:]
        candidates: list[GoalCandidate] = []

        for source_event in sources:
            item = source_event.payload
            source_id = item.get("source_id")
            if not source_id or source_id in retired:
                continue
            if project_id and item.get("project_id") != project_id:
                continue
            if source_kinds and item.get("source_kind") not in source_kinds:
                continue

            raw, _meta = self._store.get_artifact(item["artifact_id"])
            actual_hash = hashlib.sha256(raw).hexdigest()
            if actual_hash != item["content_sha256"]:
                raise GoalDiscoveryIntegrityError(
                    f"source hash mismatch for {source_id}"
                )
            text = raw.decode("utf-8")
            for match in _SENTENCE_RE.finditer(text):
                original = match.group(0)
                stripped = original.strip()
                signal = _candidate_signal(stripped)
                if signal is None:
                    continue
                candidate_type, confidence, rationale = signal
                leading = len(original) - len(original.lstrip())
                start = match.start() + leading
                end = start + len(stripped)
                candidate_id = _candidate_identity(source_id, start, end, stripped)
                review_state, review_note = reviews.get(
                    candidate_id, ("proposed", None)
                )
                if not include_reviewed and review_state != "proposed":
                    continue
                candidates.append(GoalCandidate(
                    candidate_id=candidate_id,
                    candidate_type=candidate_type,
                    text=stripped,
                    source_id=source_id,
                    artifact_id=item["artifact_id"],
                    content_sha256=actual_hash,
                    source_kind=item["source_kind"],
                    source_title=item["title"],
                    source_uri=item.get("source_uri"),
                    project_id=item.get("project_id"),
                    language=item.get("language", "und"),
                    start_char=start,
                    end_char=end,
                    confidence=confidence,
                    rationale=rationale,
                    review_state=review_state,
                    review_note=review_note,
                    source_event_id=source_event.id,
                    created_at_unix=source_event.ts_unix,
                ))

        candidates.sort(
            key=lambda candidate: (
                candidate.review_state != "proposed",
                -candidate.confidence,
                -candidate.created_at_unix,
                candidate.candidate_id,
            )
        )
        return tuple(candidates[:limit])

    def review(
        self,
        candidate_id: str,
        decision: ReviewDecision,
        *,
        actor: str = "user",
        note: str | None = None,
    ) -> GoalReviewReceipt:
        candidates = self.discover(limit=MAX_GOAL_CANDIDATES, include_reviewed=True)
        candidate = next(
            (item for item in candidates if item.candidate_id == candidate_id),
            None,
        )
        if candidate is None:
            raise ValueError(f"unknown or retired goal candidate: {candidate_id}")
        if decision not in {"accept", "defer", "dismiss"}:
            raise ValueError("decision must be accept, defer or dismiss")
        review_state: ReviewState = {
            "accept": "accepted",
            "defer": "deferred",
            "dismiss": "dismissed",
        }[decision]
        clean_note = (note or "").strip()[:500] or None
        note_hash = hashlib.sha256((clean_note or "").encode("utf-8")).hexdigest()[:12]
        event_id, created = self._store.append(
            type="memory_goal_reviewed",
            actor=actor,
            payload={
                "candidate_id": candidate_id,
                "source_id": candidate.source_id,
                "decision": decision,
                "review_state": review_state,
                "note": clean_note,
                "source_content_sha256": candidate.content_sha256,
            },
            idempotency_key=(
                f"memory-goal-review:{candidate_id}:{decision}:{note_hash}"
            ),
        )
        return GoalReviewReceipt(
            candidate_id=candidate_id,
            decision=decision,
            review_state=review_state,
            event_id=event_id,
            created=created,
        )

    def build_map(
        self,
        *,
        project_id: str | None = None,
        limit: int = 100,
        include_reviewed: bool = True,
    ) -> MemoryMindMap:
        candidates = self.discover(
            project_id=project_id,
            limit=limit,
            include_reviewed=include_reviewed,
        )
        root_id = "memory_root"
        nodes: dict[str, MindMapNode] = {
            root_id: MindMapNode(
                node_id=root_id,
                node_type="root",
                label="Miniature Memory",
            )
        }
        edges: dict[tuple[str, str, str], MindMapEdge] = {}
        project_nodes: dict[str, str] = {}
        source_nodes: dict[str, str] = {}

        for candidate in candidates:
            parent_id = root_id
            if candidate.project_id:
                if candidate.project_id not in project_nodes:
                    project_node_id = "project_" + hashlib.sha256(
                        candidate.project_id.encode("utf-8")
                    ).hexdigest()[:12]
                    project_nodes[candidate.project_id] = project_node_id
                    nodes[project_node_id] = MindMapNode(
                        node_id=project_node_id,
                        node_type="project",
                        label=candidate.project_id,
                    )
                    edges[(root_id, project_node_id, "contains")] = MindMapEdge(
                        from_node=root_id,
                        to_node=project_node_id,
                        relation="contains",
                    )
                parent_id = project_nodes[candidate.project_id]

            if candidate.source_id not in source_nodes:
                source_node_id = "source_" + candidate.source_id.removeprefix("mem-")
                source_nodes[candidate.source_id] = source_node_id
                nodes[source_node_id] = MindMapNode(
                    node_id=source_node_id,
                    node_type="source",
                    label=candidate.source_title,
                    source_id=candidate.source_id,
                    source_uri=candidate.source_uri,
                )
                edges[(parent_id, source_node_id, "contains")] = MindMapEdge(
                    from_node=parent_id,
                    to_node=source_node_id,
                    relation="contains",
                )
            source_node_id = source_nodes[candidate.source_id]
            candidate_node_id = "candidate_" + candidate.candidate_id.removeprefix("goal-")
            nodes[candidate_node_id] = MindMapNode(
                node_id=candidate_node_id,
                node_type=candidate.candidate_type,
                label=candidate.text[:120],
                source_id=candidate.source_id,
                candidate_id=candidate.candidate_id,
                source_uri=candidate.source_uri,
                review_state=candidate.review_state,
                confidence=candidate.confidence,
            )
            edges[(candidate_node_id, source_node_id, "supported_by")] = MindMapEdge(
                from_node=candidate_node_id,
                to_node=source_node_id,
                relation="supported_by",
            )

        canonical = {
            "nodes": [node.model_dump(mode="json") for node in nodes.values()],
            "edges": [edge.model_dump(mode="json") for edge in edges.values()],
        }
        map_id = "map-" + hashlib.sha256(
            json.dumps(canonical, ensure_ascii=False, sort_keys=True).encode("utf-8")
        ).hexdigest()[:24]
        return MemoryMindMap(
            map_id=map_id,
            nodes=tuple(nodes.values()),
            edges=tuple(edges.values()),
            candidate_count=len(candidates),
        )


__all__ = [
    "GoalCandidate",
    "GoalDiscovery",
    "GoalDiscoveryIntegrityError",
    "GoalReviewReceipt",
    "MemoryMindMap",
]
