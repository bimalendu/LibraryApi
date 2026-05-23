from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories import BookRepository
from app.database import BookModel

class BookService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = BookRepository(db)

    def _format_title(self, title: str) -> str:
        """DRY: Single responsibility internal rule for formatting."""
        return title.strip().title()

    async def fetch_library(self) -> list[BookModel]:
        return await self.repo.get_all()

    async def fetch_book(self, book_id: int) -> BookModel | None:
        return await self.repo.get_by_id(book_id)

    async def add_new_book(self, title: str, author: str) -> BookModel:
        book = await self.repo.create(title=self._format_title(title), author=author)
        await self.db.commit()
        return book

    async def modify_book(self, book_id: int, title: str, author: str) -> BookModel | None:
        book = await self.repo.get_by_id(book_id)
        if not book:
            return None
            
        book.title = self._format_title(title)
        book.author = author
            
        await self.db.commit()
        return book

    async def remove_book(self, book_id: int) -> bool:
        book = await self.repo.get_by_id(book_id)
        if not book:
            return False
            
        await self.repo.delete(book)
        await self.db.commit()
        return True
