from .redis_cache import redis_client
from .database import get_db

def get_redis():
    return redis_client