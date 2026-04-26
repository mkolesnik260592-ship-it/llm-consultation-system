import pytest
from types import SimpleNamespace
from unittest.mock import AsyncMock


@pytest.mark.asyncio
async def test_cmd_token_saves_to_redis(fake_redis):
    """Команда /token <jwt> должна сохранить токен в Redis."""
    from app.bot.handlers import cmd_token
    from types import SimpleNamespace
    from unittest.mock import AsyncMock

    message = SimpleNamespace(
        text="/token test.jwt.token",
        from_user=SimpleNamespace(id=123),
        chat=SimpleNamespace(id=456),
        answer=AsyncMock(),
    )

    await cmd_token(message)

    saved_token = await fake_redis.get("token:123")
    assert saved_token == "test.jwt.token"

    message.answer.assert_called_once_with("Токен сохранен")


@pytest.mark.asyncio
async def test_no_token_shows_error(fake_redis):
    """Если токена нет, бот пишет инструкцию."""
    from app.bot.handlers import handle_message
    from types import SimpleNamespace
    from unittest.mock import AsyncMock

    message = SimpleNamespace(
        text="Привет",
        from_user=SimpleNamespace(id=999),
        chat=SimpleNamespace(id=456),
        answer=AsyncMock(),
    )
    await handle_message(message)

    message.answer.assert_called_once_with("Сначала передайте токен командой /token <jwt>")


@pytest.mark.asyncio
async def test_valid_token_sends_to_celery(fake_redis, mocker):
    """С валидным токеном бот отправляет задачу в Celery."""
    from app.bot.handlers import handle_message
    from types import SimpleNamespace
    from unittest.mock import AsyncMock
    from datetime import datetime, timedelta, timezone
    from jose import jwt
    from app.core.config import settings
    from app.core.jwt import decode_and_validate

    expire = datetime.now(timezone.utc) + timedelta(hours=1)
    payload = {"sub": "1", "role": "user", "exp": expire.timestamp()}
    token = jwt.encode(payload, settings.JWT_SECRET, algorithm=settings.JWT_ALG)

    await fake_redis.flushall()
    await fake_redis.set("token:555", token)


    mock_delay = mocker.patch("app.bot.handlers.llm_request.delay")

    message = SimpleNamespace(
        text="Как дела?",
        from_user=SimpleNamespace(id=555),
        chat=SimpleNamespace(id=555),
        answer=AsyncMock(),
    )
    await handle_message(message)
    print(f"DEBUG answer called: {message.answer.call_count}")
    if message.answer.call_count > 0:
        print(f"DEBUG answer text: {message.answer.call_args}")
    mock_delay.assert_called_once_with(555, "Как дела?")
    message.answer.assert_called_once_with("Запрос принят, ожидайте ответа...")
