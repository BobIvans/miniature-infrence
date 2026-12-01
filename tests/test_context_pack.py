"""Context pack tests: hash-bound to exact SHA, provenance, byte budget."""

from __future__ import annotations

import pytest

from inference_factory.context.context_pack_builder import (
    ContextPackBuilder,
    PackRequest,
)
from inference_factory.repo_intel.mock import MockRepoIntelligenceProvider
from inference_factory.repo_intel.provider import RepoIntelEntry

SHA = "abc1234abcd"


def entry(path, symbol=None, h="h-default"):
    return RepoIntelEntry(path=path, symbol=symbol, byte_start=0, byte_end=10,
                          content_hash=h)


def provider_with_data():
    return MockRepoIntelligenceProvider(
        entries={
            "symbols": (entry("src/mod/a.py", "func_a"),),
            "dependency_closure": (entry("src/mod/b.py", "func_b"),),
            "reverse_dependency_closure": (entry("src/app/c.py", "func_c"),),
            "related_tests": (entry("tests/test_mod.py", "test_a"),),
            "recent_diffs": (entry("src/mod/a.py", h="diff-hash"),),
            "coverage": (entry("docs/patterns.md", h="pat-hash"),),
        }
    )


def pack_request(**overrides):
    fields = dict(
        request_id="req-1",
        task_id="task-1",
        repo_sha=SHA,
        owned_paths=("src/mod/a.py",),
        owned_symbols=("func_a",),
        include_tool_schemas=True,
        tool_schemas_json='{"read_file": {"type": "object"}}',
        budget_bytes=64_000,
    )
    fields.update(overrides)
    return PackRequest(**fields)


def test_pack_is_hash_bound_to_exact_sha(fixed_now):
    builder = ContextPackBuilder(provider_with_data())
    pack_a = builder.build(pack_request(), now=fixed_now())
    assert pack_a.pack_id.startswith("pack-")
    # Rebuilding on a different repo SHA changes the pack identity.
    other = builder.build(pack_request(repo_sha="def5678cdef"), now=fixed_now())
    assert other.pack_id != pack_a.pack_id
    assert other.blocks[0].provenance.repo_sha == "def5678cdef"
    # Deterministic rebuild on the same inputs is identical.
    again = builder.build(pack_request(), now=fixed_now())
    assert again.pack_id == pack_a.pack_id


def test_pack_has_provenance_per_block(fixed_now):
    pack = ContextPackBuilder(provider_with_data()).build(pack_request(), now=fixed_now())
    for block in pack.blocks:
        assert block.provenance.source_ref
        assert block.provenance.content_hash
        assert 0.0 <= block.provenance.relevance <= 1.0
        assert block.provenance.freshness in ("current", "stale", "unknown")
    types = [b.block_type for b in pack.blocks]
    assert types[0] == "task_scope"
    assert "symbols" in types and "related_tests" in types and "tool_schemas" in types


def test_tool_schemas_only_when_requested(fixed_now):
    builder = ContextPackBuilder(provider_with_data())
    with_tools = builder.build(pack_request(), now=fixed_now())
    without = builder.build(pack_request(include_tool_schemas=False,
                                         tool_schemas_json=None), now=fixed_now())
    assert "tool_schemas" in [b.block_type for b in with_tools.blocks]
    assert "tool_schemas" not in [b.block_type for b in without.blocks]


def test_never_whole_repo_budget_enforced(fixed_now):
    """A tiny budget drops low-relevance blocks instead of overflowing."""
    builder = ContextPackBuilder(provider_with_data())
    pack = builder.build(pack_request(budget_bytes=600), now=fixed_now())
    assert pack.total_bytes <= 600
    assert pack.truncated is True
    # task_scope is mandatory and survives truncation.
    assert pack.blocks[0].block_type == "task_scope"


def test_stale_snapshot_is_recorded_as_stale(fixed_now):
    provider = MockRepoIntelligenceProvider(
        entries={"symbols": (entry("src/mod/a.py", "func_a"),)},
        status_overrides={"symbols": "STALE"},
    )
    pack = ContextPackBuilder(provider).build(pack_request(), now=fixed_now())
    sym = next(b for b in pack.blocks if b.block_type == "symbols")
    assert sym.provenance.freshness == "stale"
    assert sym.provenance.provider_status == "STALE"


def test_provider_unavailable_degrades_explicitly(fixed_now):
    pack = ContextPackBuilder(None).build(pack_request(), now=fixed_now())
    types = [b.block_type for b in pack.blocks]
    assert "task_scope" in types and "tool_schemas" in types
    assert all(b.provenance.provider_status == "LOCAL" for b in pack.blocks)
    assert "provider unavailable" in pack.notes
    # Still deterministic and hash-bound.
    again = ContextPackBuilder(None).build(pack_request(), now=fixed_now())
    assert again.pack_id == pack.pack_id


def test_unsupported_language_is_noted_not_crashing(fixed_now):
    provider = MockRepoIntelligenceProvider(
        entries={},
        status_overrides={m: "UNSUPPORTED_LANGUAGE" for m in (
            "symbols", "dependency_closure", "reverse_dependency_closure",
            "related_tests", "recent_diffs", "coverage")},
    )
    pack = ContextPackBuilder(provider).build(pack_request(), now=fixed_now())
    assert "UNSUPPORTED_LANGUAGE" in pack.provider_statuses
