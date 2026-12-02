"""Explicitly gated one-MI300X live benchmark for an OpenAI-compatible server."""
from __future__ import annotations

import hashlib
import json
import statistics
import time
import uuid
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from typing import Any, Callable
from urllib.parse import urlparse

from inference_factory.accounting.counters import CounterSet, from_usage, output_tps, total_tps
from inference_factory.inference.backends.openai_compatible import OpenAICompatibleBackend
from inference_factory.inference.backends.types import (
    BackendCapabilities, GenerateRequest, RuntimeIdentity, UsageReport,
)

TARGET_OUTPUT_TOKENS_PER_HOUR = 30_000_000
TARGET_OUTPUT_TPS = TARGET_OUTPUT_TOKENS_PER_HOUR / 3600.0
_SYNTHETIC_SYSTEM = (
    "You are a coding throughput benchmark. Return only Python code. "
    "Do not include markdown fences or prose."
)
_SYNTHETIC_USER = (
    "Write a self-contained Python function normalize_route(path: str) -> str "
    "that collapses duplicate slashes, preserves a leading slash, removes a "
    "trailing slash except for root, and rejects a null byte with ValueError. "
    "Include a short docstring and type hints. Produce implementation only."
)


class LiveBenchmarkError(RuntimeError):
    """Fail-closed live benchmark refusal."""


@dataclass(frozen=True)
class GpuEvidence:
    captured_at_utc: str
    gpu_count: int
    product_name: str
    architecture: str
    device_uuid: str
    vram_type: str
    vram_size_mb: int
    rocm_driver: str
    amd_smi_api_sha256: str
    source: str = "AMD_SMI_PYTHON_API"


@dataclass(frozen=True)
class LiveBenchmarkConfig:
    endpoint_url: str
    model_id: str
    profile_id: str
    model_revision: str
    tokenizer_sha256: str
    engine: str
    engine_commit: str
    container_digest: str
    rocm_version: str
    approval_ref: str
    gpu_price_evidence_ref: str
    gpu_hourly_rate_usd: float
    max_cost_usd: float
    max_runtime_seconds: int = 3600
    concurrency_levels: tuple[int, ...] = (1, 2, 4, 8)
    repetitions: int = 3
    trial_seconds: int = 30
    soak_seconds: int = 1800
    warmup_requests: int = 2
    max_output_tokens: int = 512
    request_timeout_seconds: int = 90

    def validate(self, *, require_approval: bool) -> str:
        parsed = urlparse(self.endpoint_url)
        if parsed.scheme not in {"http", "https"} or not parsed.hostname:
            raise LiveBenchmarkError("endpoint_url must be an HTTP(S) URL")
        host = parsed.hostname.lower()
        local = host in {"localhost", "127.0.0.1", "::1"} or host.endswith(".localhost")
        if not local:
            raise LiveBenchmarkError("MI300X benchmark only accepts loopback endpoints")
        if parsed.username or parsed.password or parsed.query or parsed.fragment:
            raise LiveBenchmarkError("endpoint_url must not embed credentials or query data")
        for field in (
            "model_id", "profile_id", "model_revision", "tokenizer_sha256",
            "engine", "engine_commit", "container_digest", "rocm_version",
            "gpu_price_evidence_ref",
        ):
            if not getattr(self, field).strip():
                raise LiveBenchmarkError(f"{field} is required")
        if len(self.tokenizer_sha256) != 64 or any(
            c not in "0123456789abcdef" for c in self.tokenizer_sha256
        ):
            raise LiveBenchmarkError("tokenizer_sha256 must be a full lowercase SHA-256")
        if require_approval and not self.approval_ref.strip():
            raise LiveBenchmarkError("live execution requires operator approval_ref")
        if self.gpu_hourly_rate_usd <= 0 or self.max_cost_usd <= 0:
            raise LiveBenchmarkError("GPU hourly price and max_cost_usd must be positive")
        if self.max_runtime_seconds < 60:
            raise LiveBenchmarkError("max_runtime_seconds must be at least 60")
        if not self.concurrency_levels or any(c < 1 or c > 128 for c in self.concurrency_levels):
            raise LiveBenchmarkError("concurrency levels must be between 1 and 128")
        if tuple(sorted(set(self.concurrency_levels))) != self.concurrency_levels:
            raise LiveBenchmarkError("concurrency levels must be unique and ascending")
        if self.repetitions < 3:
            raise LiveBenchmarkError("at least three measured repetitions are required")
        if self.trial_seconds < 5 or self.soak_seconds < 60:
            raise LiveBenchmarkError("trial_seconds must be >=5 and soak_seconds >=60")
        if not 1 <= self.warmup_requests <= 100:
            raise LiveBenchmarkError("warmup_requests must be in 1..100")
        if not 1 <= self.max_output_tokens <= 8192:
            raise LiveBenchmarkError("max_output_tokens must be in 1..8192")
        if not 5 <= self.request_timeout_seconds <= 300:
            raise LiveBenchmarkError("request_timeout_seconds must be in 5..300")
        planned = (
            self.repetitions * self.trial_seconds * len(self.concurrency_levels)
            + self.soak_seconds
            + self.warmup_requests * self.request_timeout_seconds
        )
        cost_runtime = self.max_cost_usd / self.gpu_hourly_rate_usd * 3600.0
        allowed = min(self.max_runtime_seconds, cost_runtime)
        if planned > allowed:
            raise LiveBenchmarkError(
                f"planned benchmark exceeds time/cost envelope: {planned}s > {allowed:.1f}s"
            )
        return host


