"""The primary baseline candidate: Seekr FP8 checkpoint + ROCm vLLM.

Recipe re-fetched from the published model card
(https://huggingface.co/seekr-org/Inkling-2-Mini-FP8-ROCm) on 2026-11-30.
Fields not stated by the card (max batched tokens, concurrency) come from the
owner master task and are marked unverified until checked against the exact
engine build. The checkpoint is ~29 GB — never downloaded in coding tasks.
"""

from __future__ import annotations

from inference_factory.inference.profiles.model import (
    EnginePin,
    Fact,
    ProfileManifest,
    SpeculativeConfig,
)

HF_CARD = "https://huggingface.co/seekr-org/Inkling-2-Mini-FP8-ROCm"

SEEKR_FP8_ROCM_V1 = ProfileManifest(
    profile_id="seekr_fp8_rocm_v1",
    title="Seekr FP8 (E4M3FNUZ) Inkling-2-Mini on ROCm vLLM — one MI300X",
    model_id="seekr-org/Inkling-2-Mini-FP8-ROCm",
    model_revision=None,
    model_revision_verified=False,
    quantization=(
        "row-scaled FP8 E4M3FNUZ on expert tensors (converted from upstream NVFP4/MXFP8, "
        "2.41% relative RMS reconstruction error per model card); non-expert weights and "
        "DSpark draft keep upstream precision"
    ),
    engine=EnginePin(
        kind="vllm",
        repo_url=None,
        commit="391877c0f3",
        commit_verified=False,
    ),
    target_hardware="one physical AMD Instinct MI300X / gfx942",
    tensor_parallelism=1,
    rocm_requirements=("ROCm/HIP runtime matching the pinned engine build",),
    aiter=Fact(value=True, source=f"{HF_CARD} (VLLM_ROCM_USE_AITER=1)", verified=True),
    dspark=SpeculativeConfig(
        algorithm="dspark",
        draft_tokens=7,
        cli_form="vllm-json",
        config_json={"method": "dspark", "num_speculative_tokens": 7},
        verified=True,
    ),
    prefix_cache=Fact(
        value=True,
        source="engine default; explicit state must be re-verified against the pinned build",
        verified=False,
    ),
    batching={
        "max_num_batched_tokens": 2048,
        "max_num_seqs": 8,
    },
    context_limits={"max_model_len": 33280},
    compilation={"cudagraph_mode": "FULL_DECODE_ONLY"},
    environment={
        "HIP_FORCE_DEV_KERNARG": "0",
        "OMP_NUM_THREADS": "1",
        "VLLM_ROCM_USE_AITER": "1",
    },
    server_args=(
        ("--tensor-parallel-size", "1"),
        ("--max-model-len", "33280"),
        ("--max-num-batched-tokens", "2048"),
        ("--max-num-seqs", "8"),
        ("--gpu-memory-utilization", "0.65"),
    ),
    compatibility_notes=(
        "E4M3FNUZ is AMD-specific FP8; weights are NOT the official NVFP4/MXFP8 checkpoint",
        "concurrency 8 and max_num_batched_tokens 2048 come from the owner master task and "
        "are UNVERIFIED against the exact engine build",
        "exact Seekr vLLM repository/branch URL must be re-verified before any hardware run",
    ),
    local_status="MOCK_TESTED",
    hardware_status="UNQUALIFIED",
    lane="primary",
    benchmark_reference=(
        "model card (external evidence, NOT local): 32,768 input/384 output; "
        "conc 1: 246.3 decode tok/s; conc 8: 1,190.9 decode tok/s (technical documents), "
        "645.5 (prose); validation incl. 19/20 five-shot GSM8K sample"
    ),
)
