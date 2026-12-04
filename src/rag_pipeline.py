from src.config import TOP_K
from src.prompts import PROMPT


def format_context(docs):
    context_parts = []

    for doc in docs:
        source = doc.metadata.get("source", "Unknown")
        page = doc.metadata.get("page", "Unknown")

        context_parts.append(
            f"""
Source: {source}
Page: {page}
Content:
{doc.page_content}
"""
        )

    return "\n\n".join(context_parts)


def get_retrieval_k(question):
    question_lower = question.lower()

    broad_keywords = [
        "tell me about",
        "overview",
        "explain the college",
        "college details",
        "about cbit",
        "describe",
        "complete information"
    ]

    if any(keyword in question_lower for keyword in broad_keywords):
        return 10

    return TOP_K


def answer_question(question, store, llm, k=None):

    if k is None:
        k = get_retrieval_k(question)

    docs = store.similarity_search(
        question,
        k=k
    )

    if not docs:
        return (
            "I couldn't find relevant information "
            "in the available college documents.",
            []
        )

    context = format_context(docs)

    messages = PROMPT.format_messages(
        question=question,
        context=context
    )

    response = llm.invoke(messages)

    return response.content, docs

