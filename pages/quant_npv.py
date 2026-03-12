from __future__ import annotations

import numpy as np
import pandas as pd
import streamlit as st

from models.discounting import discounted_cashflow_breakdown, irr, npv
from utils.helpers import format_currency, format_percent, normalize_cashflow_table, percent_input, render_sidebar_navigation
from visualizations.charts import bar_chart, line_chart


st.set_page_config(page_title="NPV Lab", layout="wide")
render_sidebar_navigation()
st.title("Quantitative Methods: NPV vs Discount Rate")
st.write("Test how a project’s NPV changes as the discount rate moves, using editable cash flows.")

default_rows = pd.DataFrame(
    [
        {"period": 0, "cashflow": -1000.0},
        {"period": 1, "cashflow": 250.0},
        {"period": 2, "cashflow": 350.0},
        {"period": 3, "cashflow": 450.0},
        {"period": 4, "cashflow": 300.0},
    ]
)

col1, col2, col3 = st.columns([1, 2, 1])

with col1:
    st.subheader("Inputs")
    edited = st.data_editor(default_rows, num_rows="dynamic", use_container_width=True)
    discount_rate = percent_input("Discount rate (%)", value=10.0, max_value=40.0, step=0.25)
    curve_max = st.slider("Max rate for sensitivity (%)", min_value=5, max_value=50, value=25)

cashflow_table = normalize_cashflow_table(edited.to_dict("records")).sort_values("period")
cashflows = cashflow_table["cashflow"].tolist()
periods = cashflow_table["period"].tolist()
breakdown = discounted_cashflow_breakdown(cashflows, discount_rate, periods)
sensitivity_rates = np.linspace(0.0, curve_max / 100, 60)
sensitivity_npvs = [npv(cashflows, rate, periods) for rate in sensitivity_rates]

with col2:
    st.subheader("Visualization")
    st.plotly_chart(
        line_chart(sensitivity_rates * 100, sensitivity_npvs, "NPV Sensitivity", "Discount Rate (%)", "NPV"),
        use_container_width=True,
    )
    st.plotly_chart(
        bar_chart(breakdown.periods, breakdown.discounted_cashflows, "Discounted Cash Flow Contributions", "Period", "PV"),
        use_container_width=True,
    )

with col3:
    st.subheader("Outputs")
    project_npv = npv(cashflows, discount_rate, periods)
    st.metric("NPV", format_currency(project_npv))
    if min(cashflows) < 0 < max(cashflows):
        st.metric("IRR", format_percent(irr(cashflows)))
    else:
        st.metric("IRR", "Unavailable")
    st.dataframe(
        pd.DataFrame(
            {
                "Period": breakdown.periods,
                "Cash Flow": breakdown.cashflows,
                "Discounted CF": breakdown.discounted_cashflows,
            }
        ),
        use_container_width=True,
        hide_index=True,
    )
