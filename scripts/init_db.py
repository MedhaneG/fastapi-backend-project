"""Initialize database with seed data."""
import asyncio
from app.db.session import engine, Base, async_session
from app.models.user import User
from app.core.security import get_password_hash


async def init():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with async_session() as session:
        # Create admin user
        admin = User(
            email="admin@example.com",
            username="admin",
            full_name="Admin User",
            hashed_password=get_password_hash("admin123"),
            is_superuser=True,
        )
        session.add(admin)
        await session.commit()
        print("Database initialized with admin user")


if __name__ == "__main__":
    asyncio.run(init())
