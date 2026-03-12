from __future__ import annotations

import streamlit as st

from models.accounting import depreciation_schedule
from utils.helpers import format_currency, render_sidebar_navigation
from visualizations.charts import line_chart


st.set_page_config(page_title="Depreciation", layout="wide")
render_sidebar_navigation()
st.title("Financial Statement Analysis: Depreciation")
st.write("Contrast straight-line and accelerated depreciation schedules and track book value decline.")

col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    st.subheader("Inputs")
    cost = st.number_input("Asset cost", min_value=100.0, value=10000.0, step=500.0)
    salvage = st.number_input("Salvage value", min_value=0.0, value=1000.0, step=100.0)
    life = st.slider("Useful life", min_value=2, max_value=15, value=5)
    method = st.selectbox("Method", ["straight_line", "double_declining"])

schedule = depreciation_schedule(cost, salvage, life, method)

with col2:
    st.subheader("Visualization")
    st.plotly_chart(line_chart(schedule["Year"], schedule["Ending Book Value"], "Book Value Over Time", "Year", "Ending Book Value"), use_container_width=True)
    st.dataframe(schedule, use_container_width=True, hide_index=True)

with col3:
    st.subheader("Outputs")
    st.metric("Year 1 depreciation", format_currency(float(schedule.iloc[0]["Depreciation"])))
    st.metric("Ending book value", format_currency(float(schedule.iloc[-1]["Ending Book Value"])))
    st.metric("Total depreciation", format_currency(float(schedule["Depreciation"].sum())))
