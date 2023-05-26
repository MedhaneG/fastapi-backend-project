"""Authentication business logic."""
from datetime import timedelta
from typing import Optional

from app.core.config import settings
from app.core.security import verify_password, create_access_token
from app.models.user import User
from app.repositories.user import UserRepository
from app.schemas.auth import Token
from app.schemas.user import UserCreate


class AuthService:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    async def register(self, user_in: UserCreate) -> User:
        """Register a new user."""
        existing = await self.user_repo.get_by_email(user_in.email)
        if existing:
            raise ValueError("Email already registered")
        existing = await self.user_repo.get_by_username(user_in.username)
        if existing:
            raise ValueError("Username already taken")
        return await self.user_repo.create(user_in)

    async def authenticate(self, email: str, password: str) -> Optional[Token]:
        """Authenticate and return token."""
        user = await self.user_repo.get_by_email(email)
        if not user or not verify_password(password, user.hashed_password):
            return None
        if not user.is_active:
            return None
        token = create_access_token(
            data={"sub": str(user.id), "email": user.email},
            expires_delta=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES),
        )
        return Token(access_token=token)
