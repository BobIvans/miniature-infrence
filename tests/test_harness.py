"""Replay harness tests: deterministic SIMULATED receipts, A/B, CLI entry."""

from __future__ import annotations

import json

from inference_factory.benchmarking.harness import (
    ReplayHarness,
    load_manifest,
    manifest_sha256,
)
from inference_factory.ledger.store import EventStore

MANIFEST_PATH = "manifests/agent_mix.yaml"


def harness():
    store = EventStore(":memory:", now=lambda: 1_700_000_000)
    return ReplayHarness(store, repo_sha="test-sha"), store


def test_replay_produces_simulated_receipt():
    h, store = harness()
    manifest = load_manifest(MANIFEST_PATH)
    receipt = h.replay(manifest)
    assert receipt["label"] == "SIMULATED"
    assert receipt["measured"] is False
    assert "NOT MI300X evidence" in receipt["hardware_claim"]
    assert "SIMULATED" in receipt["note"]
    assert receipt["manifest_sha256"] == manifest_sha256(manifest)
    assert receipt["decisions"]["ADMITTED"] > 0
    totals = receipt["counters"]
    assert totals["output_tokens"] is not None
    assert totals["cached_input_tokens"] is not None
    # Output and total TPS are reported separately.
    assert receipt["rates"]["output_tps"] != receipt["rates"]["total_tps"]
    store.close()


def test_replay_is_deterministic_for_same_manifest_and_seed():
    manifest = load_manifest(MANIFEST_PATH)
    receipts = []
    for _ in range(2):
        h, store = harness()
        receipts.append(h.replay(manifest, store_artifact=False))
        store.close()
    assert receipts[0] == receipts[1]


def test_cold_vs_warm_prefix_changes_cache_accounting():
    manifest_cold = load_manifest("manifests/agent_mix_cold_prefix.yaml")
    manifest_warm = load_manifest("manifests/agent_mix_warm_prefix.yaml")
    h, store = harness()
    cold = h.replay(manifest_cold, store_artifact=False)
    warm = h.replay(manifest_warm, store_artifact=False)
    assert cold["counters"]["cached_input_tokens"] == 0
    assert warm["counters"]["cached_input_tokens"] > 0
    # Same committed output in both — cached input is never output.
    assert cold["counters"]["output_tokens"] == warm["counters"]["output_tokens"]
    store.close()


def test_heavy_prefill_queueing_visible_in_decisions():
    manifest = load_manifest(MANIFEST_PATH)
    manifest = dict(manifest)
    manifest["queue"] = dict(manifest["queue"], max_active_streams=2,
                             max_active_heavy_ctx=1, protected_decode_streams=1)
    h, store = harness()
    receipt = h.replay(manifest, store_artifact=False)
    assert receipt["decisions"]["QUEUED"] > 0
    store.close()


def test_ab_replay_is_simulated_and_sequential():
    h, store = harness()
    manifest = load_manifest("manifests/ab_seekr_vs_llamacpp.yaml")
    receipt = h.replay_ab(manifest, store_artifact=False)
    assert receipt["evidence"]["label"] == "SIMULATED"
    assert "sequential" in receipt["results"]["note"]
    assert receipt["base_profile"]["profile_id"] == "seekr_fp8_rocm_v1"
    assert receipt["candidate_profile"]["profile_id"] == "llamacpp_rocmfpx_v1"
    store.close()


def test_receipt_stored_as_content_addressed_artifact():
    h, store = harness()
    manifest = load_manifest(MANIFEST_PATH)
    receipt = h.replay(manifest)
    assert receipt["receipt_artifact_id"].startswith("art-")
    content, meta = store.get_artifact(receipt["receipt_artifact_id"])
    stored = json.loads(content)
    assert stored["label"] == "SIMULATED"
    assert meta.get("manifest_sha256") == receipt["manifest_sha256"]
    store.close()


def test_manifest_loader_validates_required_keys(tmp_path):
    bad = tmp_path / "bad.yaml"
    bad.write_text('{"name": "x"}', encoding="utf-8")
    try:
        load_manifest(bad)
        raise AssertionError("expected ValueError")
    except ValueError as exc:
        assert "seed" in str(exc)


def test_cli_replay_end_to_end(tmp_path, capsys):
    from inference_factory.cli.main import main

    out_path = tmp_path / "receipt.json"
    rc = main(["replay", MANIFEST_PATH, "--out", str(out_path)])
    assert rc == 0
    captured = capsys.readouterr().out
    receipt = json.loads(captured)
    assert receipt["label"] == "SIMULATED"
    written = json.loads(out_path.read_text(encoding="utf-8"))
    assert written["hardware_claim"].startswith("NOT MI300X evidence")
