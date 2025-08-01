from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Path, Depends, HTTPException, status

from app.categories import crud
from app.models import db_helper

async def category_by_id(category_id: Annotated[int, Path()], session: AsyncSession = Depends(db_helper.session_dependency)):
    category = await crud.get_category(session=session, category_id=category_id)
    if not category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")
    return category