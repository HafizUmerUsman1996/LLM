# Minimal embedding + LLM adapter. Replace with your provider's SDK (OpenAI, Cohere, etc.)
import asyncio


async def create_embeddings(text: str):
# Placeholder embedding: split-by-chars -> numeric vector
# Replace this with real embedding call
vec = [float(ord(c) % 97) / 97.0 for c in text[:512]]
return vec


async def ask_llm_with_context(question: str, docs: list):
# Simple placeholder LLM: concatenate doc snippets
context = "\n\n".join([d.get('text', '') for d in docs])
# A pretend 'LLM' response
await asyncio.sleep(0.1)
return f"Answer (simulated) to: {question}\nUsing context:\n{context[:500]}"