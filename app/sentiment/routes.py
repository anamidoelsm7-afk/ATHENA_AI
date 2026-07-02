from fastapi import APIRouter

from app.sentiment.analyzer import analyze_news
from app.sentiment.schemas import SentimentResponse
from app.sentiment.service import get_news

router = APIRouter(
    prefix="/sentiment",
    tags=["Sentiment"],
)


@router.get("/{symbol}", response_model=SentimentResponse)
async def sentiment(symbol: str):
    headlines = await get_news(symbol)

    sentiment_result, score = analyze_news(headlines)

    return SentimentResponse(
        symbol=symbol.upper(),
        sentiment=sentiment_result,
        score=score,
        headline_count=len(headlines),
    )
