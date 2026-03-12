from __future__ import annotations

from typing import Sequence

import plotly.graph_objects as go


def payoff_chart(underlying_prices: Sequence[float], payoff_values: Sequence[float], title: str) -> go.Figure:
    figure = go.Figure(go.Scatter(x=list(underlying_prices), y=list(payoff_values), mode="lines"))
    figure.update_layout(title=title, xaxis_title="Underlying Price", yaxis_title="Payoff")
    return figure
