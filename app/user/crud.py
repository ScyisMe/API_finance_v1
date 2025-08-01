from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession


from .schema import UserCreate, UserUpdate, UserUpdatePartial
from .user_models import User

async def get_users(session: AsyncSession) -> list[User]:
    stmt = select(User).order_by(User.id)
    result = await session.execute(stmt)
    users = result.scalars().all()
    return users

async def create_user(session: AsyncSession, user_in: UserCreate) -> User:
    user = User(**user_in.model_dump())
    session.add(user)
    await session.commit()
    await session.refresh(user)
    return user

async def get_user(session: AsyncSession, user_id: int) -> User | None:
    return await session.get(User, user_id)

async def update_user(session: AsyncSession, user: User, 
                      user_update: UserUpdate | UserUpdatePartial, partical = True,
                      ) -> User:
    for name, value in user_update.model_dump(exclude_unset=partical).items():
        setattr(user, name, value)
        await session.commit()
    return user

async def delete_us(session: AsyncSession, user: User) -> None:
    await session.delete(user)
    await session.commit()