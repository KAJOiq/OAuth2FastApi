from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=4, max_length=128)
    email: Optional[EmailStr] = None

class UserOut(BaseModel):
    id: int
    username: str
    email: Optional[EmailStr] = None
    class Config:
        from_attributes = True
        orm_mode = True

class LoginIn(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access: str
    refresh: str

class TokenRefresh(BaseModel):
    refresh: str

class OAuth2Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
