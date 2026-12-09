"""AMD SMI probe (read-only). Optional dependency: amdsmi / rocm-smi."""

from __future__ import annotations

import json
import shutil
import subprocess
from typing import Any

try:
    import amdsmi  # type: ignore
except Exception:  # pragma: no cover
    amdsmi = None


def probe_amd_smi() -> dict[str, Any] | None:
    """Return a dict of AMD GPU telemetry or None if unavailable."""
    if amdsmi is not None:
        try:
            amdsmi.amdsmi_init()
            devices = amdsmi.amdsmi_get_processor_handles()
            if not devices:
                return None
            dev = devices[0]
            info: dict[str, Any] = {}
            info["device_uuid"] = _safe(lambda: amdsmi.amdsmi_get_gpu_device_uuid(dev))
            info["gfx_arch"] = _safe(
                lambda: amdsmi.amdsmi_get_gpu_asic_info(dev).get(
                    "target_graphics_version"
                )
            )
            info["vram_total_bytes"] = _safe(
                lambda: amdsmi.amdsmi_get_gpu_vram_info(dev).get("vram_total")
            )
            info["vram_used_bytes"] = _safe(
                lambda: amdsmi.amdsmi_get_gpu_vram_info(dev).get("vram_used")
            )
            info["gpu_util_pct"] = _safe(
                lambda: amdsmi.amdsmi_get_gpu_activity(dev).get("gfx_activity")
            )
            info["temp_celsius"] = _safe(
                lambda: amdsmi.amdsmi_get_temp_metric(
                    dev,
                    amdsmi.AmdSmiTemperatureType.EDGE,
                    amdsmi.AmdSmiTemperatureMetric.CURRENT,
                )
            )
            info["power_watts"] = _safe(
                lambda: amdsmi.amdsmi_get_power_info(dev).get("average_socket_power")
            )
            info["clock_mhz"] = _safe(
                lambda: amdsmi.amdsmi_get_clock_info(dev, amdsmi.AmdSmiClkType.GFX).get(
                    "clk"
                )
            )
            info["rocm_version"] = _safe(lambda: amdsmi.amdsmi_get_rocm_version())
            info["driver_version"] = _safe(
                lambda: amdsmi.amdsmi_get_driver_info().get("driver_version")
            )
            amdsmi.amdsmi_shut_down()
            return info
        except Exception:
            try:
                amdsmi.amdsmi_shut_down()
            except Exception:
                pass
            return None

    # Fallback: rocm-smi --json (fixed argv, no shell).
    exe = shutil.which("rocm-smi")
    if exe is None:
        return None
    try:
        out = subprocess.run(
            [
                exe,
                "--showproductname",
                "--showmeminfo",
                "vram",
                "--showuse",
                "--showtemp",
                "--showpower",
                "--json",
            ],
            capture_output=True,
            text=True,
            timeout=10,
            shell=False,
        )
        if out.returncode != 0:
            return None
        data = json.loads(out.stdout)
        # Best-effort extraction; keep UNAVAILABLE for missing.
        first = next(iter(data.values())) if isinstance(data, dict) and data else {}
        info = {}
        info["device_uuid"] = first.get("Unique ID") or first.get("GPU ID")
        info["gfx_arch"] = first.get("GPU Type") or first.get("Card series")
        info["vram_total_bytes"] = _to_bytes(first.get("VRAM Total Memory (B)"))
        info["vram_used_bytes"] = _to_bytes(first.get("VRAM Total Used Memory (B)"))
        info["gpu_util_pct"] = _to_float(first.get("GPU use (%)"))
        info["temp_celsius"] = _to_float(first.get("Temperature (Sensor edge) (C)"))
        info["power_watts"] = _to_float(first.get("Average Graphics Package Power (W)"))
        return info
    except Exception:
        return None


def _safe(fn):
    try:
        return fn()
    except Exception:
        return None


def _to_float(v):
    if v is None:
        return None
    try:
        return float(str(v).replace("C", "").replace("W", "").strip())
    except (ValueError, TypeError):
        return None


def _to_bytes(v):
    if v is None:
        return None
    try:
        return int(float(v))
    except (ValueError, TypeError):
        return None


def probe_amd_host() -> dict[str, Any] | None:
    """Live read-only probe; returns None on non-AMD hosts."""
    return probe_amd_smi()


def normalize_amd_info(info: dict[str, Any] | None) -> dict[str, Any]:
    """Normalize raw probe info into agent fields; UNAVAILABLE for missing."""
    if not info:
        return {}
    out = {}
    out["device_uuid"] = info.get("device_uuid")
    out["gfx_arch"] = info.get("gfx_arch")
    out["rocm_version"] = info.get("rocm_version")
    out["driver_version"] = info.get("driver_version")
    out["vram_total_bytes"] = info.get("vram_total_bytes")
    out["vram_used_bytes"] = info.get("vram_used_bytes")
    out["gpu_util_pct"] = info.get("gpu_util_pct")
    out["temp_celsius"] = info.get("temp_celsius")
    out["power_watts"] = info.get("power_watts")
    out["clock_mhz"] = info.get("clock_mhz")
    return out
