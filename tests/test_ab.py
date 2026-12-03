"""A/B experiment receipt tests."""

from inference_factory.benchmarking import config_identity, run_ab_experiment
from inference_factory.inference.profiles import get_profile


WORKLOAD = {"name": "mixed-agent-smoke", "sessions": 8, "context_bins": ["8K-32K"]}


def test_config_identity_is_immutable():
    base = get_profile("seekr_fp8_rocm_v1")
    cand = get_profile("sglang_mini_rocm_v1")
    id1 = config_identity(base, cand, WORKLOAD)
    id2 = config_identity(base, cand, WORKLOAD)
    id3 = config_identity(base, cand, {**WORKLOAD, "sessions": 9})
    assert id1 == id2 and id1 != id3  # any config change changes identity


def test_receipt_without_measurement_is_simulated():
    receipt = run_ab_experiment(
        get_profile("seekr_fp8_rocm_v1"), get_profile("radiance_iq4r_dflash2_v1"), WORKLOAD
    )
    assert receipt["evidence"]["label"] == "SIMULATED"
    assert receipt["evidence"]["measured"] is False
    assert "NOT MI300X evidence" in receipt["evidence"]["hardware_claim"]
    assert receipt["evidence"]["code_revision"]  # exact code revision recorded


def test_receipt_with_mock_runner():
    def runner(base, cand, workload):
        return {"base_metrics": {"decode_tps_sim": 100.0},
                "candidate_metrics": {"decode_tps_sim": 120.0}}

    receipt = run_ab_experiment(
        get_profile("seekr_fp8_rocm_v1"), get_profile("sglang_mini_rocm_v1"), WORKLOAD,
        runner=runner,
    )
    assert receipt["results"]["candidate_metrics"]["decode_tps_sim"] == 120.0
    assert receipt["evidence"]["label"] == "SIMULATED"  # no measured artifact attached
