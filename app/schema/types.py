
import strawberry
from typing import Self
from app.database import BookModel

@strawberry.type
class Book:
    id: int
    title: str
    author: str

    @classmethod
    def from_model(cls, model: BookModel) -> Self:
        """DRY: Abstract database parsing logic out of endpoints."""
        return cls(id=model.id, title=model.title, author=model.author)

@strawberry.input
class BookInput:
    """YAGNI: Kept input signatures dead simple."""
    title: str
    author: str