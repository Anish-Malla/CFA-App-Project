import math

from models.pe_waterfall import pe_waterfall


def test_waterfall_without_hurdle_distributes_all_proceeds() -> None:
    result = pe_waterfall(capital=100, fund_return=0.5, hurdle_rate=0.0, carry=0.2, catchup=0.0)
    assert math.isclose(result.total_distributions, 150.0, rel_tol=1e-9)
    assert math.isclose(result.gp_distribution, 10.0, rel_tol=1e-9)
    assert math.isclose(result.lp_distribution, 140.0, rel_tol=1e-9)


def test_waterfall_with_hurdle_and_catchup_allocates_gp_share() -> None:
    result = pe_waterfall(capital=100, fund_return=0.4, hurdle_rate=0.08, carry=0.2, catchup=1.0)
    assert math.isclose(result.total_distributions, 140.0, rel_tol=1e-9)
    assert result.gp_distribution > 0
    assert result.preferred_return == 8.0


def test_soft_hurdle_changes_catchup_behavior() -> None:
    hard = pe_waterfall(capital=100, fund_return=0.4, hurdle_rate=0.08, carry=0.2, catchup=1.0, hard_hurdle=True)
    soft = pe_waterfall(capital=100, fund_return=0.4, hurdle_rate=0.08, carry=0.2, catchup=1.0, hard_hurdle=False)
    assert soft.gp_distribution >= hard.gp_distribution
