import redis
from .config import REDIS_HOST, REDIS_PORT, REDIS_DB, REDIS_PASSWORD, REDIS_TTL

redis_client = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    db=REDIS_DB,
    password=REDIS_PASSWORD,
    decode_responses=True,
    socket_timeout=5,
    retry_on_timeout=True
)

def get_from_cache(key: str):
    try:
        return redis_client.get(key)
    except redis.RedisError:
        return None

def set_to_cache(key: str, value: str, ttl: int = REDIS_TTL):
    try:
        redis_client.setex(key, ttl, value)
    except redis.RedisError:
        pass

def delete_from_cache(key: str):
    try:
        redis_client.delete(key)
    except redis.RedisError:
        pass

def clear_cache():
    try:
        redis_client.flushdb()
    except redis.RedisError:
        pass