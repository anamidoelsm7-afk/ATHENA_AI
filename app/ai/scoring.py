from app.technical.trend import detect_trend


def calculate_score(row):
    score = 0
    reasons = []

    trend = detect_trend(row)

    if trend == "BULLISH":
        score += 30
        reasons.append("Bullish Trend")

    elif trend == "BEARISH":
        score -= 30
        reasons.append("Bearish Trend")

    # RSI

    if row["rsi"] < 30:
        score += 20
        reasons.append("RSI Oversold")

    elif row["rsi"] > 70:
        score -= 20
        reasons.append("RSI Overbought")

    # MACD

    if row["macd"] > row["macd_signal"]:
        score += 20
        reasons.append("MACD Bullish")

    else:
        score -= 20
        reasons.append("MACD Bearish")

    # EMA

    if row["close"] > row["ema20"]:
        score += 15
        reasons.append("Above EMA20")

    else:
        score -= 15
        reasons.append("Below EMA20")

    # SMA

    if row["close"] > row["sma50"]:
        score += 15
        reasons.append("Above SMA50")

    else:
        score -= 15
        reasons.append("Below SMA50")

    return score, reasons
