import math

import numpy as np

from models.portfolio import efficient_frontier, portfolio_return, portfolio_volatility


def test_portfolio_return_and_volatility() -> None:
    weights = np.array([0.6, 0.4])
    expected_returns = np.array([0.08, 0.12])
    covariance = np.array([[0.04, 0.01], [0.01, 0.09]])

    assert math.isclose(portfolio_return(weights, expected_returns), 0.096, rel_tol=1e-9)
    assert math.isclose(portfolio_volatility(weights, covariance), math.sqrt(0.0336), rel_tol=1e-9)


def test_efficient_frontier_returns_points_with_valid_weights() -> None:
    frontier = efficient_frontier(
        expected_returns=[0.07, 0.1, 0.13],
        covariance_matrix=[
            [0.05, 0.01, 0.015],
            [0.01, 0.07, 0.02],
            [0.015, 0.02, 0.09],
        ],
        points=10,
    )
    assert frontier
    for point in frontier:
        assert math.isclose(float(np.sum(point.weights)), 1.0, rel_tol=1e-6)
        assert point.volatility >= 0
