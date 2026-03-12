from __future__ import annotations

import pandas as pd
import streamlit as st

from models.accounting import inventory_valuation
from utils.helpers import format_currency, render_sidebar_navigation
from visualizations.charts import bar_chart


st.set_page_config(page_title="Inventory Methods", layout="wide")
render_sidebar_navigation()
st.title("Financial Statement Analysis: Inventory Methods")
st.write("Compare FIFO, LIFO, and weighted-average outcomes on COGS and ending inventory.")

default_layers = pd.DataFrame(
    [
        {"units": 100, "unit_cost": 10.0},
        {"units": 100, "unit_cost": 12.0},
        {"units": 100, "unit_cost": 14.0},
    ]
)

col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    st.subheader("Inputs")
    layers = st.data_editor(default_layers, num_rows="dynamic", use_container_width=True)
    units_sold = st.number_input("Units sold", min_value=1, value=180, step=1)

units = layers["units"].astype(int).tolist()
costs = layers["unit_cost"].astype(float).tolist()
fifo = inventory_valuation(units, costs, units_sold, "fifo")
lifo = inventory_valuation(units, costs, units_sold, "lifo")
avg = inventory_valuation(units, costs, units_sold, "weighted_average")

with col2:
    st.subheader("Visualization")
    st.plotly_chart(bar_chart(["FIFO COGS", "LIFO COGS", "AVG COGS"], [fifo.cogs, lifo.cogs, avg.cogs], "COGS by Method", "Method", "COGS"), use_container_width=True)
    st.plotly_chart(bar_chart(["FIFO Inv", "LIFO Inv", "AVG Inv"], [fifo.ending_inventory, lifo.ending_inventory, avg.ending_inventory], "Ending Inventory by Method", "Method", "Inventory"), use_container_width=True)

with col3:
    st.subheader("Outputs")
    st.dataframe(
        pd.DataFrame(
            {
                "Method": ["FIFO", "LIFO", "Weighted Average"],
                "COGS": [fifo.cogs, lifo.cogs, avg.cogs],
                "Ending Inventory": [fifo.ending_inventory, lifo.ending_inventory, avg.ending_inventory],
            }
        ),
        hide_index=True,
        use_container_width=True,
    )
