from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import numpy as np


@dataclass(frozen=True)
class MarketEquilibrium:
    price: float
    quantity: float


def demand_curve(prices: Sequence[float], intercept: float, slope: float) -> np.ndarray:
    price_array = np.asarray(prices, dtype=float)
    return intercept - slope * price_array


def supply_curve(prices: Sequence[float], intercept: float, slope: float) -> np.ndarray:
    price_array = np.asarray(prices, dtype=float)
    return intercept + slope * price_array


def equilibrium_price_quantity(
    demand_intercept: float,
    demand_slope: float,
    supply_intercept: float,
    supply_slope: float,
) -> MarketEquilibrium:
    if demand_slope <= 0 or supply_slope <= 0:
        raise ValueError("Slopes must be positive.")
    price = (demand_intercept - supply_intercept) / (demand_slope + supply_slope)
    quantity = demand_intercept - demand_slope * price
    return MarketEquilibrium(price=float(price), quantity=float(quantity))


def midpoint_elasticity(old_value: float, new_value: float, old_driver: float, new_driver: float) -> float:
    average_value = (old_value + new_value) / 2
    average_driver = (old_driver + new_driver) / 2
    if average_value == 0 or average_driver == 0:
        raise ValueError("Average values must be non-zero.")
    pct_value = (new_value - old_value) / average_value
    pct_driver = (new_driver - old_driver) / average_driver
    if pct_driver == 0:
        raise ValueError("Change in driver must be non-zero.")
    return float(pct_value / pct_driver)


def ppp_implied_exchange_rate(domestic_price_level: float, foreign_price_level: float) -> float:
    if foreign_price_level <= 0:
        raise ValueError("foreign_price_level must be positive.")
    return float(domestic_price_level / foreign_price_level)


def relative_ppp_expected_spot(spot_rate: float, domestic_inflation: float, foreign_inflation: float) -> float:
    return float(spot_rate * ((1 + domestic_inflation) / (1 + foreign_inflation)))
