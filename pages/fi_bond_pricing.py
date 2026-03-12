from __future__ import annotations

import numpy as np
import pandas as pd
import streamlit as st

from models.bonds import bond_cashflow_breakdown, bond_price, duration
from utils.helpers import format_currency, percent_input, render_sidebar_navigation
from visualizations.charts import bar_chart, line_chart


st.set_page_config(page_title="Bond Pricing Lab", layout="wide")
render_sidebar_navigation()
st.title("Fixed Income: Bond Pricing")
st.write("Connect coupon, maturity, and yield assumptions to bond value, duration, and present value contributions.")

col1, col2, col3 = st.columns([1, 2, 1])

with col1:
    st.subheader("Inputs")
    face_value = st.number_input("Face value", min_value=100.0, value=1000.0, step=100.0)
    coupon_rate = percent_input("Coupon rate (%)", value=5.0, max_value=20.0, step=0.25)
    maturity_years = st.slider("Maturity (years)", min_value=1, max_value=30, value=5)
    yield_rate = percent_input("Yield to maturity (%)", value=6.0, max_value=20.0, step=0.25)
    payments_per_year = st.selectbox("Payment frequency", [1, 2, 4], index=1)

breakdown = bond_cashflow_breakdown(face_value, coupon_rate, maturity_years, yield_rate, payments_per_year)
price = bond_price(face_value, coupon_rate, maturity_years, yield_rate, payments_per_year)
yield_grid = np.linspace(max(0.001, yield_rate - 0.05), yield_rate + 0.05, 60)
price_curve = [bond_price(face_value, coupon_rate, maturity_years, y, payments_per_year) for y in yield_grid]

with col2:
    st.subheader("Visualization")
    st.plotly_chart(
        bar_chart(breakdown.periods, breakdown.present_values, "PV Contribution by Payment", "Period", "PV"),
        use_container_width=True,
    )
    st.plotly_chart(
        line_chart(yield_grid * 100, price_curve, "Price vs Yield", "Yield (%)", "Bond Price"),
        use_container_width=True,
    )
    st.dataframe(
        pd.DataFrame(
            {
                "Period": breakdown.periods.astype(int),
                "Cash Flow": breakdown.cashflows,
                "PV": breakdown.present_values,
            }
        ),
        hide_index=True,
        use_container_width=True,
    )

with col3:
    st.subheader("Outputs")
    st.metric("Bond price", format_currency(price))
    st.metric("Macaulay duration", f"{duration(face_value, coupon_rate, maturity_years, yield_rate, payments_per_year):.2f} yrs")
    st.metric("Modified duration", f"{duration(face_value, coupon_rate, maturity_years, yield_rate, payments_per_year, modified=True):.2f}")
    st.metric("Coupon payment", format_currency(face_value * coupon_rate / payments_per_year))
