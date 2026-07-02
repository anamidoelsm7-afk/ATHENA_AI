from pydantic import BaseModel


class TechnicalAnalysisResponse(BaseModel):
    symbol: str
    price: float

    trend: str

    rsi: float

    ema20: float
    ema50: float

    sma20: float
    sma50: float
    sma200: float

    macd: float

    signal: str
    confidence: int
    score: int
    reasons: list[str]
