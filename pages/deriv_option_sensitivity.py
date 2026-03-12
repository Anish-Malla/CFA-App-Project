from __future__ import annotations

import numpy as np
import pandas as pd
import streamlit as st

from models.derivatives import black_scholes_greeks, black_scholes_price
from utils.helpers import format_currency, render_sidebar_navigation
from visualizations.charts import line_chart


st.set_page_config(page_title="Option Sensitivity", layout="wide")
render_sidebar_navigation()
st.title("Derivatives: Option Sensitivity")
st.write("Inspect option value changes across spot prices and review the Black-Scholes Greeks at the current input point.")

col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    st.subheader("Inputs")
    option_type = st.selectbox("Option type", ["call", "put"])
    spot = st.number_input("Spot price", min_value=1.0, value=100.0, step=1.0)
    strike = st.number_input("Strike price", min_value=1.0, value=100.0, step=1.0)
    rate = st.number_input("Risk-free rate (%)", min_value=0.0, max_value=20.0, value=4.0, step=0.25) / 100
    vol = st.number_input("Volatility (%)", min_value=1.0, max_value=150.0, value=25.0, step=1.0) / 100
    maturity = st.slider("Time to maturity", min_value=0.25, max_value=3.0, value=1.0, step=0.25)

spot_grid = np.linspace(spot * 0.6, spot * 1.4, 60)
price_curve = [black_scholes_price(value, strike, rate, vol, maturity, option_type) for value in spot_grid]
greeks = black_scholes_greeks(spot, strike, rate, vol, maturity, option_type)

with col2:
    st.subheader("Visualization")
    st.plotly_chart(line_chart(spot_grid, price_curve, "Option Value vs Spot", "Spot Price", "Option Value"), use_container_width=True)

with col3:
    st.subheader("Outputs")
    st.metric("Fair value", format_currency(black_scholes_price(spot, strike, rate, vol, maturity, option_type)))
    st.dataframe(pd.DataFrame({"Greek": ["Delta", "Gamma", "Vega", "Theta", "Rho"], "Value": [greeks.delta, greeks.gamma, greeks.vega, greeks.theta, greeks.rho]}), hide_index=True, use_container_width=True)
