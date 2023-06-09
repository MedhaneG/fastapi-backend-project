"""CORS configuration."""
from typing import List


def get_cors_origins(env: str = "development") -> List[str]:
    """Get allowed CORS origins based on environment."""
    base_origins = ["http://localhost:3000"]
    if env == "development":
        return base_origins + ["http://localhost:8080", "http://127.0.0.1:3000"]
    elif env == "staging":
        return base_origins + ["https://staging.example.com"]
    elif env == "production":
        return ["https://example.com", "https://www.example.com"]
    return base_origins
