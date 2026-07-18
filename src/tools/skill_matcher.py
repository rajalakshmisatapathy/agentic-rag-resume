from langchain_core.tools import tool
from src.embeddings.embedder import embed_query
from src.vectorstore.chroma_store import query_collection


@tool
def skill_matcher(skill: str) -> str:
    """
    Checks if the candidate has a specific skill.
    Input should be the skill name to check.
    """
    query_vector = embed_query(f"{skill} experience knowledge")
    chunks = query_collection(query_vector, n_results=3, where={"section": "skills"})

    if not chunks:
        chunks = query_collection(query_vector, n_results=3)

    if not chunks:
        return f"No information found about {skill}."

    return "\n\n".join(c["text"] for c in chunks)