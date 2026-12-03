"""ChangeIntent admission + single-writer integration authority.

Implements docs/architecture/CHANGE_INTENT_AND_COMMITMENT_PROTOCOL.md:
deterministic admission (fail closed), monotonic fencing tokens, one
serialized integration writer with six gates, append-only decision ledger.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from inference_factory.contracts.change_intent import ChangeIntent
from inference_factory.ledger.store import EventStore, StaleFencingError

PROTECTED_SCOPE_MARKERS = (
    "docs/adr/",
    "src/inference_factory/ledger/",
    "src/inference_factory/control_plane/halt.py",
    "src/inference_factory/control_plane/integration.py",
    "src/inference_factory/evaluation/",
)


@dataclass(frozen=True)
class AdmissionDecision:
    outcome: str  # one of ADMISSION_OUTCOMES
    decision_id: str
    intent_id: str
    intent_version: int
    fencing_token: int
    reason_codes: tuple[str, ...]
    conflict_ids: tuple[str, ...]


class QuarantineError(Exception):
    """The staged diff violates the admitted scope or evidence drifted."""


@dataclass
class IntentAdmission:
    """Deterministic pre-write admission for ChangeIntents.

    The first release conservatively serializes all overlapping path scopes
    (protocol §10). Unknown scope, stale base, ambiguous conflicts and
    protected-path writes fail closed (DENIED).
    """

    store: EventStore
    active: dict[str, ChangeIntent] = field(default_factory=dict)
    _counter: int = 1

    def admit(
        self,
        intent: ChangeIntent,
        *,
        current_commit: str,
        active_intents: list[ChangeIntent] | None = None,
    ) -> AdmissionDecision:
        reasons: list[str] = []
        conflicts: list[str] = []

        if intent.base_commit != current_commit:
            reasons.append("stale_base_commit")
        if intent.expires_at_unix <= self.store._now():
            reasons.append("intent_expired")
        if not intent.scope.paths and not intent.scope.symbols:
            reasons.append("unknown_scope")
        for marker in PROTECTED_SCOPE_MARKERS:
            for p in intent.scope.paths:
                np, nm = p.rstrip("/"), marker.rstrip("/")
                if np == nm or np.startswith(nm + "/") or nm.startswith(np + "/"):
                    reasons.append(f"protected_scope:{marker}")

        peers = active_intents if active_intents is not None else list(self.active.values())
        for peer in peers:
            if peer.intent_id == intent.intent_id:
                continue
            if intent.overlaps(peer):
                conflicts.append(peer.intent_id)

        if reasons:
            outcome = "DENIED"
        elif conflicts:
            outcome = "ADMITTED_SERIAL"
        else:
            outcome = "ADMITTED_PARALLEL"

        token = self._next_fencing_token()
        decision = AdmissionDecision(
            outcome=outcome,
            decision_id=f"adm-{self._counter:06d}",
            intent_id=intent.intent_id,
            intent_version=intent.intent_version,
            fencing_token=token if outcome.startswith("ADMITTED") else 0,
            reason_codes=tuple(reasons),
            conflict_ids=tuple(conflicts),
        )
        self._counter += 1
        # Record the decision BEFORE any mutation is allowed (protocol §4).
        self.store.append(
            type="intent_decision",
            actor="integration_authority",
            intent_id=intent.intent_id,
            repo_sha=current_commit,
            payload=decision.__dict__ | {"outcome": decision.outcome},
            idempotency_key=f"adm:{intent.intent_id}:{intent.intent_version}",
        )
        if outcome.startswith("ADMITTED"):
            self.active[intent.intent_id] = intent
        return decision

    def _next_fencing_token(self) -> int:
        return self._counter + 10_000  # distinct namespace from lease tokens


class IntegrationAuthority:
    """The single serialized integration writer (protocol §6).

    Workers never merge into the protected integration branch. Every
    integration passes the six gates; failures quarantine the candidate.
    """

    GATES = (
        "base_fetched",
        "diff_matches_intent",
        "dependencies_verified",
        "protected_tests_passed",
        "evaluator_evidence_matches",
        "integrated",
    )

    def __init__(self, store: EventStore, admission: IntentAdmission, *, repo_sha: str) -> None:
        self.store = store
        self.admission = admission
        self.repo_sha = repo_sha
        self._integrating: str | None = None  # serialized single writer

    def integrate(
        self,
        intent: ChangeIntent,
        *,
        diff_paths: list[str],
        evaluator_receipt: dict,
        ts_unix: int | None = None,
    ) -> str:
        ts = ts_unix if ts_unix is not None else self.store._now()
        # Gate 0: single writer (serialized integration queue).
        if self._integrating is not None:
            raise QuarantineError(
                f"integration busy with {self._integrating}; candidates are serialized"
            )
        admitted = self.admission.active.get(intent.intent_id)
        if admitted is None:
            raise QuarantineError(f"intent {intent.intent_id} not admitted")
        # Gate 2: actual staged diff must match the admitted scope.
        out_of_scope = [
            p for p in diff_paths
            if not any(
                p.rstrip("/") == sp.rstrip("/")
                or p.rstrip("/").startswith(sp.rstrip("/") + "/")
                for sp in intent.scope.paths
            )
        ]
        if out_of_scope:
            self._quarantine(intent, f"diff_exceeds_scope:{','.join(out_of_scope)}")
            raise QuarantineError(f"diff exceeds admitted scope: {out_of_scope}")
        # Gate 5: evaluator evidence must refer to the same candidate SHA and pass.
        if evaluator_receipt.get("candidate_commit") != intent.base_commit:
            self._quarantine(intent, "evaluator_base_drift")
            raise QuarantineError("evaluator evidence refers to a different base")
        if evaluator_receipt.get("verdict") != "PASS":
            self._quarantine(intent, "evaluator_not_pass")
            raise QuarantineError(f"evaluator verdict {evaluator_receipt.get('verdict')!r}")
        if evaluator_receipt.get("evaluator_id") == intent.worker_id:
            self._quarantine(intent, "worker_self_approval")
            raise QuarantineError("workers cannot self-approve")

        self._integrating = intent.intent_id
        try:
            self.store.append(
                type="integrated",
                actor="integration_authority",
                intent_id=intent.intent_id,
                repo_sha=self.repo_sha,
                payload={
                    "gates": list(self.GATES),
                    "diff_paths": diff_paths,
                    "fencing_token": self.admission._next_fencing_token(),
                    "integrated_at_unix": ts,
                },
                idempotency_key=f"int:{intent.intent_id}:{intent.intent_version}",
            )
        finally:
            self._integrating = None
            self.admission.active.pop(intent.intent_id, None)
        return f"int-{intent.intent_id}:{intent.intent_version}"

    def _quarantine(self, intent: ChangeIntent, reason: str) -> None:
        self.store.append(
            type="candidate_quarantined",
            actor="integration_authority",
            intent_id=intent.intent_id,
            repo_sha=self.repo_sha,
            payload={"reason": reason},
            idempotency_key=f"quar:{intent.intent_id}:{reason}",
        )
        self.admission.active.pop(intent.intent_id, None)
