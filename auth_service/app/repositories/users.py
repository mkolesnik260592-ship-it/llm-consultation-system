from sqlalchemy import select
from app.db.models import User
from sqlalchemy.ext.asyncio import AsyncSession


class UserRepository:

    async def get_by_id(self, session: AsyncSession, user_id: int) -> User | None:
        """Возвращает пользователя по ID или None."""

        query = select(User).where(User.id == user_id)
        result = await session.execute(query)
        return result.scalar_one_or_none()

    async def get_by_email(self, session: AsyncSession, email: str) -> User | None:
        """Возвращает пользователя по email или None."""

        query = select(User).where(User.email == email)
        result = await session.execute(query)
        return result.scalar_one_or_none()

    async def create(self, session: AsyncSession, email: str, password_hash: str, role: str ="user") -> User:
        """Создаёт и сохраняет нового пользователя. Возвращает созданного пользователя."""

        new_user = User(
            email=email,
            password_hash=password_hash,
            role=role
        )
        session.add(new_user)
        await session.commit()
        await session.refresh(new_user)
        return new_user
