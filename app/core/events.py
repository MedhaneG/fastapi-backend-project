"""Application lifecycle events."""
import logging
from app.core.logging_config import setup_logging
from app.db.session import engine

logger = logging.getLogger(__name__)


async def on_startup():
    """Run on application startup."""
    setup_logging()
    logger.info("Application starting up...")
    # Verify database connection
    try:
        async with engine.connect() as conn:
            await conn.execute("SELECT 1")
        logger.info("Database connection verified")
    except Exception as e:
        logger.error(f"Database connection failed: {e}")


async def on_shutdown():
    """Run on application shutdown."""
    logger.info("Application shutting down...")
    await engine.dispose()