def collect_mi300x_evidence() -> GpuEvidence:
    """Read GPU identity from AMD SMI; no GPU settings are changed."""
    try:
        import amdsmi
    except ImportError as exc:
        raise LiveBenchmarkError("AMD SMI Python API is unavailable") from exc
    initialized = False
    try:
        amdsmi.amdsmi_init()
        initialized = True
        handles = amdsmi.amdsmi_get_processor_handles()
        if len(handles) != 1:
            raise LiveBenchmarkError(f"expected exactly one GPU, detected {len(handles)}")
        handle = handles[0]
        asic = amdsmi.amdsmi_get_gpu_asic_info(handle)
        board = amdsmi.amdsmi_get_gpu_board_info(handle)
        vram = amdsmi.amdsmi_get_gpu_vram_info(handle)
        device_uuid = str(amdsmi.amdsmi_get_gpu_device_uuid(handle))
        driver = amdsmi.amdsmi_get_gpu_driver_info(handle)
        payload = {
            "asic": asic, "board": board, "vram": vram,
            "uuid": device_uuid, "driver": driver,
        }
        raw_sha = hashlib.sha256(
            json.dumps(payload, sort_keys=True, default=str).encode("utf-8")
        ).hexdigest()
        evidence = GpuEvidence(
            captured_at_utc=datetime.now(timezone.utc).isoformat(),
            gpu_count=1,
            product_name=str(asic.get("market_name") or board.get("product_name") or ""),
            architecture=str(asic.get("target_graphics_version") or "").lower(),
            device_uuid=device_uuid,
            vram_type=str(vram.get("vram_type") or "UNKNOWN"),
            vram_size_mb=int(vram.get("vram_size") or 0),
            rocm_driver=json.dumps(driver, sort_keys=True, default=str),
            amd_smi_api_sha256=raw_sha,
        )
        validate_gpu_evidence(evidence)
        return evidence
    except LiveBenchmarkError:
        raise
    except Exception as exc:  # noqa: BLE001
        raise LiveBenchmarkError(f"AMD SMI discovery failed: {exc}") from exc
    finally:
        if initialized:
            try:
                amdsmi.amdsmi_shut_down()
            except Exception:
                pass


def validate_gpu_evidence(evidence: GpuEvidence) -> None:
    if evidence.gpu_count != 1:
        raise LiveBenchmarkError(f"expected exactly one physical GPU, got {evidence.gpu_count}")
    if "MI300X" not in evidence.product_name.upper():
        raise LiveBenchmarkError(f"expected MI300X, got {evidence.product_name!r}")
    if evidence.architecture != "gfx942":
        raise LiveBenchmarkError(f"expected gfx942, got {evidence.architecture!r}")
    if not evidence.device_uuid.strip() or len(evidence.amd_smi_api_sha256) != 64:
        raise LiveBenchmarkError("AMD SMI identity or evidence hash is incomplete")
    if evidence.vram_size_mb <= 0:
        raise LiveBenchmarkError("AMD SMI did not report VRAM capacity")


def _percentile(values: list[float], percentile: float) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    index = min(len(ordered) - 1, max(0, int((len(ordered) - 1) * percentile)))
    return ordered[index]


