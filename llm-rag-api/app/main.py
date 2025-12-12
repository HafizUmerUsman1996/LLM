from fastapi import FastAPI
from app.routers import auth, document, query
from app.db import mongo, redis as redis_db
from fastapi.middleware.cors import CORSMiddleware
import os


app = FastAPI(title="AI RAG Project")


# CORS
app.add_middleware(
CORSMiddleware,
allow_origins=["*"],
allow_credentials=True,
allow_methods=["*"],
allow_headers=["*"],
)


# Include routers
app.include_router(auth.router, prefix="/auth")
app.include_router(document.router, prefix="/documents")
app.include_router(query.router, prefix="/query")


@app.on_event("startup")
async def startup_event():
await mongo.init()
await redis_db.init()


@app.on_event("shutdown")
async def shutdown_event():
await mongo.close()
await redis_db.close()


@app.get("/")
async def root():
return {"status": "ok"}