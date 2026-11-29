"""Profile manifest, renderer and hardware-gate tests."""

import pytest

from inference_factory.inference.profiles import (
    PROFILES,
    assert_not_hardware_qualified,
    get_profile,
    render_command,
    render_config_json,
    render_dry_run,
)
from inference_factory.inference.profiles.model import ProfileManifest

SEEKR = "seekr_fp8_rocm_v1"


def test_all_known_profiles_present():
    assert set(PROFILES) == {
        "seekr_fp8_rocm_v1",
        "radiance_iq4r_dflash2_v1",
        "sglang_mini_rocm_v1",
        "llamacpp_rocmfpx_v1",
    }


def test_seekr_profile_exact_recipe():
    p = get_profile(SEEKR)
    assert p.model_id == "seekr-org/Inkling-2-Mini-FP8-ROCm"
    assert p.engine.commit == "391877c0f3"
    assert p.tensor_parallelism == 1
    assert p.environment == {
        "HIP_FORCE_DEV_KERNARG": "0",
        "OMP_NUM_THREADS": "1",
        "VLLM_ROCM_USE_AITER": "1",
    }
    assert dict(p.server_args)["--max-model-len"] == "33280"
    assert dict(p.server_args)["--gpu-memory-utilization"] == "0.65"
    assert dict(p.server_args)["--max-num-batched-tokens"] == "2048"
    assert p.dspark.config_json == {"method": "dspark", "num_speculative_tokens": 7}
    assert p.compilation == {"cudagraph_mode": "FULL_DECODE_ONLY"}
    assert p.hardware_status == "UNQUALIFIED"  # never locally qualified
    assert p.aiter.verified is True


def test_seekr_command_is_exact_and_deterministic():
    p = get_profile(SEEKR)
    cmd1 = render_command(p)
    cmd2 = render_command(p)
    assert cmd1 == cmd2  # byte-identical re-render
    assert "vllm serve seekr-org/Inkling-2-Mini-FP8-ROCm" in cmd1
    assert "--tensor-parallel-size 1" in cmd1
    assert ('--speculative-config {"method":"dspark","num_speculative_tokens":7}') in cmd1
    assert "--compilation-config {\"cudagraph_mode\":\"FULL_DECODE_ONLY\"}" in cmd1
    assert "HIP_FORCE_DEV_KERNARG=0" in cmd1


def test_dry_run_has_no_side_effect_language():
    text = render_dry_run(get_profile(SEEKR))
    assert "DRY RUN" in text
    assert "UNQUALIFIED" in text
    # The dry-run must never present external reference numbers as local.
    assert "NOT local" in text or "external evidence" in text.lower()


def test_no_profile_can_claim_gfx942_supported():
    for pid in PROFILES:
        assert PROFILES[pid].hardware_status != "SUPPORTED"
        assert_not_hardware_qualified(PROFILES[pid])  # gate passes only for non-SUPPORTED


def test_supported_construction_is_impossible():
    base = get_profile(SEEKR).model_dump()
    base["hardware_status"] = "SUPPORTED"
    with pytest.raises(ValueError, match="cannot be hardware-SUPPORTED"):
        ProfileManifest(**base)


def test_radiance_is_unqualified_and_notes_r9700():
    p = get_profile("radiance_iq4r_dflash2_v1")
    assert p.hardware_status == "UNQUALIFIED"
    assert any("R9700" in n for n in p.compatibility_notes)
    assert any("UNVERIFIED" in n or "unverified" in n for n in p.compatibility_notes)


def test_sglang_cannot_use_vllm_json_flags():
    p = get_profile("sglang_mini_rocm_v1")
    assert p.dspark.cli_form == "sglang-flag"
    cmd = render_command(p)
    assert "--speculative-algorithm DSPARK" in cmd
    assert "--speculative-config" not in cmd
    assert p.hardware_status == "BLOCKED"


def test_llamacpp_pins_both_fixes():
    p = get_profile("llamacpp_rocmfpx_v1")
    assert p.engine.commit == "396ed2ccea7dc5e02adde8f154261b9f6d1047f0"
    assert any("#32790" in n for n in p.compatibility_notes)


def test_config_json_is_stable_identity_input():
    p = get_profile(SEEKR)
    assert render_config_json(p) == render_config_json(p)
