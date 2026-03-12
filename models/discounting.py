from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Sequence

import numpy as np
from scipy import optimize


@dataclass(frozen=True)
class DiscountedCashflowBreakdown:
    periods: np.ndarray
    cashflows: np.ndarray
    discounted_cashflows: np.ndarray


@dataclass(frozen=True)
class CompoundingSeries:
    periods: np.ndarray
    values: np.ndarray


def _normalize_periods(length: int, time_periods: Sequence[float] | None) -> np.ndarray:
    if time_periods is None:
        return np.arange(length, dtype=float)

    periods = np.asarray(time_periods, dtype=float)
    if periods.shape[0] != length:
        raise ValueError("time_periods must match the number of cashflows.")
    return periods


def present_value(
    cashflows: Iterable[float],
    discount_rate: float,
    time_periods: Sequence[float] | None = None,
) -> float:
    cashflows_array = np.asarray(list(cashflows), dtype=float)
    periods = _normalize_periods(len(cashflows_array), time_periods)
    return float(np.sum(cashflows_array / np.power(1 + discount_rate, periods)))


def future_value(present_value: float, rate: float, periods: float) -> float:
    return float(present_value * np.power(1 + rate, periods))


def compounding_series(initial_value: float, rate: float, periods: int) -> CompoundingSeries:
    period_array = np.arange(periods + 1, dtype=float)
    values = initial_value * np.power(1 + rate, period_array)
    return CompoundingSeries(periods=period_array, values=values)


def npv(
    cashflows: Iterable[float],
    discount_rate: float,
    time_periods: Sequence[float] | None = None,
) -> float:
    return present_value(cashflows=cashflows, discount_rate=discount_rate, time_periods=time_periods)


def irr(cashflows: Iterable[float], guess: float = 0.1) -> float:
    cashflows_array = np.asarray(list(cashflows), dtype=float)
    periods = np.arange(cashflows_array.shape[0], dtype=float)

    if cashflows_array.size < 2:
        raise ValueError("IRR requires at least two cashflows.")
    if not (np.any(cashflows_array < 0) and np.any(cashflows_array > 0)):
        raise ValueError("IRR requires at least one positive and one negative cashflow.")

    def objective(rate: float) -> float:
        return float(np.sum(cashflows_array / np.power(1 + rate, periods)))

    result = optimize.newton(objective, x0=guess, maxiter=200)
    return float(result)


def discounted_cashflow_breakdown(
    cashflows: Iterable[float],
    discount_rate: float,
    time_periods: Sequence[float] | None = None,
) -> DiscountedCashflowBreakdown:
    cashflows_array = np.asarray(list(cashflows), dtype=float)
    periods = _normalize_periods(len(cashflows_array), time_periods)
    discounted = cashflows_array / np.power(1 + discount_rate, periods)
    return DiscountedCashflowBreakdown(periods=periods, cashflows=cashflows_array, discounted_cashflows=discounted)


def payback_period(cashflows: Iterable[float]) -> float | None:
    running_total = 0.0
    cashflows_list = list(cashflows)
    for index, cashflow in enumerate(cashflows_list):
        prior_total = running_total
        running_total += cashflow
        if running_total >= 0:
            if cashflow == 0:
                return float(index)
            fraction = (0 - prior_total) / cashflow
            return float(max(index - 1, 0) + fraction)
    return None
