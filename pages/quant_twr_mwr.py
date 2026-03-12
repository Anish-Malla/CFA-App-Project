from __future__ import annotations

import pandas as pd
import streamlit as st

from models.returns import money_weighted_return, subperiod_returns, time_weighted_return
from utils.helpers import format_percent, render_sidebar_navigation
from visualizations.charts import bar_chart, line_chart


st.set_page_config(page_title="TWR vs MWR", layout="wide")
render_sidebar_navigation()
st.title("Quantitative Methods: TWR vs MWR")
st.write("Compare investor experience with money-weighted return and manager skill with time-weighted return.")

default_rows = pd.DataFrame(
    [
        {"period": 0, "portfolio_value": 1000.0, "external_flow_next_period": 100.0},
        {"period": 1, "portfolio_value": 1210.0, "external_flow_next_period": -50.0},
        {"period": 2, "portfolio_value": 1300.0, "external_flow_next_period": 0.0},
        {"period": 3, "portfolio_value": 1450.0, "external_flow_next_period": 0.0},
    ]
)

col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    st.subheader("Inputs")
    table = st.data_editor(default_rows, num_rows="dynamic", use_container_width=True)

values = table["portfolio_value"].astype(float).tolist()
flows = table["external_flow_next_period"].astype(float).tolist()[:-1]
period_returns = subperiod_returns(values, flows)
mwr_cashflows = [-values[0], *[-flow for flow in flows], values[-1]]

with col2:
    st.subheader("Visualization")
    st.plotly_chart(line_chart(table["period"], table["portfolio_value"], "Portfolio Value Path", "Period", "Value"), use_container_width=True)
    st.plotly_chart(bar_chart(list(range(1, len(period_returns) + 1)), period_returns, "Subperiod Returns", "Subperiod", "Return"), use_container_width=True)

with col3:
    st.subheader("Outputs")
    st.metric("Time-weighted return", format_percent(time_weighted_return(period_returns)))
    st.metric("Money-weighted return", format_percent(money_weighted_return(mwr_cashflows)))
    st.dataframe(pd.DataFrame({"Subperiod": range(1, len(period_returns) + 1), "Return": period_returns}), use_container_width=True, hide_index=True)
