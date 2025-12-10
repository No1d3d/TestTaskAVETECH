from pydantic import BaseModel, Field
from datetime import datetime
from pydantic import ConfigDict

class Config:
    model_config = ConfigDict(from_attributes=True)

class PhoneAddressBase(BaseModel):
    phone: str = Field(..., min_length=10, max_length=20)
    address: str = Field(..., min_length=1, max_length=500)

class PhoneAddressCreate(PhoneAddressBase):
    pass

class PhoneAddressUpdate(BaseModel):
    address: str = Field(..., min_length=1, max_length=500)

class PhoneAddressResponse(PhoneAddressBase):
    created_at: datetime
    updated_at: datetime

