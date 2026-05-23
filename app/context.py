from strawberry.fastapi import BaseContext
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import AsyncSessionLocal
from app.services import BookService

class CustomContext(BaseContext):
    def __init__(self, db: AsyncSession):
        super().__init__()
        self.db = db
        # SOLID (DIP): Inverting control by bootstrapping dependencies at request genesis
        self.book_service = BookService(db)

async def get_context() -> CustomContext:
    async with AsyncSessionLocal() as session:
        try:
            yield CustomContext(db=session)
        finally:
            await session.close()
