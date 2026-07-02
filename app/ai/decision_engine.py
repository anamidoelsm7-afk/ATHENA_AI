from app.ai.models import DecisionResult
from app.ai.scoring import calculate_score


def make_decision(row):
    score, reasons = calculate_score(row)

    confidence = min(abs(score), 100)

    if score >= 40:
        signal = "BUY"

    elif score <= -40:
        signal = "SELL"

    else:
        signal = "HOLD"

    return DecisionResult(
        signal=signal,
        confidence=confidence,
        score=score,
        reasons=reasons,
    )
