from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.transactions.schema import TransactionCreate, TransactionUpdate, Transaction, TransactionUpdatePartial
from app.models import db_helper
from app.transactions import crud
from .dependency import get_transaction_id

router = APIRouter(prefix="/transactions", tags=["Transaction"])

@router.get("/", response_model=list[Transaction])
async def get_all_transactions(session: AsyncSession = Depends(db_helper.session_dependency)) -> list[Transaction]:
    return await crud.get_all_transactions(session=session)
    
    
@router.post("/", response_model=Transaction, status_code=status.HTTP_201_CREATED)
async def create_transaction(
    transaction: TransactionCreate,
    session: AsyncSession = Depends(db_helper.session_dependency)
) -> Transaction:
    return await crud.create_transaction(session=session, transaction_in=transaction)

@router.get("/{transaction_id}/", response_model=Transaction)
async def get_transaction_by_id(
    transaction: Transaction = Depends(get_transaction_id)
) -> Transaction:
    return transaction

@router.put("/{transaction_id}/", response_model=Transaction)
async def update_transaction(
    transaction_update: TransactionUpdate | TransactionUpdatePartial,
    transaction: Transaction = Depends(get_transaction_id),
    session: AsyncSession = Depends(db_helper.session_dependency),
) -> Transaction:
    return await crud.update_transaction(session=session, transaction=transaction, transaction_update=transaction_update, partial=False)

@router.patch("/{transaction_id}/", response_model=Transaction)
async def update_transaction(
    transaction_update: TransactionUpdate | TransactionUpdatePartial,
    transaction: Transaction = Depends(get_transaction_id),
    session: AsyncSession = Depends(db_helper.session_dependency),
) -> Transaction:
    return await crud.update_transaction(session=session, transaction=transaction, transaction_update=transaction_update, partial=True)

@router.delete("/{transaction_id}/", status_code=status.HTTP_204_NO_CONTENT)
async def delete_transaction(
    transaction: Transaction = Depends(get_transaction_id),
    session: AsyncSession = Depends(db_helper.session_dependency)
) -> None:
    await crud.delete_transactions(session=session, transaction=transaction)