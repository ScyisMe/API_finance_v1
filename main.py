from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.models import Base, db_helper
from app.user.views import router as user_router
from app.transactions.views import router as transactions_router
from app.categories.views import router as categories_router
import uvicorn

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with db_helper.engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(lifespan=lifespan)
app.include_router(user_router)
app.include_router(transactions_router)
app.include_router(categories_router)


if __name__ == '__main__':
    uvicorn.run("main:app", reload=True)