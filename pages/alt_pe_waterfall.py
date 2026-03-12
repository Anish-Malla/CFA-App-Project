from __future__ import annotations

import pandas as pd
import streamlit as st

from models.pe_waterfall import pe_waterfall
from utils.helpers import format_currency, render_sidebar_navigation
from visualizations.waterfall import waterfall_chart


st.set_page_config(page_title="PE Waterfall Lab", layout="wide")
render_sidebar_navigation()
st.title("Alternative Investments: Private Equity Waterfall")
st.write("Break down capital return, preferred return, catch-up, and residual carry between LP and GP.")

col1, col2, col3 = st.columns([1, 2, 1])

with col1:
    st.subheader("Inputs")
    capital = st.number_input("Committed capital", min_value=100000.0, value=1000000.0, step=100000.0)
    fund_return = st.number_input("Fund return (%)", min_value=0.0, max_value=300.0, value=40.0, step=1.0) / 100
    hurdle_rate = st.number_input("Hurdle rate (%)", min_value=0.0, max_value=30.0, value=8.0, step=0.5) / 100
    carry = st.number_input("Carry (%)", min_value=0.0, max_value=50.0, value=20.0, step=1.0) / 100
    catchup = st.slider("Catch-up proportion", min_value=0.0, max_value=1.0, value=1.0, step=0.1)
    hard_hurdle = st.checkbox("Use hard hurdle", value=True)

result = pe_waterfall(capital, fund_return, hurdle_rate, carry, catchup, hard_hurdle)
waterfall_labels = ["Capital Returned", "Preferred Return", "GP Catch-up", "Residual to LP", "Residual to GP"]
waterfall_values = [
    result.capital_returned,
    result.preferred_return,
    result.gp_catchup,
    result.residual_split_lp,
    result.residual_split_gp,
]

with col2:
    st.subheader("Visualization")
    st.plotly_chart(waterfall_chart(waterfall_labels, waterfall_values, "Distribution Waterfall"), use_container_width=True)
    st.dataframe(
        pd.DataFrame({"Stage": waterfall_labels, "Amount": waterfall_values}),
        use_container_width=True,
        hide_index=True,
    )

with col3:
    st.subheader("Outputs")
    st.metric("LP distribution", format_currency(result.lp_distribution))
    st.metric("GP distribution", format_currency(result.gp_distribution))
    st.metric("Carry paid", format_currency(result.carry_paid))
    st.metric("Total distributed", format_currency(result.total_distributions))
