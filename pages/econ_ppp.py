from __future__ import annotations

import pandas as pd
import streamlit as st

from models.economics import ppp_implied_exchange_rate, relative_ppp_expected_spot
from utils.helpers import format_percent, render_sidebar_navigation
from visualizations.charts import bar_chart


st.set_page_config(page_title="PPP", layout="wide")
render_sidebar_navigation()
st.title("Economics: Purchasing Power Parity")
st.write("Compare spot FX levels with the exchange rates implied by absolute and relative purchasing power parity.")

col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    st.subheader("Inputs")
    domestic_basket = st.number_input("Domestic basket price", min_value=1.0, value=120.0, step=1.0)
    foreign_basket = st.number_input("Foreign basket price", min_value=1.0, value=100.0, step=1.0)
    spot_rate = st.number_input("Current spot rate", min_value=0.01, value=1.15, step=0.01)
    domestic_inflation = st.number_input("Domestic inflation (%)", min_value=-10.0, max_value=30.0, value=4.0, step=0.5) / 100
    foreign_inflation = st.number_input("Foreign inflation (%)", min_value=-10.0, max_value=30.0, value=2.0, step=0.5) / 100

absolute_ppp = ppp_implied_exchange_rate(domestic_basket, foreign_basket)
relative_ppp = relative_ppp_expected_spot(spot_rate, domestic_inflation, foreign_inflation)
mispricing = (spot_rate / absolute_ppp) - 1

with col2:
    st.subheader("Visualization")
    st.plotly_chart(bar_chart(["Spot", "Absolute PPP", "Relative PPP"], [spot_rate, absolute_ppp, relative_ppp], "FX Comparison", "Rate Type", "Exchange Rate"), use_container_width=True)

with col3:
    st.subheader("Outputs")
    st.metric("Absolute PPP rate", f"{absolute_ppp:.3f}")
    st.metric("Expected spot (relative PPP)", f"{relative_ppp:.3f}")
    st.metric("Spot vs absolute PPP", format_percent(mispricing))
    st.dataframe(pd.DataFrame({"Metric": ["Domestic Inflation", "Foreign Inflation"], "Value": [domestic_inflation, foreign_inflation]}), hide_index=True, use_container_width=True)