def summarize_trial(
    *,
    counters: list[CounterSet],
    wall_seconds: float,
    ttft_seconds: list[float],
    latency_seconds: list[float],
) -> dict[str, Any]:
    measured = [c for c in counters if c.measured and c.output_tokens is not None]
    output = output_tps(measured, wall_seconds) if measured else None
    total = total_tps(measured, wall_seconds) if measured else None
    return {
        "wall_seconds": round(wall_seconds, 6),
        "counters": {
            "input_tokens": sum(c.input_tokens or 0 for c in measured),
            "cached_input_tokens": sum(c.cached_input_tokens or 0 for c in measured),
            "uncached_prefill_tokens": sum(c.uncached_prefill_tokens or 0 for c in measured),
            "output_tokens": sum(c.output_tokens or 0 for c in measured),
            "code_output_tokens": None,
            "requests_with_exact_usage": len(measured),
            "requests_without_exact_usage": len(counters) - len(measured),
        },
        "output_tps": output,
        "total_tps": total,
        "output_tokens_per_hour": output * 3600.0 if output is not None else None,
        "code_output_tps": None,
        "code_output_status": "UNAVAILABLE_NO_EXACT_CODE_TOKEN_COUNTER",
        "ttft_seconds": {
            "p50": _percentile(ttft_seconds, .50),
            "p90": _percentile(ttft_seconds, .90),
            "p99": _percentile(ttft_seconds, .99),
        },
        "end_to_end_latency_seconds": {
            "p50": _percentile(latency_seconds, .50),
            "p90": _percentile(latency_seconds, .90),
            "p99": _percentile(latency_seconds, .99),
        },
    }


def _generate_one(
    backend: OpenAICompatibleBackend,
    *,
    model_id: str,
    max_output_tokens: int,
) -> tuple[CounterSet, float, float, str | None]:
    request_id = f"mi300x-{uuid.uuid4().hex}"
    request = GenerateRequest(
        request_id=request_id,
        session_id=f"bench-{request_id}",
        model=model_id,
        messages=(
            {"role": "system", "content": _SYNTHETIC_SYSTEM},
            {"role": "user", "content": _SYNTHETIC_USER},
        ),
        max_tokens=max_output_tokens,
        temperature=0.0,
        stream=True,
        include_usage=True,
    )
    started = time.monotonic()
    first_delta = None
    error = None
    for event in backend.generate_stream(request):
        now = time.monotonic()
        if event.type == "delta" and first_delta is None:
            first_delta = now - started
        elif event.type == "error":
            error = event.error or "backend stream error"
            break
    completed = time.monotonic()
    usage: UsageReport | None = backend.collect_usage(request_id)
    counter = (
        from_usage(usage)
        if usage and usage.measured
        else CounterSet(request_id=request_id, measured=False, source="unavailable")
    )
    return counter, (
        first_delta if first_delta is not None else completed - started
    ), completed - started, error


def _run_window(
    backend: OpenAICompatibleBackend,
    *,
    model_id: str,
    concurrency: int,
    seconds: int,
    max_output_tokens: int,
    overall_deadline: float,
) -> dict[str, Any]:
    started = time.monotonic()
    counters: list[CounterSet] = []
    ttft: list[float] = []
    latencies: list[float] = []
    errors: list[str] = []
    waves = 0
    with ThreadPoolExecutor(max_workers=concurrency) as pool:
        while time.monotonic() - started < seconds and time.monotonic() < overall_deadline:
            waves += 1
            futures = [
                pool.submit(
                    _generate_one,
                    backend,
                    model_id=model_id,
                    max_output_tokens=max_output_tokens,
                )
                for _ in range(concurrency)
            ]
            for future in as_completed(futures):
                try:
                    counter, first_token, latency, error = future.result()
                except Exception as exc:  # noqa: BLE001
                    errors.append(type(exc).__name__)
                    continue
                if error:
                    errors.append(error[:200])
                counters.append(counter)
                if not counter.measured or counter.output_tokens is None:
                    errors.append("EXACT_USAGE_UNAVAILABLE")
                ttft.append(first_token)
                latencies.append(latency)
    wall = max(time.monotonic() - started, .001)
    result = summarize_trial(
        counters=counters, wall_seconds=wall,
        ttft_seconds=ttft, latency_seconds=latencies,
    )
    result.update({
        "concurrency": concurrency, "waves": waves,
        "requests": len(ttft), "errors": errors[:100],
        "error_count": len(errors),
    })
    return result


