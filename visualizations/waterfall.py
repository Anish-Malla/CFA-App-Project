from __future__ import annotations

from typing import Sequence

import plotly.graph_objects as go


def waterfall_chart(labels: Sequence[str], values: Sequence[float], title: str) -> go.Figure:
    figure = go.Figure(
        go.Waterfall(
            x=list(labels),
            y=list(values),
            measure=["relative"] * len(values),
        )
    )
    figure.update_layout(title=title, showlegend=False)
    return figure
