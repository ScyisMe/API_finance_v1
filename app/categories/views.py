from fastapi import APIRouter, Depends,status
from .schema import CategorySchema, CategoryCreate
from .categories import CategoryModel
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import db_helper
from . import crud
from .dependancy import category_by_id


router = APIRouter(prefix="/categories", tags=["Categories"])

@router.get("/", response_model=list[CategorySchema])
async def get_categories(session: AsyncSession = Depends(db_helper.session_dependency)):
    return await crud.get_all_categories(session=session)

@router.post("/", response_model=CategorySchema, status_code=status.HTTP_201_CREATED)
async def create_categories(categories: CategoryCreate,
                            session: AsyncSession = Depends(db_helper.session_dependency)):
    return await crud.create_categories(session=session, categories_in=categories)


@router.delete("/{category_id}/", status_code=status.HTTP_204_NO_CONTENT)
async def delete(
    category: CategoryModel = Depends(category_by_id),
    session: AsyncSession = Depends(db_helper.session_dependency)
):
    await crud.delete_category(session=session, category=category)