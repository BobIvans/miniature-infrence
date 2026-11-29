"""Read-only repository intelligence boundary (INF-071 adapter family).

The canonical code graph lives in the external Studious Pancake repository;
this package is a thin adapter plus a mock for tests. No second graph.
"""

from inference_factory.repo_intel.mock import MockRepoIntelligenceProvider
from inference_factory.repo_intel.provider import (
    REPO_INTEL_MODES,
    REPO_INTEL_STATUSES,
    SUPPORTED_LANGUAGES,
    RepoIntelEntry,
    RepoIntelRequest,
    RepoIntelResponse,
    RepoIntelligenceProvider,
)
from inference_factory.repo_intel.studious_pancake import (
    AUDIT_BASIS_SHA,
    StudiousPancakeProvider,
)

__all__ = [
    "AUDIT_BASIS_SHA",
    "REPO_INTEL_MODES",
    "REPO_INTEL_STATUSES",
    "SUPPORTED_LANGUAGES",
    "MockRepoIntelligenceProvider",
    "RepoIntelEntry",
    "RepoIntelRequest",
    "RepoIntelResponse",
    "RepoIntelligenceProvider",
    "StudiousPancakeProvider",
]
