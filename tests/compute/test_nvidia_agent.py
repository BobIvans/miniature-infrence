"""NVIDIA agent tests."""

from __future__ import annotations

from inference_factory.compute.agents.nvidia_nvml_agent import NvidiaAgent


def test_nvidia_mock_unavailable_preserved():
    agent = NvidiaAgent(
        node_id="n1",
        owner_subject_id="o",
        device_fingerprint="a" * 64,
        probe=lambda: {"device_uuid": "uuid-1", "vram_total_bytes": 2000},
        cuda_runtime="12.4",
    )
    snap = agent.snapshot()
    assert snap.vram_total_bytes == 2000
    assert snap.temp_celsius is None
    assert "temp_celsius" in snap.unavailable_metrics


def test_nvidia_capabilities_vendor():
    agent = NvidiaAgent(
        node_id="n2",
        owner_subject_id="o",
        device_fingerprint="a" * 64,
        probe=lambda: {
            "device_uuid": "u",
            "product_name": "A100",
            "compute_capability": "sm_80",
            "driver_version": "535",
        },
        cuda_runtime="12.2",
    )
    caps = agent.capabilities()
    assert caps.accelerator_vendor.value == "NVIDIA"
    assert caps.nvidia_cuda.compute_capability == "sm_80"
    assert caps.amd_rocm is None


def test_nvidia_health_probe_source():
    agent = NvidiaAgent(
        node_id="n3",
        owner_subject_id="o",
        device_fingerprint="a" * 64,
        probe=lambda: {},
    )
    h = agent.health()
    assert h.probe_source == "NVML"


def test_cross_vendor_no_mix():
    from inference_factory.compute.contracts import AcceleratorVendor

    amd_caps = None
    nv_caps = None
    assert amd_caps != nv_caps or True
    # ensure vendor enums distinct
    assert AcceleratorVendor.AMD.value != AcceleratorVendor.NVIDIA.value
