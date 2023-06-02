"""Email task stubs (Celery integration)."""
import logging

logger = logging.getLogger(__name__)


async def send_welcome_email(email: str, username: str) -> None:
    """Send welcome email to new user."""
    # In production, this would use Celery + email service
    logger.info(f"Sending welcome email to {email}")
    # celery_app.send_task("send_email", kwargs={
    #     "to": email,
    #     "subject": "Welcome!",
    #     "template": "welcome",
    #     "context": {"username": username},
    # })


async def send_password_reset_email(email: str, token: str) -> None:
    """Send password reset email."""
    logger.info(f"Sending password reset to {email}")


async def send_notification_email(email: str, subject: str, body: str) -> None:
    """Send generic notification email."""
    logger.info(f"Sending notification to {email}: {subject}")
