import redis.asyncio as redis
from app.core.config import settings

class RedisManager:
    client: redis.Redis = None

redis_manager = RedisManager()

async def connect_to_redis():
    redis_manager.client = redis.from_url(settings.REDIS_URL, decode_responses=True)

async def close_redis_connection():
    if redis_manager.client:
        await redis_manager.client.close()

def get_redis():
    return redis_manager.client
