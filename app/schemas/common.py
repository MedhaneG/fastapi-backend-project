"""Common/shared schemas."""
from typing import Optional, Any
from pydantic import BaseModel


class MessageResponse(BaseModel):
    message: str
    detail: Optional[str] = None


class ErrorResponse(BaseModel):
    error: str
    detail: Any = None


class HealthResponse(BaseModel):
    status: str
    version: str
    database: str = "unknown"
    cache: str = "unknown"


class SearchParams(BaseModel):
    query: str
    page: int = 1
    per_page: int = 20
    sort_by: str = "created_at"
    sort_order: str = "desc"
