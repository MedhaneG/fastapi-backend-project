"""Post repository."""
import re
from typing import Optional, List, Tuple
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.post import Post
from app.schemas.post import PostCreate, PostUpdate


class PostRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, post_id: int) -> Optional[Post]:
        result = await self.db.execute(select(Post).where(Post.id == post_id))
        return result.scalar_one_or_none()

    async def get_by_slug(self, slug: str) -> Optional[Post]:
        result = await self.db.execute(select(Post).where(Post.slug == slug))
        return result.scalar_one_or_none()

    async def list_posts(
        self, page: int = 1, per_page: int = 10, published_only: bool = True
    ) -> Tuple[List[Post], int]:
        query = select(Post)
        if published_only:
            query = query.where(Post.published == True)
        query = query.order_by(Post.created_at.desc())

        # Count
        count_q = select(func.count()).select_from(query.subquery())
        total = (await self.db.execute(count_q)).scalar() or 0

        # Paginate
        offset = (page - 1) * per_page
        query = query.offset(offset).limit(per_page)
        result = await self.db.execute(query)
        return list(result.scalars().all()), total

    async def create(self, post_in: PostCreate, author_id: int) -> Post:
        slug = self._slugify(post_in.title)
        post = Post(
            title=post_in.title,
            slug=slug,
            content=post_in.content,
            summary=post_in.summary,
            published=post_in.published,
            author_id=author_id,
        )
        self.db.add(post)
        await self.db.flush()
        await self.db.refresh(post)
        return post

    async def update(self, post: Post, post_in: PostUpdate) -> Post:
        update_data = post_in.model_dump(exclude_unset=True)
        if "title" in update_data:
            update_data["slug"] = self._slugify(update_data["title"])
        for field, value in update_data.items():
            setattr(post, field, value)
        await self.db.flush()
        await self.db.refresh(post)
        return post

    async def delete(self, post: Post) -> None:
        await self.db.delete(post)
        await self.db.flush()

    @staticmethod
    def _slugify(title: str) -> str:
        slug = title.lower().strip()
        slug = re.sub(r"[^\w\s-]", "", slug)
        slug = re.sub(r"[\s_]+", "-", slug)
        return slug[:300]
