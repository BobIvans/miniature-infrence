"""Universal Compute Fabric: canonical contracts and resource control."""

from __future__ import annotations

from inference_factory.compute.contracts import (
    ComputeNode,
    NodeIdentity,
    NodeCapabilities,
    ResourceSnapshot,
    RuntimeProfile,
    ComputeLease,
    HealthReceipt,
    RunReceipt,
    CostReceipt,
    RevocationReceipt,
)

__all__ = [
    "ComputeNode",
    "NodeIdentity",
    "NodeCapabilities",
    "ResourceSnapshot",
    "RuntimeProfile",
    "ComputeLease",
    "HealthReceipt",
    "RunReceipt",
    "CostReceipt",
    "RevocationReceipt",
]
