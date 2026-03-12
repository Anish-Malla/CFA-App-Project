from __future__ import annotations

import numpy as np
import pandas as pd
import streamlit as st

from models.economics import demand_curve, equilibrium_price_quantity, supply_curve
from utils.helpers import format_currency, render_sidebar_navigation
from visualizations.charts import line_chart


st.set_page_config(page_title="Supply and Demand", layout="wide")
render_sidebar_navigation()
st.title("Economics: Supply and Demand")
st.write("Shift linear demand and supply assumptions and watch equilibrium move in real time.")

col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    st.subheader("Inputs")
    demand_intercept = st.slider("Demand intercept", min_value=20.0, max_value=200.0, value=120.0, step=5.0)
    demand_slope = st.slider("Demand slope", min_value=0.5, max_value=5.0, value=1.5, step=0.1)
    supply_intercept = st.slider("Supply intercept", min_value=-50.0, max_value=100.0, value=20.0, step=5.0)
    supply_slope = st.slider("Supply slope", min_value=0.5, max_value=5.0, value=1.0, step=0.1)

prices = np.linspace(0, 100, 100)
qd = demand_curve(prices, demand_intercept, demand_slope)
qs = supply_curve(prices, supply_intercept, supply_slope)
eq = equilibrium_price_quantity(demand_intercept, demand_slope, supply_intercept, supply_slope)

with col2:
    st.subheader("Visualization")
    figure = line_chart(prices, qd, "Market Curves", "Price", "Quantity")
    figure.add_scatter(x=prices, y=qs, mode="lines", name="Supply")
    figure.add_scatter(x=[eq.price], y=[eq.quantity], mode="markers", name="Equilibrium", marker={"size": 12})
    st.plotly_chart(figure, use_container_width=True)

with col3:
    st.subheader("Outputs")
    st.metric("Equilibrium price", f"{eq.price:.2f}")
    st.metric("Equilibrium quantity", f"{eq.quantity:.2f}")
    st.dataframe(pd.DataFrame({"Price": prices[:10], "Demand Qty": qd[:10], "Supply Qty": qs[:10]}), hide_index=True, use_container_width=True)
