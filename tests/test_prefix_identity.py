"""Prefix identity tests: hash-bound identity, evidence-gated reuse."""

from __future__ import annotations

import pytest

from inference_factory.context.prefix_identity import (
    PrefixIdentityRecord,
    build_identity_record,
    compute_prefix_identity,
    reuse_allowed,
)

BASE = dict(
    profile_id="seekr_fp8_rocm_v1",
    prompt_version="v7",
    tool_schema_version="tools-2026-11-30",
    repo_sha="abc1234abcd",
    content_hashes=("h1", "h2"),
)


def test_identity_is_deterministic_and_hash_bound():
    a = compute_prefix_identity(**BASE)
    b = compute_prefix_identity(**BASE)
    assert a == b
    assert a.startswith("pfx-")


def test_any_component_change_changes_identity():
    base = compute_prefix_identity(**BASE)
    variants = [
        {**BASE, "profile_id": "llamacpp_rocmfpx_v1"},
        {**BASE, "prompt_version": "v8"},
        {**BASE, "tool_schema_version": "tools-2026-12-01"},
        {**BASE, "repo_sha": "def5678cdef"},
        {**BASE, "content_hashes": ("h1", "h2", "h3")},
    ]
    for variant in variants:
        assert compute_prefix_identity(**variant) != base


def test_record_validates_against_components():
    record = build_identity_record(now=1, **BASE)
    assert record.identity == compute_prefix_identity(**BASE)
    with pytest.raises(ValueError):
        PrefixIdentityRecord(
            identity="pfx-forged", computed_at_unix=1, **BASE
        )


def test_reuse_requires_exact_identity_and_hit_evidence():
    a = compute_prefix_identity(**BASE)
    b = compute_prefix_identity(**{**BASE, "repo_sha": "def5678cdef"})
    # Mismatched identity: never reuse, regardless of evidence.
    assert not reuse_allowed(identity_a=a, identity_b=b, cached_token_evidence=500)
    # Matching identity without backend hit evidence: no reuse claim.
    assert not reuse_allowed(identity_a=a, identity_b=a, cached_token_evidence=None)
    assert not reuse_allowed(identity_a=a, identity_b=a, cached_token_evidence=0)
    # Matching identity plus measured backend hit evidence: reuse.
    assert reuse_allowed(identity_a=a, identity_b=a, cached_token_evidence=500)


def test_similar_prompts_never_imply_reuse():
    """Identity is over explicit versions, not prompt text similarity."""
    a = compute_prefix_identity(**BASE)
    nearly = compute_prefix_identity(**{**BASE, "content_hashes": ("h1", "h2!")})
    assert a != nearly
    assert not reuse_allowed(identity_a=a, identity_b=nearly, cached_token_evidence=999)
