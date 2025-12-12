# AI RAG Project (Scaffold)


This repo contains a mid-level RAG architecture scaffold using FastAPI, Kafka, RabbitMQ, MongoDB, Redis and a vector DB (Chroma). It's minimal and meant to be extended.

User → FastAPI (JWT)
 → Upload File
 → MongoDB saves file
 → Kafka gets "file uploaded"
 → Kafka Consumer → RabbitMQ job
 → Rabbit Worker → LLM Embeddings
 → Vector DB stores embeddings
User → Ask Query
 → FastAPI search vector DB
 → Redis cache
 → Retrieve context
 → LLM final answer
 → Return to User


## Quickstart (local dev)


1. Create a virtualenv and install deps:


```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt# AI RAG Project (Scaffold)


This repo contains a mid-level RAG architecture scaffold using FastAPI, Kafka, RabbitMQ, MongoDB, Redis and a vector DB (Chroma). It's minimal and meant to be extended.


## Quickstart (local dev)


1. Create a virtualenv and install deps:


```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt