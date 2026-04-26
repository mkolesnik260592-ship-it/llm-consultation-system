from fastapi import Depends, Header
from app.usecases.auth import AuthUsecase
from app.repositories.users import UserRepository
from app.db.session import AsyncSessionLocal
from app.core.exceptions import *
from app.core.security import decode_token

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session


def get_users_repo() -> UserRepository:
    return UserRepository()


def get_auth_uc(repo=Depends(get_users_repo)) -> AuthUsecase:
    return AuthUsecase(repo)


async def get_current_user_id(
    authorization: str = Header(None),
) -> int:
    if not authorization:
        raise InvalidTokenError()
    scheme, _, token = authorization.partition(" ")
    if scheme.lower() != "bearer" or not token:
        raise InvalidTokenError()
    try:
        payload = decode_token(token)
    except ValueError:
        raise InvalidTokenError()
    user_id_str = payload.get("sub")
    if not user_id_str:
        raise InvalidTokenError()
    try:
        return int(user_id_str)
    except ValueError:
        raise InvalidTokenError()
