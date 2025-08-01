from app.models.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime, timezone
from typing import Optional
from sqlalchemy import Integer, ForeignKey

class Transaction(Base):
    __tablename__ = "transactions"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    amount: Mapped[float] = mapped_column(nullable=False)
    type: Mapped[str] = mapped_column(nullable=False)
    category_id: Mapped[int] = mapped_column(Integer, ForeignKey("categories.id"))
    description: Mapped[Optional[str]] = mapped_column(nullable=True)
    date: Mapped[datetime] = mapped_column(default=datetime.now(timezone.utc))
    
    category: Mapped["CategoryModel"] = relationship("CategoryModel", back_populates="transactions")