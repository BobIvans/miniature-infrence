"""AMD ROCm agent tests."""

from __future__ import annotations

from inference_factory.compute.agents.amd_rocm_agent import AmdRocmAgent
from inference_factory.compute.agents.amd_smi_probe import normalize_amd_info


def test_amd_mock_unavailable_preserved():
    # probe returns missing metrics
    agent = AmdRocmAgent(
        node_id="a1",
        owner_subject_id="o",
        device_fingerprint="a" * 64,
        probe=lambda: {
            "device_uuid": "uuid-1",
            "gfx_arch": "gfx942",
            "vram_total_bytes": 1000,
        },
        paired=True,
    )
    snap = agent.snapshot()
    assert snap.vram_total_bytes == 1000
    assert snap.gpu_util_pct is None
    assert "gpu_util_pct" in snap.unavailable_metrics
    assert snap.temp_celsius is None


def test_amd_capabilities_vendor():
    agent = AmdRocmAgent(
        node_id="a2",
        owner_subject_id="o",
        device_fingerprint="a" * 64,
        probe=lambda: {
            "device_uuid": "u",
            "gfx_arch": "gfx942",
            "rocm_version": "6.0",
            "driver_version": "6.0",
            "available": True,
        },
    )
    caps = agent.capabilities()
    assert caps.accelerator_vendor.value == "AMD"
    assert caps.amd_rocm.gfx_arch == "gfx942"
    assert caps.nvidia_cuda is None


def test_normalize_amd_info():
    info = normalize_amd_info({"device_uuid": "u", "gfx_arch": "gfx942"})
    assert info["gfx_arch"] == "gfx942"
    assert info.get("gpu_util_pct") is None


def test_amd_health_probe_source():
    agent = AmdRocmAgent(
        node_id="a3",
        owner_subject_id="o",
        device_fingerprint="a" * 64,
        probe=lambda: {},
    )
    h = agent.health()
    assert h.probe_source == "AMDSMI"


def test_probe_amd_host_callable():
    from inference_factory.compute.agents.amd_smi_probe import probe_amd_host

    # Should not raise on non-AMD host
    res = probe_amd_host()
    assert res is None or isinstance(res, dict)
