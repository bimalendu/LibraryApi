from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import BookModel

class BookRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all(self) -> list[BookModel]:
        result = await self.db.execute(select(BookModel))
        return list(result.scalars().all())

    async def get_by_id(self, book_id: int) -> BookModel | None:
        return await self.db.get(BookModel, book_id)

    async def create(self, title: str, author: str) -> BookModel:
        book = BookModel(title=title, author=author)
        self.db.add(book)
        await self.db.flush()
        return book

    async def delete(self, book: BookModel) -> None:
        await self.db.delete(book)
