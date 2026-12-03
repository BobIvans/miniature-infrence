"""Versioned profile manifests, renderer and registry."""

from inference_factory.inference.profiles.model import (
    QUALIFICATION_STATUSES,
    EnginePin,
    Fact,
    ProfileManifest,
    SpeculativeConfig,
)
from inference_factory.inference.profiles.registry import (
    PROFILES,
    assert_no_gfx942_confusion,
    assert_not_hardware_qualified,
    get_profile,
    list_profiles,
)
from inference_factory.inference.profiles.router import (
    RuntimePortfolioRouter,
    RuntimeRouteDecision,
    RuntimeRouteRequest,
    RuntimeScorecard,
)

from inference_factory.inference.profiles.renderer import (
    render_command,
    render_config_json,
    render_dry_run,
)

__all__ = [
    "PROFILES",
    "QUALIFICATION_STATUSES",
    "EnginePin",
    "Fact",
    "ProfileManifest",
    "SpeculativeConfig",
    "assert_no_gfx942_confusion",
    "assert_not_hardware_qualified",
    "get_profile",
    "list_profiles",
    "RuntimePortfolioRouter",
    "RuntimeRouteDecision",
    "RuntimeRouteRequest",
    "RuntimeScorecard",
    "render_command",
    "render_config_json",
    "render_dry_run",
]
