from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import numpy as np
from scipy.optimize import minimize


@dataclass(frozen=True)
class FrontierPoint:
    target_return: float
    volatility: float
    weights: np.ndarray


def _as_array(values: Sequence[float]) -> np.ndarray:
    return np.asarray(values, dtype=float)


def portfolio_return(weights: Sequence[float], expected_returns: Sequence[float]) -> float:
    weights_array = _as_array(weights)
    expected_returns_array = _as_array(expected_returns)
    return float(weights_array @ expected_returns_array)


def portfolio_volatility(weights: Sequence[float], covariance_matrix: Sequence[Sequence[float]]) -> float:
    weights_array = _as_array(weights)
    covariance_array = np.asarray(covariance_matrix, dtype=float)
    return float(np.sqrt(weights_array @ covariance_array @ weights_array))


def efficient_frontier(
    expected_returns: Sequence[float],
    covariance_matrix: Sequence[Sequence[float]],
    points: int = 50,
    bounds: Sequence[tuple[float, float]] | None = None,
    risk_free_rate: float | None = None,
) -> list[FrontierPoint]:
    del risk_free_rate

    expected_returns_array = _as_array(expected_returns)
    covariance_array = np.asarray(covariance_matrix, dtype=float)
    asset_count = expected_returns_array.size
    if covariance_array.shape != (asset_count, asset_count):
        raise ValueError("covariance_matrix must be square and match expected_returns.")

    if bounds is None:
        bounds = tuple((0.0, 1.0) for _ in range(asset_count))
    if len(bounds) != asset_count:
        raise ValueError("bounds must match the number of assets.")

    min_return = float(np.min(expected_returns_array))
    max_return = float(np.max(expected_returns_array))
    target_returns = np.linspace(min_return, max_return, points)

    frontier: list[FrontierPoint] = []
    initial_weights = np.full(asset_count, 1 / asset_count, dtype=float)

    for target in target_returns:
        constraints = (
            {"type": "eq", "fun": lambda w: np.sum(w) - 1},
            {"type": "eq", "fun": lambda w, target_return=target: (w @ expected_returns_array) - target_return},
        )
        result = minimize(
            lambda w: float(w @ covariance_array @ w),
            x0=initial_weights,
            method="SLSQP",
            bounds=bounds,
            constraints=constraints,
        )
        if not result.success:
            continue

        weights = np.asarray(result.x, dtype=float)
        frontier.append(
            FrontierPoint(
                target_return=float(target),
                volatility=portfolio_volatility(weights, covariance_array),
                weights=weights,
            )
        )

    if not frontier:
        raise ValueError("Unable to solve efficient frontier with the given inputs.")

    return frontier


def two_asset_portfolio_volatility(weight_asset_1: float, vol_asset_1: float, vol_asset_2: float, correlation: float) -> float:
    weight_asset_2 = 1 - weight_asset_1
    variance = (
        (weight_asset_1**2) * (vol_asset_1**2)
        + (weight_asset_2**2) * (vol_asset_2**2)
        + 2 * weight_asset_1 * weight_asset_2 * vol_asset_1 * vol_asset_2 * correlation
    )
    return float(np.sqrt(max(variance, 0.0)))


def capm_expected_return(risk_free_rate: float, beta: float, market_return: float) -> float:
    return float(risk_free_rate + beta * (market_return - risk_free_rate))
