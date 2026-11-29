"""Challenger and fallback lanes.

Radiance IQ4R-V4 + DFlash2: gfx942/MI300X is UNQUALIFIED until the exact
kernels, model artifact and runtime pass the hardware gate; two-R9700 results
are not MI300X evidence; the IQ4R-V4 artifact identity could not be verified
upstream as of 2026-11-30 (DFlash2 drafter exists at
huggingface.co/incoai/Inkling-2-Mini-DFlash2).

SGLang: independent challenger; Inkling-2-Small/gfx950 support assumptions
must not be transferred to Inkling-2-Mini/gfx942.

llama.cpp/ROCmFPX: correctness-reference and fallback lane with exact build
identity (must include the #32790 NVFP4 scale fix).
"""

from __future__ import annotations

from inference_factory.inference.profiles.model import (
    EnginePin,
    Fact,
    ProfileManifest,
    SpeculativeConfig,
)

RADIANCE_IQ4R_DFLASH2_V1 = ProfileManifest(
    profile_id="radiance_iq4r_dflash2_v1",
    title="Radiance — Inkling-2-Mini IQ4R-V4 + DFlash2 (challenger)",
    model_id="Inkling-2-Mini IQ4R-V4 (artifact identity UNVERIFIED upstream)",
    quantization="IQ4R-V4 (identity unverified; never relabel as the official checkpoint)",
    engine=EnginePin(kind="radiance", repo_url=None, commit=None, commit_verified=False),
    target_hardware="one physical AMD Instinct MI300X / gfx942",
    tensor_parallelism=1,
    aiter=None,
    dspark=SpeculativeConfig(
        algorithm="dflash2",
        draft_tokens=None,
        cli_form="none",
        config_json=None,
        verified=False,
    ),
    prefix_cache=None,
    batching={},
    context_limits={},
    compilation={},
    environment={},
    server_args=(),
    compatibility_notes=(
        "UNQUALIFIED on gfx942/MI300X until kernels + artifact + runtime pass the hardware gate",
        "two-R9700 results are NOT MI300X evidence",
        "IQ4R-V4 quantization artifact identity UNVERIFIED upstream (could not be located "
        "as of 2026-11-30); DFlash2 drafter exists at huggingface.co/incoai/Inkling-2-Mini-DFlash2",
    ),
    local_status="MOCK_TESTED",
    hardware_status="UNQUALIFIED",
    lane="challenger",
    benchmark_reference="none — no verified artifact/runtime",
)

SGLANG_MINI_ROCM_V1 = ProfileManifest(
    profile_id="sglang_mini_rocm_v1",
    title="SGLang — Inkling-2-Mini ROCm (independent challenger)",
    model_id="thinkingmachines/Inkling-2-Mini",
    quantization="official mixed NVFP4 (experts L0-19) / MXFP8 (L20-23) checkpoint",
    engine=EnginePin(kind="sglang", repo_url=None, commit=None, commit_verified=False),
    target_hardware="one physical AMD Instinct MI300X / gfx942",
    tensor_parallelism=1,
    aiter=Fact(value=False, source="SGLang lane does not use the vLLM AITER switch", verified=True),
    dspark=SpeculativeConfig(
        algorithm="dspark",
        draft_tokens=None,
        cli_form="sglang-flag",
        config_json=None,
        verified=True,
    ),
    prefix_cache=Fact(
        value=True,
        source="SGLang Unified Radix Cache is the default first tier",
        verified=True,
    ),
    batching={},
    context_limits={},
    compilation={},
    environment={},
    server_args=(("--speculative-algorithm", "DSPARK"),),
    compatibility_notes=(
        "Mini + gfx942 is BLOCKED_UNQUALIFIED: cookbook lists gfx950 and refuses other ROCm GPUs",
        "SGLang #52751 is Mini on gfx950; #53100 is Inkling-2-SMALL on gfx942 — neither is Mini on gfx942",
        "never transplant vLLM scheduler code/flags into SGLang (TASK_002 §3)",
        "vLLM JSON --speculative-config syntax is forbidden in SGLang launchers",
    ),
    local_status="MOCK_TESTED",
    hardware_status="BLOCKED",
    lane="challenger",
    benchmark_reference="none on gfx942",
)

LLAMACPP_ROCMFPX_V1 = ProfileManifest(
    profile_id="llamacpp_rocmfpx_v1",
    title="llama.cpp / ROCmFPX — correctness reference and fallback lane",
    model_id="thinkingmachines/Inkling-2-Mini (GGUF/ROCmFPX variants; identity per-run)",
    quantization="per-build; must be named exactly and never relabeled as the official checkpoint",
    engine=EnginePin(
        kind="llamacpp",
        repo_url="https://github.com/ggml-org/llama.cpp",
        commit="396ed2ccea7dc5e02adde8f154261b9f6d1047f0",
        commit_verified=True,
    ),
    target_hardware="one physical AMD Instinct MI300X / gfx942",
    tensor_parallelism=1,
    aiter=None,
    dspark=None,
    prefix_cache=None,
    batching={},
    context_limits={},
    compilation={},
    environment={},
    server_args=(),
    compatibility_notes=(
        "pin a build containing BOTH the Mini mix() operand reorder (#32855 / commit "
        "396ed2ccea7dc5e02adde8f154261b9f6d1047f0) and the #32790 NVFP4 double-halved "
        "scales fix; run backend op tests before any throughput claim",
        "#32855's reported 14-18% MI300X prefill gain is a commit-message claim until "
        "independently reproduced",
        "ROCmFPX GGUF variants cannot be compared as identical weights without naming them",
    ),
    local_status="MOCK_TESTED",
    hardware_status="UNQUALIFIED",
    lane="fallback",
    benchmark_reference="commit-message claims only — not measured evidence",
)
