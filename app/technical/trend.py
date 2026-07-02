def detect_trend(row):
    if row["ema20"] > row["ema50"] and row["close"] > row["sma200"]:
        return "BULLISH"

    if row["ema20"] < row["ema50"] and row["close"] < row["sma200"]:
        return "BEARISH"

    return "SIDEWAYS"
