from __future__ import annotations

from pathlib import Path
from typing import Iterable

import pandas as pd
import streamlit as st


TOPIC_GROUPS: dict[str, list[tuple[str, str]]] = {
    "Quantitative Methods": [
        ("Time Value of Money", "pages/quant_tvm.py"),
        ("NPV vs Discount Rate", "pages/quant_npv.py"),
        ("TWR vs MWR", "pages/quant_twr_mwr.py"),
    ],
    "Economics": [
        ("Supply and Demand", "pages/econ_supply_demand.py"),
        ("Elasticity", "pages/econ_elasticity.py"),
        ("Purchasing Power Parity", "pages/econ_ppp.py"),
    ],
    "Financial Statement Analysis": [
        ("Financial Statements", "pages/fsa_statements.py"),
        ("Inventory Methods", "pages/fsa_inventory.py"),
        ("Depreciation", "pages/fsa_depreciation.py"),
        ("Ratio Analysis", "pages/fsa_ratios.py"),
    ],
    "Corporate Issuers": [
        ("WACC", "pages/corp_wacc.py"),
        ("Capital Budgeting", "pages/corp_capital_budgeting.py"),
        ("Leverage", "pages/corp_leverage.py"),
    ],
    "Equity": [
        ("Dividend Discount Model", "pages/equity_ddm.py"),
        ("Index Construction", "pages/equity_index.py"),
    ],
    "Fixed Income": [
        ("Bond Pricing", "pages/fi_bond_pricing.py"),
        ("Duration", "pages/fi_duration.py"),
        ("Yield Curve", "pages/fi_yield_curve.py"),
        ("Credit Spread", "pages/fi_credit_spread.py"),
    ],
    "Derivatives": [
        ("Forward Pricing", "pages/deriv_forward.py"),
        ("Option Payoff", "pages/deriv_option_payoff.py"),
        ("Option Sensitivity", "pages/deriv_option_sensitivity.py"),
    ],
    "Alternative Investments": [
        ("Private Equity Waterfall", "pages/alt_pe_waterfall.py"),
        ("Real Estate", "pages/alt_real_estate.py"),
    ],
    "Portfolio Management": [
        ("Diversification", "pages/pm_diversification.py"),
        ("Efficient Frontier", "pages/pm_frontier.py"),
        ("CAPM", "pages/pm_capm.py"),
    ],
}


def format_percent(value: float, decimals: int = 2) -> str:
    return f"{value:.{decimals}%}"


def format_currency(value: float, decimals: int = 2, symbol: str = "$") -> str:
    return f"{symbol}{value:,.{decimals}f}"


def normalize_cashflow_table(rows: Iterable[dict[str, float]]) -> pd.DataFrame:
    frame = pd.DataFrame(rows)
    required_columns = {"period", "cashflow"}
    missing = required_columns.difference(frame.columns)
    if missing:
        raise ValueError(f"Cashflow table is missing columns: {', '.join(sorted(missing))}")
    return frame[["period", "cashflow"]].copy()


def render_sidebar_navigation() -> None:
    with st.sidebar:
        st.title("CFA Visual Lab")
        st.caption("Explore the curriculum by topic area.")
        for topic, pages in TOPIC_GROUPS.items():
            st.markdown(f"**{topic}**")
            for label, path in pages:
                st.page_link(path, label=label)


def render_placeholder_page(title: str, description: str) -> None:
    render_sidebar_navigation()
    st.title(title)
    st.write(description)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col1:
        st.subheader("Inputs")
        st.info("Interactive controls for this lab will be added in a later milestone.")
    with col2:
        st.subheader("Visualization")
        st.info("Plotly-driven charts will appear here when this lab is implemented.")
    with col3:
        st.subheader("Outputs")
        st.info("Computed metrics and summaries will appear here.")


def list_page_paths() -> list[Path]:
    return [Path(path) for pages in TOPIC_GROUPS.values() for _, path in pages]


def percent_input(label: str, value: float, min_value: float = 0.0, max_value: float = 100.0, step: float = 0.5) -> float:
    return st.number_input(label, min_value=min_value, max_value=max_value, value=value, step=step) / 100
