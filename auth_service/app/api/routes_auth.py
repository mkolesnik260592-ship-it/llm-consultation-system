from fastapi import APIRouter, Depends
from fastapi.security import HTTPAuthorizationCredentials, OAuth2PasswordRequestForm
from app.schemas.user import UserPublic
from app.schemas.auth import TokenResponse, RegisterRequest
from app.usecases.auth import AuthUsecase
from app.api.deps import get_auth_uc, get_current_user_id, get_db
from app.core.exceptions import *
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.security import HTTPBearer


router = APIRouter(prefix="/auth", tags=["auth"])
security = HTTPBearer()

@router.post("/register", response_model=UserPublic)
async def register(
    request: RegisterRequest,
    session: AsyncSession = Depends(get_db),
    usecase: AuthUsecase = Depends(get_auth_uc)
    ):
    """Регистрация нового пользователя."""

    return await usecase.register(session, request.email, request.password)


@router.post("/login", response_model=TokenResponse)
async def login(
    form: OAuth2PasswordRequestForm = Depends(),
    session: AsyncSession = Depends(get_db),
    usecase: AuthUsecase = Depends(get_auth_uc)
    ):
    """Логин, возвращает JWT токен."""

    email = form.username
    password = form.password
    return await usecase.login(session, email, password)

@router.get("/me", response_model=UserPublic)
async def me(
    user_id: int = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_db),
    usecase: AuthUsecase = Depends(get_auth_uc),
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    return await usecase.me(session, user_id)
