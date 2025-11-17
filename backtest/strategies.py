import pandas as pd

def ema_crossover(df, capital=100):
    if df.empty or len(df) < 60:
        return {
            "initial_capital": capital,
            "final_value": capital,
            "max_profit": 0,
            "max_loss": 0,
            "avg_profit": 0,
            "avg_loss": 0,
            "expectancy": 0,
            "num_trades": 0,
            "buy_and_hold_return": 0,
            "equity_curve": {"dates": [], "values": []},
            "trades": []
        }

    df = df.copy()
    df['EMA13'] = df['Close'].ewm(span=13).mean()
    df['EMA21'] = df['Close'].ewm(span=21).mean()
    df['EMA55'] = df['Close'].ewm(span=55).mean()

    df['Signal'] = 0
    df.loc[(df['EMA13'] > df['EMA21']) & (df['EMA21'] > df['EMA55']), 'Signal'] = 1
    df.loc[(df['EMA13'] < df['EMA21']) & (df['EMA21'] < df['EMA55']), 'Signal'] = -1

    df['Position'] = df['Signal'].shift()
    df.dropna(inplace=True)

    trades = []
    profits = []
    in_trade = False
    entry_price = entry_time = None
    direction = None
    equity_curve = []
    equity_dates = []

    initial_capital = capital
    current_capital = capital

    initial_price = df['Close'].iloc[0].item()
    final_price = df['Close'].iloc[-1].item()
    buy_and_hold_return = ((final_price - initial_price) / initial_price) * 100

    for i in range(1, len(df)):
        pos = df['Position'].iloc[i]
        prev_pos = df['Position'].iloc[i - 1]

        if not in_trade and pos != 0:
            in_trade = True
            direction = 'Long' if pos > 0 else 'Short'
            entry_price = df['Close'].iloc[i].item()
            entry_time = df['Date'].iloc[i]
        elif in_trade and pos == 0 and prev_pos != 0:
            exit_price = df['Close'].iloc[i].item()
            exit_time = df['Date'].iloc[i]
            return_pct = (exit_price - entry_price) / entry_price
            pnl = return_pct * current_capital
            current_capital += pnl

            trades.append({
                'entry_time': str(entry_time),
                'exit_time': str(exit_time),
                'entry_price': round(entry_price, 2),
                'exit_price': round(exit_price, 2),
                'direction': direction,
                'pnl': round(pnl, 2),
                'balance': round(current_capital, 2)
            })

            profits.append(pnl)
            equity_curve.append(round(current_capital, 2))
            equity_dates.append(str(exit_time))
            in_trade = False

    num_trades = len(profits)
    num_winners = len([p for p in profits if p > 0])
    num_losers = len([p for p in profits if p < 0])

    return {
        "initial_capital": initial_capital,
        "final_value": round(current_capital, 2),
        "max_profit": round(max(profits), 2) if profits else 0,
        "max_loss": round(min(profits), 2) if profits else 0,
        "avg_profit": round(sum(p for p in profits if p > 0) / max(1, num_winners), 2),
        "avg_loss": round(sum(p for p in profits if p < 0) / max(1, num_losers), 2),
        "expectancy": round(sum(profits) / num_trades, 2) if num_trades else 0,
        "num_trades": num_trades,
        "buy_and_hold_return": round(buy_and_hold_return, 2),
        "equity_curve": {
            "dates": equity_dates,
            "values": equity_curve
        },
        "trades": trades
    }
