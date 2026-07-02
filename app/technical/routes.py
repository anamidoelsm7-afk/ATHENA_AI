from fastapi import APIRouter

from app.ai.decision_engine import make_decision
from app.schemas.technical import TechnicalAnalysisResponse
from app.services.market_service import get_klines
from app.technical.indicators import calculate_indicators
from app.technical.trend import detect_trend

router = APIRouter(
    prefix="/technical",
    tags=["Technical"],
)


@router.get("/analyze/{symbol}", response_model=TechnicalAnalysisResponse)
async def analyze(symbol: str):
    df = await get_klines(symbol)

    df = calculate_indicators(df)

    latest = df.iloc[-1]

    trend = detect_trend(latest)

    decision = make_decision(latest)

    return TechnicalAnalysisResponse(
        symbol=symbol.upper(),
        price=float(latest["close"]),
        trend=trend,
        rsi=float(latest["rsi"]),
        ema20=float(latest["ema20"]),
        ema50=float(latest["ema50"]),
        sma20=float(latest["sma20"]),
        sma50=float(latest["sma50"]),
        sma200=float(latest["sma200"]),
        macd=float(latest["macd"]),
        signal=decision.signal,
        confidence=decision.confidence,
        score=decision.score,
        reasons=decision.reasons,
    )
