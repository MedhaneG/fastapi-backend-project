"""Tests for validators."""
from app.utils.validators import (
    validate_slug, validate_password_strength, sanitize_html, truncate
)


class TestValidateSlug:
    def test_valid(self):
        assert validate_slug("hello-world")
        assert validate_slug("my-post-123")

    def test_invalid(self):
        assert not validate_slug("Hello World")
        assert not validate_slug("has_underscore")
        assert not validate_slug("")


class TestPasswordStrength:
    def test_strong(self):
        result = validate_password_strength("MyP@ss1234")
        assert result["is_strong"]

    def test_weak(self):
        result = validate_password_strength("weak")
        assert not result["is_strong"]
        assert not result["min_length"]


class TestSanitizeHtml:
    def test_removes_script(self):
        result = sanitize_html("<p>Hello</p><script>alert('xss')</script>")
        assert "<script>" not in result
        assert "<p>Hello</p>" in result


class TestTruncate:
    def test_short(self):
        assert truncate("short", 100) == "short"

    def test_long(self):
        text = "This is a long sentence that should be truncated at a word boundary"
        result = truncate(text, 30)
        assert len(result) <= 33  # 30 + "..."
        assert result.endswith("...")
