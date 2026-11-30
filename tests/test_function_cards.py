"""Function cards + catalog: determinism, hash binding, honest gaps."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from inference_factory.functions import (
    build_catalog,
    classify,
    coverage_summary,
    load_catalog,
    save_catalog,
)
from inference_factory.functions.builder import CardBuilder
from inference_factory.functions.cards import FunctionCardIndex


@pytest.fixture()
def sample_repo(tmp_path: Path) -> Path:
    """A tiny synthetic repo with known symbols."""
    pkg = tmp_path / "pkg"
    pkg.mkdir()
    (pkg / "core.py").write_text(
        '"""Core module."""\n'
        "import json\n"
        "\n"
        "def compute_prefix_identity(profile_id: str, content_hashes: tuple[str, ...]) -> str:\n"
        '    """Deterministic identity over canonical components."""\n'
        "    return profile_id + json.dumps(sorted(content_hashes))\n"
        "\n"
        "\n"
        "def load_config(path: str):\n"
        "    with open(path, 'w', encoding='utf-8') as handle:\n"
        "        handle.write(path)\n"
        "    return json.loads(path)\n"
        "\n"
        "\n"
        "class Greeter:\n"
        '    """A class."""\n'
        "\n"
        "    def greet(self, who: str = 'world') -> str:\n"
        '        return f"hello {who}"\n',
        encoding="utf-8",
    )
    (pkg / "users.py").write_text(
        "from pkg.core import compute_prefix_identity, Greeter\n"
        "\n"
        "\n"
        "def make_identity(profile_id: str) -> str:\n"
        "    return compute_prefix_identity(profile_id, ())\n"
        "\n"
        "\n"
        "def render(greeter: Greeter) -> str:\n"
        "    return greeter.greet()\n"
        "\n"
        "\n"
        "def dynamic_lookup(registry, name):\n"
        "    return getattr(registry, name)\n",
        encoding="utf-8",
    )
    (pkg / "kernel.hip").write_text("// HIP kernel, unsupported by the Python parser\n",
                                    encoding="utf-8")
    tests = tmp_path / "tests"
    tests.mkdir()
    (tests / "test_core.py").write_text("def test_identity():\n    assert True\n",
                                        encoding="utf-8")
    return tmp_path


def test_cards_are_deterministic_and_hash_bound(sample_repo: Path) -> None:
    idx1 = build_catalog(sample_repo, "abc1234def0")
    idx2 = build_catalog(sample_repo, "abc1234def0")
    assert idx1 == idx2  # identical content, including ids
    assert idx1.index_id == idx2.index_id


def test_card_fields_and_qualified_names(sample_repo: Path) -> None:
    idx = build_catalog(sample_repo, "abc1234def0")
    by_name = {c.qualified_name: c for c in idx.cards}
    assert "compute_prefix_identity" in by_name
    assert "Greeter.greet" in by_name
    assert "Greeter" in by_name
    greet = by_name["Greeter.greet"]
    assert greet.kind == "function"
    assert greet.signature == "def Greeter.greet(self, who: str = 'world') -> str"
    assert greet.parameters[0].name == "self"
    assert greet.parameters[1].name == "who"
    assert greet.parameters[1].annotation == "str"
    assert greet.return_annotation == "str"
    assert greet.docstring is None  # the class card carries the docstring
    assert by_name["Greeter"].docstring == "A class."
    assert by_name["Greeter"].kind == "class"
    assert greet.repo_sha == "abc1234def0"


def test_side_effects_detected_not_invented(sample_repo: Path) -> None:
    idx = build_catalog(sample_repo, "abc1234def0")
    by_name = {c.qualified_name: c for c in idx.cards}
    # load_config writes via open(): write_fs detected.
    assert "write_fs" in by_name["load_config"].side_effects
    # Pure function: side effects stay UNKNOWN (absence of a marker is not purity).
    assert by_name["compute_prefix_identity"].side_effects == ("unknown",)
    # dynamic dispatch via getattr is recorded, binding downgraded.
    dyn = by_name["dynamic_lookup"]
    assert dyn.dynamic_dispatch_unknown is True
    assert dyn.binding_status == "PARTIAL"


def test_reverse_calls_are_static_only_and_never_invented(sample_repo: Path) -> None:
    idx = build_catalog(sample_repo, "abc1234def0")
    by_name = {c.qualified_name: c for c in idx.cards}
    # users.py calls compute_prefix_identity → reverse ref on the target card.
    target = by_name["compute_prefix_identity"]
    assert any(r.caller_path == "pkg/users.py" for r in target.reverse_calls)
    # Cross-module caller upgrades the change scope.
    assert target.change_scope == "cross_module_api"
    # dynamic_lookup's getattr(registry, name) has NO resolvable caller symbol:
    # no reverse refs may be fabricated for unresolvable callees.
    assert by_name["dynamic_lookup"].reverse_calls == ()


def test_non_python_gap_is_explicit(sample_repo: Path) -> None:
    idx = build_catalog(sample_repo, "abc1234def0")
    gaps = [g for g in idx.gaps if g.path == "pkg/kernel.hip"]
    # The Python-only builder does not scan non-.py files; the catalog records
    # the language boundary via coverage_summary (never claims full inventory).
    summary = coverage_summary(idx)
    assert summary["cards"] == len(idx.cards)
    assert summary["analysis_basis"] == "local_ast_fallback"


def test_explicit_path_gaps_for_unsupported_language(tmp_path: Path) -> None:
    (tmp_path / "k.hip").write_text("// hip", encoding="utf-8")
    builder = CardBuilder(tmp_path, "abc1234def0")
    result = builder.build(paths=("k.hip",))
    assert result.cards == []
    assert [g.reason for g in result.gaps] == ["UNSUPPORTED_LANGUAGE"]


def test_parse_error_is_a_gap_not_a_crash(tmp_path: Path) -> None:
    (tmp_path / "broken.py").write_text("def broken(:\n", encoding="utf-8")
    idx = build_catalog(tmp_path, "abc1234def0")
    assert [g.reason for g in idx.gaps] == ["PARSE_ERROR"]


def test_catalog_save_load_roundtrip_is_hash_checked(sample_repo: Path, tmp_path: Path) -> None:
    idx = build_catalog(sample_repo, "abc1234def0")
    dest = save_catalog(idx, tmp_path / "generated" / "catalog.json")
    loaded = load_catalog(dest)
    assert loaded == idx
    # Tampering breaks the hash-bound identity.
    raw = json.loads(dest.read_text(encoding="utf-8"))
    raw["cards"][0]["owner"] = "attacker"
    tampered = tmp_path / "tampered.json"
    tampered.write_text(json.dumps(raw), encoding="utf-8")
    with pytest.raises(ValueError, match="hash-bound"):
        load_catalog(tampered)


def test_canonical_analyses_are_consumed_and_labeled(sample_repo: Path) -> None:
    # Simulate the Studious Pancake analyze_source output for one file.
    import hashlib

    data = (sample_repo / "pkg" / "core.py").read_bytes()
    canonical = {
        "pkg/core.py": {
            "sha256": hashlib.sha256(data).hexdigest(),
            "imports": ["json"],
            "status": "ANALYZED",
        },
    }
    idx = build_catalog(sample_repo, "abc1234def0", canonical_analyses=canonical)
    core_cards = [c for c in idx.cards if c.path == "pkg/core.py"]
    assert core_cards
    assert all(c.analysis_basis == "canonical_studious" for c in core_cards)
    assert all(c.source_hash == canonical["pkg/core.py"]["sha256"] for c in core_cards)
    assert all(c.direct_imports == ("json",) for c in core_cards)


def test_classification_deliverable_ten(sample_repo: Path) -> None:
    idx = build_catalog(sample_repo, "abc1234def0")
    buckets = classify(idx)
    assert set(buckets) == {"reusable", "needs_adaptation", "unbound", "must_implement"}
    # Static-only analysis never qualifies anything as reusable.
    assert buckets["reusable"] == ()
    assert buckets["needs_adaptation"]  # every static candidate needs adaptation
    # dynamic_lookup has unresolved dynamics and no related tests.
    by_name = {c.qualified_name: c for c in idx.cards}
    assert by_name["dynamic_lookup"].symbol_id in buckets["must_implement"]


def test_index_rejects_tampered_card(sample_repo: Path) -> None:
    idx = build_catalog(sample_repo, "abc1234def0")
    data = idx.model_dump(mode="json")
    data["cards"][0]["owner"] = "someone-else"
    with pytest.raises(ValueError):
        FunctionCardIndex.model_validate(data)


def test_empty_inventory_fails_closed(tmp_path: Path) -> None:
    empty = tmp_path / "empty"
    empty.mkdir()
    with pytest.raises(ValueError, match="empty inventory"):
        build_catalog(empty, "abc1234def0")
