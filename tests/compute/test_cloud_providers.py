"""Cloud provider tests."""

from __future__ import annotations

import time

import pytest

from inference_factory.compute.providers.base import SkuQuote
from inference_factory.compute.providers.mock_provider import MockCloudProvider
from inference_factory.compute.errors import ProviderApprovalRequiredError


def _sku():
    now = int(time.time())
    return SkuQuote(
        provider_id="mock",
        sku_id="gpu-a100",
        region="us-east",
        gpu_model="A100",
        billing_unit="per_hour",
        unit_price_usd=2.0,
        observed_at_unix=now,
        fresh_until_unix=now + 3600,
    )


def test_provider_disabled_by_default():
    p = MockCloudProvider(disabled=True, skus=[_sku()])
    with pytest.raises(ProviderApprovalRequiredError):
        p.provision("gpu-a100", "us-east", "token", 10.0)


def test_provider_requires_approval_token():
    p = MockCloudProvider(disabled=False, skus=[_sku()])
    with pytest.raises(ProviderApprovalRequiredError):
        p.provision("gpu-a100", "us-east", None, 10.0)


def test_provider_provision_with_approval():
    p = MockCloudProvider(disabled=False, skus=[_sku()])
    h = p.provision("gpu-a100", "us-east", "approval-1", 10.0)
    assert h.state == "ACTIVE"
    assert h.expires_at_unix > h.created_at_unix


def test_provider_ttl_expiry():
    now = [1000]
    p = MockCloudProvider(disabled=False, skus=[_sku()], now=lambda: now[0])
    # make quote fresh
    sku = p.quote("gpu-a100", "us-east")
    sku.observed_at_unix = 1000
    sku.fresh_until_unix = 2000
    p._skus = [sku]
    h = p.provision("gpu-a100", "us-east", "tok", 10.0)
    assert h.state == "ACTIVE"
    now[0] = h.expires_at_unix + 1
    st = p.status(h.instance_id)
    assert st.state == "EXPIRING"


def test_provider_stale_quote_rejected():
    now = [5000]
    p = MockCloudProvider(disabled=False, skus=[_sku()], now=lambda: now[0])
    sku = _sku()
    sku.fresh_until_unix = 1000
    p._skus = [sku]
    with pytest.raises(ValueError):
        p.provision("gpu-a100", "us-east", "tok", 10.0)


def test_provider_teardown():
    p = MockCloudProvider(disabled=False, skus=[_sku()])
    h = p.provision("gpu-a100", "us-east", "tok", 10.0)
    assert p.teardown(h.instance_id) is True
    assert p.status(h.instance_id).state == "TERMINATED"


def test_no_real_spend_default():
    p = MockCloudProvider()  # disabled default True
    assert p.disabled is True
