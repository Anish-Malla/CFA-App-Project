import math

from models.returns import money_weighted_return, subperiod_returns, time_weighted_return


def test_subperiod_returns_without_external_flows() -> None:
    result = subperiod_returns([100, 110, 120])
    assert math.isclose(result[0], 0.1, rel_tol=1e-9)
    assert math.isclose(result[1], 120 / 110 - 1, rel_tol=1e-9)


def test_subperiod_returns_with_external_flows() -> None:
    result = subperiod_returns([100, 125, 150], external_flows=[10, 0])
    assert result.tolist() == [125 / 110 - 1, 150 / 125 - 1]


def test_time_weighted_return_compounds_subperiod_returns() -> None:
    assert math.isclose(time_weighted_return([0.1, -0.05, 0.08]), 0.1286, rel_tol=1e-4)


def test_money_weighted_return_matches_irr_style_example() -> None:
    result = money_weighted_return([-1000, 200, 300, 700])
    assert math.isclose(result, 0.07912028332627877, rel_tol=1e-9)
