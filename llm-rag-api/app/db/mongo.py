import motor.motor_asyncio
import os


MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017')
DB_NAME = os.getenv('MONGO_DB', 'ai_rag_db')
client = None
db = None


async def init():
global client, db
client = motor.motor_asyncio.AsyncIOMotorClient(MONGO_URI)
db = client[DB_NAME]


async def close():
global client
if client:
client.close()


async def save_file_metadata(metadata: dict):
await db.files.insert_one(metadata)


async def get_file_metadata(file_id: str):
return await db.files.find_one({"_id": file_id})


# load file content (synchronous helper for simple worker usage)
def load_file_content(file_id: str) -> str:
# Simple implementation: metadata has filename path
import asyncio
loop = asyncio.get_event_loop()
meta = loop.run_until_complete(db.files.find_one({"_id": file_id}))
if not meta:
return ""
path = meta.get('filename')
try:
with open(path, 'r', encoding='utf-8') as f:
return f.read()
except Exception:
return ""