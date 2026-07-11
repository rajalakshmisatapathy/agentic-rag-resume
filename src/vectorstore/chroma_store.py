import chromadb
from chromadb.config import Settings
from src.config import CHROMA_DIR, CHROMA_COLLECTION
import logging

logger = logging.getLogger(__name__)


def get_chroma_client():
    return chromadb.PersistentClient(
        path=str(CHROMA_DIR),
        settings=Settings(anonymized_telemetry=False)
    )


def get_or_create_collection(client):
    return client.get_or_create_collection(
        name=CHROMA_COLLECTION,
        metadata={"hnsw:space": "cosine"}
    )


def store_chunks(chunks: list[dict]):
    client = get_chroma_client()
    collection = get_or_create_collection(client)

    ids        = [chunk["chunk_id"] for chunk in chunks]
    embeddings = [chunk["embedding"] for chunk in chunks]
    documents  = [chunk["text"] for chunk in chunks]
    metadatas  = [
        {
            "section":  chunk["section"],
            "filename": chunk["filename"],
        }
        for chunk in chunks
    ]

    collection.upsert(
        ids=ids,
        embeddings=embeddings,
        documents=documents,
        metadatas=metadatas
    )

    logger.info(f"Stored {len(chunks)} chunks in ChromaDB collection '{CHROMA_COLLECTION}'")


def query_collection(query_embedding: list[float], n_results: int = 3, where: dict = None):
    client = get_chroma_client()
    collection = get_or_create_collection(client)

    kwargs = {
        "query_embeddings": [query_embedding],
        "n_results": n_results,
        "include": ["documents", "metadatas", "distances"]
    }

    if where:
        kwargs["where"] = where

    results = collection.query(**kwargs)

    chunks = []
    for i in range(len(results["ids"][0])):
        chunks.append({
            "chunk_id": results["ids"][0][i],
            "text":     results["documents"][0][i],
            "metadata": results["metadatas"][0][i],
            "score":    1 - results["distances"][0][i]
        })

    return chunks