from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .database import get_db, init_db
from . import schemas, crud
from .redis_cache import get_from_cache
from .dependencies import get_redis
from .config import DATABASE_URL
from .retry import wait_for_db

app = FastAPI(
    title="Phone Address Service",
    description="Microservice for storing and managing phone-address pairs with Redis caching",
    version="1.0.0"
)

@app.on_event("startup")
def startup_event():
    if not wait_for_db(DATABASE_URL):
        raise RuntimeError("Could not connect to database after multiple retries")
    init_db()

@app.get(
    "/address/{phone}",
    response_model=schemas.PhoneAddressResponse,
    status_code=status.HTTP_200_OK
)
def get_address(phone: str, db: Session = Depends(get_db)):
    cached_address = get_from_cache(phone)
    if cached_address:
        db_phone_address = crud.get_phone_address(db, phone)
        if db_phone_address:
            return db_phone_address
    
    db_phone_address = crud.get_phone_address(db, phone=phone)
    if not db_phone_address:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Phone not found"
        )
    
    return db_phone_address

@app.post(
    "/address",
    response_model=schemas.PhoneAddressResponse,
    status_code=status.HTTP_201_CREATED
)
def create_address(
    phone_address: schemas.PhoneAddressCreate,
    db: Session = Depends(get_db)
):
    existing = crud.get_phone_address(db, phone=phone_address.phone)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Phone already exists"
        )
    
    return crud.create_phone_address(db=db, phone_address=phone_address)

@app.put(
    "/address/{phone}",
    response_model=schemas.PhoneAddressResponse
)
def update_address(
    phone: str,
    address_update: schemas.PhoneAddressUpdate,
    db: Session = Depends(get_db)
):
    db_phone_address = crud.update_phone_address(db, phone=phone, address_update=address_update)
    if not db_phone_address:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Phone not found"
        )
    return db_phone_address

@app.delete(
    "/address/{phone}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_address(phone: str, db: Session = Depends(get_db)):
    deleted = crud.delete_phone_address(db, phone=phone)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Phone not found"
        )

@app.get("/health")
def health_check(redis=Depends(get_redis)):
    try:
        redis.ping()
        redis_healthy = True
    except:
        redis_healthy = False
    
    return {
        "status": "healthy",
        "redis": "healthy" if redis_healthy else "unhealthy",
        "service": "phone-address-service"
    }

@app.get("/")
def root():
    return {
        "message": "Phone Address Service",
        "docs": "/docs",
        "redoc": "/redoc"
    }