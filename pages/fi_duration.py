from __future__ import annotations

import numpy as np
import streamlit as st

from models.bonds import bond_price, duration
from utils.helpers import format_currency, percent_input, render_sidebar_navigation
from visualizations.charts import line_chart


st.set_page_config(page_title="Duration", layout="wide")
render_sidebar_navigation()
st.title("Fixed Income: Duration")
st.write("Use modified duration to estimate price sensitivity to yield shifts and compare it with exact pricing.")

col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    st.subheader("Inputs")
    face = st.number_input("Face value", min_value=100.0, value=1000.0, step=100.0)
    coupon = percent_input("Coupon rate (%)", 5.0, max_value=20.0)
    maturity = st.slider("Maturity (years)", min_value=1, max_value=20, value=6)
    ytm = percent_input("Yield (%)", 5.5, max_value=20.0)
    frequency = st.selectbox("Payments per year", [1, 2, 4], index=1)

base_price = bond_price(face, coupon, maturity, ytm, frequency)
mac_duration = duration(face, coupon, maturity, ytm, frequency)
mod_duration = duration(face, coupon, maturity, ytm, frequency, modified=True)
yield_changes = np.linspace(-0.02, 0.02, 41)
estimated_prices = [base_price * (1 - mod_duration * change) for change in yield_changes]
exact_prices = [bond_price(face, coupon, maturity, max(0.0001, ytm + change), frequency) for change in yield_changes]

with col2:
    st.subheader("Visualization")
    figure = line_chart(yield_changes * 100, exact_prices, "Price Sensitivity", "Yield Change (bps/100)", "Price")
    figure.add_scatter(x=yield_changes * 100, y=estimated_prices, mode="lines", name="Duration Estimate")
    st.plotly_chart(figure, use_container_width=True)

with col3:
    st.subheader("Outputs")
    st.metric("Bond price", format_currency(base_price))
    st.metric("Macaulay duration", f"{mac_duration:.2f} yrs")
    st.metric("Modified duration", f"{mod_duration:.2f}")