def build_preflight_receipt(config: LiveBenchmarkConfig) -> dict[str, Any]:
    """Describe the live run without probing hardware or making a network call."""
    host = config.validate(require_approval=False)
    planned = (
        config.repetitions * config.trial_seconds * len(config.concurrency_levels)
        + config.soak_seconds
        + config.warmup_requests * config.request_timeout_seconds
    )
    runtime_ceiling = min(
        config.max_runtime_seconds,
        config.max_cost_usd / config.gpu_hourly_rate_usd * 3600.0,
    )
    return {
        "schema": "miniature.mi300x-live-benchmark-preflight.v1",
        "status": "PREFLIGHT_ONLY",
        "label": "NOT_GPU_EVIDENCE",
        "endpoint_host": host,
        "model_id": config.model_id,
        "profile_id": config.profile_id,
        "engine": config.engine,
        "engine_commit": config.engine_commit,
        "container_digest": config.container_digest,
        "rocm_version": config.rocm_version,
        "concurrency_levels": list(config.concurrency_levels),
        "repetitions": config.repetitions,
        "trial_seconds": config.trial_seconds,
        "soak_seconds": config.soak_seconds,
        "planned_seconds": planned,
        "runtime_ceiling_seconds": runtime_ceiling,
        "gpu_hourly_rate_usd": config.gpu_hourly_rate_usd,
        "max_cost_usd": config.max_cost_usd,
        "planned_gpu_rental_estimate_usd": planned * config.gpu_hourly_rate_usd / 3600.0,
        "target_output_tokens_per_hour": TARGET_OUTPUT_TOKENS_PER_HOUR,
        "required_output_tps": TARGET_OUTPUT_TPS,
        "execution_started": False,
        "cloud_instance_created": False,
        "model_downloaded": False,
    }


