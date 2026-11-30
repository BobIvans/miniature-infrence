"""infctl V2 subcommands: functions build/list/show + efficiency selftest."""

from __future__ import annotations

import json

from inference_factory.cli.main import main


def _all_json(text: str) -> list[dict]:
    """Parse concatenated JSON documents from CLI stdout."""
    decoder = json.JSONDecoder()
    docs: list[dict] = []
    idx = 0
    while idx < len(text):
        while idx < len(text) and text[idx] in " \t\r\n":
            idx += 1
        if idx >= len(text):
            break
        doc, end = decoder.raw_decode(text, idx)
        docs.append(doc)
        idx = end
    return docs


def test_functions_build_is_deterministic(tmp_path, capsys) -> None:
    out_a = tmp_path / "a.json"
    out_b = tmp_path / "b.json"
    rc_a = main(["functions", "build", "--repo-root", "src", "--repo-sha",
                 "abc1234def0", "--out", str(out_a),
                 "--paths", "inference_factory/efficiency"])
    rc_b = main(["functions", "build", "--repo-root", "src", "--repo-sha",
                 "abc1234def0", "--out", str(out_b),
                 "--paths", "inference_factory/efficiency"])
    assert rc_a == rc_b == 0
    summaries = _all_json(capsys.readouterr().out)
    assert len(summaries) == 2
    summary = summaries[0]
    # Everything except the per-run catalog_path is identical.
    for s in summaries:
        s.pop("catalog_path")
    assert summaries[0] == summaries[1]
    # The saved catalogs are byte-identical (created_at excluded from the hash).
    catalog_a = json.loads(out_a.read_text(encoding="utf-8"))
    catalog_b = json.loads(out_b.read_text(encoding="utf-8"))
    assert catalog_a == catalog_b
    assert catalog_a["repo_sha"] == "abc1234def0"
    assert len(catalog_a["cards"]) > 0
    # The stdout summary carries coverage + classification counts.
    assert summary["coverage"]["cards"] == len(catalog_a["cards"])
    assert summary["label"].startswith("SIMULATED")
    assert summary["index_id"] == catalog_a["index_id"]


def test_functions_list_and_show(tmp_path, capsys) -> None:
    catalog = tmp_path / "catalog.json"
    assert main(["functions", "build", "--repo-root", "src", "--repo-sha",
                 "abc1234def0", "--out", str(catalog),
                 "--paths", "inference_factory/efficiency"]) == 0
    capsys.readouterr()
    assert main(["functions", "list", "--catalog", str(catalog), "--limit", "3"]) == 0
    listed = [json.loads(line) for line in capsys.readouterr().out.strip().splitlines()]
    assert len(listed) == 3
    assert main(["functions", "show", "--catalog", str(catalog),
                 "--symbol", listed[0]["symbol_id"]]) == 0
    shown = _all_json(capsys.readouterr().out)[0]
    assert shown["symbol_id"] == listed[0]["symbol_id"]
    assert main(["functions", "show", "--catalog", str(catalog),
                 "--symbol", "fn-does-not-exist"]) == 1


def test_efficiency_selftest_prints_simulated_metrics(capsys) -> None:
    rc = main(["efficiency", "selftest"])
    assert rc == 0
    metrics = _all_json(capsys.readouterr().out)[0]
    assert metrics["label"].startswith("SIMULATED")
    assert metrics["deterministic_offload"]["agent_spawns_avoided"] == 1
    assert metrics["context_budgeter"]["allocation_rounds"] == 1
