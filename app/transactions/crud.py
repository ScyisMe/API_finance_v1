from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.transactions.schema import TransactionCreate, TransactionUpdate, TransactionUpdatePartial
from app.transactions.transactions_orm import Transaction

async def get_all_transactions(session: AsyncSession) -> list[Transaction]:
    stmt = select(Transaction).order_by(Transaction.id)
    result = await session.execute(stmt)
    transactions = result.scalars().all()
    return transactions

async def create_transaction(session: AsyncSession, transaction_in: TransactionCreate) -> Transaction:
    transaction = Transaction(**transaction_in.model_dump())
    session.add(transaction)
    await session.commit()
    await session.refresh(transaction)
    return transaction

async def get_transaction(session: AsyncSession, transaction_id: int) -> Transaction | None:
    return await session.get(Transaction, transaction_id)

async def update_transaction(session: AsyncSession, transaction: Transaction,
                            transaction_update: TransactionUpdate | TransactionUpdatePartial,
                            partial: bool = True,
                            ) -> Transaction:
    for name, value in transaction_update.model_dump(exclude_unset=partial).items():
        setattr(transaction, name, value)
    await session.commit()
    return transaction

async def delete_transactions(session: AsyncSession, transaction: Transaction) -> None:
    await session.delete(transaction)
    await session.commit()