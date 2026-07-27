from src.config import LLM_PROVIDER, LLM_MODEL, GROQ_API_KEY, GOOGLE_API_KEY
import logging

logger = logging.getLogger(__name__)


def get_llm():
    logger.info(f"Loading LLM: provider={LLM_PROVIDER}, model={LLM_MODEL}")

    if LLM_PROVIDER == "groq":
        from langchain_groq import ChatGroq
        return ChatGroq(api_key=GROQ_API_KEY, model=LLM_MODEL)

    elif LLM_PROVIDER == "google":
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(model=LLM_MODEL, google_api_key=GOOGLE_API_KEY)

    elif LLM_PROVIDER == "ollama":
        from langchain_ollama import ChatOllama
        return ChatOllama(model=LLM_MODEL)

    else:
        raise ValueError(f"Unsupported LLM provider: {LLM_PROVIDER}")