from __future__ import annotations


def net_operating_income(gross_rental_income: float, vacancy_rate: float, operating_expense_ratio: float) -> float:
    effective_gross_income = gross_rental_income * (1 - vacancy_rate)
    operating_expenses = effective_gross_income * operating_expense_ratio
    return float(effective_gross_income - operating_expenses)


def property_value_from_cap_rate(noi: float, cap_rate: float) -> float:
    if cap_rate <= 0:
        raise ValueError("cap_rate must be positive.")
    return float(noi / cap_rate)


def leveraged_equity_return(
    property_value: float,
    loan_to_value: float,
    mortgage_rate: float,
    appreciation_rate: float,
    annual_noi: float,
) -> float:
    debt = property_value * loan_to_value
    equity = property_value - debt
    if equity <= 0:
        raise ValueError("Equity must be positive.")
    interest_cost = debt * mortgage_rate
    ending_equity = equity + (property_value * appreciation_rate) + (annual_noi - interest_cost)
    return float((ending_equity - equity) / equity)
