"""Create a superuser via CLI."""
import asyncio
import sys
from getpass import getpass

from app.db.session import async_session
from app.repositories.user import UserRepository
from app.schemas.user import UserCreate


async def create_superuser():
    email = input("Email: ")
    username = input("Username: ")
    password = getpass("Password: ")
    confirm = getpass("Confirm password: ")

    if password != confirm:
        print("Passwords don't match!")
        sys.exit(1)

    async with async_session() as session:
        repo = UserRepository(session)
        existing = await repo.get_by_email(email)
        if existing:
            print(f"User with email {email} already exists!")
            sys.exit(1)

        user_in = UserCreate(email=email, username=username, password=password)
        user = await repo.create(user_in)
        user.is_superuser = True
        await session.commit()
        print(f"Superuser created: {username} ({email})")


if __name__ == "__main__":
    asyncio.run(create_superuser())
