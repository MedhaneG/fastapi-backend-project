"""Input validation utilities."""
import re
from typing import Optional


def validate_slug(slug: str) -> bool:
    """Validate URL slug format."""
    return bool(re.match(r"^[a-z0-9]+(?:-[a-z0-9]+)*$", slug))


def validate_password_strength(password: str) -> dict:
    """Check password meets strength requirements."""
    checks = {
        "min_length": len(password) >= 8,
        "has_uppercase": bool(re.search(r"[A-Z]", password)),
        "has_lowercase": bool(re.search(r"[a-z]", password)),
        "has_digit": bool(re.search(r"\d", password)),
        "has_special": bool(re.search(r"[!@#$%^&*(),.?":{}|<>]", password)),
    }
    checks["is_strong"] = all(checks.values())
    return checks


def sanitize_html(text: str) -> str:
    """Basic HTML sanitization."""
    dangerous_tags = re.compile(r"<(script|iframe|object|embed|form)[^>]*>.*?</\1>", re.IGNORECASE | re.DOTALL)
    text = dangerous_tags.sub("", text)
    text = re.sub(r"on\w+\s*=", "", text, flags=re.IGNORECASE)
    return text


def truncate(text: str, max_length: int = 200, suffix: str = "...") -> str:
    """Truncate text at word boundary."""
    if len(text) <= max_length:
        return text
    truncated = text[:max_length].rsplit(" ", 1)[0]
    return truncated + suffix
