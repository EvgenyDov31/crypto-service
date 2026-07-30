from pydantic import BaseModel


class PriceResponse(BaseModel):
    ticker: str
    index_price: float
    timestamp: int

