POSITIVE_WORDS = {
    "gain",
    "gaining",
    "bull",
    "bullish",
    "rise",
    "surge",
    "positive",
    "optimistic",
    "growth",
    "higher",
}

NEGATIVE_WORDS = {
    "drop",
    "fall",
    "bear",
    "bearish",
    "negative",
    "crash",
    "sell",
    "fear",
    "lower",
}


def analyze_news(headlines: list[str]):
    score = 0

    for headline in headlines:
        text = headline.lower()

        for word in POSITIVE_WORDS:
            if word in text:
                score += 1

        for word in NEGATIVE_WORDS:
            if word in text:
                score -= 1

    if score > 0:
        sentiment = "POSITIVE"
    elif score < 0:
        sentiment = "NEGATIVE"
    else:
        sentiment = "NEUTRAL"

    return sentiment, score
