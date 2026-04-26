from app.infra.celery_app import celery_app
from app.services.openrouter_client import call_openrouter
import asyncio


@celery_app.task(name="llm_request")
def llm_request(tg_chat_id: int, prompt: str) -> str:
    """Отправляет запрос в LLM и возвращает ответ."""
    loop = asyncio.get_event_loop()
    answer = loop.run_until_complete(call_openrouter(prompt))
    return answer
