from celery import Celery
from app.core.config import settings

celery_app = Celery(
    "bot_service",
    broker=settings.RABBITMQ_URL,
    backend=f"{settings.REDIS_URL}/1",  # отдельная БД для результатов
)

celery_app.autodiscover_tasks(["app.tasks"])
