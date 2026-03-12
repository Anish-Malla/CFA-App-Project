from __future__ import annotations

from dataclasses import dataclass

import pandas as pd


@dataclass(frozen=True)
class ProjectedStatements:
    income_statement: pd.DataFrame
    balance_sheet: pd.DataFrame
    cash_flow_statement: pd.DataFrame


@dataclass(frozen=True)
class InventoryResult:
    cogs: float
    ending_inventory: float


def project_statements(
    revenue: float,
    cogs_ratio: float,
    operating_expense_ratio: float,
    depreciation: float,
    interest_expense: float,
    tax_rate: float,
    cash: float,
    inventory: float,
    debt: float,
    equity: float,
) -> ProjectedStatements:
    cogs = revenue * cogs_ratio
    gross_profit = revenue - cogs
    operating_expenses = revenue * operating_expense_ratio
    ebit = gross_profit - operating_expenses - depreciation
    pre_tax_income = ebit - interest_expense
    taxes = max(pre_tax_income, 0) * tax_rate
    net_income = pre_tax_income - taxes

    income_statement = pd.DataFrame(
        {
            "Line Item": ["Revenue", "COGS", "Gross Profit", "Operating Expenses", "Depreciation", "EBIT", "Interest", "Taxes", "Net Income"],
            "Amount": [revenue, -cogs, gross_profit, -operating_expenses, -depreciation, ebit, -interest_expense, -taxes, net_income],
        }
    )

    assets = cash + inventory
    liabilities = debt
    retained_earnings = equity + net_income
    balance_sheet = pd.DataFrame(
        {
            "Line Item": ["Cash", "Inventory", "Total Assets", "Debt", "Equity incl. retained earnings", "Total Liabilities + Equity"],
            "Amount": [cash, inventory, assets, liabilities, retained_earnings, liabilities + retained_earnings],
        }
    )

    operating_cash_flow = net_income + depreciation
    cash_flow_statement = pd.DataFrame(
        {
            "Line Item": ["Net Income", "Add Back Depreciation", "Operating Cash Flow"],
            "Amount": [net_income, depreciation, operating_cash_flow],
        }
    )

    return ProjectedStatements(
        income_statement=income_statement,
        balance_sheet=balance_sheet,
        cash_flow_statement=cash_flow_statement,
    )


def inventory_valuation(units: list[int], unit_costs: list[float], units_sold: int, method: str) -> InventoryResult:
    if len(units) != len(unit_costs):
        raise ValueError("units and unit_costs must have the same length.")
    layers = [{"units": int(unit), "cost": float(cost)} for unit, cost in zip(units, unit_costs, strict=True)]

    if method not in {"fifo", "lifo", "weighted_average"}:
        raise ValueError("method must be fifo, lifo, or weighted_average.")

    total_units = sum(layer["units"] for layer in layers)
    if units_sold > total_units:
        raise ValueError("units_sold cannot exceed total available units.")

    if method == "weighted_average":
        average_cost = sum(layer["units"] * layer["cost"] for layer in layers) / total_units
        cogs = units_sold * average_cost
        ending_inventory = (total_units - units_sold) * average_cost
        return InventoryResult(cogs=float(cogs), ending_inventory=float(ending_inventory))

    remaining_to_sell = units_sold
    cogs = 0.0
    sale_layers = layers if method == "fifo" else list(reversed(layers))
    for layer in sale_layers:
        sold_from_layer = min(remaining_to_sell, layer["units"])
        cogs += sold_from_layer * layer["cost"]
        layer["units"] -= sold_from_layer
        remaining_to_sell -= sold_from_layer
        if remaining_to_sell == 0:
            break

    ending_inventory = sum(layer["units"] * layer["cost"] for layer in layers)
    return InventoryResult(cogs=float(cogs), ending_inventory=float(ending_inventory))


def depreciation_schedule(cost: float, salvage_value: float, useful_life: int, method: str) -> pd.DataFrame:
    if useful_life <= 0:
        raise ValueError("useful_life must be positive.")
    depreciable_base = cost - salvage_value
    schedule: list[dict[str, float]] = []

    if method == "straight_line":
        annual = depreciable_base / useful_life
        book_value = cost
        for year in range(1, useful_life + 1):
            book_value -= annual
            schedule.append({"Year": year, "Depreciation": annual, "Ending Book Value": max(book_value, salvage_value)})
    elif method == "double_declining":
        rate = 2 / useful_life
        book_value = cost
        for year in range(1, useful_life + 1):
            depreciation = min(book_value * rate, book_value - salvage_value)
            book_value -= depreciation
            schedule.append({"Year": year, "Depreciation": depreciation, "Ending Book Value": max(book_value, salvage_value)})
    else:
        raise ValueError("method must be straight_line or double_declining.")

    return pd.DataFrame(schedule)


def ratio_analysis(
    revenue: float,
    net_income: float,
    assets: float,
    equity: float,
    current_assets: float,
    current_liabilities: float,
    inventory: float,
    debt: float,
) -> dict[str, float]:
    return {
        "Net Margin": net_income / revenue if revenue else 0.0,
        "ROA": net_income / assets if assets else 0.0,
        "ROE": net_income / equity if equity else 0.0,
        "Current Ratio": current_assets / current_liabilities if current_liabilities else 0.0,
        "Quick Ratio": (current_assets - inventory) / current_liabilities if current_liabilities else 0.0,
        "Debt to Equity": debt / equity if equity else 0.0,
    }


def leverage_metrics(revenue: float, variable_cost_ratio: float, fixed_costs: float, interest_expense: float, tax_rate: float) -> dict[str, float]:
    contribution_margin = revenue * (1 - variable_cost_ratio)
    ebit = contribution_margin - fixed_costs
    ebt = ebit - interest_expense
    net_income = ebt * (1 - tax_rate)
    dol = contribution_margin / ebit if ebit else 0.0
    dfl = ebit / ebt if ebt else 0.0
    dtl = dol * dfl
    return {
        "Contribution Margin": contribution_margin,
        "EBIT": ebit,
        "EBT": ebt,
        "Net Income": net_income,
        "DOL": dol,
        "DFL": dfl,
        "DTL": dtl,
    }
