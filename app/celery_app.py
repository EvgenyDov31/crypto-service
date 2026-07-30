from celery import Celery
from app.core.logging import setup_logging


setup_logging()

app = Celery(
    "crypto_service",
    broker="redis://redis:6379/0",
    include=[
        "app.tasks.update_prices"
    ]
)


app.conf.beat_schedule = {
    "update-prices-every-minute": {
        "task": "app.tasks.update_prices.update_prices",
        "schedule": 60.0,
    }
}


app.conf.timezone = "UTC"