import math

from models.derivatives import black_scholes_greeks, black_scholes_price, forward_price, option_payoff


def test_forward_price_compounds_carry() -> None:
    assert math.isclose(forward_price(100, 0.05, 1.0), 105.12710963760242, rel_tol=1e-9)


def test_black_scholes_call_price_matches_known_benchmark() -> None:
    result = black_scholes_price(100, 100, 0.05, 0.2, 1.0, "call")
    assert math.isclose(result, 10.450583572185565, rel_tol=1e-9)


def test_option_payoff_supports_short_put_profile() -> None:
    profile = option_payoff([80, 100, 120], strike_price=100, premium=5, option_type="put", position="short")
    assert profile.payoffs.tolist() == [-15.0, 5.0, 5.0]


def test_black_scholes_greeks_return_expected_signs() -> None:
    greeks = black_scholes_greeks(100, 100, 0.05, 0.2, 1.0, "call")
    assert greeks.delta > 0
    assert greeks.gamma > 0
