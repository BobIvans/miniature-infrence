"""Profile registry and hardware-qualification gate."""

from __future__ import annotations

from inference_factory.inference.profiles.challengers import (
    LLAMACPP_ROCMFPX_V1,
    RADIANCE_IQ4R_DFLASH2_V1,
    SGLANG_MINI_ROCM_V1,
)
from inference_factory.inference.profiles.model import ProfileManifest
from inference_factory.inference.profiles.seekr import SEEKR_FP8_ROCM_V1

PROFILES: dict[str, ProfileManifest] = {
    p.profile_id: p
    for p in (
        SEEKR_FP8_ROCM_V1,
        RADIANCE_IQ4R_DFLASH2_V1,
        SGLANG_MINI_ROCM_V1,
        LLAMACPP_ROCMFPX_V1,
    )
}


def get_profile(profile_id: str) -> ProfileManifest:
    if profile_id not in PROFILES:
        raise KeyError(f"unknown profile {profile_id!r}; known: {sorted(PROFILES)}")
    return PROFILES[profile_id]


def list_profiles() -> list[dict]:
    return [
        {
            "profile_id": p.profile_id,
            "lane": p.lane,
            "local_status": p.local_status,
            "hardware_status": p.hardware_status,
            "title": p.title,
        }
        for p in PROFILES.values()
    ]


def assert_not_hardware_qualified(profile: ProfileManifest) -> None:
    """Hardware gate: nothing in this repository may claim gfx942 SUPPORTED.

    Without hardware execution no backend is hardware-qualified; the manifest
    validator already rejects SUPPORTED at construction, and this guard is the
    runtime check used before any rendering or promotion.
    """
    if profile.hardware_status in ("SUPPORTED",):
        raise ValueError(
            f"profile {profile.profile_id} claims hardware SUPPORTED without evidence — refused"
        )


# GFX942 support confusion guards (INF-083 acceptance rules).
def assert_no_gfx942_confusion(profile: ProfileManifest) -> None:
    notes = " ".join(profile.compatibility_notes)
    banned = (
        "SGLang #52751 is Mini on gfx950",
        "SGLang #53100 is Inkling-2-SMALL on gfx942",
    )
    if profile.hardware_status != "UNQUALIFIED" and profile.hardware_status != "BLOCKED":
        for b in banned:
            if b in notes:
                raise ValueError(
                    f"profile {profile.profile_id} references unproven upstream support while "
                    f"claiming status {profile.hardware_status}"
                )
