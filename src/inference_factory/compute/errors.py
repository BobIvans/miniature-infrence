"""Typed fail-closed error contract for the compute fabric."""

from __future__ import annotations

from inference_factory.ledger.store import StaleFencingError


class ComputeError(Exception):
    """Base compute fabric error."""


class UnauthorizedNodeError(ComputeError):
    """Unpaired, bad token, revoked node, or missing grant."""


class StaleNodeError(ComputeError):
    """Expired heartbeat or snapshot TTL."""


class StaleLeaseError(ComputeError):
    """Stale fencing token or expired lease TTL."""


class CapabilityMismatchError(ComputeError):
    """AMD/NVIDIA/VRAM/runtime incompatibility or UNAVAILABLE metric."""


class BudgetCeilingError(ComputeError):
    """Budget exceeded or stale/missing cost quote."""


class ProviderApprovalRequiredError(ComputeError):
    """Live cloud provisioning/spend without explicit owner approval."""


class ArbitraryExecutionDeniedError(ComputeError):
    """Any unapproved shell/path/admin request."""


def map_stale_fencing(exc: StaleFencingError) -> StaleLeaseError:
    return StaleLeaseError(str(exc))
