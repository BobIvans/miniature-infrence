"""Pricing helpers and cost receipt construction."""

from __future__ import annotations

from inference_factory.compute.contracts import CostReceipt


def build_cost_receipt(
    *,
    job_id: str,
    node_id: str,
    provider_id: str | None,
    billing_unit: str,
    unit_price_usd: float,
    duration_seconds: float,
    ceiling_usd: float | None,
    quote_observed_at_unix: int,
    quote_fresh_until_unix: int,
) -> CostReceipt:
    estimated = (
        unit_price_usd * duration_seconds
        if billing_unit == "per_second"
        else unit_price_usd * (duration_seconds / 3600.0)
    )
    return CostReceipt(
        job_id=job_id,
        node_id=node_id,
        provider_id=provider_id,
        billing_unit=billing_unit,
        unit_price_usd=unit_price_usd,
        duration_seconds=duration_seconds,
        estimated_cost_usd=round(estimated, 6),
        ceiling_usd=ceiling_usd,
        quote_observed_at_unix=quote_observed_at_unix,
        quote_fresh_until_unix=quote_fresh_until_unix,
    )
