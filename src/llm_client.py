from langchain_groq import ChatGroq

from src.config import GROQ_API_KEY, GROQ_MODEL


def get_llm():

    if not GROQ_API_KEY:
        raise ValueError(
            "GROQ_API_KEY is missing. Add it to Hugging Face Secrets."
        )

    llm = ChatGroq(
        model=GROQ_MODEL,
        temperature=0,
        api_key=GROQ_API_KEY
    )

    return llm
