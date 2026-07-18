from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from src.config import GROQ_API_KEY

REWRITE_PROMPT = """
You are an expert at converting natural language questions into
effective search queries for a resume database.

Rewrite the following question into a concise search query that will
retrieve the most relevant information from a resume.
Return ONLY the rewritten query, nothing else.

Original question: {question}

Rewritten query:
"""


def rewrite_query(question: str) -> str:
    llm = ChatGroq(api_key=GROQ_API_KEY, model="llama-3.1-8b-instant")
    prompt = ChatPromptTemplate.from_template(REWRITE_PROMPT)
    chain = prompt | llm
    result = chain.invoke({"question": question})
    return result.content.strip()