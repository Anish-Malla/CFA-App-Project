from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Sequence

import numpy as np


@dataclass(frozen=True)
class BondCashflowBreakdown:
    periods: np.ndarray
    cashflows: np.ndarray
    present_values: np.ndarray


def _bond_cashflows(
    face_value: float,
    coupon_rate: float,
    maturity_years: float,
    payments_per_year: int,
) -> tuple[np.ndarray, np.ndarray]:
    total_periods = int(round(maturity_years * payments_per_year))
    if total_periods <= 0:
        raise ValueError("maturity_years must produce at least one payment period.")

    periods = np.arange(1, total_periods + 1, dtype=float)
    coupon_payment = face_value * coupon_rate / payments_per_year
    cashflows = np.full(total_periods, coupon_payment, dtype=float)
    cashflows[-1] += face_value
    return periods, cashflows


def bond_price(
    face_value: float,
    coupon_rate: float,
    maturity_years: float,
    yield_rate: float,
    payments_per_year: int = 2,
) -> float:
    periods, cashflows = _bond_cashflows(face_value, coupon_rate, maturity_years, payments_per_year)
    periodic_yield = yield_rate / payments_per_year
    present_values = cashflows / np.power(1 + periodic_yield, periods)
    return float(np.sum(present_values))


def bond_cashflow_breakdown(
    face_value: float,
    coupon_rate: float,
    maturity_years: float,
    yield_rate: float,
    payments_per_year: int = 2,
) -> BondCashflowBreakdown:
    periods, cashflows = _bond_cashflows(face_value, coupon_rate, maturity_years, payments_per_year)
    periodic_yield = yield_rate / payments_per_year
    present_values = cashflows / np.power(1 + periodic_yield, periods)
    return BondCashflowBreakdown(periods=periods, cashflows=cashflows, present_values=present_values)


def duration(
    face_value: float,
    coupon_rate: float,
    maturity_years: float,
    yield_rate: float,
    payments_per_year: int = 2,
    modified: bool = False,
) -> float:
    breakdown = bond_cashflow_breakdown(
        face_value=face_value,
        coupon_rate=coupon_rate,
        maturity_years=maturity_years,
        yield_rate=yield_rate,
        payments_per_year=payments_per_year,
    )
    price = float(np.sum(breakdown.present_values))
    time_years = breakdown.periods / payments_per_year
    macaulay = float(np.sum(time_years * breakdown.present_values) / price)
    if modified:
        return float(macaulay / (1 + (yield_rate / payments_per_year)))
    return macaulay


def yield_curve_bootstrap(
    maturities: Sequence[float],
    instrument_cashflows: Sequence[Iterable[float]],
    market_prices: Sequence[float],
) -> dict[float, float]:
    maturities_array = np.asarray(maturities, dtype=float)
    prices_array = np.asarray(market_prices, dtype=float)
    if not (len(instrument_cashflows) == maturities_array.size == prices_array.size):
        raise ValueError("maturities, instrument_cashflows, and market_prices must have the same length.")

    zero_rates: dict[float, float] = {}
    for maturity, cashflows, price in sorted(
        zip(maturities_array, instrument_cashflows, prices_array, strict=True),
        key=lambda item: item[0],
    ):
        cashflow_array = np.asarray(list(cashflows), dtype=float)
        if cashflow_array.size == 0:
            raise ValueError("Each instrument must contain at least one cashflow.")

        if cashflow_array.size == 1:
            zero_rates[float(maturity)] = float((cashflow_array[0] / price) ** (1 / maturity) - 1)
            continue

        periods = np.linspace(1 / cashflow_array.size, maturity, cashflow_array.size)
        final_cashflow = cashflow_array[-1]
        known_pv = 0.0
        for period, cashflow in zip(periods[:-1], cashflow_array[:-1], strict=True):
            nearest = min(zero_rates, key=lambda known_maturity: abs(known_maturity - period), default=None)
            if nearest is None:
                raise ValueError("Bootstrap requires earlier zero rates for multi-cashflow instruments.")
            known_pv += cashflow / ((1 + zero_rates[nearest]) ** period)

        residual_price = price - known_pv
        zero_rates[float(maturity)] = float((final_cashflow / residual_price) ** (1 / maturity) - 1)

    return zero_rates


def risky_bond_price(
    face_value: float,
    coupon_rate: float,
    maturity_years: float,
    benchmark_yield: float,
    credit_spread: float,
    payments_per_year: int = 2,
) -> float:
    return bond_price(
        face_value=face_value,
        coupon_rate=coupon_rate,
        maturity_years=maturity_years,
        yield_rate=benchmark_yield + credit_spread,
        payments_per_year=payments_per_year,
    )
