import yfinance as yf
import pandas as pd

def get_historical_data(ticker, start_date, end_date):
    """
    Downloads historical stock data for a given ticker and date range.
    """
    try:
        data = yf.download(ticker, start=start_date, end=end_date)
        if data.empty:
            print(f"Warning: No data found for ticker '{ticker}' in the specified date range.")
            return None
        return data
    except Exception as e:
        print(f"Error fetching data for '{ticker}': {e}")
        return None

def calculate_moving_averages(data, short_window, long_window):
    """
    Calculates Simple Moving Averages (SMA) for given windows.
    """
    if data is None or data.empty:
        return pd.DataFrame()
    
    df = data.copy()
    df['SMA_Short'] = df['Close'].rolling(window=short_window, min_periods=1).mean()
    df['SMA_Long'] = df['Close'].rolling(window=long_window, min_periods=1).mean()
    
    return df