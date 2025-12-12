from fastapi import APIRouter
from pydantic import BaseModel
from app.services.vector_service import vector_search
from app.services.cache_service import get_cached_answer, set_cached_answer
from app.services.embedding_service import ask_llm_with_context


router = APIRouter()


class QuerySchema(BaseModel):
question: str


@router.post("/ask")
async def ask(q: QuerySchema):
question = q.question
# Check cache
cached = await get_cached_answer(question)
if cached:
return {"answer": cached, "cached": True}


# Vector search
docs = await vector_search(question, top_k=3)


# Call LLM with retrieved context
answer = await ask_llm_with_context(question, docs)


# Cache
await set_cached_answer(question, answer)


return {"answer": answer, "cached": False}