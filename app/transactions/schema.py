from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, ClassVar
from datetime import datetime, timezone
from enum import Enum   

class TransactionType(str, Enum):
    income = "income"
    expense = "expense"

class TransactionBase(BaseModel):
    amount: float = Field(..., gt=0, description="Amount of the transaction")
    type: TransactionType = Field(..., description="Type of transaction, either 'income' or 'expense'")
    category_id: int = Field(..., description="ID of the category associated with the transaction")
    description: Optional[str] = Field(None, description="Description of the transaction")
    date: datetime = Field(default_factory=datetime.now, description="Date and time of the transaction")
        
class TransactionCreate(TransactionBase):
    pass

class TransactionUpdate(TransactionBase):
    pass

class TransactionUpdatePartial(BaseModel):
    amount: Optional[float] = Field(None, gt=0, description="Amount of the transaction")
    type: Optional[TransactionType] = Field(None, description="Type of transaction, either 'income' or 'expense'")
    category_id: Optional[int] = Field(None, description="ID of the category associated with the transaction")
    description: Optional[str] = Field(None, description="Description of the transaction")
    date: Optional[datetime] = Field(None, description="Date and time of the transaction")

class Transaction(TransactionBase):
    id: int
    model_config: ClassVar[ConfigDict] = ConfigDict(from_attributes=True)

