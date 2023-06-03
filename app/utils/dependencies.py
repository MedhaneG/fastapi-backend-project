"""Reusable FastAPI dependencies."""
from typing import Optional
from fastapi import Header, HTTPException, Query


async def verify_api_key(x_api_key: Optional[str] = Header(None)):
    """Optional API key verification for external clients."""
    # Placeholder - implement with actual key validation
    if x_api_key and x_api_key.startswith("invalid"):
        raise HTTPException(status_code=401, detail="Invalid API key")
    return x_api_key


class CommonQueryParams:
    """Common query parameters for list endpoints."""
    def __init__(
        self,
        skip: int = Query(0, ge=0),
        limit: int = Query(20, ge=1, le=100),
        sort_by: str = Query("created_at"),
        order: str = Query("desc", regex="^(asc|desc)$"),
    ):
        self.skip = skip
        self.limit = limit
        self.sort_by = sort_by
        self.order = order
