import requests
from fastapi import APIRouter, HTTPException

from app.schemas.chat import ChatRequest
from app.services import rag_pipeline

router = APIRouter(prefix="/api", tags=["chat"])


@router.post("/chat")
def chat(request: ChatRequest):
    try:
        return rag_pipeline.answer_question(request.question.strip())
    except requests.ConnectionError:
        raise HTTPException(
            status_code=503,
            detail="Cannot reach Ollama. Start it with 'ollama serve' and pull the model with 'ollama pull llama3.2'.",
        )
    except requests.RequestException as error:
        raise HTTPException(status_code=502, detail=f"Ollama error: {error}")
