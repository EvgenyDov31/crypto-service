FROM python:3.14-slim

WORKDIR /app

RUN useradd -m celery

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN chown -R celery:celery /app

USER celery

CMD ["celery", "-A", "app.celery_app", "worker", "--loglevel=info"]