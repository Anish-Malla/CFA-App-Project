from __future__ import annotations

import pandas as pd
import streamlit as st

from models.accounting import leverage_metrics
from utils.helpers import format_currency, percent_input, render_sidebar_navigation
from visualizations.charts import bar_chart


st.set_page_config(page_title="Leverage", layout="wide")
render_sidebar_navigation()
st.title("Corporate Issuers: Leverage")
st.write("Measure how operating cost structure and financing choices magnify sensitivity in earnings.")

col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    st.subheader("Inputs")
    revenue = st.number_input("Revenue", min_value=100.0, value=1000.0, step=50.0)
    variable_cost_ratio = percent_input("Variable cost ratio (%)", 55.0, max_value=95.0)
    fixed_costs = st.number_input("Fixed costs", min_value=0.0, value=220.0, step=10.0)
    interest = st.number_input("Interest expense", min_value=0.0, value=60.0, step=5.0)
    tax_rate = percent_input("Tax rate (%)", 25.0, max_value=60.0)

metrics = leverage_metrics(revenue, variable_cost_ratio, fixed_costs, interest, tax_rate)

with col2:
    st.subheader("Visualization")
    st.plotly_chart(bar_chart(["DOL", "DFL", "DTL"], [metrics["DOL"], metrics["DFL"], metrics["DTL"]], "Leverage Multipliers", "Metric", "Value"), use_container_width=True)

with col3:
    st.subheader("Outputs")
    st.metric("EBIT", format_currency(metrics["EBIT"]))
    st.metric("Net income", format_currency(metrics["Net Income"]))
    st.dataframe(pd.DataFrame({"Metric": list(metrics.keys()), "Value": list(metrics.values())}), hide_index=True, use_container_width=True)
