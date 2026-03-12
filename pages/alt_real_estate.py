from __future__ import annotations

import streamlit as st

from models.real_estate import leveraged_equity_return, net_operating_income, property_value_from_cap_rate
from utils.helpers import format_currency, format_percent, percent_input, render_sidebar_navigation
from visualizations.charts import bar_chart


st.set_page_config(page_title="Real Estate", layout="wide")
render_sidebar_navigation()
st.title("Alternative Investments: Real Estate")
st.write("Translate rental income, vacancy, expenses, cap rate, and leverage into value and equity return.")

col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    st.subheader("Inputs")
    gross_income = st.number_input("Gross rental income", min_value=1000.0, value=150000.0, step=5000.0)
    vacancy = percent_input("Vacancy rate (%)", 6.0, max_value=40.0)
    expense_ratio = percent_input("Operating expense ratio (%)", 35.0, max_value=80.0)
    cap_rate = percent_input("Cap rate (%)", 6.5, max_value=20.0)
    ltv = percent_input("Loan-to-value (%)", 60.0, max_value=90.0)
    mortgage_rate = percent_input("Mortgage rate (%)", 5.0, max_value=20.0)
    appreciation = percent_input("Appreciation rate (%)", 3.0, max_value=20.0)

noi = net_operating_income(gross_income, vacancy, expense_ratio)
property_value = property_value_from_cap_rate(noi, cap_rate)
equity_return = leveraged_equity_return(property_value, ltv, mortgage_rate, appreciation, noi)

with col2:
    st.subheader("Visualization")
    st.plotly_chart(bar_chart(["NOI", "Property Value", "Debt", "Equity"], [noi, property_value, property_value * ltv, property_value * (1 - ltv)], "Real Estate Capital Stack", "Component", "Amount"), use_container_width=True)

with col3:
    st.subheader("Outputs")
    st.metric("NOI", format_currency(noi))
    st.metric("Property value", format_currency(property_value))
    st.metric("Levered equity return", format_percent(equity_return))
