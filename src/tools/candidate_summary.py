from langchain_core.tools import tool
from src.embeddings.embedder import embed_query
from src.vectorstore.chroma_store import query_collection


@tool
def candidate_summary(query: str = "candidate profile summary overview") -> str:
    """
    Returns a high level summary of the candidate's profile.
    Use this when asked for an overview or introduction of the candidate.
    """
    query_vector = embed_query(query)
    chunks = query_collection(query_vector, n_results=2, where={"section": "summary"})

    if not chunks:
        chunks = query_collection(query_vector, n_results=2)

    if not chunks:
        return "No summary found in the resume."

    return "\n\n".join(c["text"] for c in chunks)