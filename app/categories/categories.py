from sqlalchemy import  Integer, String
from app.models.base import Base  
from sqlalchemy.orm import relationship, Mapped, mapped_column
from typing import List

class CategoryModel(Base):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    description: Mapped[str] = mapped_column(String(255), nullable=True)
    
    transactions: Mapped[List["Transaction"]] = relationship("Transaction", back_populates="category")