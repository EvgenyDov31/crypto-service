"""
Клиент для Deribit
"""

import aiohttp
import asyncio

from app.models.price_data import PriceData

from datetime import datetime


class DeribitClient:

    def __init__(self):
        self.session = aiohttp.ClientSession()


    def _parse_index_price(self, response: dict) -> float | None:
        """
        Возвращает индекс цены из указанного response.
        Принимает response.
        """
        result = response.get("result")

        if result:
            return result.get("index_price")

        return None


    async def get_index_prices(self) -> dict[str, PriceData | None]:
        """
        Возвращает индекс цены.
        """
        index_names = ["btc_usd", "eth_usd"]
        index_price_dict = {}

        for index_name in index_names:
            params = {"index_name": index_name}

            async with self.session.get(f"https://test.deribit.com/api/v2/public/get_index_price", params=params) as response:
                if response.status == 200:
                    response_text = await response.json()

                    index_price = self._parse_index_price(response=response_text)

                    timestamp = int(datetime.now().timestamp())

                    price_data = PriceData(
                        ticker=index_name,
                        price=index_price,
                        timestamp=timestamp
                    )

                    index_price_dict[index_name] = price_data
                
                elif response.status == 400:
                    print("Ощибка запроса")
                    index_price_dict[index_name] = None

                else:
                    index_price_dict[index_name] = None

        await self.session.close()
        return index_price_dict
