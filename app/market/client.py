import httpx


class BinanceClient:
    BASE_URL = "https://api.binance.com/api/v3"

    def __init__(self):
        self.client = httpx.Client(timeout=10)

    def get_price(self, symbol: str):
        response = self.client.get(
            f"{self.BASE_URL}/ticker/price",
            params={"symbol": symbol.upper()},
        )

        response.raise_for_status()

        return response.json()

    def get_24hr_ticker(self, symbol: str):
        response = self.client.get(
            f"{self.BASE_URL}/ticker/24hr",
            params={"symbol": symbol.upper()},
        )

        response.raise_for_status()

        return response.json()

    def get_order_book(self, symbol: str, limit: int = 20):
        response = self.client.get(
            f"{self.BASE_URL}/depth",
            params={
                "symbol": symbol.upper(),
                "limit": limit,
            },
        )

        response.raise_for_status()

        return response.json()

    def get_klines(
        self,
        symbol: str,
        interval: str = "1h",
        limit: int = 100,
    ):
        response = self.client.get(
            f"{self.BASE_URL}/klines",
            params={
                "symbol": symbol.upper(),
                "interval": interval,
                "limit": limit,
            },
        )

        response.raise_for_status()

        return response.json()