def run_live_benchmark(
    config: LiveBenchmarkConfig,
    *,
    api_key: str | None = None,
    gpu_probe: Callable[[], GpuEvidence] = collect_mi300x_evidence,
) -> dict[str, Any]:
    """Run explicitly authorized local-endpoint measurements on one MI300X."""
    host = config.validate(require_approval=True)
    evidence = gpu_probe()
    validate_gpu_evidence(evidence)
    capabilities = BackendCapabilities(
        backend_id=f"{config.profile_id}-live",
        model_id=config.model_id,
        quantization="operator-pinned; see run receipt",
        device_arch=evidence.architecture,
        max_context_tokens=None,
        streaming=True,
        available_metrics=("amd_smi_identity", "engine_usage"),
    )
    identity = RuntimeIdentity(
        backend_id=capabilities.backend_id,
        engine=config.engine,
        engine_commit=config.engine_commit,
        container_digest=config.container_digest,
        rocm_version=config.rocm_version,
        gpu_identity=evidence.device_uuid,
        profile_id=config.profile_id,
    )
    backend = OpenAICompatibleBackend(
        base_url=config.endpoint_url,
        model_id=config.model_id,
        capabilities=capabilities,
        identity=identity,
        timeout_seconds=config.request_timeout_seconds,
        api_key=api_key,
    )
    health = backend.health()
    if not health.ok:
        raise LiveBenchmarkError(f"serving endpoint health check failed: {health.detail}")

    runtime_ceiling = min(
        config.max_runtime_seconds,
        int(config.max_cost_usd / config.gpu_hourly_rate_usd * 3600.0),
    )
    started = time.monotonic()
    overall_deadline = started + runtime_ceiling
    warmup_results = []
    for _ in range(config.warmup_requests):
        if time.monotonic() >= overall_deadline:
            raise LiveBenchmarkError("budget/time envelope exhausted during warm-up")
        counter, ttft, latency, error = _generate_one(
            backend, model_id=config.model_id,
            max_output_tokens=config.max_output_tokens,
        )
        warmup_results.append({
            "usage_available": counter.measured and counter.output_tokens is not None,
            "ttft_seconds": ttft,
            "latency_seconds": latency,
            "error": error,
        })
        if not counter.measured or counter.output_tokens is None or error:
            raise LiveBenchmarkError("warm-up did not return exact engine usage")

    trials = []
    for concurrency in config.concurrency_levels:
        for repetition in range(config.repetitions):
            if time.monotonic() >= overall_deadline:
                raise LiveBenchmarkError("budget/time envelope exhausted before all repetitions")
            trial = _run_window(
                backend,
                model_id=config.model_id,
                concurrency=concurrency,
                seconds=config.trial_seconds,
                max_output_tokens=config.max_output_tokens,
                overall_deadline=overall_deadline,
            )
            trial["repetition"] = repetition + 1
            trials.append(trial)
            if trial["requests"] == 0:
                raise LiveBenchmarkError("trial produced no requests with exact usage")
            if trial["error_count"]:
                raise LiveBenchmarkError(f"trial had {trial['error_count']} errors")

    grouped: dict[int, list[float]] = {}
    for trial in trials:
        value = trial.get("output_tps")
        if isinstance(value, (int, float)):
            grouped.setdefault(int(trial["concurrency"]), []).append(float(value))
    if not grouped:
        raise LiveBenchmarkError("no exact output token throughput was measured")
    medians = {c: statistics.median(values) for c, values in grouped.items()}
    best_concurrency = max(medians, key=medians.get)
    if time.monotonic() >= overall_deadline:
        raise LiveBenchmarkError("budget/time envelope exhausted before sustained soak")

    soak = _run_window(
        backend,
        model_id=config.model_id,
        concurrency=best_concurrency,
        seconds=config.soak_seconds,
        max_output_tokens=config.max_output_tokens,
        overall_deadline=overall_deadline,
    )
    finished = time.monotonic()
    elapsed = max(finished - started, .001)
    estimated_cost = elapsed * config.gpu_hourly_rate_usd / 3600.0
    all_values = [value for values in grouped.values() for value in values]
    target_numeric = (
        bool(all_values)
        and statistics.median(all_values) >= TARGET_OUTPUT_TPS
        and (soak.get("output_tps") or 0.0) >= TARGET_OUTPUT_TPS
    )
    return {
        "schema": "miniature.mi300x-live-benchmark-receipt.v1",
        "status": "MEASURED",
        "label": "MEASURED_SINGLE_PHYSICAL_MI300X",
        "approval_ref": config.approval_ref,
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "elapsed_seconds": round(elapsed, 6),
        "estimated_gpu_rental_cost_usd": round(estimated_cost, 6),
        "gpu_cost_scope": "GPU_RENTAL_ESTIMATE_ONLY_EXCLUDES_STORAGE_NETWORK_TAX_AND_PROVIDER_MINIMUMS",
        "gpu_hourly_rate_usd": config.gpu_hourly_rate_usd,
        "max_cost_usd": config.max_cost_usd,
        "max_runtime_seconds": runtime_ceiling,
        "gpu_evidence": asdict(evidence),
        "endpoint_host": host,
        "model": {
            "model_id": config.model_id,
            "revision": config.model_revision,
            "tokenizer_sha256": config.tokenizer_sha256,
        },
        "runtime": {
            "profile_id": config.profile_id,
            "engine": config.engine,
            "engine_commit": config.engine_commit,
            "container_digest": config.container_digest,
            "rocm_version": config.rocm_version,
            "gpu_count": evidence.gpu_count,
            "gpu_architecture": evidence.architecture,
        },
        "warmup": warmup_results,
        "concurrency_trials": trials,
        "median_output_tps_by_concurrency": medians,
        "selected_soak_concurrency": best_concurrency,
        "sustained_soak": soak,
        "output_tokens_per_hour_target": TARGET_OUTPUT_TOKENS_PER_HOUR,
        "required_output_tps": TARGET_OUTPUT_TPS,
        "numeric_target_status": (
            "NUMERICALLY_REACHED_REQUIRES_QUALITY_REVIEW"
            if target_numeric else "NOT_REACHED_OR_UNQUALIFIED"
        ),
        "code_output_tokens": None,
        "code_output_tps": None,
        "coding_automation_quality_status": "NOT_EVALUATED_BY_THROUGHPUT_BENCHMARK",
        "independent_evaluator_required": True,
        "input_tokens": sum(int(t["counters"]["input_tokens"]) for t in trials)
        + int(soak["counters"]["input_tokens"]),
        "cached_input_tokens": sum(
            int(t["counters"]["cached_input_tokens"]) for t in trials
        ) + int(soak["counters"]["cached_input_tokens"]),
        "output_tokens": sum(int(t["counters"]["output_tokens"]) for t in trials)
        + int(soak["counters"]["output_tokens"]),
        "total_tps_is_not_output_tps": True,
        "raw_generation_text_saved": False,
        "cloud_instance_created": False,
        "model_downloaded": False,
    }
