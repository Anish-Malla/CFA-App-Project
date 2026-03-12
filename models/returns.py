from __future__ import annotations

from typing import Iterable, Sequence

import numpy as np
from scipy import optimize


def subperiod_returns(
    values: Sequence[float],
    external_flows: Sequence[float] | None = None,
) -> np.ndarray:
    values_array = np.asarray(values, dtype=float)
    if values_array.size < 2:
        raise ValueError("values must contain at least two observations.")

    if external_flows is None:
        flows_array = np.zeros(values_array.size - 1, dtype=float)
    else:
        flows_array = np.asarray(external_flows, dtype=float)
        if flows_array.shape[0] != values_array.size - 1:
            raise ValueError("external_flows must have length len(values) - 1.")

    beginning_values = values_array[:-1] + flows_array
    if np.any(beginning_values == 0):
        raise ValueError("Beginning values adjusted for flows must be non-zero.")
    return (values_array[1:] / beginning_values) - 1


def time_weighted_return(period_returns: Iterable[float]) -> float:
    returns_array = np.asarray(list(period_returns), dtype=float)
    if returns_array.size == 0:
        raise ValueError("period_returns cannot be empty.")
    return float(np.prod(1 + returns_array) - 1)


def money_weighted_return(
    cashflows: Sequence[float],
    dates_or_periods: Sequence[float] | None = None,
    guess: float = 0.1,
) -> float:
    cashflows_array = np.asarray(cashflows, dtype=float)
    if cashflows_array.size < 2:
        raise ValueError("cashflows must contain at least two entries.")
    if not (np.any(cashflows_array < 0) and np.any(cashflows_array > 0)):
        raise ValueError("MWR requires at least one positive and one negative cashflow.")

    if dates_or_periods is None:
        periods = np.arange(cashflows_array.size, dtype=float)
    else:
        periods = np.asarray(dates_or_periods, dtype=float)
        if periods.shape[0] != cashflows_array.shape[0]:
            raise ValueError("dates_or_periods must match the number of cashflows.")

    def objective(rate: float) -> float:
        return float(np.sum(cashflows_array / np.power(1 + rate, periods)))

    result = optimize.newton(objective, x0=guess, maxiter=200)
    return float(result)
