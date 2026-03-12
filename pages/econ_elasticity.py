from __future__ import annotations

import pandas as pd
import streamlit as st

from models.economics import midpoint_elasticity
from utils.helpers import render_sidebar_navigation
from visualizations.charts import bar_chart


st.set_page_config(page_title="Elasticity", layout="wide")
render_sidebar_navigation()
st.title("Economics: Elasticity")
st.write("Use the midpoint method to classify how responsive quantity is to changes in price or income.")

col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    st.subheader("Inputs")
    old_driver = st.number_input("Initial price or income", min_value=1.0, value=10.0, step=1.0)
    new_driver = st.number_input("New price or income", min_value=1.0, value=12.0, step=1.0)
    old_quantity = st.number_input("Initial quantity", min_value=1.0, value=100.0, step=1.0)
    new_quantity = st.number_input("New quantity", min_value=1.0, value=85.0, step=1.0)

elasticity = midpoint_elasticity(old_quantity, new_quantity, old_driver, new_driver)
classification = "Elastic" if abs(elasticity) > 1 else "Unit Elastic" if abs(elasticity) == 1 else "Inelastic"

with col2:
    st.subheader("Visualization")
    st.plotly_chart(bar_chart(["Old Driver", "New Driver", "Old Qty", "New Qty"], [old_driver, new_driver, old_quantity, new_quantity], "Elasticity Inputs", "Metric", "Level"), use_container_width=True)

with col3:
    st.subheader("Outputs")
    st.metric("Elasticity", f"{elasticity:.2f}")
    st.metric("Classification", classification)
    st.dataframe(pd.DataFrame({"Metric": ["Old Driver", "New Driver", "Old Qty", "New Qty"], "Value": [old_driver, new_driver, old_quantity, new_quantity]}), hide_index=True, use_container_width=True)
