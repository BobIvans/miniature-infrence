from decimal import Decimal

import pytest

from inference_factory.laya.finance_demo import (
    JpyPaperScenario,
    simulate_jpy_paper_scenario,
)


def scenario(**updates):
    values = {
        "scenario_id": "jpy-demo-1bn",
        "home_currency": "EUR",
        "principal_jpy": "1000000000",
        "annual_loan_apr_percent": "3.0",
        "term_days": 90,
        "start_home_per_jpy": "0.0060",
        "end_home_per_jpy": "0.0063",
        "buy_fx_spread_bps": "30",
        "sell_fx_spread_bps": "30",
        "asset_return_percent": "8.0",
        "buy_asset_fee_bps": "10",
        "sell_asset_fee_bps": "10",
        "loan_origination_fee_jpy": "0",
        "other_exit_fee_home": "0",
        "label": "ILLUSTRATIVE_NOT_A_QUOTE",
    }
    values.update(updates)
    return values


def test_one_billion_yen_scenario_returns_full_cost_and_fx_break_even():
    result = simulate_jpy_paper_scenario(scenario())

    assert result.paper_only is True
    assert result.principal_jpy == Decimal("1000000000.00")
    assert result.interest_jpy == Decimal("7397260.27")
    assert result.repayment_jpy == Decimal("1007397260.27")
    assert result.converted_initial_home == Decimal("6000000.00")
    assert result.repayment_value_home == Decimal("6346602.74")
    assert result.fx_rate_move_percent == Decimal("5.0000")
    assert result.break_even_asset_return_percent > Decimal("0")
    assert result.net_result_home != Decimal("0")


def test_yen_appreciation_worsens_unhedged_home_currency_result():
    weaker_yen = simulate_jpy_paper_scenario(
        scenario(end_home_per_jpy="0.0058")
    )
    stronger_yen = simulate_jpy_paper_scenario(
        scenario(end_home_per_jpy="0.0066")
    )

    assert stronger_yen.repayment_value_home > weaker_yen.repayment_value_home
    assert stronger_yen.net_result_home < weaker_yen.net_result_home


def test_higher_borrowing_apr_reduces_net_result():
    low_rate = simulate_jpy_paper_scenario(
        scenario(annual_loan_apr_percent="1.5")
    )
    high_rate = simulate_jpy_paper_scenario(
        scenario(annual_loan_apr_percent="6.0")
    )

    assert high_rate.interest_jpy > low_rate.interest_jpy
    assert high_rate.net_result_home < low_rate.net_result_home


def test_negative_asset_return_and_fees_can_make_result_negative():
    result = simulate_jpy_paper_scenario(
        scenario(
            asset_return_percent="-20",
            buy_fx_spread_bps="100",
            sell_fx_spread_bps="100",
            buy_asset_fee_bps="50",
            sell_asset_fee_bps="50",
        )
    )
    assert result.net_result_home < Decimal("0")


def test_usd_scenario_uses_user_supplied_currency_rates():
    result = simulate_jpy_paper_scenario(
        scenario(
            home_currency="USD",
            start_home_per_jpy="0.0067",
            end_home_per_jpy="0.0069",
        )
    )
    assert result.home_currency == "USD"
    assert result.repayment_value_home > Decimal("0")


@pytest.mark.parametrize("bad", [
    {"principal_jpy": "0"},
    {"principal_jpy": "-1"},
    {"annual_loan_apr_percent": "101"},
    {"term_days": 0},
    {"term_days": 1826},
    {"start_home_per_jpy": "0"},
    {"end_home_per_jpy": "0"},
    {"asset_return_percent": "-101"},
    {"buy_fx_spread_bps": "5001"},
    {"home_currency": "JPY"},
])
def test_invalid_scenario_inputs_are_rejected(bad):
    with pytest.raises(Exception):
        JpyPaperScenario.model_validate(scenario(**bad))


def test_boolean_is_not_accepted_as_numeric_input():
    with pytest.raises(Exception):
        JpyPaperScenario.model_validate(scenario(principal_jpy=True))
