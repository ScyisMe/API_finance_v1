from pydantic import BaseModel, Field, ConfigDict
from typing import ClassVar

class CategoryBase(BaseModel):
    name: str 
    description: str 

class CategoryCreate(CategoryBase):
    pass

class CategorySchema(CategoryBase):
    id: int
    model_config: ClassVar[ConfigDict] = ConfigDict(from_attributes=True)