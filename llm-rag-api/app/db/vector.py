# Minimal in-memory vector store. Replace with Chroma/FAISS client.
import math
from typing import List


_STORE = {}


async def add_vector(id: str, vector: List[float], metadata: dict = None):
_STORE[id] = {"vector": vector, "meta": metadata or {}}


async def embed_text(text: str):
# same simple embedding as embedding_service
return [float(ord(c) % 97) / 97.0 for c in text[:512]]


async def search(query_vec: List[float], top_k: int = 3):
# cosine similarity
def cosine(a, b):
dot = sum(x * y for x, y in zip(a, b))
norm_a = math.sqrt(sum(x * x for x in a))
norm_b = math.sqrt(sum(y * y for y in b))
if norm_a == 0 or norm_b == 0:
return 0
return dot / (norm_a * norm_b)


scores = []
for _id, entry in _STORE.items():
v = entry['vector']
# pad shorter vectors
ln = min(len(v), len(query_vec))
score = cosine(v[:ln], query_vec[:ln])
scores.append((_id, score, entry['meta']))


scores.sort(key=lambda x: x[1], reverse=True)
results = []
for _id, score, meta in scores[:top_k]:
results.append({"id": _id, "score": score, "meta": meta, "text": meta.get('text', '')})
return results