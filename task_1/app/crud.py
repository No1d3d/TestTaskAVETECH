from sqlalchemy.orm import Session
from . import models, schemas
from .redis_cache import set_to_cache, delete_from_cache

def get_phone_address(db: Session, phone: str):
    return db.query(models.PhoneAddress).filter(models.PhoneAddress.phone == phone).first()

def create_phone_address(db: Session, phone_address: schemas.PhoneAddressCreate):
    db_phone_address = models.PhoneAddress(**phone_address.model_dump())
    db.add(db_phone_address)
    db.commit()
    db.refresh(db_phone_address)
    set_to_cache(db_phone_address.phone, db_phone_address.address)
    return db_phone_address

def update_phone_address(db: Session, phone: str, address_update: schemas.PhoneAddressUpdate):
    db_phone_address = get_phone_address(db, phone)
    if db_phone_address:
        db_phone_address.address = address_update.address
        db.commit()
        db.refresh(db_phone_address)
        set_to_cache(db_phone_address.phone, db_phone_address.address)
    return db_phone_address

def delete_phone_address(db: Session, phone: str):
    db_phone_address = get_phone_address(db, phone)
    if db_phone_address:
        db.delete(db_phone_address)
        db.commit()
        delete_from_cache(phone)
        return True
    return False