"""Tests for caching utility."""
import time
from app.utils.cache import InMemoryCache


class TestInMemoryCache:
    def test_set_get(self):
        cache = InMemoryCache(default_ttl=60)
        cache.set("key1", "value1")
        assert cache.get("key1") == "value1"

    def test_expiry(self):
        cache = InMemoryCache(default_ttl=1)
        cache.set("key1", "value1", ttl=0)
        time.sleep(0.1)
        assert cache.get("key1") is None

    def test_delete(self):
        cache = InMemoryCache()
        cache.set("key1", "value1")
        assert cache.delete("key1")
        assert cache.get("key1") is None

    def test_clear(self):
        cache = InMemoryCache()
        cache.set("a", 1)
        cache.set("b", 2)
        cache.clear()
        assert cache.get("a") is None
        assert cache.get("b") is None
