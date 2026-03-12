import math

import numpy as np

from models.equity import ddm_sensitivity, equal_weighted_index_return, gordon_growth_value, market_cap_weighted_index, price_weighted_index


def test_gordon_growth_value() -> None:
    assert math.isclose(gordon_growth_value(4, 0.1, 0.04), 66.66666666666667, rel_tol=1e-9)


def test_ddm_sensitivity_shape() -> None:
    grid = ddm_sensitivity(4, [0.08, 0.1], [0.02, 0.04, 0.06])
    assert grid.shape == (3, 2)
    assert np.isnan(ddm_sensitivity(4, [0.05], [0.06])[0, 0])


def test_index_helpers() -> None:
    assert math.isclose(price_weighted_index([100, 50, 150]), 300.0, rel_tol=1e-9)
    assert math.isclose(market_cap_weighted_index([10, 20], [5, 2]), 90.0, rel_tol=1e-9)
    assert math.isclose(equal_weighted_index_return([0.04, 0.02, -0.01]), 0.016666666666666666, rel_tol=1e-9)
