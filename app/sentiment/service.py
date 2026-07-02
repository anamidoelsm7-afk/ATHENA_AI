BINANCE_NEWS_URL = (
    "https://www.binance.com/bapi/composite/v1/public/cms/article/list/query"
)


async def get_news(symbol: str):
    """
    Temporary implementation.

    In the next step we will replace this
    with a real news provider.
    """

    return [
        f"{symbol} is gaining momentum",
        f"Analysts expect higher prices for {symbol}",
        f"Investors are optimistic about {symbol}",
    ]
