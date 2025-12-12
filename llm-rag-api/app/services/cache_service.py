from app.db.redis import redis_client


async def get_cached_answer(key: str):
return await redis_client.get(key)


async def set_cached_answer(key: str, value: str, ttl: int = 3600):
await redis_client.setex(key, ttl, value)