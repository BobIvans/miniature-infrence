"""Base agent contracts for compute nodes."""

from __future__ import annotations

from abc import ABC, abstractmethod

from inference_factory.compute.contracts import (
    ComputeNode,
    HealthReceipt,
    NodeCapabilities,
    NodeIdentity,
    ResourceSnapshot,
)


class ComputeAgent(ABC):
    """Base for all node agents."""

    @abstractmethod
    def identity(self) -> NodeIdentity: ...

    @abstractmethod
    def capabilities(self) -> NodeCapabilities: ...

    @abstractmethod
    def snapshot(self) -> ResourceSnapshot: ...

    @abstractmethod
    def health(self) -> HealthReceipt: ...

    def to_node(self) -> ComputeNode:
        from inference_factory.compute.contracts import ComputeNode

        snap = self.snapshot()
        return ComputeNode(
            identity=self.identity(),
            capabilities=self.capabilities(),
            latest_snapshot=snap,
            state=snap.node_state,
        )
