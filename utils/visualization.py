import plotly.graph_objects as go

def create_chart(
    historical_dates,
    historical_sales,
    future_dates,
    future_sales
):

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=historical_dates,
            y=historical_sales,
            mode="lines+markers",
            name="Historical Sales"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=future_dates,
            y=future_sales,
            mode="lines+markers",
            name="Forecast"
        )
    )

    fig.update_layout(
        template="plotly_dark",
        title="Historical vs Forecast Sales",
        xaxis_title="Date",
        yaxis_title="Sales",
        hovermode="x unified",
        height=600
    )

    return fig