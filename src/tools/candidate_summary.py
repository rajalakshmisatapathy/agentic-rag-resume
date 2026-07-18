from langchain_core.tools import tool
from src.embeddings.embedder import embed_query
from src.vectorstore.chroma_store import query_collection


@tool
def candidate_summary(dummy: str = "") -> str:
    """
    Returns a high level summary of the candidate's profile.
    Use this when asked for an overview of the candidate.
    """
    query_vector = embed_query("candidate summary profile overview")
    chunks = query_collection(query_vector, n_results=2, where={"section": "summary"})

    if not chunks:
        return "No summary found in the resume."

    return "\n\n".join(c["text"] for c in chunks)