"""NVIDIA NVML / nvidia-smi probe (read-only)."""

from __future__ import annotations

import shutil
import subprocess
from typing import Any

try:
    import pynvml  # type: ignore
except Exception:  # pragma: no cover
    pynvml = None


def probe_nvidia() -> dict[str, Any] | None:
    if pynvml is not None:
        try:
            pynvml.nvmlInit()
            count = pynvml.nvmlDeviceGetCount()
            if count == 0:
                pynvml.nvmlShutdown()
                return None
            h = pynvml.nvmlDeviceGetHandleByIndex(0)
            info: dict[str, Any] = {}
            info["device_uuid"] = (
                pynvml.nvmlDeviceGetUUID(h).decode()
                if hasattr(pynvml.nvmlDeviceGetUUID(h), "decode")
                else str(pynvml.nvmlDeviceGetUUID(h))
            )
            info["product_name"] = pynvml.nvmlDeviceGetName(h)
            if isinstance(info["product_name"], bytes):
                info["product_name"] = info["product_name"].decode()
            info["vram_total_bytes"] = pynvml.nvmlDeviceGetMemoryInfo(h).total
            info["vram_used_bytes"] = pynvml.nvmlDeviceGetMemoryInfo(h).used
            try:
                info["temp_celsius"] = pynvml.nvmlDeviceGetTemperature(
                    h, pynvml.NVML_TEMPERATURE_GPU
                )
            except Exception:
                info["temp_celsius"] = None
            try:
                util = pynvml.nvmlDeviceGetUtilizationRates(h)
                info["gpu_util_pct"] = util.gpu
            except Exception:
                info["gpu_util_pct"] = None
            try:
                info["power_watts"] = pynvml.nvmlDeviceGetPowerUsage(h) / 1000.0
            except Exception:
                info["power_watts"] = None
            try:
                info["compute_capability"] = None
                major, minor = pynvml.nvmlDeviceGetCudaComputeCapability(h)
                info["compute_capability"] = f"sm_{major}{minor}"
            except Exception:
                pass
            try:
                info["driver_version"] = pynvml.nvmlSystemGetDriverVersion()
                if isinstance(info["driver_version"], bytes):
                    info["driver_version"] = info["driver_version"].decode()
            except Exception:
                info["driver_version"] = None
            pynvml.nvmlShutdown()
            return info
        except Exception:
            try:
                pynvml.nvmlShutdown()
            except Exception:
                pass
            return None

    exe = shutil.which("nvidia-smi")
    if exe is None:
        return None
    try:
        out = subprocess.run(
            [
                exe,
                "--query-gpu=uuid,name,memory.total,memory.used,"
                "temperature.gpu,utilization.gpu,power.draw,driver_version",
                "--format=csv,noheader,nounits",
            ],
            capture_output=True,
            text=True,
            timeout=10,
            shell=False,
        )
        if out.returncode != 0:
            return None
        line = out.stdout.strip().splitlines()[0] if out.stdout.strip() else ""
        parts = [p.strip() for p in line.split(",")]
        info = {}
        if len(parts) >= 8:
            info["device_uuid"] = parts[0]
            info["product_name"] = parts[1]
            info["vram_total_bytes"] = _mb_to_bytes(parts[2])
            info["vram_used_bytes"] = _mb_to_bytes(parts[3])
            info["temp_celsius"] = _to_float(parts[4])
            info["gpu_util_pct"] = _to_float(parts[5])
            info["power_watts"] = _to_float(parts[6])
            info["driver_version"] = parts[7]
        return info
    except Exception:
        return None


def _to_float(v):
    if v is None:
        return None
    try:
        return float(str(v).strip())
    except (ValueError, TypeError):
        return None


def _mb_to_bytes(v):
    f = _to_float(v)
    if f is None:
        return None
    return int(f * 1024 * 1024)


def probe_nvidia_host() -> dict[str, Any] | None:
    return probe_nvidia()
