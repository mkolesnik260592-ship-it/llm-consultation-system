from app.repositories.users import UserRepository
from app.schemas.user import UserPublic
from app.schemas.auth import TokenResponse
from app.core.security import hash_password, verify_password, create_access_token
from app.core.exceptions import *


class AuthUsecase:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    async def register(self, session, email, password) -> UserPublic:
        """Регистрация нового пользователя. Проверяет уникальность email, хеширует пароль."""
        existing_user = await self.repo.get_by_email(session, email)
        if existing_user:
            raise UserAlreadyExistsError()
        hashed = hash_password(password)
        user = await self.repo.create(session, email, hashed)
        return UserPublic.model_validate(user)


    async def login(self, session, email, password) -> TokenResponse:
        """Аутентификация пользователя. Возвращает токен при успехе."""
        user = await self.repo.get_by_email(session, email)
        if not user:
            raise InvalidCredentialsError()
        if not verify_password(password, user.password_hash):
            raise InvalidCredentialsError()
        token = create_access_token({"sub": str(user.id), "role": user.role})
        return TokenResponse(access_token=token)


    async def me(self, session, user_id: int) -> UserPublic:
        """Возвращает профиль пользователя по ID."""
        user = await self.repo.get_by_id(session, user_id)
        if not user:
            raise UserNotFoundError()
        return UserPublic.model_validate(user)
