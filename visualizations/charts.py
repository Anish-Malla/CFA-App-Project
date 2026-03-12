from __future__ import annotations

from typing import Sequence

import plotly.graph_objects as go


def line_chart(x: Sequence[float], y: Sequence[float], title: str, x_label: str, y_label: str) -> go.Figure:
    figure = go.Figure(go.Scatter(x=list(x), y=list(y), mode="lines"))
    figure.update_layout(title=title, xaxis_title=x_label, yaxis_title=y_label)
    return figure


def bar_chart(x: Sequence[float] | Sequence[str], y: Sequence[float], title: str, x_label: str, y_label: str) -> go.Figure:
    figure = go.Figure(go.Bar(x=list(x), y=list(y)))
    figure.update_layout(title=title, xaxis_title=x_label, yaxis_title=y_label)
    return figure


def scatter_chart(
    x: Sequence[float],
    y: Sequence[float],
    title: str,
    x_label: str,
    y_label: str,
    labels: Sequence[str] | None = None,
) -> go.Figure:
    figure = go.Figure(
        go.Scatter(
            x=list(x),
            y=list(y),
            mode="markers+text" if labels else "markers",
            text=list(labels) if labels else None,
            textposition="top center",
        )
    )
    figure.update_layout(title=title, xaxis_title=x_label, yaxis_title=y_label)
    return figure


def heatmap(
    z_values: Sequence[Sequence[float]],
    x_values: Sequence[float],
    y_values: Sequence[float],
    title: str,
    x_label: str,
    y_label: str,
) -> go.Figure:
    figure = go.Figure(go.Heatmap(z=z_values, x=list(x_values), y=list(y_values), colorscale="Blues"))
    figure.update_layout(title=title, xaxis_title=x_label, yaxis_title=y_label)
    return figure
