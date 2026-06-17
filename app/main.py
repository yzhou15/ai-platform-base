from fastapi import FastAPI
from app.api.v1 import health, rag

app = FastAPI(title="AI Platform Base", version="1.0.0")
app.include_router(health.router, prefix="/api/v1", tags=["Health"])
app.include_router(rag.router, prefix="/api/v1", tags=["RAG"])