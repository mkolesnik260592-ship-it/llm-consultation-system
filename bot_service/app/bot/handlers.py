from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from app.core.jwt import decode_and_validate
from app.infra.redis import get_redis
from app.tasks.llm_tasks import llm_request

router = Router()

@router.message(Command("token"))
async def cmd_token(message: Message):
    """Сохраняет JWT токен пользователя в Redis."""
    parts = message.text.split(" ", 1)
    if len(parts) < 2:
        await message.answer("Использование: /token <jwt>")
        return
    token = parts[1]
    tg_user_id = str(message.from_user.id)

    redis = get_redis()
    await redis.set(f"token:{tg_user_id}", token)
    await message.answer("Токен сохранен")

@router.message()
async def handle_message(message: Message):
    """Обрабатывает обычное сообщение: проверяет токен и отправляет LLM."""
    tg_user_id = str(message.from_user.id)
    redis = get_redis()
    token = await redis.get(f"token:{tg_user_id}")
    if not token:
        await message.answer("Сначала передайте токен командой /token <jwt>")
        return
    try:
        payload = decode_and_validate(token)
        tg_chat_id = message.chat.id
        prompt = message.text
        llm_request.delay(tg_chat_id, prompt)
        await message.answer("Запрос принят, ожидайте ответа...")
        return
    except ValueError:
        await redis.delete(f"token:{tg_user_id}")
        await message.answer("Токен истёк или недействителен. Пройдите авторизацию заново.")
        return
