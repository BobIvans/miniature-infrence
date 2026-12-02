"""Paper-only JPY funding / FX carry calculator.

This module models hypothetical borrowing and conversion costs. It is not a
lender quote, forecast, investment recommendation or trading integration.
All FX rates and asset returns are explicit scenario inputs supplied by the
user; no provider, bank, broker or exchange is contacted.
"""
from __future__ import annotations

from decimal import Decimal, InvalidOperation, ROUND_HALF_UP, localcontext
from typing import Literal

from pydantic import Field, field_validator

from inference_factory.contracts.base import VersionedModel


D = Decimal
BPS = D("10000")
HUNDRED = D("100")
YEAR_DAYS = D("365")


class JpyPaperScenario(VersionedModel):
    """One hypothetical yen borrowing -> EUR/USD asset basket scenario."""

    scenario_id: str = Field(min_length=1, max_length=96)
    home_currency: Literal["EUR", "USD"]
    principal_jpy: Decimal = Field(gt=0, le=D("1000000000000"))
    annual_loan_apr_percent: Decimal = Field(ge=0, le=100)
    term_days: int = Field(ge=1, le=1825)
    start_home_per_jpy: Decimal = Field(gt=0, le=10)
    end_home_per_jpy: Decimal = Field(gt=0, le=10)
    buy_fx_spread_bps: Decimal = Field(ge=0, le=5000)
    sell_fx_spread_bps: Decimal = Field(ge=0, le=5000)
    asset_return_percent: Decimal = Field(ge=-100, le=1000)
    buy_asset_fee_bps: Decimal = Field(ge=0, le=5000)
    sell_asset_fee_bps: Decimal = Field(ge=0, le=5000)
    loan_origination_fee_jpy: Decimal = Field(ge=0, le=D("1000000000000"))
    other_exit_fee_home: Decimal = Field(
        ge=0, le=D("100000000000000"), default=D("0")
    )
    label: str = Field(default="USER_SUPPLIED_ASSUMPTIONS", max_length=80)

    @field_validator(
        "principal_jpy", "annual_loan_apr_percent", "start_home_per_jpy",
        "end_home_per_jpy", "buy_fx_spread_bps", "sell_fx_spread_bps",
        "asset_return_percent", "buy_asset_fee_bps", "sell_asset_fee_bps",
        "loan_origination_fee_jpy", "other_exit_fee_home",
        mode="before",
    )
    @classmethod
    def _decimal_from_number(cls, value):
        try:
            if isinstance(value, bool):
                raise ValueError("boolean is not a numeric scenario input")
            parsed = D(str(value))
            if not parsed.is_finite():
                raise ValueError("scenario amounts and rates must be finite")
            return parsed
        except (InvalidOperation, ValueError, TypeError) as exc:
            raise ValueError("scenario amounts and rates must be finite decimals") from exc


class JpyPaperResult(VersionedModel):
    schema_version: str = "laya.jpy-paper-result.v1"
    scenario_id: str
    home_currency: str
    paper_only: bool = True
    principal_jpy: Decimal
    interest_jpy: Decimal
    origination_fee_jpy: Decimal
    repayment_jpy: Decimal
    converted_initial_home: Decimal
    investable_after_entry_costs_home: Decimal
    exit_proceeds_home: Decimal
    repayment_value_home: Decimal
    net_result_home: Decimal
    break_even_asset_return_percent: Decimal
    fx_rate_move_percent: Decimal
    assumptions_label: str
    warnings: tuple[str, ...] = (
        "Illustrative paper model only; not a lender quote or financing approval.",
        "Asset return is a user assumption, not a forecast.",
        "No shares, cryptoassets, currencies or other assets were purchased.",
        "No DEX, flashloan, wallet, broker or exchange API was used.",
    )


def _money(value: Decimal) -> Decimal:
    return value.quantize(D("0.01"), rounding=ROUND_HALF_UP)


def _percent(value: Decimal) -> Decimal:
    return value.quantize(D("0.0001"), rounding=ROUND_HALF_UP)


def simulate_jpy_paper_scenario(
    scenario: JpyPaperScenario | dict,
) -> JpyPaperResult:
    """Calculate unhedged JPY funding exposure in EUR or USD, without trading."""
    model = (
        scenario if isinstance(scenario, JpyPaperScenario)
        else JpyPaperScenario.model_validate(scenario)
    )
    with localcontext() as ctx:
        ctx.prec = 36

        principal = model.principal_jpy
        interest = (
            principal * model.annual_loan_apr_percent
            * D(model.term_days) / (HUNDRED * YEAR_DAYS)
        )
        repayment = principal + interest + model.loan_origination_fee_jpy

        initial_gross_home = principal * model.start_home_per_jpy
        after_buy_fx = initial_gross_home * (
            D("1") - model.buy_fx_spread_bps / BPS
        )
        investable = after_buy_fx * (
            D("1") - model.buy_asset_fee_bps / BPS
        )

        asset_gross = investable * (
            D("1") + model.asset_return_percent / HUNDRED
        )
        after_sell_asset_fee = asset_gross * (
            D("1") - model.sell_asset_fee_bps / BPS
        )
        after_other_exit_fee = after_sell_asset_fee - model.other_exit_fee_home
        exit_proceeds = after_other_exit_fee * (
            D("1") - model.sell_fx_spread_bps / BPS
        )
        repayment_home = repayment * model.end_home_per_jpy
        net_result = exit_proceeds - repayment_home

        exit_factor = (
            D("1") - model.sell_asset_fee_bps / BPS
        ) * (
            D("1") - model.sell_fx_spread_bps / BPS
        )
        break_even_denominator = investable * exit_factor
        if break_even_denominator <= 0:
            raise ValueError("entry/exit fees leave no positive investable amount")
        break_even_numerator = (
            repayment_home
            + model.other_exit_fee_home
            * (D("1") - model.sell_fx_spread_bps / BPS)
        )
        break_even = (
            break_even_numerator / break_even_denominator - D("1")
        ) * HUNDRED
        fx_move = (
            model.end_home_per_jpy / model.start_home_per_jpy - D("1")
        ) * HUNDRED

        return JpyPaperResult(
            scenario_id=model.scenario_id,
            home_currency=model.home_currency,
            principal_jpy=_money(principal),
            interest_jpy=_money(interest),
            origination_fee_jpy=_money(model.loan_origination_fee_jpy),
            repayment_jpy=_money(repayment),
            converted_initial_home=_money(initial_gross_home),
            investable_after_entry_costs_home=_money(investable),
            exit_proceeds_home=_money(exit_proceeds),
            repayment_value_home=_money(repayment_home),
            net_result_home=_money(net_result),
            break_even_asset_return_percent=_percent(break_even),
            fx_rate_move_percent=_percent(fx_move),
            assumptions_label=model.label,
        )
