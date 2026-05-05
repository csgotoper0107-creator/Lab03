from pydantic import BaseModel, Field
from datetime import date
from typing import Optional

class MemberCreate(BaseModel):
    full_name: str = Field(..., min_length=3, max_length=100)
    phone: str = Field(..., min_length=10, max_length=20)
    subscription_type: str = Field(..., pattern="^(месяц|год|разово)$")
    start_date: date
    price: float = Field(..., gt=0)

class MemberUpdate(BaseModel):
    full_name: str
    phone: str
    subscription_type: str
    start_date: date
    price: float

class MemberPatch(BaseModel):
    full_name: Optional[str] = None
    phone: Optional[str] = None
    subscription_type: Optional[str] = None
    start_date: Optional[date] = None
    price: Optional[float] = None

class MemberRead(BaseModel):
    id: int
    full_name: str
    phone: str
    subscription_type: str
    start_date: date
    price: float