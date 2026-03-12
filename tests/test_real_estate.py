import math

from models.real_estate import leveraged_equity_return, net_operating_income, property_value_from_cap_rate


def test_real_estate_valuation_helpers() -> None:
    noi = net_operating_income(150000, 0.06, 0.35)
    assert math.isclose(noi, 91650.0, rel_tol=1e-9)
    value = property_value_from_cap_rate(noi, 0.065)
    assert math.isclose(value, noi / 0.065, rel_tol=1e-9)
    assert leveraged_equity_return(value, 0.6, 0.05, 0.03, noi) > 0
