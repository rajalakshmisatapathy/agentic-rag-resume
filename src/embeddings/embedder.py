from langchain_ollama import OllamaEmbeddings
from src.config import EMBEDDING_MODEL, OLLAMA_HOST
import logging

logger = logging.getLogger(__name__)


def get_embedder():
    return OllamaEmbeddings(
        model=EMBEDDING_MODEL,
        base_url=OLLAMA_HOST
    )


def embed_chunks(chunks: list[dict]) -> list[dict]:
    embedder = get_embedder()
    texts = [chunk["text"] for chunk in chunks]

    logger.info(f"Embedding {len(texts)} chunks...")
    vectors = embedder.embed_documents(texts)

    for chunk, vector in zip(chunks, vectors):
        chunk["embedding"] = vector

    logger.info(f"Done. Each vector has {len(vectors[0])} dimensions.")
    return chunks


def embed_query(query: str) -> list[float]:
    embedder = get_embedder()
    return embedder.embed_query(query)