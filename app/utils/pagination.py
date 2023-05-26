"""Pagination utilities."""
from typing import TypeVar, Generic, List, Optional
from pydantic import BaseModel
from fastapi import Query

T = TypeVar("T")


class PaginationParams:
    """Common pagination parameters."""
    def __init__(
        self,
        page: int = Query(1, ge=1, description="Page number"),
        per_page: int = Query(20, ge=1, le=100, description="Items per page"),
    ):
        self.page = page
        self.per_page = per_page
        self.offset = (page - 1) * per_page


class PaginatedResponse(BaseModel):
    """Generic paginated response."""
    items: List
    total: int
    page: int
    per_page: int
    pages: int

    @classmethod
    def create(cls, items: List, total: int, page: int, per_page: int):
        pages = (total + per_page - 1) // per_page
        return cls(items=items, total=total, page=page, per_page=per_page, pages=pages)
