import os
from pathlib import Path

from dotenv import load_dotenv

BACKEND_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BACKEND_DIR / ".env")

EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")
CHROMA_DIR = BACKEND_DIR / os.getenv("CHROMA_DIR", "chroma_db")
TOP_K = int(os.getenv("TOP_K", "3"))

CHUNK_SIZE = 800
CHUNK_OVERLAP = 100
SAMPLE_PDF_PATH = BACKEND_DIR / "data" / "sample_docs" / "sample_rag_knowledge.pdf"
