import math

from models.wacc import cost_of_equity_capm, wacc


def test_cost_of_equity_capm() -> None:
    assert math.isclose(cost_of_equity_capm(0.03, 1.1, 0.05), 0.085, rel_tol=1e-9)


def test_wacc_combines_debt_and_equity_costs() -> None:
    result = wacc(
        risk_free_rate=0.03,
        beta=1.1,
        market_risk_premium=0.05,
        cost_of_debt=0.06,
        debt_ratio=0.4,
        tax_rate=0.25,
    )
    assert math.isclose(result, 0.069, rel_tol=1e-9)
