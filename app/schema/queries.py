import strawberry
from app.context import CustomContext
from app.schema.types import Book

@strawberry.type
class BookQuery:
    @strawberry.field
    async def get_all_books(self, info: strawberry.Info[CustomContext, None]) -> list[Book]:
        db_books = await info.context.book_service.fetch_library()
        return [Book.from_model(b) for b in db_books]

    @strawberry.field
    async def get_book_by_id(self, info: strawberry.Info[CustomContext, None], id: int) -> Book | None:
        b = await info.context.book_service.fetch_book(id)
        return Book.from_model(b) if b else None
