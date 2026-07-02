from pydantic import BaseModel


class SentimentResponse(BaseModel):
    symbol: str
    sentiment: str
    score: int
    headline_count: int
