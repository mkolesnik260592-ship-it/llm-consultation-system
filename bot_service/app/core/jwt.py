from jose import jwt, JWTError
from app.core.config import settings


def decode_and_validate(token: str) -> dict:
    """Проверяет подпись и срок действия JWT. Возвращает payload при успехе, иначе ValueError."""
    try:
        payload = jwt.decode(token, settings.JWT_SECRET, algorithms=[settings.JWT_ALG])
        return payload
    except JWTError:
        raise ValueError("Invalid token")
