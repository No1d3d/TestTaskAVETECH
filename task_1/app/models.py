from sqlalchemy import Column, String, DateTime, func
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class PhoneAddress(Base):
    __tablename__ = "phone_addresses"

    phone = Column(String, primary_key=True, index=True)
    address = Column(String, nullable=False)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())