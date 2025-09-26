import pandas as pd
import numpy as np

def run_backtest(data, short_window, long_window, initial_capital=100000):
    """
    Simulates a Moving Average Crossover trading strategy using a fully vectorized approach.
    
    Args:
        data (pd.DataFrame): DataFrame containing stock data.
        short_window (int): The window for the short-term moving average.
        long_window (int): The window for the long-term moving average.
        initial_capital (float): Starting portfolio value.
        
    Returns:
        pd.DataFrame: A DataFrame with the equity curve.
        list: A list of timestamps for buy signals.
        list: A list of timestamps for sell signals.
    """
    if data is None or data.empty:
        return pd.DataFrame(), [], []

    # Work on a copy to avoid warnings
    df = data.copy()

    # 1. Calculate Signals
    df['SMA_Short'] = df['Close'].rolling(window=short_window, min_periods=1).mean()
    df['SMA_Long'] = df['Close'].rolling(window=long_window, min_periods=1).mean()

    # Strategy position: 1 for long, -1 for short
    df['position'] = np.where(df['SMA_Short'] > df['SMA_Long'], 1, -1)

    # Ensure Series
    daily_returns = df['Close'].pct_change().fillna(0).astype(float).squeeze()
    positions = df['position'].shift(1).fillna(0).astype(float).squeeze()

    # Strategy returns (force Series)
    strategy_returns = (daily_returns * positions).squeeze()

    # Cumulative returns (force Series)
    cumulative_returns = (1 + strategy_returns).cumprod().fillna(1).squeeze()

    # 2. Create Portfolio DataFrame
    portfolio = pd.DataFrame(index=df.index)
    portfolio['equity_curve'] = (initial_capital * cumulative_returns).values

    # 3. Identify Buy and Sell Signals
    df['signal_change'] = df['position'].diff()
    buy_signals = df[df['signal_change'] == 2].index.tolist()
    sell_signals = df[df['signal_change'] == -2].index.tolist()

    return portfolio, buy_signals, sell_signals
