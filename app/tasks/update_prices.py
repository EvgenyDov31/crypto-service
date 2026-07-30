from app.services.deribit_client import DeribitClient
from app.services.price_service import PriceService
from app.celery_app import app

import asyncio


@app.task
def update_prices() -> None:
    """
    Парсит биржу и добавляет данные в БД
    """

    asyncio.run(
        update_prices_async()
    )

    
async def update_prices_async() -> None:
    deribit = DeribitClient()
    price_service = PriceService()

    prices_dict = await deribit.get_index_prices()

    for ticker, price_data in prices_dict.items():

        if price_data:
            result = price_service.add_price_to_db(price_data=price_data)

            if result:
                print(f"Данные о {ticker} успешно добавленны в БД")
            else:
                print(f"Данные о {ticker} не были добавленны в БД")

        else:
            print(f"Нет данных о {ticker}")