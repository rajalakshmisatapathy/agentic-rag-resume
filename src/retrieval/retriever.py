from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from src.embeddings.embedder import embed_query
from src.vectorstore.chroma_store import query_collection
from src.agents.reflection import reflect_on_answer
from src.config import GROQ_API_KEY, LLM_MODEL
from src.retrieval.query_transformer import rewrite_query

import logging

logger = logging.getLogger(__name__)

PROMPT_TEMPLATE = """
You are an expert HR assistant analyzing a candidate's resume.
Answer the question based ONLY on the context provided below.
Ignore any gender pronouns in the question — treat them as references to the candidate.
If the answer is not in the context, say "I don't have enough information to answer this."
Do not make up information.

Context:
{context}

Question:
{question}

Answer:
"""


def retrieve_and_answer(question: str, n_results: int = 3, section_filter: str = None) -> dict:
    # Step 1: Rewrite query for better retrieval
    rewritten = rewrite_query(question)
    logger.info(f"Original : {question}")
    logger.info(f"Rewritten: {rewritten}")

    # Step 2: Embed the rewritten query
    query_vector = embed_query(rewritten)

    # Step 3: Retrieve top N chunks
    where = {"section": section_filter} if section_filter else None
    chunks = query_collection(query_vector, n_results=n_results, where=where)

    # Step 4: Build context
    context = "\n\n".join(
        f"[{c['metadata']['section'].upper()}]\n{c['text']}"
        for c in chunks
    )

    # Step 5: Generate answer
    prompt = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)
    llm = ChatGroq(api_key=GROQ_API_KEY, model=LLM_MODEL)
    chain = prompt | llm
    response = chain.invoke({"context": context, "question": question})
    answer = response.content

    # Step 6: Reflect on answer
    reflection = reflect_on_answer(question, context, answer)
    logger.info(f"Reflection: {reflection}")

    return {
        "question":   question,
        "rewritten":  rewritten,
        "answer":     answer,
        "chunks":     chunks,
        "reflection": reflection
    }