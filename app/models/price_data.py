from dataclasses import dataclass

@dataclass
class PriceData:
    """Объект данных валюты"""
    ticker: str
    price: float
    timestamp: int