from __future__ import annotations

import pandas as pd
import streamlit as st

from models.bonds import yield_curve_bootstrap
from utils.helpers import render_sidebar_navigation
from visualizations.charts import line_chart


st.set_page_config(page_title="Yield Curve", layout="wide")
render_sidebar_navigation()
st.title("Fixed Income: Yield Curve")
st.write("Bootstrap a simple spot curve from zero-coupon instruments and inspect the resulting term structure.")

default_instruments = pd.DataFrame(
    [
        {"maturity": 1.0, "price": 97.0, "cashflow": 100.0},
        {"maturity": 2.0, "price": 93.5, "cashflow": 100.0},
        {"maturity": 3.0, "price": 89.0, "cashflow": 100.0},
        {"maturity": 5.0, "price": 80.0, "cashflow": 100.0},
    ]
)

col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    st.subheader("Inputs")
    table = st.data_editor(default_instruments, num_rows="dynamic", use_container_width=True)

maturities = table["maturity"].astype(float).tolist()
prices = table["price"].astype(float).tolist()
cashflows = [[value] for value in table["cashflow"].astype(float).tolist()]
curve = yield_curve_bootstrap(maturities, cashflows, prices)
curve_df = pd.DataFrame({"Maturity": list(curve.keys()), "Spot Rate": list(curve.values())}).sort_values("Maturity")

with col2:
    st.subheader("Visualization")
    st.plotly_chart(line_chart(curve_df["Maturity"], curve_df["Spot Rate"], "Bootstrapped Spot Curve", "Maturity", "Spot Rate"), use_container_width=True)

with col3:
    st.subheader("Outputs")
    st.dataframe(curve_df, hide_index=True, use_container_width=True)
