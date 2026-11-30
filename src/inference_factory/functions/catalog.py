"""FunctionCapabilityCatalog: build, persist and classify a card inventory.

The catalog is a derived navigation layer over the canonical repository
intelligence — never a second graph. Deliverable 10's classification
(reusable / needs adaptation / unbound / must implement) is deterministic and
conservative: classification can only be RAISED by registered independent
verification evidence, never by static analysis optimism.
"""

from __future__ import annotations

import json
from pathlib import Path

from inference_factory.functions.builder import CardBuilder
from inference_factory.functions.cards import (
    FunctionCard,
    FunctionCardIndex,
    compute_index_id,
)


def build_catalog(
    repo_root: str | Path,
    repo_sha: str,
    *,
    paths: tuple[str, ...] | None = None,
    canonical_analyses: dict[str, dict] | None = None,
    owner_map: dict[str, str] | None = None,
    surface_map: dict[tuple[str, str], str] | None = None,
    index_version: str = "fnidx-v1",
) -> FunctionCardIndex:
    result = CardBuilder(
        repo_root, repo_sha,
        canonical_analyses=canonical_analyses,
        owner_map=owner_map,
        surface_map=surface_map,
    ).build(paths)
    if not result.cards and not result.gaps:
        raise ValueError(
            "empty inventory: no cards and no coverage gaps (fail closed)"
        )
    basis = ("canonical_studious"
             if result.cards and all(c.analysis_basis == "canonical_studious"
                                     for c in result.cards)
             else "local_ast_fallback")
    return FunctionCardIndex(
        index_id=compute_index_id(
            repo_sha=repo_sha,
            index_version=index_version,
            analysis_basis=basis,
            cards=tuple(result.cards),
            gaps=tuple(result.gaps),
        ),
        repo_sha=repo_sha,
        index_version=index_version,
        analysis_basis=basis,
        cards=tuple(result.cards),
        gaps=tuple(result.gaps),
        created_at_unix=0,
    )


def save_catalog(index: FunctionCardIndex, destination: str | Path) -> Path:
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(index.model_dump(mode="json"), indent=2, sort_keys=True),
                    encoding="utf-8")
    return path


def load_catalog(source: str | Path) -> FunctionCardIndex:
    index = FunctionCardIndex.model_validate(json.loads(Path(source).read_text(encoding="utf-8")))
    if index.index_id != compute_index_id(
        repo_sha=index.repo_sha,
        index_version=index.index_version,
        analysis_basis=index.analysis_basis,
        cards=index.cards,
        gaps=index.gaps,
    ):
        raise ValueError("catalog file failed its hash-bound identity check")
    return index


def coverage_summary(index: FunctionCardIndex) -> dict:
    """Explicit inventory coverage: what was analyzed and what was NOT."""
    reasons: dict[str, int] = {}
    for gap in index.gaps:
        reasons[gap.reason] = reasons.get(gap.reason, 0) + 1
    return {
        "repo_sha": index.repo_sha,
        "analysis_basis": index.analysis_basis,
        "cards": len(index.cards),
        "coverage_gaps": len(index.gaps),
        "gap_reasons": reasons,
        "languages_unsupported": tuple(sorted({
            g.language for g in index.gaps if g.reason == "UNSUPPORTED_LANGUAGE" and g.language
        })),
        "dynamic_dispatch_unknown": sum(1 for c in index.cards if c.dynamic_dispatch_unknown),
    }


def classify(index: FunctionCardIndex) -> dict[str, tuple[str, ...]]:
    """Deliverable 10: reusable / needs_adaptation / unbound / must_implement.

    - reusable: independently verified evidence (registry promotes; static
      analysis alone never qualifies a card as REUSE).
    - needs_adaptation: usable candidate whose evidence is static-only or
      whose validation predates the current repo SHA.
    - unbound: no runtime composition surface beyond module_api.
    - must_implement: unresolved dynamics on every candidate path or
      UNKNOWN-heavy cards with no related tests.
    """
    reusable: list[str] = []
    needs_adaptation: list[str] = []
    unbound: list[str] = []
    must_implement: list[str] = []
    for card in index.cards:
        if card.evidence_status == "runtime_verified":
            reusable.append(card.symbol_id)
        elif card.evidence_status in ("test_backed", "static_only", "unvalidated"):
            needs_adaptation.append(card.symbol_id)
        if card.composition_status == "unbound" or card.surface == "none":
            unbound.append(card.symbol_id)
        has_tests = any(r.kind == "test" for r in card.related)
        if card.dynamic_dispatch_unknown and not has_tests:
            # No safe reuse path without a typed adapter + tests: build instead.
            must_implement.append(card.symbol_id)
    return {
        "reusable": tuple(sorted(reusable)),
        "needs_adaptation": tuple(sorted(needs_adaptation)),
        "unbound": tuple(sorted(unbound)),
        "must_implement": tuple(sorted(must_implement)),
    }
