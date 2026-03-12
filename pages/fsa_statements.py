from __future__ import annotations

import streamlit as st

from models.accounting import project_statements
from utils.helpers import format_currency, percent_input, render_sidebar_navigation
from visualizations.charts import bar_chart


st.set_page_config(page_title="Statements", layout="wide")
render_sidebar_navigation()
st.title("Financial Statement Analysis: Statements")
st.write("Project a simple set of linked statements and inspect how profitability flows into cash and equity.")

col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    st.subheader("Inputs")
    revenue = st.number_input("Revenue", min_value=100.0, value=1000.0, step=50.0)
    cogs_ratio = percent_input("COGS as % of revenue", 55.0, max_value=95.0)
    opex_ratio = percent_input("Operating expense %", 20.0, max_value=60.0)
    depreciation = st.number_input("Depreciation", min_value=0.0, value=60.0, step=10.0)
    interest = st.number_input("Interest expense", min_value=0.0, value=25.0, step=5.0)
    tax_rate = percent_input("Tax rate (%)", 25.0, max_value=60.0)
    cash = st.number_input("Cash", min_value=0.0, value=250.0, step=25.0)
    inventory = st.number_input("Inventory", min_value=0.0, value=180.0, step=20.0)
    debt = st.number_input("Debt", min_value=0.0, value=300.0, step=25.0)
    equity = st.number_input("Opening equity", min_value=0.0, value=400.0, step=25.0)

statements = project_statements(revenue, cogs_ratio, opex_ratio, depreciation, interest, tax_rate, cash, inventory, debt, equity)

with col2:
    st.subheader("Visualization")
    st.plotly_chart(bar_chart(statements.income_statement["Line Item"], statements.income_statement["Amount"], "Income Statement Profile", "Line Item", "Amount"), use_container_width=True)
    st.dataframe(statements.income_statement, use_container_width=True, hide_index=True)
    st.dataframe(statements.balance_sheet, use_container_width=True, hide_index=True)

with col3:
    st.subheader("Outputs")
    st.metric("Net income", format_currency(float(statements.income_statement.iloc[-1]["Amount"])))
    st.metric("Total assets", format_currency(float(statements.balance_sheet.iloc[2]["Amount"])))
    st.metric("Operating cash flow", format_currency(float(statements.cash_flow_statement.iloc[-1]["Amount"])))
    st.dataframe(statements.cash_flow_statement, use_container_width=True, hide_index=True)
