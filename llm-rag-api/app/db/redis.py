import aioredis
import os


REDIS_URL = os.getenv('REDIS_URL', 'redis://localhost:6379')
redis = None


class RedisClient:
def __init__(self):
self._client = None


async def init(self):
self._client = aioredis.from_url(REDIS_URL, decode_responses=True)


async def close(self):
if self._client:
await self._client.close()


async def get(self, key: str):
return await self._client.get(key)


async def setex(self, key: str, ttl: int, value: str):
return await self._client.setex(key, ttl, value)


redis_client = RedisClient()


# convenience wrappers used by services
async def init():
await redis_client.init()


async def close():
await redis_client.close()