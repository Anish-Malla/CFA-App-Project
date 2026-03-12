from __future__ import annotations

import numpy as np
import pandas as pd
import streamlit as st

from models.discounting import irr, npv, payback_period
from utils.helpers import format_currency, format_percent, normalize_cashflow_table, percent_input, render_sidebar_navigation
from visualizations.charts import line_chart


st.set_page_config(page_title="Capital Budgeting", layout="wide")
render_sidebar_navigation()
st.title("Corporate Issuers: Capital Budgeting")
st.write("Assess a project with NPV, IRR, and payback using an editable investment cash flow schedule.")

default_cf = pd.DataFrame(
    [{"period": 0, "cashflow": -1500.0}, {"period": 1, "cashflow": 400.0}, {"period": 2, "cashflow": 500.0}, {"period": 3, "cashflow": 600.0}, {"period": 4, "cashflow": 450.0}]
)

col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    st.subheader("Inputs")
    cashflow_table = st.data_editor(default_cf, num_rows="dynamic", use_container_width=True)
    hurdle_rate = percent_input("Hurdle rate (%)", 10.0, max_value=40.0)

cf = normalize_cashflow_table(cashflow_table.to_dict("records")).sort_values("period")
cashflows = cf["cashflow"].tolist()
periods = cf["period"].tolist()
rate_grid = np.linspace(0.0, 0.3, 50)
npv_curve = [npv(cashflows, rate, periods) for rate in rate_grid]

with col2:
    st.subheader("Visualization")
    st.plotly_chart(line_chart(rate_grid * 100, npv_curve, "Project NPV vs Hurdle Rate", "Discount Rate (%)", "NPV"), use_container_width=True)

with col3:
    st.subheader("Outputs")
    st.metric("NPV", format_currency(npv(cashflows, hurdle_rate, periods)))
    st.metric("IRR", format_percent(irr(cashflows)))
    payback = payback_period(cashflows)
    st.metric("Payback period", f"{payback:.2f} periods" if payback is not None else "Not recovered")
