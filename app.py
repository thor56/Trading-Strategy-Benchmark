from flask import Flask, render_template, request
import yfinance as yf
import pandas as pd
import json
import os
from backtest.strategies import ema_crossover

app = Flask(__name__)
app.config['DEBUG'] = True

TICKERS_FILE = 'static/tickers.json'

def load_tickers():
    if not os.path.exists(TICKERS_FILE):
        return []
    with open(TICKERS_FILE, 'r') as f:
        return json.load(f)["tickers"]

@app.route('/', methods=['GET', 'POST'])
def index():
    tickers = load_tickers()
    results = None
    ticker = 'AAPL'
    from_date = '2024-01-01'
    to_date = '2025-01-01'
    interval = '1h'

    if request.method == 'POST':
        ticker = request.form['ticker']
        from_date = request.form['from_date']
        to_date = request.form['to_date']
        interval = request.form['interval']

        df = yf.download(ticker, start=from_date, end=to_date, interval=interval)
        df.reset_index(inplace=True)
        if 'Datetime' in df.columns:
            df.rename(columns={'Datetime': 'Date'}, inplace=True)
        elif 'Date' not in df.columns:
            df['Date'] = df.index

        results = ema_crossover(df)

    return render_template('index.html', tickers=tickers, ticker=ticker, from_date=from_date,
                           to_date=to_date, interval=interval, results=results)

if __name__ == "__main__":
    app.run(debug=True)