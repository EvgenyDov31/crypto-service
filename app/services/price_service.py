
from app.models.price_data import PriceData
from app.database.database import get_db_session
from app.repositories.price_repository import PriceRepository

import asyncio


class PriceService:

    def __init__(self):
        db_session = get_db_session()
        self.repository = PriceRepository(db_session)


    def add_price_to_db(self, price_data: PriceData) -> bool:
        """
        """
        result = self.repository.add_price(price_data)
        self.repository.close_session()
        return result


    def get_last_price(self, ticker: str) -> PriceData | None:
        """
        """
        result = self.repository.get_last_price(ticker)
        self.repository.close_session()
        return result


    def get_all_price(self, ticker: str) -> list[PriceData] | None:
        """
        """
        result = self.repository.get_price_all(ticker)
        self.repository.close_session()
        return result


    def get_price_by_date(self, ticker: str, date: int) -> PriceData | None:
        """
        """
        result = self.repository.get_price_by_date(ticker, date)
        self.repository.close_session()
        return result

