"""Tag endpoints."""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
import re

from app.api.deps import get_current_active_user
from app.db.session import get_db
from app.models.tag import Tag
from app.models.user import User
from pydantic import BaseModel

router = APIRouter()


class TagCreate(BaseModel):
    name: str


class TagResponse(BaseModel):
    id: int
    name: str
    slug: str

    class Config:
        from_attributes = True


@router.get("/", response_model=List[TagResponse])
async def list_tags(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Tag).order_by(Tag.name))
    return list(result.scalars().all())


@router.post("/", response_model=TagResponse, status_code=201)
async def create_tag(
    tag_in: TagCreate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_active_user),
):
    slug = re.sub(r"[^a-z0-9]+", "-", tag_in.name.lower()).strip("-")
    existing = await db.execute(select(Tag).where(Tag.slug == slug))
    if existing.scalar_one_or_none():
        raise HTTPException(status_code=409, detail="Tag already exists")
    tag = Tag(name=tag_in.name, slug=slug)
    db.add(tag)
    await db.flush()
    await db.refresh(tag)
    return tag
