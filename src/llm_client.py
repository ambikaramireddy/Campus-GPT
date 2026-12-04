"""Groq chat model through LangChain."""
from langchain_groq import ChatGroq
from src.config import GROQ_API_KEY, GROQ_MODEL


def get_llm() -> ChatGroq:
    if not GROQ_API_KEY:
        raise RuntimeError(
            "GROQ_API_KEY is not set. Add it to .env locally, or to Secrets on Hugging Face Spaces."
        )
    return ChatGroq(model=GROQ_MODEL, temperature=0, api_key=GROQ_API_KEY)
