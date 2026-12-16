from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import chat, upload
from app.services import rag_pipeline, vector_store

app = FastAPI(title="vibe-naive")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload.router)
app.include_router(chat.router)


@app.get("/api/health")
def health():
    try:
        vector_store.count_chunks()
        chroma_status = "connected"
    except Exception:
        chroma_status = "error"
    ollama_status = "connected" if rag_pipeline.ollama_is_available() else "unavailable"
    return {"fastapi": "ok", "chromadb": chroma_status, "ollama": ollama_status}
