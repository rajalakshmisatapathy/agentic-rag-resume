from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from src.config import GROQ_API_KEY

REFLECTION_PROMPT = """
You are a quality checker for an HR assistant.
Given a question, retrieved context, and a generated answer,
evaluate if the answer is grounded in the context.

Question: {question}
Context: {context}
Answer: {answer}

Respond with JSON only in this format:
{{
    "is_grounded": true or false,
    "confidence": a number between 0.0 and 1.0,
    "reason": "brief reason"
}}
"""


def reflect_on_answer(question: str, context: str, answer: str) -> dict:
    llm = ChatGroq(api_key=GROQ_API_KEY, model="llama-3.1-8b-instant")
    prompt = ChatPromptTemplate.from_template(REFLECTION_PROMPT)
    chain = prompt | llm
    result = chain.invoke({
        "question": question,
        "context": context,
        "answer": answer
    })

    import json
    try:
        text = result.content.strip()
        text = text.replace("```json", "").replace("```", "").strip()
        return json.loads(text)
    except Exception:
        return {"is_grounded": True, "confidence": 0.5, "reason": "Could not parse reflection"}