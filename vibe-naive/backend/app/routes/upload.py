import uuid
from datetime import datetime, timezone

from fastapi import APIRouter, File, HTTPException, UploadFile

from app.config import SAMPLE_PDF_PATH
from app.services import embedding_service, pdf_processor, text_splitter, vector_store

router = APIRouter(prefix="/api/documents", tags=["documents"])


def ingest_pdf(filename, pdf_bytes):
    """Shared ingestion pipeline: extract -> chunk -> embed -> store."""
    try:
        pages = pdf_processor.extract_pages(pdf_bytes)
    except Exception:
        raise HTTPException(status_code=400, detail="Could not read this PDF file.")
    chunks = text_splitter.split_pages(pages)
    if not chunks:
        raise HTTPException(status_code=422, detail="No extractable text found in this PDF.")

    embeddings = embedding_service.embed_texts([chunk["text"] for chunk in chunks])
    document = {
        "id": uuid.uuid4().hex,
        "filename": filename,
        "size": len(pdf_bytes),
        "uploaded_at": datetime.now(timezone.utc).isoformat(),
    }
    vector_store.add_chunks(document, chunks, embeddings)
    return {**document, "chunks": len(chunks), "status": "indexed"}


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    if not (file.filename or "").lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed.")
    return ingest_pdf(file.filename, await file.read())


@router.post("/sample")
def upload_sample_document():
    if not SAMPLE_PDF_PATH.exists():
        raise HTTPException(status_code=404, detail="Sample PDF not found on the server.")
    return ingest_pdf(SAMPLE_PDF_PATH.name, SAMPLE_PDF_PATH.read_bytes())


@router.get("")
def list_documents():
    return {"documents": vector_store.list_documents(), "total_chunks": vector_store.count_chunks()}


@router.delete("/{document_id}")
def delete_document(document_id: str):
    removed = vector_store.delete_document(document_id)
    if removed == 0:
        raise HTTPException(status_code=404, detail="Document not found.")
    return {"deleted": document_id, "chunks_removed": removed}
