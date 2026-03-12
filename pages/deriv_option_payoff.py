from __future__ import annotations

import pandas as pd
import numpy as np
import streamlit as st

from models.derivatives import black_scholes_price, option_payoff
from utils.helpers import format_currency, render_sidebar_navigation
from visualizations.payoff_plot import payoff_chart


st.set_page_config(page_title="Option Payoff Lab", layout="wide")
render_sidebar_navigation()
st.title("Derivatives: Option Payoff")
st.write("Compare option payoff shapes and connect them to an estimated Black-Scholes fair value.")

col1, col2, col3 = st.columns([1, 2, 1])

with col1:
    st.subheader("Inputs")
    option_type = st.selectbox("Option type", ["call", "put"])
    position = st.selectbox("Position", ["long", "short"])
    strike = st.number_input("Strike price", min_value=1.0, value=100.0, step=1.0)
    premium = st.number_input("Premium", min_value=0.0, value=8.0, step=0.5)
    spot = st.number_input("Spot price", min_value=1.0, value=100.0, step=1.0)
    volatility = st.number_input("Volatility (%)", min_value=1.0, max_value=150.0, value=25.0, step=1.0) / 100
    rate = st.number_input("Risk-free rate (%)", min_value=0.0, max_value=20.0, value=4.0, step=0.25) / 100
    maturity = st.slider("Time to maturity (years)", min_value=0.25, max_value=3.0, value=1.0, step=0.25)

underlying_prices = np.linspace(max(1.0, strike * 0.5), strike * 1.5, 100)
profile = option_payoff(underlying_prices, strike, premium, option_type, position)
fair_value = black_scholes_price(spot, strike, rate, volatility, maturity, option_type)
breakeven = strike + premium if option_type == "call" else strike - premium

with col2:
    st.subheader("Visualization")
    st.plotly_chart(
        payoff_chart(profile.underlying_prices, profile.payoffs, "Option Payoff Diagram"),
        use_container_width=True,
    )
    st.dataframe(
        pd.DataFrame({"Underlying Price": profile.underlying_prices, "Payoff": profile.payoffs}).round(2),
        use_container_width=True,
        hide_index=True,
    )

with col3:
    st.subheader("Outputs")
    st.metric("Black-Scholes value", format_currency(fair_value))
    st.metric("Entered premium", format_currency(premium))
    st.metric("Break-even price", format_currency(breakeven))
    st.metric("Payoff at spot", format_currency(float(option_payoff([spot], strike, premium, option_type, position).payoffs[0])))
