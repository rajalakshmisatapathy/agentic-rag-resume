from langchain_core.tools import tool
from src.embeddings.embedder import embed_query
from src.vectorstore.chroma_store import query_collection


@tool
def resume_retriever(question: str) -> str:
    """
    Retrieves relevant chunks from the resume based on the question.
    Use this tool for any question about the candidate's background.
    """
    query_vector = embed_query(question)
    chunks = query_collection(query_vector, n_results=3)

    if not chunks:
        return "No relevant information found in the resume."

    result = ""
    for chunk in chunks:
        result += f"[{chunk['metadata']['section'].upper()}]\n{chunk['text']}\n\n"

    return result.strip()