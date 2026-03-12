from __future__ import annotations

import numpy as np
import streamlit as st

from models.portfolio import capm_expected_return
from utils.helpers import format_percent, percent_input, render_sidebar_navigation
from visualizations.charts import line_chart


st.set_page_config(page_title="CAPM", layout="wide")
render_sidebar_navigation()
st.title("Portfolio Management: CAPM")
st.write("Map expected return against beta on the security market line.")

col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    st.subheader("Inputs")
    rf = percent_input("Risk-free rate (%)", 3.0, max_value=15.0)
    market_return = percent_input("Expected market return (%)", 9.0, max_value=25.0)
    beta = st.number_input("Asset beta", min_value=0.0, value=1.2, step=0.1)

beta_grid = np.linspace(0, 2.5, 40)
sml = [capm_expected_return(rf, value, market_return) for value in beta_grid]

with col2:
    st.subheader("Visualization")
    figure = line_chart(beta_grid, sml, "Security Market Line", "Beta", "Expected Return")
    figure.add_scatter(x=[beta], y=[capm_expected_return(rf, beta, market_return)], mode="markers", name="Selected Asset", marker={"size": 12})
    st.plotly_chart(figure, use_container_width=True)

with col3:
    st.subheader("Outputs")
    st.metric("Expected return", format_percent(capm_expected_return(rf, beta, market_return)))
    st.metric("Market risk premium", format_percent(market_return - rf))
