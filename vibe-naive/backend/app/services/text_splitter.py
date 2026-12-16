from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.config import CHUNK_OVERLAP, CHUNK_SIZE

splitter = RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP)


def split_pages(pages):
    """Turn (page_number, text) pairs into a list of {text, page} chunks."""
    chunks = []
    for page_number, text in pages:
        for piece in splitter.split_text(text):
            chunks.append({"text": piece, "page": page_number})
    return chunks
