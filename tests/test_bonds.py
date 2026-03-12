import math

from models.bonds import bond_cashflow_breakdown, bond_price, duration, yield_curve_bootstrap


def test_bond_price_returns_par_for_par_bond() -> None:
    result = bond_price(face_value=1000, coupon_rate=0.06, maturity_years=5, yield_rate=0.06, payments_per_year=2)
    assert math.isclose(result, 1000.0, rel_tol=1e-9)


def test_duration_modified_is_less_than_macaulay() -> None:
    macaulay = duration(1000, 0.05, 4, 0.04, modified=False)
    modified_duration = duration(1000, 0.05, 4, 0.04, modified=True)
    assert modified_duration < macaulay


def test_bond_cashflow_breakdown_matches_price() -> None:
    breakdown = bond_cashflow_breakdown(1000, 0.04, 3, 0.05, payments_per_year=2)
    assert math.isclose(breakdown.present_values.sum(), bond_price(1000, 0.04, 3, 0.05, 2), rel_tol=1e-9)


def test_yield_curve_bootstrap_handles_zero_coupon_inputs() -> None:
    zero_rates = yield_curve_bootstrap(
        maturities=[1, 2],
        instrument_cashflows=[[105], [110]],
        market_prices=[100, 100],
    )
    assert math.isclose(zero_rates[1.0], 0.05, rel_tol=1e-9)
    assert math.isclose(zero_rates[2.0], (110 / 100) ** 0.5 - 1, rel_tol=1e-9)
