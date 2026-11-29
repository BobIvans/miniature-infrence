"""A/B experiment orchestration with immutable config identities.

`run_ab_experiment(base_profile, candidate_profile, workload_manifest)` hashes
the canonical configuration into an identity, executes via an injected runner
(mock in coding tasks), and produces a machine-readable receipt that records
exact code/config revisions and labels everything SIMULATED unless a measured
evidence artifact is attached. Engine comparisons are sequential — never
several engines on one GPU at once.
"""

from __future__ import annotations

import hashlib
import itertools
import json
import subprocess
import sys
import time

from inference_factory.inference.profiles.model import ProfileManifest

_COUNTER = itertools.count(1)


def config_identity(
    base: ProfileManifest, candidate: ProfileManifest, workload_manifest: dict
) -> str:
    payload = {
        "base": base.canonical_json(),
        "candidate": candidate.canonical_json(),
        "workload": workload_manifest,
    }
    blob = json.dumps(payload, sort_keys=True).encode("utf-8")
    return "cfg-" + hashlib.sha256(blob).hexdigest()[:32]


def code_revision() -> str:
    """Best-effort exact code revision for receipts."""
    try:
        sha = subprocess.run(
            ["git", "rev-parse", "HEAD"], capture_output=True, text=True, timeout=5
        )
        if sha.returncode == 0:
            return sha.stdout.strip()
    except Exception:  # noqa: BLE001 — receipts must never crash the run
        pass
    return "unknown"


def run_ab_experiment(
    base: ProfileManifest,
    candidate: ProfileManifest,
    workload_manifest: dict,
    *,
    runner=None,
    measured_evidence_artifact: str | None = None,
) -> dict:
    """Execute (or mock-execute) a one-variable A/B comparison.

    runner(base_profile, candidate_profile, workload_manifest) -> dict of
    results. Without a measured evidence artifact the receipt is SIMULATED.
    """
    identity = config_identity(base, candidate, workload_manifest)
    if runner is None:
        results = {
            "note": "no runner provided; configuration identity computed only",
            "base_metrics": None,
            "candidate_metrics": None,
        }
    else:
        results = runner(base, candidate, workload_manifest)
    measured = measured_evidence_artifact is not None
    receipt = {
        "experiment_id": f"ab-{next(_COUNTER):06d}",
        "config_identity": identity,
        "base_profile": {"profile_id": base.profile_id, "status": base.hardware_status},
        "candidate_profile": {"profile_id": candidate.profile_id, "status": candidate.hardware_status},
        "workload": workload_manifest.get("name", "unnamed"),
        "results": results,
        "evidence": {
            "label": "MEASURED" if measured else "SIMULATED",
            "measured": measured,
            "evidence_artifact": measured_evidence_artifact,
            "code_revision": code_revision(),
            "python": sys.version.split()[0],
            "created_at_unix": int(time.time()),
            "hardware_claim": (
                "single-MI300X measured" if measured else "NOT MI300X evidence — SIMULATED"
            ),
        },
    }
    return receipt
