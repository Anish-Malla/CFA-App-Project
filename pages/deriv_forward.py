from __future__ import annotations

import numpy as np
import streamlit as st

from models.derivatives import forward_price
from utils.helpers import format_currency, percent_input, render_sidebar_navigation
from visualizations.charts import line_chart


st.set_page_config(page_title="Forward Pricing", layout="wide")
render_sidebar_navigation()
st.title("Derivatives: Forward Pricing")
st.write("Use no-arbitrage carry relationships to map forward value across different maturities.")

col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    st.subheader("Inputs")
    spot = st.number_input("Spot price", min_value=1.0, value=100.0, step=1.0)
    risk_free = percent_input("Risk-free rate (%)", 4.0, max_value=20.0)
    income_yield = percent_input("Income yield (%)", 1.0, max_value=20.0)
    maturity = st.slider("Time to maturity (years)", min_value=0.25, max_value=3.0, value=1.0, step=0.25)

time_grid = np.linspace(0.1, 3.0, 30)
forward_curve = [forward_price(spot, risk_free, time, income_yield) for time in time_grid]

with col2:
    st.subheader("Visualization")
    st.plotly_chart(line_chart(time_grid, forward_curve, "Forward Price vs Maturity", "Years", "Forward Price"), use_container_width=True)

with col3:
    st.subheader("Outputs")
    st.metric("Forward price", format_currency(forward_price(spot, risk_free, maturity, income_yield)))
    st.metric("Net carry", f"{risk_free - income_yield:.2%}")
