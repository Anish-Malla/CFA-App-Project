import math

from models.discounting import future_value, irr, npv, present_value


def test_present_value_and_npv_match_known_example() -> None:
    cashflows = [-1000, 300, 400, 500]
    expected = -21.0368144252443
    assert math.isclose(present_value(cashflows, 0.1), expected, rel_tol=1e-9)
    assert math.isclose(npv(cashflows, 0.1), expected, rel_tol=1e-9)


def test_future_value_compounds_annually() -> None:
    assert math.isclose(future_value(1000, 0.08, 3), 1259.712, rel_tol=1e-9)


def test_irr_solves_standard_cashflow_series() -> None:
    result = irr([-1000, 300, 420, 680])
    assert math.isclose(result, 0.1634056, rel_tol=1e-6)
