import math

from models.accounting import depreciation_schedule, inventory_valuation, leverage_metrics, project_statements, ratio_analysis


def test_project_statements_produces_positive_operating_cash_flow() -> None:
    statements = project_statements(1000, 0.5, 0.2, 50, 20, 0.25, 200, 150, 250, 400)
    assert float(statements.cash_flow_statement.iloc[-1]["Amount"]) > 0


def test_inventory_valuation_distinguishes_fifo_and_lifo() -> None:
    fifo = inventory_valuation([100, 100], [10, 12], 120, "fifo")
    lifo = inventory_valuation([100, 100], [10, 12], 120, "lifo")
    assert fifo.cogs != lifo.cogs


def test_depreciation_schedule_ends_at_salvage_value() -> None:
    schedule = depreciation_schedule(10000, 1000, 5, "straight_line")
    assert math.isclose(float(schedule.iloc[-1]["Ending Book Value"]), 1000.0, rel_tol=1e-9)


def test_ratio_and_leverage_metrics_return_expected_keys() -> None:
    ratios = ratio_analysis(1200, 120, 1500, 700, 500, 250, 150, 800)
    leverage = leverage_metrics(1000, 0.55, 220, 60, 0.25)
    assert "ROE" in ratios
    assert "DTL" in leverage
