"""Offline replay harness (INF-074): deterministic workload manifests.

The harness tests SCHEDULER AND CONTROL-PLANE DECISIONS — admission,
fairness, backpressure, accounting — not fabricated throughput. Every
synthetic result is labeled SIMULATED; the receipt schema is identical for
measured runs so live measurements can replace the mock providers without a
schema change.

Manifest keys (JSON or YAML — JSON is valid YAML):
    name, seed, profile_id, mode: {type: open_loop|closed_loop,
        arrival_rate_seconds | concurrency}, workload: [{task_class, count,
        prompt_tokens, output_tokens}], prefix: cold|warm,
    queue: {max_active_streams, max_active_heavy_ctx, ...},
    ab: {base_profile_id, candidate_profile_id} (optional)
"""

from __future__ import annotations

import hashlib
import itertools
import json
from pathlib import Path

from inference_factory.accounting.counters import (
    CounterSet,
    merge_totals,
    output_tps,
    total_tps,
)
from inference_factory.benchmarking.ab import code_revision, run_ab_experiment
from inference_factory.inference.admission import (
    AdmissionConfig,
    ClassBins,
    InferenceAdmissionScheduler,
    InferenceRequest,
    classify_context,
)
from inference_factory.inference.backends.types import UsageReport
from inference_factory.inference.kv.accounting import KvEstimator, KvProfileParams
from inference_factory.ledger.artifacts import ArtifactStore
from inference_factory.ledger.store import EventStore

SIMULATED_NOTE = "SIMULATED offline replay — not MI300X evidence"


def load_manifest(path: str | Path) -> dict:
    """Load a workload manifest. Uses PyYAML when present; plain JSON is
    always accepted (JSON is valid YAML) so the core stays dependency-free."""
    raw = Path(path).read_text(encoding="utf-8")
    try:
        import yaml  # type: ignore[import-not-found]

        data = yaml.safe_load(raw)
    except ImportError:
        data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError(f"manifest {path} must deserialize to an object")
    for key in ("name", "seed", "mode", "workload"):
        if key not in data:
            raise ValueError(f"manifest {path} missing required key {key!r}")
    return data


def manifest_sha256(manifest: dict) -> str:
    blob = json.dumps(manifest, sort_keys=True).encode("utf-8")
    return hashlib.sha256(blob).hexdigest()[:32]


class MockGpuMetrics:
    """Deterministic SIMULATED metrics provider (never real GPU data)."""

    def __init__(self, seed: int, *, baseline_tpot_ms: float = 20.0) -> None:
        self._state = seed & 0xFFFFFFFF
        self.baseline_tpot_ms = baseline_tpot_ms
        self.snapshots = 0

    def _next(self) -> int:
        # xorshift for a fixed reproducible sequence
        x = self._state
        x ^= (x << 13) & 0xFFFFFFFF
        x ^= x >> 17
        x ^= (x << 5) & 0xFFFFFFFF
        self._state = x
        return x

    def tpot_ms(self, load_ratio: float = 1.0) -> float:
        jitter = 0.9 + (self._next() % 21) / 100.0  # 0.9..1.1
        return round(self.baseline_tpot_ms * load_ratio * jitter, 3)

    def metrics_snapshot(self) -> dict:
        self.snapshots += 1
        return {
            "provider": "mock",
            "label": "SIMULATED",
            "active_streams": 0,
            "note": SIMULATED_NOTE,
        }


