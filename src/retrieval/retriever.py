from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from src.embeddings.embedder import embed_query
from src.vectorstore.chroma_store import query_collection
from src.config import GROQ_API_KEY, LLM_MODEL
import logging

logger = logging.getLogger(__name__)

PROMPT_TEMPLATE = """
You are an expert HR assistant analyzing a candidate's resume.
Answer the question based ONLY on the context provided below.
If the answer is not in the context, say "I don't have enough information to answer this."
Do not make up information.

Context:
{context}

Question:
{question}

Answer:
"""


def retrieve_and_answer(question: str, n_results: int = 3, section_filter: str = None) -> dict:
    # Step 1: Embed the question
    logger.info(f"Question: {question}")
    query_vector = embed_query(question)

    # Step 2: Retrieve top N chunks from ChromaDB
    where = {"section": section_filter} if section_filter else None
    chunks = query_collection(query_vector, n_results=n_results, where=where)

    logger.info(f"Retrieved {len(chunks)} chunks")

    # Step 3: Build context from retrieved chunks
    context = "\n\n".join(
        f"[{c['metadata']['section'].upper()}]\n{c['text']}"
        for c in chunks
    )

    # Step 4: Build prompt and call LLM
    prompt = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)
    llm    = ChatGroq(api_key=GROQ_API_KEY, model=LLM_MODEL)
    chain  = prompt | llm

    response = chain.invoke({
        "context":  context,
        "question": question
    })

    return {
        "question": question,
        "answer":   response.content,
        "chunks":   chunks
    }