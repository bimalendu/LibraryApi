from contextlib import asynccontextmanager
import strawberry
from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter

from app.config import settings
from app.context import get_context
from app.database import engine, Base
from app.schema.queries import BookQuery
from app.schema.mutations import BookMutation

@strawberry.type
class Query(BookQuery):
    pass

@strawberry.type
class Mutation(BookMutation):
    pass

schema = strawberry.Schema(query=Query, mutation=Mutation)

graphql_app = GraphQLRouter(
    schema, 
    context_getter=get_context,
    graphql_ide="graphiql" if settings.DEBUG else None
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(debug=settings.DEBUG, title="Optimized GraphQL Production Engine", lifespan=lifespan)
app.include_router(graphql_app, prefix="/graphql")
