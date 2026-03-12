from __future__ import annotations

import numpy as np
import streamlit as st

from models.portfolio import two_asset_portfolio_volatility
from utils.helpers import format_percent, percent_input, render_sidebar_navigation
from visualizations.charts import line_chart


st.set_page_config(page_title="Diversification", layout="wide")
render_sidebar_navigation()
st.title("Portfolio Management: Diversification")
st.write("See how two-asset portfolio risk changes with correlation and weight mix.")

col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    st.subheader("Inputs")
    weight_1 = st.slider("Weight in asset 1", min_value=0.0, max_value=1.0, value=0.5, step=0.05)
    vol_1 = percent_input("Asset 1 volatility (%)", 12.0, max_value=80.0)
    vol_2 = percent_input("Asset 2 volatility (%)", 20.0, max_value=80.0)
    correlation = st.slider("Correlation", min_value=-1.0, max_value=1.0, value=0.25, step=0.05)

correlation_grid = np.linspace(-1.0, 1.0, 50)
vol_curve = [two_asset_portfolio_volatility(weight_1, vol_1, vol_2, corr) for corr in correlation_grid]

with col2:
    st.subheader("Visualization")
    st.plotly_chart(line_chart(correlation_grid, vol_curve, "Portfolio Volatility vs Correlation", "Correlation", "Portfolio Volatility"), use_container_width=True)

with col3:
    st.subheader("Outputs")
    st.metric("Portfolio volatility", format_percent(two_asset_portfolio_volatility(weight_1, vol_1, vol_2, correlation)))
    st.metric("Weighted avg volatility", format_percent(weight_1 * vol_1 + (1 - weight_1) * vol_2))
