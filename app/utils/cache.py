"""Caching utilities."""
import json
import hashlib
from typing import Optional, Any, Callable
from functools import wraps


class InMemoryCache:
    """Simple in-memory cache (replace with Redis in production)."""

    def __init__(self, default_ttl: int = 300):
        self._store = {}
        self._ttl = default_ttl

    def get(self, key: str) -> Optional[Any]:
        import time
        entry = self._store.get(key)
        if entry is None:
            return None
        value, expires_at = entry
        if time.time() > expires_at:
            del self._store[key]
            return None
        return value

    def set(self, key: str, value: Any, ttl: Optional[int] = None) -> None:
        import time
        expires_at = time.time() + (ttl or self._ttl)
        self._store[key] = (value, expires_at)

    def delete(self, key: str) -> bool:
        return self._store.pop(key, None) is not None

    def clear(self) -> None:
        self._store.clear()


cache = InMemoryCache()


def cached(ttl: int = 300, key_prefix: str = ""):
    """Decorator for caching function results."""
    def decorator(func: Callable):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            # Generate cache key
            key_data = f"{key_prefix}:{func.__name__}:{args}:{kwargs}"
            cache_key = hashlib.md5(key_data.encode()).hexdigest()
            result = cache.get(cache_key)
            if result is not None:
                return result
            result = await func(*args, **kwargs)
            cache.set(cache_key, result, ttl)
            return result
        return wrapper
    return decorator
