from fastapi import APIRouter

from app.market.schemas import (
    PriceResponse,
    Ticker24hResponse,
)
from app.market.service import MarketService

router = APIRouter(
    prefix="/market",
    tags=["Market"],
)

service = MarketService()


@router.get(
    "/price/{symbol}",
    response_model=PriceResponse,
)
def get_price(symbol: str):
    data = service.get_price(symbol)

    return PriceResponse(
        symbol=data["symbol"],
        price=float(data["price"]),
    )


@router.get(
    "/ticker/{symbol}",
    response_model=Ticker24hResponse,
)
def get_ticker(symbol: str):
    data = service.get_24hr_ticker(symbol)

    return Ticker24hResponse(
        symbol=data["symbol"],
        lastPrice=float(data["lastPrice"]),
        priceChangePercent=float(data["priceChangePercent"]),
        highPrice=float(data["highPrice"]),
        lowPrice=float(data["lowPrice"]),
        volume=float(data["volume"]),
    )
