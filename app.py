from __future__ import annotations

from pathlib import Path

import streamlit as st

from utils.helpers import TOPIC_GROUPS, render_sidebar_navigation


st.set_page_config(page_title="CFA Visual Finance Lab", layout="wide")
render_sidebar_navigation()

st.title("CFA Level I Visual Finance Lab")
st.write(
    "This release includes working labs across the CFA Level I curriculum with reusable model engines, "
    "interactive controls, Plotly visuals, and consistent topic-by-topic navigation."
)

st.subheader("Curriculum Map")
for topic, pages in TOPIC_GROUPS.items():
    with st.container(border=True):
        st.markdown(f"### {topic}")
        st.write(", ".join(label for label, _ in pages))

st.subheader("Current milestone")
col1, col2, col3 = st.columns(3)
model_engine_count = len([path for path in Path("models").glob("*.py") if path.name != "__init__.py"])
lab_count = sum(len(pages) for pages in TOPIC_GROUPS.values())
col1.metric("Model engines", str(model_engine_count))
col2.metric("Interactive labs", str(lab_count))
col3.metric("Deployment targets", "Docker + Streamlit Cloud")

st.info(
    "Every lab follows the shared layout pattern of inputs, visualization, and outputs while keeping finance logic in the model layer."
)
