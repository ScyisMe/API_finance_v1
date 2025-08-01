from sqlalchemy.ext.asyncio import AsyncSession
from app.transactions.transactions_orm import Transaction
from app.models import db_helper
from typing import Annotated
from fastapi import Path, HTTPException, status, Depends
from app.transactions import crud

async def get_transaction_id( transaction_id: Annotated[int, Path()], session: AsyncSession = Depends(db_helper.session_dependency)) -> Transaction | None:
    transaction = await crud.get_transaction(session=session, transaction_id=transaction_id)
    if not transaction:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Transaction not found")
    return transaction