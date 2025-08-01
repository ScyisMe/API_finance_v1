from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.user import crud
from app.user.schema import UserCreate, UserUpdate, UserUpdatePartial, User
from app.models import db_helper
from .depandency import user_by_id
router = APIRouter(prefix="/users", tags=["User"])

@router.get("/", response_model=list[User])
async def get_user(session: AsyncSession = Depends(db_helper.session_dependency)):
    return await crud.get_user(session=session)

@router.post("/", response_model=User, status_code=status.HTTP_201_CREATED)
async def create_user(user: UserCreate,
                      session: AsyncSession = Depends(db_helper.session_dependency)):
    return await crud.create_user(session=session, user_in=user)

@router.get("/{user_id}/", response_model=User)
async def get_user_by_id(user: User = Depends(user_by_id)) -> User:
    return user

@router.put("/{user_id}/", response_model=User)
async def update_user(
    user_update: UserUpdate | UserUpdatePartial,
    user: User = Depends(user_by_id),
    session: AsyncSession = Depends(db_helper.session_dependency),
):
    return await crud.update_user(session=session, user=user, user_update=user_update, partial=False)

@router.patch("/{user_id}/", response_model=User)
async def update_user_partial(
    user_update: UserUpdate | UserUpdatePartial,
    user: User = Depends(user_by_id),
    session: AsyncSession = Depends(db_helper.session_dependency),
):
    return await crud.update_user(session=session, user=user, user_update=user_update, partial=True)

@router.delete("/{user_id}/", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
    user: User = Depends(user_by_id),
    session: AsyncSession = Depends(db_helper.session_dependency)
):
    await crud.delete_us(session=session, user=user)