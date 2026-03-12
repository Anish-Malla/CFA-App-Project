from __future__ import annotations

from typing import Sequence

import plotly.graph_objects as go


def frontier_chart(volatilities: Sequence[float], returns: Sequence[float], title: str = "Efficient Frontier") -> go.Figure:
    figure = go.Figure(go.Scatter(x=list(volatilities), y=list(returns), mode="lines+markers"))
    figure.update_layout(title=title, xaxis_title="Volatility", yaxis_title="Expected Return")
    return figure
