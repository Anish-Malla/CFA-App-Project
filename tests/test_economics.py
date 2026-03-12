import math

from models.economics import equilibrium_price_quantity, midpoint_elasticity, ppp_implied_exchange_rate, relative_ppp_expected_spot


def test_equilibrium_price_quantity() -> None:
    equilibrium = equilibrium_price_quantity(120, 2, 20, 1)
    assert math.isclose(equilibrium.price, 100 / 3, rel_tol=1e-9)
    assert math.isclose(equilibrium.quantity, 120 - 2 * (100 / 3), rel_tol=1e-9)


def test_midpoint_elasticity() -> None:
    result = midpoint_elasticity(100, 80, 10, 12)
    assert result < 0


def test_ppp_functions() -> None:
    assert math.isclose(ppp_implied_exchange_rate(120, 100), 1.2, rel_tol=1e-9)
    assert math.isclose(relative_ppp_expected_spot(1.15, 0.04, 0.02), 1.1725490196078432, rel_tol=1e-9)
