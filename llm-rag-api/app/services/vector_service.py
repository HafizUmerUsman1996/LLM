# Very simple in-memory vector store facade for development.
# Replace with Chroma/FAISS client implementation in production.
from typing import List
from app.db import vector as vector_db


async def store_vector(doc_id: str, embedding: List[float], metadata: dict = None):
await vector_db.add_vector(doc_id, embedding, metadata or {})


async def vector_search(query: str, top_k: int = 3):
# Convert query into embedding (placeholder)
emb = await vector_db.embed_text(query)
results = await vector_db.search(emb, top_k=top_k)
return results