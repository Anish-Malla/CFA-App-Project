from __future__ import annotations

from typing import Sequence

import numpy as np


def gordon_growth_value(dividend_next: float, required_return: float, growth_rate: float) -> float:
    if required_return <= growth_rate:
        raise ValueError("required_return must be greater than growth_rate.")
    return float(dividend_next / (required_return - growth_rate))


def ddm_sensitivity(
    dividend_next: float,
    required_returns: Sequence[float],
    growth_rates: Sequence[float],
) -> np.ndarray:
    grid = np.empty((len(growth_rates), len(required_returns)), dtype=float)
    for row, growth in enumerate(growth_rates):
        for col, required_return in enumerate(required_returns):
            grid[row, col] = np.nan if required_return <= growth else gordon_growth_value(dividend_next, required_return, growth)
    return grid


def price_weighted_index(prices: Sequence[float], divisor: float = 1.0) -> float:
    return float(np.sum(np.asarray(prices, dtype=float)) / divisor)


def market_cap_weighted_index(prices: Sequence[float], shares_outstanding: Sequence[float], divisor: float = 1.0) -> float:
    prices_array = np.asarray(prices, dtype=float)
    shares_array = np.asarray(shares_outstanding, dtype=float)
    return float(np.sum(prices_array * shares_array) / divisor)


def equal_weighted_index_return(period_returns: Sequence[float]) -> float:
    returns_array = np.asarray(period_returns, dtype=float)
    return float(np.mean(returns_array))
