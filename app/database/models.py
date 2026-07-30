"""
Модели для БД
"""

from sqlalchemy.orm import declarative_base, Mapped, mapped_column
from sqlalchemy import Integer, String, Float

Base = declarative_base()

class Price(Base):
        __tablename__ = "price_history"
        
        id: Mapped[int] = mapped_column(Integer, primary_key=True)
        ticker: Mapped[str] = mapped_column(String, nullable=False)
        price_index: Mapped[float] = mapped_column(Float, nullable=False)
        timestamp: Mapped[int] = mapped_column(Integer, nullable=False)
