"""Retrieve chunks from Chroma and ask Groq to answer from them."""
from src.config import TOP_K
from src.prompts import PROMPT


def format_context(docs) -> str:
    parts = []
    for d in docs:
        label = f"[{d.metadata.get('source', '?')} p.{d.metadata.get('page', '?')}]"
        parts.append(f"{label} {d.page_content}")
    return "\n\n".join(parts)


def answer_question(question: str, store, llm, k: int = TOP_K):
    docs = store.similarity_search(question, k=k)
    messages = PROMPT.format_messages(context=format_context(docs), question=question)
    response = llm.invoke(messages)
    return response.content, docs
