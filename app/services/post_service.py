"""Post business logic."""
from typing import Optional, Tuple, List

from app.models.post import Post
from app.repositories.post import PostRepository
from app.schemas.post import PostCreate, PostUpdate


class PostService:
    def __init__(self, post_repo: PostRepository):
        self.post_repo = post_repo

    async def create_post(self, post_in: PostCreate, author_id: int) -> Post:
        """Create post with slug generation."""
        return await self.post_repo.create(post_in, author_id)

    async def get_post(self, post_id: int) -> Optional[Post]:
        return await self.post_repo.get_by_id(post_id)

    async def list_published(self, page: int, per_page: int) -> Tuple[List[Post], int]:
        return await self.post_repo.list_posts(page=page, per_page=per_page)

    async def update_post(self, post_id: int, post_in: PostUpdate, user_id: int) -> Post:
        post = await self.post_repo.get_by_id(post_id)
        if not post:
            raise ValueError("Post not found")
        if post.author_id != user_id:
            raise PermissionError("Not authorized to edit this post")
        return await self.post_repo.update(post, post_in)

    async def delete_post(self, post_id: int, user_id: int) -> None:
        post = await self.post_repo.get_by_id(post_id)
        if not post:
            raise ValueError("Post not found")
        if post.author_id != user_id:
            raise PermissionError("Not authorized to delete this post")
        await self.post_repo.delete(post)
