from __future__ import annotations

import pandas as pd
import streamlit as st

from models.equity import equal_weighted_index_return, market_cap_weighted_index, price_weighted_index
from utils.helpers import render_sidebar_navigation
from visualizations.charts import bar_chart


st.set_page_config(page_title="Index Construction", layout="wide")
render_sidebar_navigation()
st.title("Equity: Index Construction")
st.write("Compare price-weighted, market-cap-weighted, and equal-weighted index construction using a small stock basket.")

default_constituents = pd.DataFrame(
    [
        {"stock": "A", "price": 100.0, "shares": 10.0, "period_return": 0.05},
        {"stock": "B", "price": 60.0, "shares": 20.0, "period_return": 0.02},
        {"stock": "C", "price": 140.0, "shares": 8.0, "period_return": -0.01},
    ]
)

col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    st.subheader("Inputs")
    table = st.data_editor(default_constituents, num_rows="dynamic", use_container_width=True)
    divisor = st.number_input("Index divisor", min_value=0.1, value=1.0, step=0.1)

prices = table["price"].astype(float).tolist()
shares = table["shares"].astype(float).tolist()
returns = table["period_return"].astype(float).tolist()

pw = price_weighted_index(prices, divisor)
mcw = market_cap_weighted_index(prices, shares, divisor)
ew = equal_weighted_index_return(returns)

with col2:
    st.subheader("Visualization")
    st.plotly_chart(bar_chart(["Price Weighted Level", "Market Cap Level", "Equal Weight Return"], [pw, mcw, ew], "Index Construction Comparison", "Index Type", "Value"), use_container_width=True)

with col3:
    st.subheader("Outputs")
    st.metric("Price-weighted level", f"{pw:.2f}")
    st.metric("Market-cap-weighted level", f"{mcw:.2f}")
    st.metric("Equal-weighted return", f"{ew:.2%}")
