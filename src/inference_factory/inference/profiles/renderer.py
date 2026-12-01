"""Deterministic command/profile renderer with --dry-run semantics.

The renderer prints the exact future command and configuration WITHOUT
starting a server, downloading a model or installing anything. Output is a
pure function of the profile: byte-identical across runs (no timestamps,
no dict-order dependence).
"""

from __future__ import annotations

import json

from inference_factory.inference.profiles.model import ProfileManifest


def render_environment(profile: ProfileManifest) -> str:
    """`KEY=VALUE KEY=VALUE` prefix, keys sorted for determinism."""
    return " ".join(f"{k}={profile.environment[k]}" for k in sorted(profile.environment))


def render_speculative_arg(profile: ProfileManifest) -> tuple[str, str] | None:
    if profile.dspark is None or profile.dspark.cli_form == "none":
        return None
    if profile.dspark.cli_form == "vllm-json":
        cfg = json.dumps(profile.dspark.config_json, sort_keys=True, separators=(",", ":"))
        return ("--speculative-config", cfg)
    if profile.dspark.cli_form == "sglang-flag":
        return ("--speculative-algorithm", profile.dspark.algorithm.upper())
    raise ValueError(f"unknown speculative cli_form {profile.dspark.cli_form!r}")


def render_command(profile: ProfileManifest) -> str:
    """The exact future serving command for this profile.

    vLLM/SGLang shapes only; other engine kinds render a pinned-launcher
    placeholder with their identity instead of inventing CLI flags.
    """
    parts: list[str] = []
    env = render_environment(profile)
    if env:
        parts.append(env)

    if profile.engine.kind in ("vllm", "sglang"):
        launcher = "vllm serve" if profile.engine.kind == "vllm" else \
            "python -m sglang.launch_server"
        parts.append(f"{launcher} {profile.model_id}")
        args: list[tuple[str, str]] = list(profile.server_args)
        spec = render_speculative_arg(profile)
        if spec is not None:
            args.append(spec)
        for flag, value in args:
            parts.append(f"{flag} {value}")
    else:
        # Radiance / llama.cpp / unknown engines: launcher identity only. No
        # invented flags — the exact command is defined when the artifact and
        # runtime pass their hardware gate.
        pin = profile.engine.commit or "UNPINNED"
        parts.append(f"# {profile.engine.kind} launcher (gate-gated; engine commit {pin})")
        parts.append(f"# model artifact: {profile.model_id}")

    if profile.compilation and profile.engine.kind == "vllm":
        parts.append(
            "--compilation-config "
            + json.dumps(profile.compilation, sort_keys=True, separators=(",", ":"))
        )
    return " \\\n  ".join(parts)


def render_config_json(profile: ProfileManifest) -> str:
    """Full manifest as deterministic JSON (the rendered configuration)."""
    return profile.canonical_json()


def render_dry_run(profile: ProfileManifest) -> str:
    """Complete dry-run output: status banner, command, config. No side effects."""
    lines = [
        f"PROFILE {profile.profile_id} (v{profile.version}) — DRY RUN (nothing is started, "
        "downloaded or installed)",
        f"lane: {profile.lane} | local_status: {profile.local_status} | "
        f"hardware_status: {profile.hardware_status} | target: {profile.target_hardware}",
        f"engine: {profile.engine.kind} commit={profile.engine.commit or 'UNPINNED'}"
        f"{' (verified)' if profile.engine.commit_verified else ' (unverified)'}",
        "",
        "# exact future command:",
        render_command(profile),
        "",
        "# rendered configuration (identity input):",
        render_config_json(profile),
    ]
    if profile.benchmark_reference:
        lines += ["", "# benchmark reference: " + profile.benchmark_reference]
    return "\n".join(lines)
