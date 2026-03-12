from __future__ import annotations

import numpy as np
import streamlit as st

from models.wacc import cost_of_equity_capm, wacc
from utils.helpers import format_percent, percent_input, render_sidebar_navigation
from visualizations.charts import line_chart


st.set_page_config(page_title="WACC", layout="wide")
render_sidebar_navigation()
st.title("Corporate Issuers: WACC")
st.write("Tie CAPM, after-tax debt, and capital structure together to see the blended hurdle rate.")

col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    st.subheader("Inputs")
    rf = percent_input("Risk-free rate (%)", 3.0, max_value=15.0)
    beta = st.number_input("Beta", min_value=0.0, value=1.1, step=0.1)
    mrp = percent_input("Market risk premium (%)", 5.0, max_value=20.0)
    cod = percent_input("Pre-tax cost of debt (%)", 6.0, max_value=20.0)
    debt_ratio = percent_input("Debt ratio (%)", 40.0, max_value=95.0)
    tax = percent_input("Tax rate (%)", 25.0, max_value=60.0)

debt_grid = np.linspace(0.0, 0.9, 50)
wacc_curve = [wacc(rf, beta, mrp, cod, value, tax) for value in debt_grid]

with col2:
    st.subheader("Visualization")
    st.plotly_chart(line_chart(debt_grid * 100, wacc_curve, "WACC vs Debt Ratio", "Debt Ratio (%)", "WACC"), use_container_width=True)

with col3:
    st.subheader("Outputs")
    st.metric("Cost of equity", format_percent(cost_of_equity_capm(rf, beta, mrp)))
    st.metric("After-tax cost of debt", format_percent(cod * (1 - tax)))
    st.metric("WACC", format_percent(wacc(rf, beta, mrp, cod, debt_ratio, tax)))
