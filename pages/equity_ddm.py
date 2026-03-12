from __future__ import annotations

import numpy as np
import streamlit as st

from models.equity import ddm_sensitivity, gordon_growth_value
from utils.helpers import format_currency, percent_input, render_sidebar_navigation
from visualizations.charts import heatmap


st.set_page_config(page_title="DDM", layout="wide")
render_sidebar_navigation()
st.title("Equity: Dividend Discount Model")
st.write("Estimate intrinsic value with a Gordon growth model and visualize sensitivity to growth and required return.")

col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    st.subheader("Inputs")
    dividend_next = st.number_input("Next dividend (D1)", min_value=0.01, value=4.0, step=0.1)
    required_return = percent_input("Required return (%)", 10.0, max_value=30.0)
    growth_rate = percent_input("Growth rate (%)", 4.0, max_value=15.0)

required_grid = np.linspace(0.06, 0.16, 11)
growth_grid = np.linspace(0.01, 0.09, 9)
grid = ddm_sensitivity(dividend_next, required_grid, growth_grid)

with col2:
    st.subheader("Visualization")
    st.plotly_chart(heatmap(grid, required_grid * 100, growth_grid * 100, "DDM Sensitivity", "Required Return (%)", "Growth Rate (%)"), use_container_width=True)

with col3:
    st.subheader("Outputs")
    st.metric("Intrinsic value", format_currency(gordon_growth_value(dividend_next, required_return, growth_rate)))
    st.metric("Dividend yield at value", f"{(dividend_next / gordon_growth_value(dividend_next, required_return, growth_rate)):.2%}")
