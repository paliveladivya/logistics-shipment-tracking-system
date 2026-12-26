from datetime import datetime
from pydantic import BaseModel, EmailStr, Field, ConfigDict


class CustomerCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    phone: str = Field(min_length=7, max_length=20)
    address: str = Field(min_length=5, max_length=500)


class CustomerUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    phone: str = Field(min_length=7, max_length=20)
    address: str = Field(min_length=5, max_length=500)


class CustomerResponse(BaseModel):
    id: int
    user_id: int
    full_name: str
    email: EmailStr
    phone: str
    address: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)