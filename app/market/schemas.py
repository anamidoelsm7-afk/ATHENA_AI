from pydantic import BaseModel


class PriceResponse(BaseModel):
    symbol: str
    price: float


class Ticker24hResponse(BaseModel):
    symbol: str
    lastPrice: float
    priceChangePercent: float
    highPrice: float
    lowPrice: float
    volume: float
