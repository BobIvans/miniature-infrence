"""RuntimeProfile binding to ProfileManifest and ComputeNode."""

from __future__ import annotations

from inference_factory.compute.contracts import (
    RuntimeProfile,
    verify_profile_matches_node as _verify_profile_matches_node,
)
from inference_factory.inference.profiles.model import ProfileManifest


def profile_manifest_to_runtime_profile(
    manifest: ProfileManifest, vendor: str, arch: str | None = None
) -> RuntimeProfile:
    from inference_factory.compute.contracts import AcceleratorVendor

    v = (
        AcceleratorVendor(vendor)
        if vendor in ("AMD", "NVIDIA", "CPU", "NONE")
        else AcceleratorVendor.NONE
    )
    runtime_name = (
        "ROCm"
        if v == AcceleratorVendor.AMD
        else ("CUDA" if v == AcceleratorVendor.NVIDIA else "CPU")
    )
    return RuntimeProfile(
        profile_id=manifest.profile_id,
        vendor=v,
        arch=arch or manifest.target_hardware,
        min_vram_bytes=None,
        runtime_name=runtime_name,
        profile_manifest_id=manifest.profile_id,
    )


def verify_profile_matches_node(profile, node):
    return _verify_profile_matches_node(profile, node)
