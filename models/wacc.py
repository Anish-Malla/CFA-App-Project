from __future__ import annotations


def cost_of_equity_capm(risk_free_rate: float, beta: float, market_risk_premium: float) -> float:
    return float(risk_free_rate + beta * market_risk_premium)


def wacc(
    risk_free_rate: float,
    beta: float,
    market_risk_premium: float,
    cost_of_debt: float,
    debt_ratio: float,
    tax_rate: float,
) -> float:
    if not 0 <= debt_ratio <= 1:
        raise ValueError("debt_ratio must be between 0 and 1.")
    if not 0 <= tax_rate <= 1:
        raise ValueError("tax_rate must be between 0 and 1.")

    equity_ratio = 1 - debt_ratio
    cost_of_equity = cost_of_equity_capm(risk_free_rate, beta, market_risk_premium)
    after_tax_cost_of_debt = cost_of_debt * (1 - tax_rate)
    return float((equity_ratio * cost_of_equity) + (debt_ratio * after_tax_cost_of_debt))
