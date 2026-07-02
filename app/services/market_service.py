import httpx
import pandas as pd

BASE_URL = "https://api.binance.com"


async def get_klines(
    symbol: str,
    interval: str = "1h",
    limit: int = 200,
):
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{BASE_URL}/api/v3/klines",
            params={
                "symbol": symbol.upper(),
                "interval": interval,
                "limit": limit,
            },
        )

    response.raise_for_status()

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
            "quote_asset_volume",
            "trades",
            "taker_buy_base",
            "taker_buy_quote",
            "ignore",
        ],
    )

    for col in ["open", "high", "low", "close", "volume"]:
        df[col] = df[col].astype(float)

    return df
