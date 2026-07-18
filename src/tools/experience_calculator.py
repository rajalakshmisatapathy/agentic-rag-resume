from langchain_core.tools import tool
from src.embeddings.embedder import embed_query
from src.vectorstore.chroma_store import query_collection


@tool
def experience_calculator(technology: str) -> str:
    """
    Calculates years of experience for a given technology or domain.
    Input should be the technology or domain name.
    """
    query_vector = embed_query(f"{technology} work experience years")
    chunks = query_collection(query_vector, n_results=5, where={"section": "experience"})

    if not chunks:
        chunks = query_collection(query_vector, n_results=5)

    if not chunks:
        return f"No experience information found for {technology}."

    return "\n\n".join(c["text"] for c in chunks)