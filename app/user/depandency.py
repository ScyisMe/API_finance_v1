from typing import Annotated
from fastapi import Path, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import db_helper
from app.user import crud
from app.user.schema import User

async def user_by_id(user_id: Annotated[int, Path()], session: AsyncSession = Depends(db_helper.session_dependency)) -> User:
    user = await crud.get_user(session=session, user_id=user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user