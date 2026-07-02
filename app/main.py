from fastapi import FastAPI

from app.api.routes.auth import router as auth_router
from app.api.routes.users import router as users_router
from app.core.config import settings
from app.market.routes import router as market_router
from app.sentiment.routes import router as sentiment_router
from app.technical.routes import router as technical_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
)

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(market_router)
app.include_router(technical_router)
app.include_router(sentiment_router)


@app.get("/")
def root():
    return {
        "message": "Welcome to ATHENA AI",
        "version": settings.APP_VERSION,
    }
