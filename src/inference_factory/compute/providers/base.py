"""Cloud provider adapter contracts."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


@dataclass
class SkuQuote:
    provider_id: str
    sku_id: str
    region: str
    gpu_model: str
    billing_unit: str
    unit_price_usd: float
    observed_at_unix: int
    fresh_until_unix: int
    capacity_available: bool = True
    quota_remaining: int = 0


@dataclass
class InstanceHandle:
    instance_id: str
    provider_id: str
    sku_id: str
    region: str
    state: str = "PROVISIONING"
    created_at_unix: int = 0
    expires_at_unix: int = 0


class CloudComputeProvider(Protocol):
    provider_id: str
    disabled: bool

    def discover_skus(self, region: str | None = None) -> list[SkuQuote]: ...

    def quote(self, sku_id: str, region: str) -> SkuQuote: ...

    def provision(
        self,
        sku_id: str,
        region: str,
        approval_token: str | None,
        max_cost_usd: float | None,
    ) -> InstanceHandle: ...

    def status(self, instance_id: str) -> InstanceHandle: ...

    def teardown(self, instance_id: str) -> bool: ...
