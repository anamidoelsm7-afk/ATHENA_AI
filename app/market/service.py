import httpx
import pandas as pd

from app.market.client import BinanceClient


class MarketService:
    def __init__(self):
        self.client = BinanceClient()

    def get_price(self, symbol: str):
        return self.client.get_price(symbol)

    def get_24hr_ticker(self, symbol: str):
        return self.client.get_24hr_ticker(symbol)

    def get_order_book(self, symbol: str, limit: int = 20):
        return self.client.get_order_book(symbol, limit)

    def get_klines(
        self,
        symbol: str,
        interval: str = "1h",
        limit: int = 100,
    ):
        return self.client.get_klines(
            symbol,
            interval,
            limit,
        )


async def get_klines(
    symbol: str,
    interval: str = "1h",
    limit: int = 100,
):
    url = "https://api.binance.com/api/v3/klines"

    params = {
        "symbol": symbol.upper(),
        "interval": interval,
        "limit": limit,
    }

    async with httpx.AsyncClient() as client:
        response = await client.get(url, params=params)

    data = response.json()

    df = pd.DataFrame(
        data,
        columns=[
            "open_time",
            "open",
            "high",
            "low",
            "close",
            "volume",
            "close_time",
            "quote_volume",
            "trades",
            "taker_buy_base",
            "taker_buy_quote",
            "ignore",
        ],
    )

    df["close"] = df["close"].astype(float)

    return df
