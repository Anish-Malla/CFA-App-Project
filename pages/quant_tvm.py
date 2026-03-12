from __future__ import annotations

import pandas as pd
import streamlit as st

from models.discounting import compounding_series, future_value, present_value
from utils.helpers import format_currency, format_percent, percent_input, render_sidebar_navigation
from visualizations.charts import line_chart


st.set_page_config(page_title="TVM Lab", layout="wide")
render_sidebar_navigation()
st.title("Quantitative Methods: Time Value of Money")
st.write("Move between present value and future value to see how compounding changes cash value over time.")

col1, col2, col3 = st.columns([1, 2, 1])

with col1:
    st.subheader("Inputs")
    base_amount = st.number_input("Base amount", min_value=0.0, value=1000.0, step=100.0)
    annual_rate = percent_input("Annual rate (%)", value=8.0, max_value=50.0, step=0.25)
    periods = st.slider("Periods", min_value=1, max_value=30, value=10)
    mode = st.selectbox("Starting point", ["Present Value", "Future Value"])

if mode == "Present Value":
    pv_value = base_amount
    fv_value = future_value(base_amount, annual_rate, periods)
    series = compounding_series(base_amount, annual_rate, periods)
else:
    fv_value = base_amount
    pv_value = present_value([0.0, fv_value], annual_rate, time_periods=[0, periods])
    series = compounding_series(pv_value, annual_rate, periods)

with col2:
    st.subheader("Visualization")
    st.plotly_chart(
        line_chart(series.periods, series.values, "Value Through Time", "Period", "Value"),
        use_container_width=True,
    )
    st.dataframe(
        pd.DataFrame({"Period": series.periods.astype(int), "Value": series.values}),
        use_container_width=True,
        hide_index=True,
    )

with col3:
    st.subheader("Outputs")
    st.metric("Present value", format_currency(pv_value))
    st.metric("Future value", format_currency(fv_value))
    st.metric("Growth multiple", f"{(fv_value / pv_value):.2f}x" if pv_value else "N/A")
    st.caption(f"Annual rate: {format_percent(annual_rate)}")
