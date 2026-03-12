from __future__ import annotations

import pandas as pd
import streamlit as st

from models.accounting import ratio_analysis
from utils.helpers import format_percent, render_sidebar_navigation
from visualizations.charts import bar_chart


st.set_page_config(page_title="Ratios", layout="wide")
render_sidebar_navigation()
st.title("Financial Statement Analysis: Ratios")
st.write("Turn a compact set of financial statement values into profitability, liquidity, and solvency ratios.")

col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    st.subheader("Inputs")
    revenue = st.number_input("Revenue", min_value=100.0, value=1200.0, step=50.0)
    net_income = st.number_input("Net income", value=120.0, step=10.0)
    assets = st.number_input("Assets", min_value=100.0, value=1500.0, step=50.0)
    equity = st.number_input("Equity", min_value=100.0, value=700.0, step=25.0)
    current_assets = st.number_input("Current assets", min_value=0.0, value=500.0, step=25.0)
    current_liabilities = st.number_input("Current liabilities", min_value=1.0, value=250.0, step=25.0)
    inventory = st.number_input("Inventory", min_value=0.0, value=150.0, step=10.0)
    debt = st.number_input("Debt", min_value=0.0, value=800.0, step=25.0)

ratios = ratio_analysis(revenue, net_income, assets, equity, current_assets, current_liabilities, inventory, debt)

with col2:
    st.subheader("Visualization")
    st.plotly_chart(bar_chart(list(ratios.keys()), list(ratios.values()), "Ratio Dashboard", "Ratio", "Value"), use_container_width=True)

with col3:
    st.subheader("Outputs")
    st.dataframe(pd.DataFrame({"Ratio": list(ratios.keys()), "Value": list(ratios.values())}), hide_index=True, use_container_width=True)
