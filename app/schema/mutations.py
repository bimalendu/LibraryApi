import strawberry
from app.context import CustomContext
from app.schema.types import Book, BookInput

@strawberry.type
class BookMutation:
    @strawberry.mutation
    async def create_book(self, info: strawberry.Info[CustomContext, None], data: BookInput) -> Book:
        b = await info.context.book_service.add_new_book(title=data.title, author=data.author)
        return Book.from_model(b)

    @strawberry.mutation
    async def update_book(self, info: strawberry.Info[CustomContext, None], id: int, data: BookInput) -> Book | None:
        b = await info.context.book_service.modify_book(book_id=id, title=data.title, author=data.author)
        return Book.from_model(b) if b else None

    @strawberry.mutation
    async def delete_book(self, info: strawberry.Info[CustomContext, None], id: int) -> bool:
        return await info.context.book_service.remove_book(id)
