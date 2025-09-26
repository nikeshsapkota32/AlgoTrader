import dash
from dash import dcc, html
from dash.dependencies import Input, Output, State
import dash_bootstrap_components as dbc
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np

# Import your custom modules
from data_handler import get_historical_data, calculate_moving_averages
from backtester import run_backtest

# Initialize the Dash app with a modern Bootstrap theme
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.CYBORG, "https://use.fontawesome.com/releases/v5.10.2/css/all.css"])

# ---------------- Sidebar ---------------- #
sidebar = dbc.Col(
    [
        html.H2("⚡ AlgoTrader", className="text-center mb-4 text-info fw-bold"),

        dbc.InputGroup([
            dbc.InputGroupText(html.I(className="fas fa-chart-line")),
            dbc.Input(id="symbol", placeholder="Stock Symbol (e.g. AAPL)", type="text", value="AAPL"),
        ], className="mb-3"),

        dbc.InputGroup([
            dbc.InputGroupText(html.I(className="fas fa-bolt")),
            dbc.Input(id="short_ma", placeholder="Short MA (e.g. 10)", type="number", value=50),
        ], className="mb-3"),

        dbc.InputGroup([
            dbc.InputGroupText(html.I(className="fas fa-wave-square")),
            dbc.Input(id="long_ma", placeholder="Long MA (e.g. 30)", type="number", value=200),
        ], className="mb-3"),

        dbc.InputGroup([
            dbc.InputGroupText(html.I(className="fas fa-calendar-alt")),
            dbc.Input(id="start_date", placeholder="Start Date (YYYY-MM-DD)", type="text", value="2020-01-01"),
        ], className="mb-3"),

        dbc.InputGroup([
            dbc.InputGroupText(html.I(className="fas fa-calendar-check")),
            dbc.Input(id="end_date", placeholder="End Date (YYYY-MM-DD)", type="text", value="2022-01-01"),
        ], className="mb-3"),

        dbc.Button("🚀 Run Backtest", id="submit", color="primary", className="mt-2 w-100 fw-bold"),
    ],
    width=3,
    className="bg-dark p-4 sidebar shadow-lg"
)

# ---------------- Content ---------------- #
content = dbc.Col(
    [
        dbc.Row(id="metrics-row", className="mb-4"),

        dbc.Row([
            dbc.Col(
                dbc.Card(
                    dbc.CardBody([
                        html.H5("📈 Trading Chart", className="card-title text-info fw-bold"),
                        dcc.Loading(dcc.Graph(id="trading-chart"))
                    ]),
                    className="shadow-lg border-0 rounded-3"
                ),
                width=12
            )
        ], className="mb-4"),

        dbc.Row([
            dbc.Col(
                dbc.Card(
                    dbc.CardBody([
                        html.H5("📊 Performance Metrics", className="card-title text-warning fw-bold"),
                        html.P("Advanced performance statistics will go here.", className="card-text"),
                    ]),
                    className="shadow-lg border-0 rounded-3"
                ),
                width=12
            )
        ])
    ],
    width=9,
    className="p-4"
)

# ---------------- Layout ---------------- #
app.layout = html.Div(
    dbc.Row([sidebar, content], className="g-0"),
    className="bg-secondary"
)

# ---------------- Callbacks ---------------- #
@app.callback(
    [Output("trading-chart", "figure"),
     Output("metrics-row", "children")],
    [Input("submit", "n_clicks")],
    [State("symbol", "value"),
     State("start_date", "value"),
     State("end_date", "value"),
     State("short_ma", "value"),
     State("long_ma", "value")]
)
def update_chart(n_clicks, ticker, start, end, short_ma, long_ma):
    if not n_clicks:
        return go.Figure(), []

    # Fetch and process data
    data = get_historical_data(ticker, start, end)
    if data is None or data.empty:
        return go.Figure(), [
            dbc.Col(dbc.Alert(f"❌ Error: Could not retrieve data for {ticker}.", color="danger"), width=12)
        ]

    df_with_ma = calculate_moving_averages(data, short_ma, long_ma)
    portfolio, buy_signals_indices, sell_signals_indices = run_backtest(df_with_ma, short_ma, long_ma)

    # Metrics
    final_value = portfolio["equity_curve"].iloc[-1]
    buy_and_hold_returns = data["Close"].iloc[-1] / data["Close"].iloc[0]
    buy_and_hold_value = float(100000 * buy_and_hold_returns)

    metrics_cards = [
        dbc.Col(
            dbc.Card(
                dbc.CardBody([
                    html.H4("💰 Final Value", className="card-title"),
                    html.H3(f"${final_value:,.2f}", className="text-success fw-bold"),
                ]), className="shadow border-0 text-center"
            ), width=6
        ),
        dbc.Col(
            dbc.Card(
                dbc.CardBody([
                    html.H4("📦 Buy & Hold", className="card-title"),
                    html.H3(f"${buy_and_hold_value:,.2f}", className="text-info fw-bold"),
                ]), className="shadow border-0 text-center"
            ), width=6
        )
    ]

    # Create figure
    fig = make_subplots(rows=2, cols=1, shared_xaxes=True,
                        row_heights=[0.7, 0.3], vertical_spacing=0.1,
                        specs=[[{"type": "candlestick"}], [{"type": "scatter"}]])

    # Candlestick
    fig.add_trace(go.Candlestick(
        x=data.index, open=data["Open"], high=data["High"],
        low=data["Low"], close=data["Close"], name="Price"
    ), row=1, col=1)

    # Moving Averages
    fig.add_trace(go.Scatter(x=df_with_ma.index, y=df_with_ma["SMA_Short"],
                             mode="lines", name=f"{short_ma} SMA", line=dict(color="cyan")),
                  row=1, col=1)
    fig.add_trace(go.Scatter(x=df_with_ma.index, y=df_with_ma["SMA_Long"],
                             mode="lines", name=f"{long_ma} SMA", line=dict(color="orange")),
                  row=1, col=1)

    # Buy/Sell
    buy_dates = data.index[buy_signals_indices]
    sell_dates = data.index[sell_signals_indices]

    fig.add_trace(go.Scatter(x=buy_dates, y=data.loc[buy_dates]["Close"],
                             mode="markers", name="Buy",
                             marker=dict(color="green", symbol="triangle-up", size=12)), row=1, col=1)
    fig.add_trace(go.Scatter(x=sell_dates, y=data.loc[sell_dates]["Close"],
                             mode="markers", name="Sell",
                             marker=dict(color="red", symbol="triangle-down", size=12)), row=1, col=1)

    # Equity Curve
    fig.add_trace(go.Scatter(x=portfolio.index, y=portfolio["equity_curve"],
                             mode="lines", name="Equity", line=dict(color="purple", width=2)),
                  row=2, col=1)

    fig.update_layout(
        height=850, template="plotly_dark",
        title=f"Trading Strategy Backtest - {ticker.upper()}",
        xaxis_rangeslider_visible=False,
        margin=dict(l=20, r=20, t=40, b=20)
    )

    return fig, metrics_cards


if __name__ == "__main__":
    app.run(debug=True)
