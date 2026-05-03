from app.core import errors
from app.core.security import create_access_token, hash_password, verify_password
from app.repositories.users import UsersRepository
from app.schemas.auth import TokenResponse
from app.schemas.user import UserPublic


class AuthUseCase:
    def __init__(self, users_repo: UsersRepository) -> None:
        self._users_repo = users_repo

    async def register(self, email: str, password: str) -> UserPublic:
        # Проверяем, что такой email ещё не занят
        existing = await self._users_repo.get_by_email(email)
        if existing is not None:
            raise errors.ConflictError("User with this email already exists")

        # Хешируем пароль и создаём пользователя
        password_hash = hash_password(password)
        user = await self._users_repo.create(email=email, password_hash=password_hash)

        # Возвращаем публичную схему
        return UserPublic.model_validate(user)

    async def login(self, email: str, password: str) -> TokenResponse:
        user = await self._users_repo.get_by_email(email)
        if user is None:
            raise errors.UnauthorizedError("Invalid credentials")

        if not verify_password(password, user.password_hash):
            raise errors.UnauthorizedError("Invalid credentials")

        token = create_access_token(user_id=user.id, role=user.role)
        return TokenResponse(access_token=token)

    async def get_profile(self, user_id: int) -> UserPublic:
        user = await self._users_repo.get_by_id(user_id)
        if user is None:
            raise errors.NotFoundError("User not found")

        return UserPublic.model_validate(user)