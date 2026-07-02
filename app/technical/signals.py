def generate_signal(row):
    if row["rsi"] < 30:
        return "BUY"

    if row["rsi"] > 70:
        return "SELL"

    return "HOLD"
