from app.database.database import get_db_session
from app.database.models import Price
from app.models.price_data import PriceData

from sqlalchemy.orm import Session
from datetime import datetime
import logging


logger = logging.getLogger(__name__)

class PriceRepository:

    def __init__(self, db_session: Session):
        self.session = db_session


    def close_session(self) -> None:
        """
        Закрывает сессию.
        """
        self.session.close()


    def _to_price_data(self, price: Price) -> PriceData:
        return PriceData(
            ticker=price.ticker,
            price=price.price_index,
            timestamp=price.timestamp
        )


    def add_price(self, price_data: PriceData) -> bool:
        """
        Добавляет индекс цены, тикер валюты и таймштамп в БД.
        Возвращает True, при успешном добавлении.
        Принимает объект PriceData.
        """
        try:
            ticker = price_data.ticker
            price_index = price_data.price
            timestamp = price_data.timestamp

            new_price = Price(ticker=ticker, price_index=price_index, timestamp=timestamp)

            self.session.add(new_price)
            self.session.commit()

            return True

        except Exception as err:
            self.session.rollback()
            logger.error("Database error: %s", err)
            return False


    def get_price_by_date(self, ticker: str, date: int) -> PriceData | str:
        """
        Возвращает объект PriceData по указанной дате.
        Принимает дату и название валюты.
        """
        if not ticker or not isinstance(ticker, str):
            logger.warning("invalid ticker format: %s", ticker)
            return "INVALID_FORMAT"

        if not date or not isinstance(date, int):
            logger.warning("invalid timestamp format: %s", date)
            return "INVALID_FORMAT"

        if date < 0:
            logger.warning("invalid timestamp format: %s", date)
            return "INVALID_FORMAT"

        try:
            result = self.session.query(Price).filter(Price.ticker == ticker, Price.timestamp == date).first()

            if result:
                price_data = self._to_price_data(result)
                return price_data

            return "NOT_FOUND"

        except Exception as err:
            logger.error("Database error: %s", err)
            return "ERROR"


    def get_price_all(self, ticker: str) -> list[PriceData] | str:
        """
        Возвращает все записи из БД указанной валюты.
        Принимает название валюты.
        """
        if not ticker or not isinstance(ticker, str):
            logger.warning("invalid ticker format: %s", ticker)
            return "INVALID_FORMAT"

        try:
            result = self.session.query(Price).filter(Price.ticker == ticker).all()

            if result:
                return [self._to_price_data(price) for price in result]
                    
            return "NOT_FOUND"

        except Exception as err:
            logger.error("Database error: %s", err)
            return "ERROR"


    def get_last_price(self, ticker: str) -> PriceData | str:
        """
        Возвращает последнюю запись из БД указанного валюты.
        Принимает название валюты.
        """
        if not ticker or not isinstance(ticker, str):
            logger.warning(f"invalid ticker format: %s", ticker)
            return "INVALID_FORMAT"

        try:
            result = self.session.query(Price).filter(Price.ticker == ticker).order_by(Price.id.desc()).first()

            if result:
                price_data = self._to_price_data(result)

                return price_data

            return "NOT_FOUND"

        except Exception as err:
            logger.error("Database error: %s", err)
            return "ERROR"