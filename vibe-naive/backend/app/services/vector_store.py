import chromadb

from app.config import CHROMA_DIR

client = chromadb.PersistentClient(path=str(CHROMA_DIR))
collection = client.get_or_create_collection("documents", metadata={"hnsw:space": "cosine"})


def add_chunks(document, chunks, embeddings):
    collection.add(
        ids=[f"{document['id']}-{i}" for i in range(len(chunks))],
        documents=[chunk["text"] for chunk in chunks],
        embeddings=embeddings,
        metadatas=[
            {
                "document_id": document["id"],
                "filename": document["filename"],
                "size": document["size"],
                "uploaded_at": document["uploaded_at"],
                "page": chunk["page"],
            }
            for chunk in chunks
        ],
    )


def search(question_embedding, top_k):
    result = collection.query(query_embeddings=[question_embedding], n_results=top_k)
    return [
        {"text": text, "filename": meta["filename"], "page": meta["page"], "distance": distance}
        for text, meta, distance in zip(
            result["documents"][0], result["metadatas"][0], result["distances"][0]
        )
    ]


def list_documents():
    metadatas = collection.get(include=["metadatas"])["metadatas"]
    documents = {}
    for meta in metadatas:
        doc = documents.setdefault(
            meta["document_id"],
            {
                "id": meta["document_id"],
                "filename": meta["filename"],
                "size": meta["size"],
                "uploaded_at": meta["uploaded_at"],
                "chunks": 0,
                "status": "indexed",
            },
        )
        doc["chunks"] += 1
    return sorted(documents.values(), key=lambda d: d["uploaded_at"], reverse=True)


def delete_document(document_id):
    found = collection.get(where={"document_id": document_id})["ids"]
    if found:
        collection.delete(ids=found)
    return len(found)


def count_chunks():
    return collection.count()
