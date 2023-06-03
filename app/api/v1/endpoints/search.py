"""Search endpoints."""
from typing import List
from fastapi import APIRouter, Depends, Query
from sqlalchemy import select, or_
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.models.post import Post
from app.schemas.post import PostResponse

router = APIRouter()


@router.get("/", response_model=List[PostResponse])
async def search_posts(
    q: str = Query(min_length=2, max_length=100),
    limit: int = Query(10, ge=1, le=50),
    db: AsyncSession = Depends(get_db),
):
    """Full-text search across posts."""
    pattern = f"%{q}%"
    query = (
        select(Post)
        .where(
            or_(
                Post.title.ilike(pattern),
                Post.content.ilike(pattern),
                Post.summary.ilike(pattern),
            )
        )
        .where(Post.published == True)
        .limit(limit)
    )
    result = await db.execute(query)
    return list(result.scalars().all())
