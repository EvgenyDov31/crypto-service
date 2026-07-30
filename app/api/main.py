from fastapi import FastAPI

from app.api.routers import prices
from app.core.logging import setup_logging

setup_logging()

app = FastAPI(
    title="Crypto Service API",
    version="1.0.0"
)


app.include_router(prices.router)