def _requests_from_manifest(manifest: dict, *, now_base: int) -> list[InferenceRequest]:
    bins = ClassBins()
    requests: list[InferenceRequest] = []
    seq = itertools.count(1)
    for entry in manifest["workload"]:
        task_class = entry.get("task_class") or classify_context(int(entry["prompt_tokens"]))
        count = int(entry.get("count", 1))
        for _i in range(count):
            n = next(seq)
            requests.append(
                InferenceRequest(
                    request_id=f"req-{n:06d}",
                    session_id=f"sess-{n:06d}",
                    context_length=int(entry["prompt_tokens"]),
                    estimated_uncached_prefill_tokens=int(
                        entry.get("uncached_prefill_tokens",
                                  entry["prompt_tokens"] if manifest.get("prefix") == "cold"
                                  else max(0, entry["prompt_tokens"] // 4))),
                    prefix_cache_identity=entry.get("prefix_identity"),
                    max_output_tokens=int(entry.get("output_tokens", 256)),
                    priority=int(entry.get("priority", 5)),
                    profile_id=manifest.get("profile_id", "unknown"),
                    task_class=task_class,
                    created_at_unix=now_base + n,
                )
            )
    return requests


class ReplayHarness:
    """Deterministic offline replay through the canonical admission authority.

    The harness runs on its OWN internal fixed clock so the same manifest and
    seed always produce the same receipt — never wall-clock dependent.
    """

    START_UNIX = 1_700_000_000

    def __init__(self, store: EventStore, *, repo_sha: str = "unknown",
                 start_unix: int | None = None) -> None:
        self._store = store
        self._artifacts = ArtifactStore(store)
        self._repo_sha = repo_sha
        clock = [int(start_unix or self.START_UNIX)]

        def now() -> int:
            return clock[0]

        def advance(seconds: int) -> None:
            clock[0] += int(seconds)

        now.advance = advance  # type: ignore[attr-defined]
        self._now = now

    # ------------------------------------------------------------------ replay
    def replay(self, manifest: dict, *, store_artifact: bool = True) -> dict:
        seed = int(manifest["seed"])
        metrics = MockGpuMetrics(seed)
        mode = manifest["mode"]
        mode_type = mode.get("type", "closed_loop")

        queue_cfg = manifest.get("queue", {})
        config = AdmissionConfig(
            max_active_streams=int(queue_cfg.get("max_active_streams", 8)),
            max_active_heavy_ctx=int(queue_cfg.get("max_active_heavy_ctx", 2)),
            protected_decode_streams=int(queue_cfg.get("protected_decode_streams", 1)),
            max_output_token_budget=int(queue_cfg.get("max_output_token_budget", 65_536)),
            max_queue_depth=int(queue_cfg.get("max_queue_depth", 2_000)),
        )
        kv_params = KvProfileParams(
            layers=int(queue_cfg.get("kv_layers", 80)),
            kv_heads=int(queue_cfg.get("kv_heads", 8)),
            head_dim=int(queue_cfg.get("kv_head_dim", 128)),
            dtype_bytes=2,
        )
        estimator = KvEstimator(kv_params)

        def kv_pressure(request: InferenceRequest):
            report = estimator.estimate(
                context_tokens=request.context_length,
                extra_output_tokens=request.max_output_tokens,
                concurrent_streams=1,
            )
            capacity = queue_cfg.get("kv_capacity_bytes")
            if capacity:
                report = report.model_copy(update={"capacity_bytes": int(capacity),
                                                   "ratio": report.estimated_bytes / int(capacity)})
            return report

        scheduler = InferenceAdmissionScheduler(
            self._store, config=config, kv_pressure=kv_pressure,
            now=self._now, repo_sha=self._repo_sha,
        )
        scheduler.set_tpot_baseline(metrics.baseline_tpot_ms)

        now_base = int(self._now())
        requests = _requests_from_manifest(manifest, now_base=now_base)
        by_id = {r.request_id: r for r in requests}

        concurrency = max(1, int(mode.get("concurrency", 8)))
        arrival_step = max(1, int(mode.get("arrival_step_seconds", 1)))
        window_seconds = max(1, int(mode.get("window_seconds", 1)))

        counters: list[CounterSet] = []
        decisions = {"ADMITTED": 0, "QUEUED": 0, "REJECTED_POLICY": 0, "CANCELLED": 0}
        completion_order: list[str] = []
        wall_ticks = 0

        pending: list[InferenceRequest] = list(requests)
        admitted_ids: set[str] = set()
        queued_ids: set[str] = set()
        stagnation = 0
        while pending and stagnation < 64:
            for request in list(pending):
                if len(admitted_ids) >= concurrency:
                    break
                if request.request_id in admitted_ids or request.request_id in queued_ids:
                    continue  # active or waiting; the scheduler tracks them
                decision = scheduler.admit(request)
                decisions[decision.outcome] = decisions.get(decision.outcome, 0) + 1
                if decision.outcome == "ADMITTED":
                    admitted_ids.add(request.request_id)
                elif decision.outcome == "QUEUED":
                    queued_ids.add(request.request_id)
                elif decision.outcome in ("REJECTED_POLICY", "CANCELLED"):
                    pending.remove(request)

            # Drain promotions move queued sessions into active streams.
            promoted = {r.request_id for r in scheduler.active_streams()}
            admitted_ids |= promoted
            queued_ids -= promoted

            active = scheduler.active_streams()
            if not admitted_ids and not active:
                # Queue saturated with nothing running: age the queue and
                # retry; a bounded stagnation cap keeps this deterministic.
                stagnation += 1
                self._advance(arrival_step)
                scheduler.drain()
                continue

            stagnation = 0
            for record in active:  # one decode window
                request = by_id[record.request_id]
                load_ratio = 1.0 + 0.1 * (len(active) / max(1, config.max_active_streams))
                tpot = metrics.tpot_ms(load_ratio)
                usage = self._simulated_usage(request, manifest, metrics)
                counters.append(usage)
                scheduler.complete(request.request_id, usage=usage,
                                   wall_seconds=tpot / 1000.0, tpot_ms=tpot)
                pending.remove(request)
                admitted_ids.discard(request.request_id)
                queued_ids.discard(request.request_id)
                completion_order.append(request.request_id)
            wall_ticks += 1
            self._advance(window_seconds)
            scheduler.drain()

        wall_seconds = wall_ticks * (metrics.baseline_tpot_ms / 1000.0)
        receipt = self._build_receipt(manifest, seed, decisions, counters,
                                      wall_seconds, metrics, mode_type)
        remaining = len(pending)
        if remaining:
            receipt["not_admitted_remaining"] = remaining
            receipt["note"] += f"; {remaining} requests never admitted under this config"
        if store_artifact:
            artifact_id = self._artifacts.put_json(receipt, kind="replay_receipt",
                                                   meta={"manifest_sha256": receipt["manifest_sha256"]})
            receipt["receipt_artifact_id"] = artifact_id
        return receipt

    # ---------------------------------------------------------------------- AB
    def replay_ab(self, manifest: dict, *, store_artifact: bool = True) -> dict:
        """A/B replay via the Piece A runner with a SIMULATED internal runner."""
        from inference_factory.inference.profiles import get_profile

        ab = manifest.get("ab") or {}
        base = get_profile(ab.get("base_profile_id", "seekr_fp8_rocm_v1"))
        candidate = get_profile(ab.get("candidate_profile_id", "llamacpp_rocmfpx_v1"))
        workload = {k: v for k, v in manifest.items() if k != "ab"}

        def runner(base_profile, candidate_profile, workload_manifest):  # SIMULATED
            replay = self.replay(workload_manifest, store_artifact=False)
            return {
                "label": "SIMULATED",
                "base_counters": replay["counters"],
                "candidate_counters": replay["counters"],
                "note": "sequential comparison; one engine per run (never concurrent)",
            }

        receipt = run_ab_experiment(base, candidate, workload, runner=runner)
        receipt["simulated_note"] = SIMULATED_NOTE
        if store_artifact:
            artifact_id = self._artifacts.put_json(receipt, kind="ab_receipt",
                                                   meta={"manifest_sha256": manifest_sha256(manifest)})
            receipt["receipt_artifact_id"] = artifact_id
        return receipt

    # --------------------------------------------------------------- internals
    def _advance(self, seconds: int) -> None:
        clock = getattr(self._now, "advance", None)
        if callable(clock):
            clock(seconds)

    def _simulated_usage(self, request: InferenceRequest, manifest: dict,
                         metrics: MockGpuMetrics) -> UsageReport:
        prefix_mode = manifest.get("prefix", "warm")
        cached = 0 if prefix_mode == "cold" else request.context_length // 4
        input_tokens = request.context_length
        output = request.max_output_tokens
        reasoning = output // 3 if request.task_class != "LIGHT_ITER" else 0
        return UsageReport(
            request_id=request.request_id,
            input_tokens=input_tokens,
            cached_input_tokens=cached,
            uncached_prefill_tokens=max(0, input_tokens - cached),
            output_tokens=output,
            code_output_tokens=int(output * 0.6),
            reasoning_output_tokens=reasoning,
            draft_tokens=None,
            accepted_draft_tokens=None,
            rejected_draft_tokens=None,
            measured=False,
            source="mock-openai-sim",
        )

    def _build_receipt(self, manifest: dict, seed: int, decisions: dict[str, int],
                       counters: list[CounterSet], wall_seconds: float,
                       metrics: MockGpuMetrics, mode_type: str) -> dict:
        totals = merge_totals(counters)
        return {
            "receipt_kind": "offline_replay",
            "manifest_sha256": manifest_sha256(manifest),
            "manifest_name": manifest.get("name", "unnamed"),
            "seed": seed,
            "mode": mode_type,
            "label": "SIMULATED",
            "measured": False,
            "hardware_claim": "NOT MI300X evidence — SIMULATED",
            "note": SIMULATED_NOTE,
            "decisions": decisions,
            "counters": totals,
            "rates": {
                "output_tps": output_tps(counters, wall_seconds),
                "total_tps": total_tps(counters, wall_seconds),
                "note": "output_tps and total_tps reported separately (§2); both SIMULATED",
            },
            "code_revision": code_revision(),
            "profiles": [manifest.get("profile_id", "unknown")],
            "metrics_provider": {"provider": "mock", "snapshots": metrics.snapshots,
                                 "label": "SIMULATED"},
        }
