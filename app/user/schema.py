from pydantic import BaseModel, ConfigDict, EmailStr

class UserBase(BaseModel):
    username: str
    email: EmailStr
    hashed_password: str
    is_active: bool = True
    
class UserCreate(UserBase):
    pass 

class UserUpdate(UserBase):
    pass

class UserUpdatePartial(BaseModel):
    username: str 
    email: EmailStr | None = None
    hashed_password: str 
    is_active: bool | None = None

class User(UserBase):
    model_config = ConfigDict(from_attributes=True)
    id: int