from __future__ import annotations

import streamlit as st

from models.bonds import bond_price, risky_bond_price
from utils.helpers import format_currency, percent_input, render_sidebar_navigation
from visualizations.charts import bar_chart


st.set_page_config(page_title="Credit Spread", layout="wide")
render_sidebar_navigation()
st.title("Fixed Income: Credit Spread")
st.write("Compare benchmark pricing with risky pricing after adding a credit spread to the required yield.")

col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    st.subheader("Inputs")
    face = st.number_input("Face value", min_value=100.0, value=1000.0, step=100.0)
    coupon = percent_input("Coupon rate (%)", 5.0, max_value=20.0)
    maturity = st.slider("Maturity (years)", min_value=1, max_value=20, value=5)
    benchmark = percent_input("Benchmark yield (%)", 3.5, max_value=20.0)
    spread = percent_input("Credit spread (%)", 1.5, max_value=10.0)
    frequency = st.selectbox("Payments per year", [1, 2, 4], index=1)

benchmark_price = bond_price(face, coupon, maturity, benchmark, frequency)
risky_price = risky_bond_price(face, coupon, maturity, benchmark, spread, frequency)

with col2:
    st.subheader("Visualization")
    st.plotly_chart(bar_chart(["Benchmark Price", "Risky Price"], [benchmark_price, risky_price], "Price Impact of Credit Spread", "Bond Type", "Price"), use_container_width=True)

with col3:
    st.subheader("Outputs")
    st.metric("Benchmark price", format_currency(benchmark_price))
    st.metric("Risky price", format_currency(risky_price))
    st.metric("Yield with spread", f"{benchmark + spread:.2%}")
