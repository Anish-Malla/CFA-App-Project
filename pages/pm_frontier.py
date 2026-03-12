from __future__ import annotations

import numpy as np
import pandas as pd
import streamlit as st

from models.portfolio import efficient_frontier, portfolio_return, portfolio_volatility
from utils.helpers import format_percent, normalize_cashflow_table, percent_input, render_sidebar_navigation
from visualizations.frontier_plot import frontier_chart


st.set_page_config(page_title="Efficient Frontier Lab", layout="wide")
render_sidebar_navigation()
st.title("Portfolio Management: Efficient Frontier")
st.write("Build a small asset set manually and compare a trial allocation against the efficient frontier.")

default_assets = pd.DataFrame(
    [
        {"asset": "Asset A", "return": 0.07, "volatility": 0.12, "weight": 0.4},
        {"asset": "Asset B", "return": 0.10, "volatility": 0.18, "weight": 0.35},
        {"asset": "Asset C", "return": 0.13, "volatility": 0.24, "weight": 0.25},
    ]
)
default_corr = pd.DataFrame(
    [[1.0, 0.25, 0.15], [0.25, 1.0, 0.30], [0.15, 0.30, 1.0]],
    columns=["Asset A", "Asset B", "Asset C"],
    index=["Asset A", "Asset B", "Asset C"],
)

col1, col2, col3 = st.columns([1, 2, 1])

with col1:
    st.subheader("Inputs")
    assets = st.data_editor(default_assets, num_rows="fixed", use_container_width=True)
    corr_matrix = st.data_editor(default_corr, num_rows="fixed", use_container_width=True)
    frontier_points = st.slider("Frontier points", min_value=10, max_value=80, value=30)

asset_names = assets["asset"].tolist()
expected_returns = assets["return"].astype(float).to_numpy()
vols = assets["volatility"].astype(float).to_numpy()
weights = assets["weight"].astype(float).to_numpy()
weights = weights / weights.sum()
correlations = corr_matrix.astype(float).to_numpy()
covariance = np.outer(vols, vols) * correlations
frontier = efficient_frontier(expected_returns, covariance, points=frontier_points)
frontier_returns = [point.target_return for point in frontier]
frontier_vols = [point.volatility for point in frontier]
trial_return = portfolio_return(weights, expected_returns)
trial_vol = portfolio_volatility(weights, covariance)

with col2:
    st.subheader("Visualization")
    figure = frontier_chart(frontier_vols, frontier_returns)
    figure.add_scatter(x=[trial_vol], y=[trial_return], mode="markers", name="Trial Portfolio", marker={"size": 12})
    st.plotly_chart(figure, use_container_width=True)

    frontier_table = pd.DataFrame(
        {
            "Target Return": frontier_returns,
            "Volatility": frontier_vols,
        }
    )
    st.dataframe(frontier_table, use_container_width=True, hide_index=True)

with col3:
    st.subheader("Outputs")
    st.metric("Trial return", format_percent(trial_return))
    st.metric("Trial volatility", format_percent(trial_vol))
    min_vol_point = min(frontier, key=lambda point: point.volatility)
    st.metric("Min-vol return", format_percent(min_vol_point.target_return))
    st.dataframe(
        pd.DataFrame({"Asset": asset_names, "Normalized Weight": weights}),
        use_container_width=True,
        hide_index=True,
    )
