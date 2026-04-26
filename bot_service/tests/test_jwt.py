import pytest
from datetime import datetime, timedelta, timezone
from jose import jwt
from app.core.jwt import decode_and_validate
from app.core.config import settings



def test_decode_valid_token():
    """Валидный токен должен декодироваться и содержать sub."""
    expire = datetime.now(timezone.utc) + timedelta(hours=1)
    payload = {
        "sub": "123",
        "role": "user",
        "exp": expire.timestamp()
    }
    token = jwt.encode(payload, settings.JWT_SECRET, algorithm=settings.JWT_ALG)
    result = decode_and_validate(token)
    assert result["sub"] == "123"



def test_decode_invalid_token():
    """Мусорная строка должна вызывать ValueError."""
    with pytest.raises(ValueError):
        decode_and_validate("not.a.token")
