[👉 Tradebenchmark - Website](https://tradebenchmark-e411a0ce1dc9.herokuapp.com/) <!-- Replace with your actual URL -->

# EMA Crossover Backtest App

A simple Flask web app to backtest an **EMA crossover** trading strategy on stocks using historical data from Yahoo Finance.

Users can select a ticker, date range, and interval, then view equity curves of how the strategy would have performed over that period, and comprare it againt just buying and holding the asset.

---

## Features

- Select ticker from a predefined list (`tickers.json`)
- Choose date range and time interval (e.g., 1h)
- Fetch historical OHLCV data via **yfinance**
- Run an EMA crossover backtest on the server
- View results in a clean web UI

---

## Tech Stack

- **Backend:** Flask, Python
- **Data & TA:** pandas, numpy, ta, yfinance
- **Server:** gunicorn (for production)
- **Config:** `tickers.json` for available symbols

---

## Getting Started

```bash
# 1. Clone the repo
git clone https://github.com/your-username/ema-crossover-backtest.git
cd ema-crossover-backtest

# 2. Create & activate a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
export FLASK_APP=app.py       # On Windows: set FLASK_APP=app.py
flask run
