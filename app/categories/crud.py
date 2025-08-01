from sqlalchemy.ext.asyncio import AsyncSession
from .categories import CategoryModel
from .schema import CategoryCreate
from sqlalchemy import select

async def get_all_categories(session: AsyncSession) -> list[CategoryModel]:
    stmt = select(CategoryModel).group_by(CategoryModel.id)
    result = await session.execute(stmt)
    categories = result.scalars().all()
    return categories

async def create_categories(session: AsyncSession, categories_in: CategoryCreate) -> CategoryModel:
    categories = CategoryModel(**categories_in.model_dump())
    session.add(categories)
    await session.commit()
    await session.refresh(categories)
    return categories

async def get_category(session: AsyncSession, category_id: int) -> CategoryModel | None:
    return await session.get(CategoryModel, category_id)


async def delete_category(session: AsyncSession, category: CategoryModel):
    await session.delete(category)
    await session.commit()
    