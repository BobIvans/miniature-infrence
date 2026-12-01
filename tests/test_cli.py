"""CLI smoke tests."""

import json

from inference_factory.cli.main import main


def test_selftest_end_to_end(capsys):
    rc = main(["selftest"])
    out = capsys.readouterr().out
    assert rc == 0
    assert "ACCEPTED" in out
    assert "SIMULATED" in out  # receipts must never look like real evidence


def test_schema_export(tmp_path):
    rc = main(["schema", "export", str(tmp_path / "out")])
    assert rc == 0
    assert (tmp_path / "out" / "schemas" / "ChangeIntent.schema.json").exists()


def test_goal_validate_ok_and_fail(tmp_path, goal):
    p = tmp_path / "goal.json"
    p.write_text(json.dumps(goal.model_dump(mode="json")), encoding="utf-8")
    assert main(["goal", "validate", str(p)]) == 0
    bad = goal.model_copy(update={"acceptance_criteria": ()})
    p2 = tmp_path / "bad_goal.json"
    p2.write_text(json.dumps(bad.model_dump(mode="json")), encoding="utf-8")
    assert main(["goal", "validate", str(p2)]) == 1


def test_plan_validate_roundtrip(tmp_path, goal, task):
    from inference_factory.contracts.task import TaskGraph

    p = tmp_path / "plan.json"
    payload = {
        "goal": goal.model_dump(mode="json"),
        "graph": TaskGraph(goal_id=goal.goal_id, tasks=(task,)).model_dump(mode="json"),
    }
    p.write_text(json.dumps(payload), encoding="utf-8")
    assert main(["plan", "validate", str(p)]) == 0
