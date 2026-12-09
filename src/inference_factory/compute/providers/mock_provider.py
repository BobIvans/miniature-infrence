"""Mock cloud provider with TTL + spend enforcement (zero real spend)."""

from __future__ import annotations

import time
import uuid

from inference_factory.compute.providers.base import InstanceHandle, SkuQuote


class MockCloudProvider:
    def __init__(
        self,
        *,
        provider_id: str = "mock",
        disabled: bool = True,
        skus: list[SkuQuote] | None = None,
        now=None,
    ) -> None:
        self.provider_id = provider_id
        self.disabled = disabled
        self._skus = skus or []
        self._now = now or (lambda: int(time.time()))
        self._instances: dict[str, InstanceHandle] = {}

    def discover_skus(self, region: str | None = None) -> list[SkuQuote]:
        if region is None:
            return list(self._skus)
        return [s for s in self._skus if s.region == region]

    def quote(self, sku_id: str, region: str) -> SkuQuote:
        for s in self._skus:
            if s.sku_id == sku_id and s.region == region:
                return s
        raise ValueError(f"unknown sku {sku_id} in {region}")

    def provision(
        self,
        sku_id: str,
        region: str,
        approval_token: str | None,
        max_cost_usd: float | None,
    ) -> InstanceHandle:
        from inference_factory.compute.errors import (
            ProviderApprovalRequiredError,
        )

        if self.disabled:
            raise ProviderApprovalRequiredError(
                "provider disabled by default; explicit approval required"
            )
        if not approval_token:
            raise ProviderApprovalRequiredError("missing approval_token")
        quote = self.quote(sku_id, region)
        now = self._now()
        if quote.fresh_until_unix < now:
            raise ValueError("stale quote")
        if max_cost_usd is not None and quote.unit_price_usd > max_cost_usd:
            raise ValueError("quote exceeds max_cost_usd")
        iid = f"inst-{uuid.uuid4().hex[:12]}"
        ttl = 300
        handle = InstanceHandle(
            instance_id=iid,
            provider_id=self.provider_id,
            sku_id=sku_id,
            region=region,
            state="ACTIVE",
            created_at_unix=now,
            expires_at_unix=now + ttl,
        )
        self._instances[iid] = handle
        return handle

    def status(self, instance_id: str) -> InstanceHandle:
        h = self._instances.get(instance_id)
        if h is None:
            raise ValueError(f"unknown instance {instance_id}")
        now = self._now()
        if h.state == "ACTIVE" and h.expires_at_unix <= now:
            h.state = "EXPIRING"
        return h

    def teardown(self, instance_id: str) -> bool:
        h = self._instances.get(instance_id)
        if h is None:
            return False
        h.state = "TERMINATED"
        return True
