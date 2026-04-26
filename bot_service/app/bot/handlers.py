from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from app.core.jwt import decode_and_validate
from app.services.openrouter_client import call_openrouter

router = Router()

# Хранилище токенов в памяти (вместо Redis)
user_tokens = {}

@router.message(Command("token"))
async def cmd_token(message: Message):
    """Сохраняет JWT токен пользователя в памяти."""
    parts = message.text.split(" ", 1)
    if len(parts) < 2:
        await message.answer("Использование: /token <jwt>")
        return
    token = parts[1]
    tg_user_id = str(message.from_user.id)
    user_tokens[tg_user_id] = token
    await message.answer("Токен сохранен")

@router.message()
async def handle_message(message: Message):
    """Обрабатывает обычное сообщение: проверяет токен и отправляет LLM."""
    tg_user_id = str(message.from_user.id)
    token = user_tokens.get(tg_user_id)

    if not token:
        await message.answer("Сначала передайте токен командой /token <jwt>")
        return

    try:
        payload = decode_and_validate(token)
    except ValueError:
        user_tokens.pop(tg_user_id, None)
        await message.answer("Токен истёк или недействителен. Пройдите авторизацию заново.")
        return

    await message.answer("Запрос принят, обрабатываю...")
    try:
        answer = await call_openrouter(message.text)
        await message.answer(answer)
    except Exception as e:
        await message.answer(f"Ошибка OpenRouter: {e}")
