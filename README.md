AlgoTrader: Interactive Algorithmic Trading Backtester


Live Demo: https://algotrader-mu36.onrender.com

AlgoTrader is an interactive Dash web application for backtesting algorithmic trading strategies. It currently supports a Moving Average Crossover strategy, visualizes buy/sell signals, portfolio equity curve, and performance metrics.

🌟 Features

Dynamic stock selection (AAPL, TSLA, NVDA, etc.)

Flexible historical date range

Moving Average Crossover strategy:

Buy when short-term MA crosses above long-term MA

Sell when short-term MA crosses below long-term MA

Candlestick charts with moving averages overlay

Buy/Sell markers for strategy signals

Portfolio equity curve visualization

Performance metrics vs Buy & Hold strategy

Interactive GUI built with Dash + Bootstrap

📁 Project Structure
AlgoTrader/
├── app.py               # Main Dash application
├── backtester.py        # Strategy & backtesting logic
├── data_handler.py      # Fetches historical data and calculates indicators
├── requirements.txt     # Python dependencies
├── Procfile             # Deployment configuration for Render
├── README.md            # Project documentation
└── assets/              # Optional: images, CSS, JS files

🛠 Installation

Clone the repository:

git clone https://github.com/<your-username>/AlgoTrader.git
cd AlgoTrader


Create a virtual environment:

python -m venv venv
source venv/bin/activate      # Mac/Linux
venv\Scripts\activate         # Windows


Install dependencies:

pip install -r requirements.txt


Run the app locally:

python app.py


Open your browser at http://127.0.0.1:8050/

📊 How to Use

Enter a stock ticker (e.g., AAPL, TSLA, NVDA)

Set Start Date and End Date

Set Short MA and Long MA windows

Click Run Backtest

The app will display:

Candlestick chart + moving averages

Buy/Sell markers for trades

Portfolio equity curve

Performance metrics comparing strategy vs Buy & Hold

⚡ Deployment on Render.com

Make sure your project is on GitHub

Create a requirements.txt including gunicorn:

dash==2.13.0
dash-bootstrap-components==2.0.4
pandas==2.0.3
numpy==1.27.0
plotly==5.16.0
yfinance==0.2.66
gunicorn==20.1.0


In Render Web Service Settings:

Build Command:

pip install -r requirements.txt


Start Command:

gunicorn app:app


Render will deploy the app and provide a live URL.

🔧 Recommended Test Data
Stock	Start Date	End Date	Short MA	Long MA
AAPL	2020-01-01	2022-01-01	50	200
TSLA	2021-01-01	2022-01-01	20	50
NVDA	2022-01-01	2023-01-01	20	50
🧩 Future Improvements

Add more strategies (RSI, MACD, Bollinger Bands)

Multi-stock backtests

Stop-loss / Take-profit rules

Live trading integration with brokers

Dark/light mode toggle

Advanced performance metrics

💻 Technologies Used

Python 3.11+

Dash & Plotly

Pandas / NumPy

yfinance

Gunicorn

Dash Bootstrap Components

📜 License

This project is licensed under the MIT License.
