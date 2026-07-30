from fastapi import APIRouter
from fastapi.responses import JSONResponse
from fastapi import HTTPException

from app.api.schemas.price import PriceResponse
from app.models.price_data import PriceData
from app.services.price_service import PriceService


router = APIRouter(
    prefix="/prices",
    tags=["Prices"]
)


def check_result(result):
    if result == "NOT_FOUND":
        raise HTTPException(404, "ticker not found")

    if result == "INVALID_FORMAT":
        raise HTTPException(422, "invalid ticker format")

    if result == "ERROR":
        raise HTTPException(500, "server error")


@router.get("/last-price", response_model=PriceResponse)
def get_last_price(ticker: str):

    price_service = PriceService()

    result = price_service.get_last_price(ticker)

    check_result(result)

    return PriceResponse(
        ticker=result.ticker,
        index_price=result.price,
        timestamp=result.timestamp
    )


@router.get("/all-prices", response_model=list[PriceResponse])
def get_all_prices(ticker: str):

    price_service = PriceService()

    result = price_service.get_all_price(ticker)

    check_result(result)

    return [
        PriceResponse(
            ticker=item.ticker,
            index_price=item.price,
            timestamp=item.timestamp
        )
        for item in result
    ]


@router.get("/price-by-date", response_model=PriceResponse)
def get_price_by_date(ticker: str, date: int):

    price_service = PriceService()

    result = price_service.get_price_by_date(ticker, date)

    check_result(result)

    return PriceResponse(
            ticker=result.ticker,
            index_price=result.price,
            timestamp=result.timestamp
        )
