import requests

from app.config import OLLAMA_BASE_URL, OLLAMA_MODEL, TOP_K
from app.services import embedding_service, vector_store

NOT_FOUND_MESSAGE = "The information is not available in the uploaded documents."

PROMPT_TEMPLATE = """You are a helpful assistant. Answer the question using ONLY the context below.
If the answer is not in the context, reply exactly: "{not_found}"
Do not use outside knowledge. Keep the answer simple and short.

Context:
{context}

Question: {question}

Answer:"""


def build_prompt(question, chunks):
    context = "\n\n".join(f"[{c['filename']}, page {c['page']}]\n{c['text']}" for c in chunks)
    return PROMPT_TEMPLATE.format(not_found=NOT_FOUND_MESSAGE, context=context, question=question)


def ask_ollama(prompt):
    response = requests.post(
        f"{OLLAMA_BASE_URL}/api/generate",
        json={"model": OLLAMA_MODEL, "prompt": prompt, "stream": False, "options": {"temperature": 0}},
        timeout=300,
    )
    response.raise_for_status()
    return response.json()["response"].strip()


def answer_question(question):
    """Naive RAG: embed question -> top-k search -> prompt -> LLM."""
    chunks = vector_store.search(embedding_service.embed_question(question), TOP_K)
    if not chunks:
        return {"answer": NOT_FOUND_MESSAGE, "sources": []}
    return {"answer": ask_ollama(build_prompt(question, chunks)), "sources": chunks}


def ollama_is_available():
    try:
        return requests.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=2).ok
    except requests.RequestException:
        return False
